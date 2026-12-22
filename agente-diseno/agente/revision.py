"""Revisión automática de una página en escritorio y en móvil con el navegador local."""
from __future__ import annotations

import html
import json
import os
import re
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List
from urllib.parse import unquote, urlparse

from .almacen import escribir_json
from .marca import contraste

NAVEGADORES = [
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
]
VISTAS = {"escritorio": (1440, 900), "movil": (390, 844)}

GUION = r"""
<script>
window.addEventListener('load', function () {
  setTimeout(function () {
    const ancho = document.documentElement.clientWidth;
    const resultado = { ancho: ancho, desborde: document.documentElement.scrollWidth - ancho, imagenes: [], texto: [], menu: null, fuera: [] };
    document.querySelectorAll('img').forEach(function (img) {
      if (img.complete && img.naturalWidth === 0) resultado.imagenes.push(img.getAttribute('src') || '(sin src)');
    });
    document.querySelectorAll('video').forEach(function (video) {
      if (video.error) resultado.imagenes.push(video.currentSrc || video.getAttribute('src') || 'video');
    });
    function rgb(valor) {
      const m = String(valor).match(/rgba?\(([^)]+)\)/);
      if (!m) return null;
      const p = m[1].split(/[,\s/]+/).filter(Boolean).map(Number);
      return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 };
    }
    function fondo(el) {
      let nodo = el;
      while (nodo && nodo.nodeType === 1) {
        const estilo = getComputedStyle(nodo);
        if (estilo.backgroundImage && estilo.backgroundImage !== 'none') return null;
        const c = rgb(estilo.backgroundColor);
        if (c && c.a >= 0.95) return c;
        nodo = nodo.parentElement;
      }
      return { r: 255, g: 255, b: 255, a: 1 };
    }
    function hex(c) { return '#' + [c.r, c.g, c.b].map(v => Math.round(v).toString(16).padStart(2, '0')).join(''); }
    const vistos = new Set();
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    let nodo;
    while ((nodo = walker.nextNode())) {
      const texto = nodo.textContent.replace(/\s+/g, ' ').trim();
      const el = nodo.parentElement;
      if (!texto || !el || el.closest('script,style,svg,.sr,[aria-hidden="true"],.escena')) continue;
      const estilo = getComputedStyle(el);
      const caja = el.getBoundingClientRect();
      if (estilo.visibility === 'hidden' || estilo.display === 'none' || Number(estilo.opacity) < 0.1 || caja.width < 2 || caja.height < 2) continue;
      if (estilo.webkitTextFillColor === 'rgba(0, 0, 0, 0)' || estilo.color === 'rgba(0, 0, 0, 0)') continue;
      const color = rgb(estilo.webkitTextFillColor && estilo.webkitTextFillColor !== 'rgba(0, 0, 0, 0)' ? estilo.webkitTextFillColor : estilo.color);
      const bg = fondo(el);
      if (color && bg && color.a >= 0.9) {
        const clave = hex(color) + hex(bg);
        if (!vistos.has(clave)) {
          vistos.add(clave);
          resultado.texto.push({ texto: texto.slice(0, 60), color: hex(color), fondo: hex(bg), tamano: parseFloat(estilo.fontSize), peso: estilo.fontWeight });
        }
      }
      if (caja.right > ancho + 2 && caja.left < ancho && estilo.position !== 'fixed') {
        const contenedor = el.closest('[style*="overflow"], .galeria, .marquesina, [class*="scroll"], [class*="marquee"]');
        if (!contenedor && resultado.fuera.length < 8) resultado.fuera.push(texto.slice(0, 50));
      }
    }
    const boton = document.querySelector('#menu, .menu, [aria-controls], [class*="menu-btn"], [class*="burger"], button[aria-label*="men" i]');
    if (boton) {
      const r = boton.getBoundingClientRect();
      const e = getComputedStyle(boton);
      resultado.menu = { visible: r.width > 0 && r.height > 0 && e.display !== 'none' && e.visibility !== 'hidden', ancho: Math.round(r.width), alto: Math.round(r.height) };
    }
    const salida = document.createElement('pre');
    salida.id = 'revision-automatica';
    salida.textContent = JSON.stringify(resultado);
    document.body.appendChild(salida);
  }, 1200);
});
</script>
"""


def navegador() -> Path | None:
    for ruta in NAVEGADORES:
        if ruta.is_file():
            return ruta
    return None


