"""Memoria de tendencias: entrada, revisión de fuentes y aprobación."""
from __future__ import annotations

import hashlib
import html
import ipaddress
import re
import socket
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser
from typing import Any, Dict, List, Optional

from .almacen import escribir_json, escribir_texto, leer_json
from .rutas import METODOLOGIAS, TENDENCIAS, preparar_carpetas

MAX_DESCARGA = 600_000
LAYOUTS_VALIDOS = {"capitulos", "editorial", "cinematico", "tablero", "bento", "galeria", "dividida"}


def _ahora() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def identificador(texto: str) -> str:
    plano = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode("ascii").lower()
    plano = re.sub(r"[^a-z0-9]+", "-", plano).strip("-")
    return plano[:60] or "tendencia"


def _carpetas() -> None:
    preparar_carpetas()
    for nombre in ("pendientes", "aprobadas", "rechazadas"):
        (TENDENCIAS / nombre).mkdir(parents=True, exist_ok=True)


def listar(estado: Optional[str] = None) -> List[Dict[str, Any]]:
    _carpetas()
    estados = [estado] if estado else ["pendientes", "aprobadas", "rechazadas"]
    resultado = []
    for nombre in estados:
        for archivo in sorted((TENDENCIAS / nombre).glob("*.json")):
            datos = leer_json(archivo, {})
            if datos:
                resultado.append(datos)
    return resultado


def agregar(
    nombre: str,
    resumen: str,
    fuente: str = "",
    tipo: str = "tecnica",
    como: str = "",
    layouts: Optional[List[str]] = None,
    origen: str = "agregada por el usuario",
) -> Dict[str, Any]:
    _carpetas()
    nombre = (nombre or "").strip()[:120]
    resumen = (resumen or "").strip()[:1200]
    if len(nombre) < 3 or len(resumen) < 10:
        return {"ok": False, "error": "Indica un nombre y una descripción breve de la tendencia."}
    if fuente and not fuente.startswith(("http://", "https://")):
        return {"ok": False, "error": "La fuente debe ser una dirección http o https."}
    base = "tendencia-" + identificador(nombre)
    existentes = {item["id"]: item for item in listar()}
    if base in existentes:
        return {"ok": False, "error": f"La tendencia «{nombre}» ya está registrada con estado {existentes[base]['estado']}.", "tendencia": existentes[base]}
    datos = {
        "id": base,
        "nombre": nombre,
        "resumen": resumen,
        "fuente": fuente.strip()[:500],
        "tipo": "metodologia" if tipo == "metodologia" else "tecnica",
        "como": como.strip()[:800],
        "layouts": [item for item in (layouts or []) if item in LAYOUTS_VALIDOS],
        "origen": origen,
        "estado": "pendiente",
        "registrada": _ahora(),
    }
    escribir_json(TENDENCIAS / "pendientes" / f"{base}.json", datos)
    return {"ok": True, "tendencia": datos}


def decidir(ident: str, aprobar: bool) -> Dict[str, Any]:
    _carpetas()
    if not re.fullmatch(r"[a-z0-9-]+", ident or ""):
        return {"ok": False, "error": "Identificador de tendencia no válido."}
    origen = TENDENCIAS / "pendientes" / f"{ident}.json"
    if not origen.is_file():
        return {"ok": False, "error": "No encuentro esa tendencia pendiente."}
    datos = leer_json(origen, {})
    datos["estado"] = "aprobada" if aprobar else "rechazada"
    datos["decidida"] = _ahora()
    destino = TENDENCIAS / ("aprobadas" if aprobar else "rechazadas") / origen.name
    escribir_json(destino, datos)
    origen.unlink()
    if aprobar and datos.get("tipo") == "metodologia":
        escribir_json(METODOLOGIAS / "aprobadas" / f"{ident}.json", {
            "id": ident,
            "nombre": datos["nombre"],
            "descripcion": datos["resumen"],
            "pasos": [parte.strip() for parte in re.split(r"[.;]\s+", datos.get("como") or datos["resumen"]) if parte.strip()][:6],
            "tecnicas": [],
            "layout": (datos.get("layouts") or ["editorial"])[0],
            "origen": "tendencia aprobada",
            "estado": "activa",
            "fuente": datos.get("fuente", ""),
        })
    if aprobar:
        escribir_texto(TENDENCIAS / "aprobadas" / f"{ident}.md", f"""# {datos['nombre']}

{datos['resumen']}

- Tipo: {datos['tipo']}
- Fuente: {datos.get('fuente') or 'sin fuente indicada'}
- Aprobada: {datos['decidida']}

## Aplicación

{datos.get('como') or 'Aplicar el principio de la tendencia con una ejecución original y recursos locales.'}
""")
    from .conocimiento import aprender

    aprender()
    return {"ok": True, "tendencia": datos}


def fuentes() -> List[Dict[str, Any]]:
    return leer_json(TENDENCIAS / "fuentes.json", [])


def agregar_fuente(url: str, nombre: str = "") -> Dict[str, Any]:
    url = (url or "").strip()
    error = validar_url(url)
    if error:
        return {"ok": False, "error": error}
    lista = fuentes()
    if any(item["url"] == url for item in lista):
        return {"ok": False, "error": "Esa fuente ya está registrada."}
    lista.append({"url": url, "nombre": (nombre or urllib.parse.urlparse(url).netloc)[:120], "agregada": _ahora(), "huella": "", "ultima_revision": ""})
    escribir_json(TENDENCIAS / "fuentes.json", lista)
    return {"ok": True, "fuentes": lista}


