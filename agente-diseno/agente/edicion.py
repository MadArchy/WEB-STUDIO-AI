"""Cambios sobre páginas ya construidas, con historial de versiones."""
from __future__ import annotations

import re
import shutil
from typing import Any, Dict, List

from . import creacion, revision, secciones
from .almacen import escribir_json, escribir_texto, leer_json
from .marca import _hex, contraste, luminancia, mezclar
from .rutas import PAGINAS, PROPUESTAS

FUENTES_TITULO = {
    "serif": "'Playfair Display', Georgia, serif",
    "sans": "'Space Grotesk', 'Inter', 'Segoe UI', sans-serif",
    "condensada": "'Anton', 'Arial Narrow', Impact, sans-serif",
}


def _copiar_anton(carpeta) -> None:
    from .rutas import PROYECTOS

    destino = carpeta / "assets" / "fonts"
    destino.mkdir(parents=True, exist_ok=True)
    reglas = []
    for nombre in ("anton-f043da41c28a588a.woff2", "anton-9514cf6d61e9b22c.woff2"):
        origen = PROYECTOS / "prod-michael" / "assets" / "fonts" / nombre
        if origen.is_file():
            shutil.copy2(origen, destino / nombre)
            reglas.append(f"@font-face{{font-family:'Anton';font-style:normal;font-weight:400;font-display:swap;src:url('assets/fonts/{nombre}') format('woff2')}}")
    if reglas:
        archivo = carpeta / "index.html"
        pagina = archivo.read_text(encoding="utf-8")
        pagina = pagina.replace("</style>", "\n".join(reglas) + "\n</style>", 1)
        escribir_texto(archivo, pagina)


def _carpeta(slug: str):
    if not re.fullmatch(r"[a-z0-9-]+", slug or ""):
        return None
    carpeta = PAGINAS / slug
    return carpeta if (carpeta / "index.html").is_file() else None


def cargar(slug: str) -> Dict[str, Any]:
    carpeta = _carpeta(slug)
    if not carpeta:
        return {}
    propuesta = leer_json(carpeta / "propuesta.json", {})
    if propuesta:
        return propuesta
    meta = leer_json(carpeta / "project.json", {})
    if meta.get("propuesta"):
        return leer_json(PROPUESTAS / f"{meta['propuesta']}.json", {})
    return {}


def versiones(slug: str) -> List[Dict[str, Any]]:
    carpeta = _carpeta(slug)
    if not carpeta or not (carpeta / "versiones").is_dir():
        return []
    resultado = []
    for version in sorted((carpeta / "versiones").iterdir()):
        if version.is_dir():
            datos = leer_json(version / "version.json", {"version": version.name})
            datos["url"] = f"/paginas/{slug}/versiones/{version.name}/index.html"
            resultado.append(datos)
    return resultado


def _aplicar_colores(p: Dict[str, Any], cambios: Dict[str, Any]) -> None:
    colores = dict(p["colores"])
    for clave, campo in (("fondo", "color_fondo"), ("acento", "color_acento"), ("texto", "color_texto")):
        if cambios.get(campo):
            colores[clave] = _hex(str(cambios[campo]))
    if contraste(colores["texto"], colores["fondo"]) < 4.5:
        colores["texto"] = "#f4f6f5" if luminancia(colores["fondo"]) < 0.4 else "#111416"
    colores["superficie"] = mezclar(colores["fondo"], colores["texto"], 0.08)
    colores["suave"] = mezclar(colores["texto"], colores["fondo"], 0.35)
    colores["contraste"] = "#ffffff" if contraste(colores["acento"], "#ffffff") >= contraste(colores["acento"], "#0a0d0e") else "#0a0d0e"
    colores["nombre"] = "Colores ajustados"
    p["colores"] = colores
    p["paleta"] = "ajustada"
    p["paleta_nombre"] = "Colores ajustados"


