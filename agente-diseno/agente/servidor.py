"""Servidor local del agente de diseño en http://127.0.0.1:8096."""
from __future__ import annotations

import json
import mimetypes
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from agente import biblioteca, conocimiento, contacto, contenido, conversacion, creacion, descarga, edicion, favoritos, imagenes, marca, opiniones, portal_api, publicacion, revision, secciones, tendencias
    from agente.almacen import leer_json
    from agente.rutas import AGENTE, CONOCIMIENTO, INTERFAZ, PAGINAS, PROMPTS, PROPUESTAS, PROYECTOS, TENDENCIAS
else:
    from . import biblioteca, conocimiento, contacto, contenido, conversacion, creacion, descarga, edicion, favoritos, imagenes, marca, opiniones, portal_api, publicacion, revision, secciones, tendencias
    from .almacen import leer_json
    from .rutas import AGENTE, CONOCIMIENTO, INTERFAZ, PAGINAS, PROMPTS, PROPUESTAS, PROYECTOS, TENDENCIAS

PUERTO = 8096
MAX_CUERPO = 200_000
MAX_ARCHIVO = 6_000_000
ICONO = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#1d211c"/><circle cx="16" cy="16" r="8" fill="#b4502a"/><circle cx="16" cy="16" r="3" fill="#f4f0e8"/></svg>"""
RAICES = {
    "/vitrina/": PROYECTOS,
    "/paginas/": PAGINAS,
    "/propuestas/": PROPUESTAS,
    "/conocimiento/": CONOCIMIENTO,
    "/biblioteca/prompts/": PROMPTS,
}
INTERVALO_REVISION = 24 * 60 * 60


def _dentro(destino: Path, base: Path) -> bool:
    try:
        destino.relative_to(base)
        return True
    except ValueError:
        return False


def archivo_seguro(raiz: Path, relativo: str) -> Path | None:
    relativo = unquote(relativo).lstrip("/")
    destino = (raiz / relativo).resolve()
    permitidas = [raiz.resolve()]
    if raiz == PAGINAS and (PAGINAS / "michael").is_dir():
        # Michael comparte una sola copia con la página de la vitrina.
        permitidas.append((PROYECTOS / "prod-michael").resolve())
    if not any(_dentro(destino, base) for base in permitidas):
        return None
    if destino.is_dir():
        destino = destino / "index.html"
    return destino if destino.is_file() else None