def quitar_fuente(url: str) -> Dict[str, Any]:
    lista = [item for item in fuentes() if item["url"] != url]
    escribir_json(TENDENCIAS / "fuentes.json", lista)
    return {"ok": True, "fuentes": lista}


def validar_url(url: str) -> str:
    partes = urllib.parse.urlparse(url or "")
    if partes.scheme not in ("http", "https") or not partes.hostname:
        return "La fuente debe ser una dirección http o https pública."
    if partes.username or partes.password:
        return "La dirección no puede incluir credenciales."
    try:
        direcciones = socket.getaddrinfo(partes.hostname, partes.port or (443 if partes.scheme == "https" else 80))
    except (socket.gaierror, UnicodeError, ValueError):
        return "No se pudo resolver la dirección de la fuente."
    for direccion in direcciones:
        ip = ipaddress.ip_address(direccion[4][0].split("%")[0])
        if not ip.is_global:
            return "Solo se revisan fuentes públicas de internet."
    return ""


class _RedireccionSegura(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if validar_url(newurl):
            raise urllib.error.URLError("La redirección apunta a una dirección no permitida.")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


class _Resumen(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.titulo = ""
        self.descripcion = ""
        self.encabezados: List[str] = []
        self._en_titulo = False
        self._en_encabezado = False
        self._actual = ""

    def handle_starttag(self, tag, attrs):
        atributos = dict(attrs)
        if tag == "title":
            self._en_titulo = True
        if tag in ("h1", "h2", "h3"):
            self._en_encabezado = True
            self._actual = ""
        if tag == "meta":
            clave = (atributos.get("name") or atributos.get("property") or "").lower()
            if clave in ("description", "og:description") and not self.descripcion:
                self.descripcion = atributos.get("content") or ""
            if clave == "og:title" and not self.titulo:
                self.titulo = atributos.get("content") or ""

    def handle_endtag(self, tag):
        if tag == "title":
            self._en_titulo = False
        if tag in ("h1", "h2", "h3") and self._en_encabezado:
            self._en_encabezado = False
            texto = " ".join(self._actual.split())
            if 3 <= len(texto) <= 120 and texto not in self.encabezados:
                self.encabezados.append(texto)

    def handle_data(self, data):
        if self._en_titulo and not self.titulo:
            self.titulo += data
        if self._en_encabezado:
            self._actual += data


def _descargar(url: str) -> str:
    solicitud = urllib.request.Request(url, headers={"User-Agent": "AgenteDiseno/1.0 (revision de tendencias)"})
    abridor = urllib.request.build_opener(_RedireccionSegura)
    with abridor.open(solicitud, timeout=15) as respuesta:
        tipo = respuesta.headers.get("Content-Type", "")
        if "html" not in tipo and "text" not in tipo:
            raise ValueError("La fuente no devuelve una página de texto.")
        datos = respuesta.read(MAX_DESCARGA)
        codificacion = respuesta.headers.get_content_charset() or "utf-8"
    return datos.decode(codificacion, errors="ignore")


def revisar_fuentes() -> Dict[str, Any]:
    """Lee el título, la descripción y los encabezados de cada fuente registrada."""
    _carpetas()
    lista = fuentes()
    nuevas = []
    errores = []
    sin_cambios = []
    for fuente in lista:
        url = fuente["url"]
        error = validar_url(url)
        if error:
            errores.append({"url": url, "error": error})
            continue
        try:
            contenido = _descargar(url)
        except (urllib.error.URLError, TimeoutError, ValueError, OSError) as exc:
            errores.append({"url": url, "error": f"No se pudo leer la fuente: {exc}"[:200]})
            continue
        parser = _Resumen()
        parser.feed(contenido)
        titulo = " ".join(html.unescape(parser.titulo).split())[:120]
        descripcion = " ".join(html.unescape(parser.descripcion).split())[:400]
        encabezados = [html.unescape(item) for item in parser.encabezados[:8]]
        huella = hashlib.sha256("|".join([titulo, descripcion, *encabezados]).encode("utf-8")).hexdigest()
        fuente["ultima_revision"] = _ahora()
        if huella == fuente.get("huella"):
            sin_cambios.append(url)
            continue
        fuente["huella"] = huella
        nombre = titulo or fuente.get("nombre") or url
        partes = []
        if descripcion:
            partes.append(descripcion)
        if encabezados:
            partes.append("Temas visibles: " + "; ".join(encabezados) + ".")
        resumen = " ".join(partes) or f"Contenido publicado en {url}."
        resultado = agregar(
            nombre=f"{nombre}"[:110] + (f" ({huella[:4]})" if any(item["id"] == "tendencia-" + identificador(nombre) for item in listar()) else ""),
            resumen=resumen[:1200],
            fuente=url,
            origen="revisión de fuente registrada",
        )
        if resultado.get("ok"):
            nuevas.append(resultado["tendencia"])
        else:
            sin_cambios.append(url)
    escribir_json(TENDENCIAS / "fuentes.json", lista)
    escribir_json(TENDENCIAS / "ultima_revision.json", {"fecha": _ahora(), "nuevas": len(nuevas), "errores": errores})
    return {"ok": True, "fuentes": len(lista), "nuevas": nuevas, "sin_cambios": sin_cambios, "errores": errores}