def _referencias_faltantes(carpeta: Path, pagina: str) -> List[str]:
    faltantes = []
    patrones = [
        r"""(?:src|href|poster)\s*=\s*["']([^"'#]+)["']""",
        r"""url\(\s*["']?([^"')#]+)["']?\s*\)""",
        r"""\.src\s*=\s*["']([^"'#]+)["']""",
    ]
    vistos = set()
    for patron in patrones:
        for ref in re.findall(patron, pagina, re.IGNORECASE):
            ref = ref.strip()
            if not ref or ref in vistos or ref.startswith(("data:", "http:", "https:", "//", "mailto:", "tel:", "javascript:", "blob:", "#")):
                continue
            if any(token in ref for token in ("${", "{{", "' +", '" +')):
                continue
            vistos.add(ref)
            ruta = unquote(urlparse(ref).path)
            if not ruta or ruta.startswith("/"):
                continue
            if not (carpeta / ruta).resolve().is_file() and re.search(r"\.[A-Za-z0-9]{2,5}$", ruta):
                faltantes.append(ref)
    return faltantes


def _medir(exe: Path, archivo: Path, ancho: int, alto: int) -> Dict[str, Any] | None:
    # Chrome no reduce su ventana por debajo de 500 px, así que la vista móvil
    # se carga dentro de un marco del ancho pedido.
    marco = archivo.with_name("_revision_marco.html")
    marco.write_text(
        "<!DOCTYPE html><html><head><meta charset='utf-8'><style>html,body{margin:0;background:#fff}"
        f"iframe{{display:block;border:0;width:{ancho}px;height:{alto}px}}</style></head><body>"
        f"<iframe id='marco' src='{html.escape(archivo.name)}'></iframe>"
        "<script>document.getElementById('marco').addEventListener('load',function(){"
        "const f=this;const t=setInterval(function(){const d=f.contentDocument;"
        "const r=d&&d.getElementById('revision-automatica');if(r){clearInterval(t);"
        "const s=document.createElement('pre');s.id='revision-automatica';s.textContent=r.textContent;document.body.appendChild(s);}},200);});</script>"
        "</body></html>",
        encoding="utf-8",
    )
    try:
        return _volcar(exe, marco, max(ancho, 520), alto + 20)
    finally:
        if marco.exists():
            os.remove(marco)