class Manejador(BaseHTTPRequestHandler):
    server_version = "AgenteDiseno/1.0"

    def log_message(self, formato, *args):
        if "/api/" in str(args[0] if args else ""):
            super().log_message(formato, *args)

    def _json(self, estado: int, datos) -> None:
        cuerpo = json.dumps(datos, ensure_ascii=False).encode("utf-8")
        self.send_response(estado)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(cuerpo)

    def _archivo(self, ruta: Path) -> None:
        tipo = mimetypes.guess_type(str(ruta))[0] or "application/octet-stream"
        if ruta.suffix in (".md", ".txt"):
            tipo = "text/plain; charset=utf-8"
        elif tipo.startswith("text/") or tipo in ("application/javascript", "application/json"):
            tipo += "; charset=utf-8"
        datos = ruta.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", tipo)
        self.send_header("Content-Length", str(len(datos)))
        self.end_headers()
        self.wfile.write(datos)

    def _bytes(self, limite: int) -> bytes:
        try:
            longitud = int(self.headers.get("Content-Length", "0") or 0)
        except ValueError:
            raise ValueError("Solicitud no válida.")
        if longitud <= 0 or longitud > limite:
            raise ValueError("Solicitud vacía o demasiado grande.")
        return self.rfile.read(longitud)

    def _cuerpo(self) -> dict:
        datos = json.loads(self._bytes(MAX_CUERPO).decode("utf-8"))
        if not isinstance(datos, dict):
            raise ValueError("Solicitud no válida.")
        return datos

    def _icono(self) -> None:
        datos = ICONO.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "image/svg+xml")
        self.send_header("Content-Length", str(len(datos)))
        self.send_header("Cache-Control", "public, max-age=86400")
        self.end_headers()
        self.wfile.write(datos)

    def _zip(self, nombre: str, datos: bytes) -> None:
        self.send_response(200)
        self.send_header("Content-Type", "application/zip")
        self.send_header("Content-Disposition", f'attachment; filename="{nombre}"')
        self.send_header("Content-Length", str(len(datos)))
        self.end_headers()
        self.wfile.write(datos)

    def do_GET(self):
        partes = urlparse(self.path)
        ruta = partes.path
        consulta = {clave: valores[0] for clave, valores in parse_qs(partes.query).items()}
        if ruta in ("/", "/index.html"):
            return self._archivo(INTERFAZ / "index.html")
        if ruta in ("/favicon.ico", "/favicon.svg"):
            return self._icono()
        if ruta == "/api/estado":
            return self._json(200, conversacion.estado())
        if ruta == "/api/pagina/descargar":
            resultado = descarga.paquete(consulta.get("slug", ""), consulta.get("origen", "agente"))
            if not resultado:
                return self._json(404, {"error": "No encuentro esa página."})
            return self._zip(*resultado)
        if ruta == "/api/biblioteca":
            return self._json(200, biblioteca.buscar(
                consulta.get("q", ""), consulta.get("tipo", ""), consulta.get("tono", ""),
                consulta.get("categoria", ""), consulta.get("ola", ""), consulta.get("medio", ""),
                int(consulta.get("desde", "0")) if consulta.get("desde", "0").isdigit() else 0,
            ))
        if ruta == "/api/favoritos":
            return self._json(200, favoritos.listar())
        if ruta == "/api/pagina/versiones":
            return self._json(200, {"ok": True, "versiones": edicion.versiones(consulta.get("slug", "")), "datos": edicion.cargar(consulta.get("slug", ""))})
        if ruta == "/api/contacto":
            return self._json(200, {"ok": True, "mensajes": contacto.listar()})
        if ruta == "/api/secciones":
            return self._json(200, {"secciones": secciones.TIPOS})
        if ruta == "/api/ia":
            return self._json(200, contenido.estado_ia())
        respuesta = portal_api.get(ruta)
        if respuesta:
            return self._json(*respuesta)
        if ruta == "/instrucciones.md":
            return self._archivo(AGENTE / "instrucciones.md")
        for prefijo, raiz in RAICES.items():
            if ruta.startswith(prefijo):
                archivo = archivo_seguro(raiz, ruta[len(prefijo):])
                if archivo:
                    return self._archivo(archivo)
                return self._json(404, {"error": "No encontrado."})
        return self._json(404, {"error": "No encontrado."})

    def do_POST(self):
        ruta = urlparse(self.path).path
        origen = self.headers.get("Origin")
        if origen and urlparse(origen).hostname not in ("127.0.0.1", "localhost"):
            return self._json(403, {"error": "Origen no permitido."})
        if ruta in portal_api.RUTAS_POST:
            try:
                cuerpo = self._bytes(portal_api.MAX_SESION)
            except ValueError as exc:
                return self._json(400, {"error": str(exc)})
            respuesta = portal_api.post(ruta, self.headers.get("Content-Type", ""), cuerpo)
            if respuesta:
                return self._json(*respuesta)
        if ruta in ("/api/propuesta/marca", "/api/logo", "/api/imagen"):
            return self._propuesta_con_marca(ruta)
        try:
            datos = self._cuerpo()
        except (ValueError, json.JSONDecodeError, UnicodeDecodeError) as exc:
            return self._json(400, {"error": str(exc)})
        try:
            if ruta == "/api/mensaje":
                return self._json(200, conversacion.responder(str(datos.get("mensaje", ""))))
            if ruta == "/api/propuesta":
                resultado = creacion.proponer(
                    str(datos.get("idea", "")), str(datos.get("publico", "")),
                    str(datos.get("tono", "")), str(datos.get("marca", "")),
                    str(datos.get("composicion", "")), str(datos.get("logo_id", "")),
                    str(datos.get("color_fondo", "")), str(datos.get("color_acento", "")),
                    str(datos.get("color_texto", "")),
                    datos.get("imagenes") if isinstance(datos.get("imagenes"), list) else [],
                    str(datos.get("estilo", "")),
                )
                return self._json(200 if resultado["ok"] else 400, resultado)
            if ruta == "/api/pagina/publicar":
                resultado = publicacion.publicar(str(datos.get("slug", "")), datos.get("aprobado") is True)
                return self._json(200 if resultado["ok"] else 400, resultado)
            if ruta == "/api/pagina/revisar":
                slug = str(datos.get("slug", ""))
                if not slug or "/" in slug or "\\" in slug or slug in (".", "..") or not (PAGINAS / slug / "index.html").is_file():
                    return self._json(404, {"ok": False, "error": "No encuentro esa página del agente."})
                return self._json(200, {"ok": True, "revision": revision.revisar(PAGINAS / slug)})
            if ruta == "/api/propuesta/aprobar":
                resultado = creacion.construir(str(datos.get("id", "")))
                return self._json(200 if resultado["ok"] else 400, resultado)
            if ruta == "/api/opinion":
                resultado = opiniones.registrar(str(datos.get("id", "")), str(datos.get("valor", "")), str(datos.get("comentario", "")))
                return self._json(200 if resultado["ok"] else 400, resultado)
            if ruta == "/api/tendencia":
                resultado = tendencias.agregar(
                    str(datos.get("nombre", "")), str(datos.get("resumen", "")),
                    str(datos.get("fuente", "")), str(datos.get("tipo", "tecnica")),
                    str(datos.get("como", "")),
                )
                return self._json(200 if resultado["ok"] else 400, resultado)
            if ruta == "/api/tendencia/decidir":
                resultado = tendencias.decidir(str(datos.get("id", "")), bool(datos.get("aprobar")))
                return self._json(200 if resultado["ok"] else 400, resultado)
            if ruta == "/api/metodologia/decidir":
                resultado = conocimiento.decidir_metodologia(str(datos.get("id", "")), bool(datos.get("aprobar")))
                return self._json(200 if resultado["ok"] else 400, resultado)
            if ruta == "/api/fuente":
                if datos.get("quitar"):
                    return self._json(200, tendencias.quitar_fuente(str(datos.get("url", ""))))
                resultado = tendencias.agregar_fuente(str(datos.get("url", "")), str(datos.get("nombre", "")))
                return self._json(200 if resultado["ok"] else 400, resultado)
            if ruta == "/api/fuentes/revisar":
                return self._json(200, tendencias.revisar_fuentes())
            if ruta == "/api/aprender":
                return self._json(200, conocimiento.aprender())
            if ruta == "/api/contacto":
                resultado = contacto.guardar(datos)
                return self._json(200 if resultado["ok"] else 400, resultado)
            if ruta == "/api/pagina/modificar":
                resultado = edicion.modificar(str(datos.get("slug", "")), datos.get("cambios") if isinstance(datos.get("cambios"), dict) else {})
                return self._json(200 if resultado["ok"] else 400, resultado)
            if ruta == "/api/pagina/restaurar":
                resultado = edicion.restaurar(str(datos.get("slug", "")), str(datos.get("version", "")))
                return self._json(200 if resultado["ok"] else 400, resultado)
            if ruta == "/api/favorito":
                resultado = favoritos.marcar_pagina(str(datos.get("referencia", "")), bool(datos.get("quitar")))
                return self._json(200 if resultado["ok"] else 400, resultado)
            if ruta == "/api/estilo":
                if datos.get("quitar"):
                    return self._json(200, favoritos.quitar_estilo(str(datos.get("id", ""))))
                resultado = favoritos.guardar_estilo(str(datos.get("referencia", "")), str(datos.get("nombre", "")))
                return self._json(200 if resultado["ok"] else 400, resultado)
            if ruta == "/api/variante":
                resultado = creacion.elegir_variante(str(datos.get("id", "")))
                return self._json(200 if resultado["ok"] else 400, resultado)
        except Exception as exc:  # respuesta controlada para la interfaz
            return self._json(500, {"error": f"El agente encontró un problema: {exc}"})
        return self._json(404, {"error": "No encontrado."})

    def _propuesta_con_marca(self, ruta: str) -> None:
        try:
            cuerpo = self._bytes(MAX_ARCHIVO)
            datos = json.loads(cuerpo.decode("utf-8"))
            if not isinstance(datos, dict):
                raise ValueError("Solicitud no válida.")
        except (ValueError, json.JSONDecodeError, UnicodeDecodeError) as exc:
            return self._json(400, {"ok": False, "error": str(exc)})
        try:
            if ruta == "/api/imagen":
                import uuid

                identificador = "img-" + uuid.uuid4().hex[:12]
                guardada = imagenes.guardar_imagen(str(datos.get("nombre", "")), str(datos.get("contenido", "")), identificador)
                return self._json(200, {"ok": True, "imagen_id": identificador, "url": f"/propuestas/imagenes/{guardada['archivo']}"})
            if ruta == "/api/logo":
                import uuid

                identificador = "logo-" + uuid.uuid4().hex[:12]
                guardado = marca.guardar_logo(str(datos.get("nombre", "")), str(datos.get("contenido", "")), identificador)
                marca.guardar_datos_logo(identificador, guardado)
                return self._json(200, {
                    "ok": True,
                    "logo_id": identificador,
                    "url": f"/propuestas/logos/{guardado['archivo']}",
                    "colores": guardado["colores"],
                })
            resultado = creacion.proponer(
                str(datos.get("idea", "")), str(datos.get("publico", "")),
                str(datos.get("tono", "")), str(datos.get("marca", "")),
                str(datos.get("composicion", "")), str(datos.get("logo_id", "")),
                str(datos.get("color_fondo", "")), str(datos.get("color_acento", "")),
                str(datos.get("color_texto", "")),
                datos.get("imagenes") if isinstance(datos.get("imagenes"), list) else [],
                str(datos.get("estilo", "")),
            )
            return self._json(200 if resultado["ok"] else 400, resultado)
        except ValueError as exc:
            return self._json(400, {"ok": False, "error": str(exc)})
        except Exception as exc:
            return self._json(500, {"ok": False, "error": f"El agente encontró un problema: {exc}"})


def revision_periodica() -> None:
    while True:
        time.sleep(60 * 30)
        try:
            if not tendencias.fuentes():
                continue
            ultima = leer_json(TENDENCIAS / "ultima_revision.json", {}).get("fecha", "")
            if ultima:
                from datetime import datetime, timezone

                pasada = datetime.fromisoformat(ultima)
                if (datetime.now(timezone.utc) - pasada).total_seconds() < INTERVALO_REVISION:
                    continue
            tendencias.revisar_fuentes()
        except Exception:
            continue


def iniciar(puerto: int = PUERTO) -> None:
    if not (CONOCIMIENTO / "indice.json").is_file():
        resumen = conocimiento.aprender()
        print(f"Conocimiento preparado con {resumen['prompts_leidos']} prompts.")
    hilo = threading.Thread(target=revision_periodica, daemon=True)
    hilo.start()
    servidor = ThreadingHTTPServer(("127.0.0.1", puerto), Manejador)
    print(f"Agente de diseño disponible en http://127.0.0.1:{puerto}/")
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        servidor.server_close()


if __name__ == "__main__":
    puerto = int(sys.argv[1]) if len(sys.argv) > 1 else PUERTO
    iniciar(puerto)