def modificar(slug: str, cambios: Dict[str, Any]) -> Dict[str, Any]:
    carpeta = _carpeta(slug)
    if not carpeta:
        return {"ok": False, "error": "No encuentro esa página del agente."}
    p = cargar(slug)
    if not p:
        return _modificar_html(slug, carpeta, cambios)
    if not (carpeta / "versiones").is_dir() or not any((carpeta / "versiones").iterdir()):
        creacion.guardar_version(carpeta, "Versión anterior al primer cambio")
    aplicados = []
    try:
        if cambios.get("titular"):
            texto = " ".join(str(cambios["titular"]).split())[:120]
            partes = [parte.strip() for parte in re.split(r"\s*[|/]\s*", texto) if parte.strip()]
            if len(partes) == 1:
                palabras = texto.split()
                mitad = max(1, len(palabras) // 2)
                partes = [" ".join(palabras[:mitad]), " ".join(palabras[mitad:])] if len(palabras) > 3 else [texto]
            p["titular"] = [parte for parte in partes if parte][:2]
            aplicados.append("titular")
        if cambios.get("descripcion"):
            p["descripcion"] = " ".join(str(cambios["descripcion"]).split())[:300]
            aplicados.append("descripción")
        if cambios.get("accion"):
            p["accion"] = " ".join(str(cambios["accion"]).split())[:40]
            aplicados.append("acción principal")
        if cambios.get("marca"):
            p["marca"] = " ".join(str(cambios["marca"]).split())[:40]
            aplicados.append("nombre")
        if any(cambios.get(c) for c in ("color_fondo", "color_acento", "color_texto")):
            _aplicar_colores(p, cambios)
            aplicados.append("colores")
        if cambios.get("paleta") in creacion.PALETAS:
            p["paleta"] = cambios["paleta"]
            p["colores"] = dict(creacion.PALETAS[cambios["paleta"]])
            p["paleta_nombre"] = p["colores"]["nombre"]
            aplicados.append("paleta")
        if cambios.get("layout") in creacion.LAYOUT_NOMBRES:
            p["layout"] = cambios["layout"]
            p["layout_nombre"] = creacion.LAYOUT_NOMBRES[cambios["layout"]]
            aplicados.append("composición")
        if cambios.get("degradado"):
            from .biblioteca import DEGRADADOS

            opciones = {f"degradado-local-{i}": css for i, (_, css) in enumerate(DEGRADADOS, 1)}
            if cambios["degradado"] not in opciones:
                return {"ok": False, "error": "Degradado no reconocido."}
            p["degradado"] = opciones[cambios["degradado"]]
            aplicados.append("fondo degradado")
        if cambios.get("quitar_degradado"):
            p.pop("degradado", None)
            aplicados.append("fondo degradado retirado")
        if cambios.get("fuente") in FUENTES_TITULO:
            p["fuente_titulo"] = cambios["fuente"]
            aplicados.append("tipografía")
        if cambios.get("agregar_seccion"):
            tipo = str(cambios["agregar_seccion"])
            if tipo not in secciones.TIPOS:
                return {"ok": False, "error": "Sección no reconocida. Opciones: " + ", ".join(secciones.TIPOS)}
            extras = list(p.get("secciones_extra", []))
            if tipo not in extras:
                extras.append(tipo)
            p["secciones_extra"] = extras
            aplicados.append(f"sección {secciones.TIPOS[tipo].lower()}")
        if cambios.get("quitar_seccion"):
            tipo = str(cambios["quitar_seccion"])
            p["secciones_extra"] = [s for s in p.get("secciones_extra", []) if s != tipo]
            if tipo == "galeria":
                p["sin_galeria"] = True
                p["secciones_extra"] = [s for s in p["secciones_extra"] if s != "galeria"]
        if cambios.get("agregar_seccion") == "galeria":
            p["sin_galeria"] = False
            aplicados.append("sección retirada")
        if isinstance(cambios.get("seccion"), dict):
            indice = int(cambios["seccion"].get("indice", 0)) - 1
            if 0 <= indice < len(p["secciones"]):
                if cambios["seccion"].get("titulo"):
                    p["secciones"][indice]["titulo"] = " ".join(str(cambios["seccion"]["titulo"]).split())[:60]
                if cambios["seccion"].get("texto"):
                    p["secciones"][indice]["texto"] = " ".join(str(cambios["seccion"]["texto"]).split())[:300]
                aplicados.append(f"sección {indice + 1}")
        if cambios.get("imagenes") is not None and isinstance(cambios.get("imagenes"), list):
            p["imagenes"] = [str(i) for i in cambios["imagenes"]]
            aplicados.append("imágenes")
    except (ValueError, TypeError) as exc:
        return {"ok": False, "error": str(exc)}
    if not aplicados:
        return {"ok": False, "error": "No indicaste ningún cambio."}

    creacion.escribir_pagina(carpeta, p, slug)
    if p.get("fuente_titulo") in FUENTES_TITULO and p.get("layout") != "tipografico":
        pagina = (carpeta / "index.html").read_text(encoding="utf-8")
        fuente = FUENTES_TITULO[p["fuente_titulo"]]
        pagina = pagina.replace("</style>", f"h1,h2,h3{{font-family:{fuente}}}\n</style>", 1)
        escribir_texto(carpeta / "index.html", pagina)
    if p.get("fuente_titulo") == "condensada":
        _copiar_anton(carpeta)
    if p.get("degradado"):
        pagina = (carpeta / "index.html").read_text(encoding="utf-8")
        fondo = f'<style id="fondo-degradado">body{{background-image:{p["degradado"]}!important;background-attachment:fixed}}</style>'
        pagina = pagina.replace("</head>", fondo + "\n</head>", 1)
        escribir_texto(carpeta / "index.html", pagina)
    escribir_json(carpeta / "propuesta.json", p)
    escribir_texto(carpeta / "PROMPT.md", creacion.prompt_de_produccion(p))
    if p.get("id"):
        escribir_json(PROPUESTAS / f"{p['id']}.json", p)
    meta = leer_json(carpeta / "project.json", {})
    meta.update({"name": p["marca"], "layout": p["layout"], "paleta": p["paleta"]})
    escribir_json(carpeta / "project.json", meta)
    version = creacion.guardar_version(carpeta, "Cambio: " + ", ".join(aplicados))
    informe = revision.revisar(carpeta)
    return {
        "ok": True,
        "slug": slug,
        "cambios": aplicados,
        "version": version,
        "url": f"/paginas/{slug}/index.html",
        "revision": informe,
    }


def _modificar_html(slug: str, carpeta, cambios: Dict[str, Any]) -> Dict[str, Any]:
    """Aplica cambios directamente al HTML de páginas propias, como Michael, sin regenerarlas."""
    import html as html_mod

    archivo = carpeta / "index.html"
    pagina = archivo.read_text(encoding="utf-8")
    aplicados = []
    no_admitidos = [c for c in ("layout", "paleta", "fuente", "imagenes", "seccion") if cambios.get(c)]
    if no_admitidos:
        return {"ok": False, "error": "Esta página tiene un diseño propio. Puedes cambiar su titular, descripción, nombre, colores, fondo degradado y secciones añadidas."}

    def esc(valor: Any, limite: int) -> str:
        return html_mod.escape(" ".join(str(valor).split())[:limite], quote=True)

    if cambios.get("titular"):
        texto = esc(cambios["titular"], 120)
        pagina, n = re.subn(r"(<h1\b[^>]*>).*?(</h1>)", lambda m: m.group(1) + texto + m.group(2), pagina, count=1, flags=re.DOTALL)
        if n:
            aplicados.append("titular")
    if cambios.get("descripcion"):
        texto = esc(cambios["descripcion"], 300)
        pagina, n = re.subn(
            r'(<meta\s+name=["\']description["\']\s+content=["\'])[^"\']*(["\'])',
            lambda m: m.group(1) + texto + m.group(2), pagina, count=1, flags=re.IGNORECASE,
        )
        if not n:
            pagina = pagina.replace("</head>", f'  <meta name="description" content="{texto}">\n</head>', 1)
        aplicados.append("descripción")
    if cambios.get("marca"):
        texto = esc(cambios["marca"], 60)
        pagina = re.sub(r"(<title>).*?(</title>)", lambda m: m.group(1) + texto + m.group(2), pagina, count=1, flags=re.DOTALL)
        aplicados.append("nombre")
    colores = []
    for campo, variable in (("color_fondo", "--fondo-ajustado"), ("color_acento", "--acento-ajustado"), ("color_texto", "--texto-ajustado")):
        if cambios.get(campo):
            try:
                valor = _hex(str(cambios[campo]))
            except ValueError as exc:
                return {"ok": False, "error": str(exc)}
            colores.append((campo, valor))
    if colores:
        reglas = []
        mapa = dict(colores)
        if "color_fondo" in mapa:
            reglas.append(f"body{{background-color:{mapa['color_fondo']}!important}}")
            reglas.append(f":root{{--fondo-logo:{mapa['color_fondo']};--fondo:{mapa['color_fondo']}}}")
        if "color_acento" in mapa:
            reglas.append(f":root{{--teal:{mapa['color_acento']};--acento:{mapa['color_acento']};--sx-acento:{mapa['color_acento']}}}")
        if "color_texto" in mapa:
            reglas.append(f"body{{color:{mapa['color_texto']}}}")
            reglas.append(f":root{{--blanco:{mapa['color_texto']};--texto:{mapa['color_texto']}}}")
        bloque = '<style id="colores-ajustados">' + "".join(reglas) + "</style>"
        if 'id="colores-ajustados"' in pagina:
            pagina = re.sub(r'<style id="colores-ajustados">.*?</style>', bloque, pagina, count=1, flags=re.DOTALL)
        else:
            pagina = pagina.replace("</head>", bloque + "\n</head>", 1)
        aplicados.append("colores")

    if cambios.get("degradado") or cambios.get("quitar_degradado"):
        from .biblioteca import DEGRADADOS

        opciones = {f"degradado-local-{i}": css for i, (_, css) in enumerate(DEGRADADOS, 1)}
        pagina = re.sub(r'<style id="fondo-degradado">.*?</style>\n?', "", pagina, flags=re.DOTALL)
        if cambios.get("degradado"):
            if cambios["degradado"] not in opciones:
                return {"ok": False, "error": "Degradado no reconocido."}
            pagina = pagina.replace("</head>", f'<style id="fondo-degradado">body{{background-image:{opciones[cambios["degradado"]]}!important;background-attachment:fixed}}</style>\n</head>', 1)
        aplicados.append("fondo degradado")
    tipo = str(cambios.get("agregar_seccion") or "")
    quitar = str(cambios.get("quitar_seccion") or "")
    if tipo:
        if tipo not in secciones.TIPOS:
            return {"ok": False, "error": "Sección no reconocida. Opciones: " + ", ".join(secciones.TIPOS)}
        if f'data-seccion="{tipo}"' in pagina:
            return {"ok": False, "error": "Esa sección ya está en la página."}
        titulo = re.search(r"<title>(.*?)</title>", pagina, re.DOTALL)
        nombre = html_mod.unescape(titulo.group(1).split("—")[0].strip()) if titulo else slug
        datos = {
            "marca": nombre,
            "accion": "Contactar",
            "secciones": [{"titulo": "Conversación", "texto": "Cuéntanos qué necesitas."}, {"titulo": "Propuesta", "texto": "Preparamos una respuesta para tu proyecto."}, {"titulo": "Entrega", "texto": "Avanzamos hasta el resultado acordado."}],
            "colores": {"acento": "#4aaea4", "contraste": "#0a0d0e"},
        }
        fotos = [
            f"assets/imagenes/{f.name}" for f in sorted((carpeta / "assets" / "imagenes").glob("*.jpg"))
        ] if (carpeta / "assets" / "imagenes").is_dir() else []
        if tipo == "galeria" and not fotos:
            fotos = [f"assets/{f.name}" for f in sorted((carpeta / "assets").glob("*.jpg")) if "poster" not in f.name and "logo" not in f.name][:4]
        bloque = secciones.bloque(tipo, datos, fotos, slug)
        if 'id="estilos-secciones"' not in pagina:
            bloque = '<style>:root{--sx-acento:#4aaea4;--sx-contraste:#0a0d0e}</style>' + secciones.CSS + bloque
        pagina = secciones.añadir_atributo_pagina(pagina, slug)
        posicion = pagina.find('<section class="contacto" id="contacto">')
        if posicion < 0:
            posicion = pagina.rfind("</main>")
        if posicion < 0:
            posicion = pagina.rfind("</body>")
        pagina = pagina[:posicion] + bloque + "\n" + pagina[posicion:]
        aplicados.append(f"sección {secciones.TIPOS[tipo].lower()}")
    if quitar:
        patron = re.compile(r'<section\b[^>]*data-seccion="' + re.escape(quitar) + r'"[^>]*>.*?</section>\s*(?:<script>.*?</script>)?', re.DOTALL)
        pagina, n = patron.subn("", pagina, count=1)
        if n:
            aplicados.append("sección retirada")
    if not aplicados:
        return {"ok": False, "error": "No indicaste ningún cambio aplicable."}
    if not (carpeta / "versiones").is_dir() or not any((carpeta / "versiones").iterdir()):
        creacion.guardar_version(carpeta, "Versión anterior al primer cambio")
    escribir_texto(archivo, pagina)
    version = creacion.guardar_version(carpeta, "Cambio: " + ", ".join(aplicados))
    return {
        "ok": True,
        "slug": slug,
        "cambios": aplicados,
        "version": version,
        "url": f"/paginas/{slug}/index.html",
        "revision": revision.revisar(carpeta),
        "edicion_directa": True,
    }


def restaurar(slug: str, version: str) -> Dict[str, Any]:
    carpeta = _carpeta(slug)
    if not carpeta or not re.fullmatch(r"v\d{3}", version or ""):
        return {"ok": False, "error": "Versión no válida."}
    origen = carpeta / "versiones" / version
    if not (origen / "index.html").is_file():
        return {"ok": False, "error": "No encuentro esa versión."}
    for archivo in ("index.html", "PROMPT.md", "project.json", "propuesta.json"):
        if (origen / archivo).is_file():
            shutil.copy2(origen / archivo, carpeta / archivo)
    if (origen / "assets").is_dir():
        if (carpeta / "assets").is_dir():
            shutil.rmtree(carpeta / "assets")
        shutil.copytree(origen / "assets", carpeta / "assets")
    p = leer_json(carpeta / "propuesta.json", {})
    if p.get("id"):
        escribir_json(PROPUESTAS / f"{p['id']}.json", p)
    nueva = creacion.guardar_version(carpeta, f"Restaurada desde {version}")
    return {"ok": True, "slug": slug, "version": nueva, "url": f"/paginas/{slug}/index.html", "revision": revision.revisar(carpeta)}