def _volcar(exe: Path, archivo: Path, ancho: int, alto: int) -> Dict[str, Any] | None:
    with tempfile.TemporaryDirectory(prefix="revision-perfil-") as perfil:
        comando = [
            str(exe), "--headless=new", "--disable-gpu", "--no-first-run", "--no-default-browser-check",
            "--allow-file-access-from-files",
            "--disable-extensions", "--hide-scrollbars", f"--user-data-dir={perfil}",
            f"--window-size={ancho},{alto}", "--virtual-time-budget=5000", "--dump-dom",
            archivo.resolve().as_uri(),
        ]
        try:
            proceso = subprocess.run(comando, capture_output=True, timeout=60, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        except (subprocess.TimeoutExpired, OSError):
            return None
    salida = proceso.stdout.decode("utf-8", errors="ignore")
    coincidencia = re.search(r'<pre id="revision-automatica">(.*?)</pre>', salida, re.DOTALL)
    if not coincidencia:
        return None
    try:
        return json.loads(html.unescape(coincidencia.group(1)))
    except json.JSONDecodeError:
        return None


def revisar(carpeta: Path) -> Dict[str, Any]:
    indice = carpeta / "index.html"
    informe: Dict[str, Any] = {
        "fecha": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "vistas": {},
        "problemas": [],
        "avisos": [],
    }
    if not indice.is_file():
        informe["problemas"].append("La página no tiene index.html.")
        informe["ok"] = False
        escribir_json(carpeta / "revision.json", informe)
        return informe
    pagina = indice.read_text(encoding="utf-8", errors="ignore")
    for ref in _referencias_faltantes(carpeta, pagina):
        informe["problemas"].append(f"Falta el archivo local `{ref}`.")
    if 'rel="icon"' not in pagina and "rel='icon'" not in pagina:
        informe["avisos"].append("La página no declara un icono de pestaña.")
    if re.search(r"https?://(?:fonts\.googleapis|fonts\.gstatic|cdn\.|unpkg|cdnjs)", pagina):
        informe["problemas"].append("La página carga recursos externos. Usa archivos locales.")

    # SEO básico
    titulo = re.search(r"<title>(.*?)</title>", pagina, re.IGNORECASE | re.DOTALL)
    if not titulo or not titulo.group(1).strip():
        informe["problemas"].append("La página no tiene título.")
    elif len(html.unescape(titulo.group(1).strip())) > 70:
        informe["avisos"].append("El título de la página supera los 70 caracteres.")
    descripcion = re.search(r'<meta\s+name=["\']description["\']\s+content=["\']([^"\']*)["\']', pagina, re.IGNORECASE)
    if not descripcion or not descripcion.group(1).strip():
        informe["avisos"].append("La página no tiene descripción para buscadores.")
    if not re.search(r"<html[^>]*\slang=", pagina, re.IGNORECASE):
        informe["avisos"].append("La página no indica su idioma.")
    encabezados = len(re.findall(r"<h1\b", pagina, re.IGNORECASE))
    if encabezados == 0:
        informe["problemas"].append("La página no tiene un encabezado principal h1.")
    elif encabezados > 1:
        informe["avisos"].append(f"La página tiene {encabezados} encabezados h1.")
    sin_alt = [etiqueta for etiqueta in re.findall(r"<img\b[^>]*>", pagina, re.IGNORECASE) if not re.search(r"\salt\s*=", etiqueta, re.IGNORECASE)]
    if sin_alt:
        informe["avisos"].append(f"{len(sin_alt)} imagen(es) no tienen texto alternativo.")

    # Peso de los recursos
    pesados = []
    total = 0
    for archivo in carpeta.rglob("*"):
        if not archivo.is_file() or "versiones" in archivo.relative_to(carpeta).parts:
            continue
        tamano = archivo.stat().st_size
        total += tamano
        if archivo.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp") and tamano > 1_500_000:
            pesados.append(f"{archivo.relative_to(carpeta).as_posix()} ({tamano / 1_000_000:.1f} MB)")
        if archivo.suffix.lower() in (".mp4", ".webm") and tamano > 12_000_000:
            pesados.append(f"{archivo.relative_to(carpeta).as_posix()} ({tamano / 1_000_000:.1f} MB)")
    informe["peso_mb"] = round(total / 1_000_000, 2)
    if pesados:
        informe["avisos"].append("Archivos pesados que conviene comprimir: " + ", ".join(pesados[:6]) + ".")
    if total > 30_000_000:
        informe["avisos"].append(f"La página ocupa {total / 1_000_000:.1f} MB en total.")

    exe = navegador()
    if not exe:
        informe["avisos"].append("No encontré Chrome ni Edge para revisar la página en escritorio y móvil.")
    else:
        temporal = carpeta / "_revision.html"
        temporal.write_text(pagina.replace("</body>", GUION + "\n</body>", 1) if "</body>" in pagina else pagina + GUION, encoding="utf-8")
        try:
            for nombre, (ancho, alto) in VISTAS.items():
                medida = _medir(exe, temporal, ancho, alto)
                if medida is None:
                    informe["avisos"].append(f"No pude medir la vista de {nombre}.")
                    continue
                informe["vistas"][nombre] = medida
                if medida.get("desborde", 0) > 2:
                    informe["problemas"].append(f"En {nombre} la página se desplaza {int(medida['desborde'])} px hacia los lados.")
                for src in sorted(set(medida.get("imagenes", []))):
                    mensaje = f"En {nombre} no carga la imagen `{src}`."
                    if mensaje not in informe["problemas"]:
                        informe["problemas"].append(mensaje)
                for elemento in medida.get("fuera", []):
                    informe["avisos"].append(f"En {nombre} el texto «{elemento}» sale del ancho visible.")
                for texto in medida.get("texto", []):
                    try:
                        relacion = contraste(texto["color"], texto["fondo"])
                    except (ValueError, KeyError):
                        continue
                    grande = texto.get("tamano", 0) >= 24 or (texto.get("tamano", 0) >= 18.66 and str(texto.get("peso", "")).isdigit() and int(texto["peso"]) >= 700)
                    minimo = 3.0 if grande else 4.5
                    if relacion < minimo:
                        informe["problemas"].append(
                            f"En {nombre} el texto «{texto['texto']}» tiene poco contraste ({relacion:.1f}:1, mínimo {minimo}:1)."
                        )
                menu = medida.get("menu")
                if nombre == "movil" and menu and not menu.get("visible"):
                    tiene_nav = bool(re.search(r"<nav\b", pagina, re.IGNORECASE))
                    if tiene_nav:
                        informe["problemas"].append("En móvil el botón del menú no se ve.")
                if nombre == "movil" and menu and menu.get("visible") and (menu.get("ancho", 0) < 32 or menu.get("alto", 0) < 32):
                    informe["avisos"].append("En móvil el botón del menú es menor de 32 px.")
        finally:
            if temporal.exists():
                os.remove(temporal)
    informe["problemas"] = list(dict.fromkeys(informe["problemas"]))
    informe["avisos"] = list(dict.fromkeys(informe["avisos"]))
    informe["completa"] = set(informe["vistas"]) == set(VISTAS)
    informe["ok"] = not informe["problemas"] and informe["completa"]
    if not informe["completa"]:
        informe["resumen"] = "La revisión quedó incompleta porque no se pudieron medir todas las vistas."
    elif informe["ok"]:
        informe["resumen"] = "Revisión en escritorio y móvil sin problemas."
    else:
        informe["resumen"] = f"La revisión encontró {len(informe['problemas'])} problema(s)."
    escribir_json(carpeta / "revision.json", informe)
    return informe
