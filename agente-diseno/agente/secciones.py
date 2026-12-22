"""Bloques que se pueden incorporar a una página creada y formulario de contacto local."""
from __future__ import annotations

import html
import re
from typing import Any, Dict, List

TIPOS = {
    "galeria": "Galería de imágenes",
    "precios": "Planes y precios",
    "proceso": "Proceso de trabajo",
    "preguntas": "Preguntas frecuentes",
    "cifras": "Cifras destacadas",
    "contacto": "Formulario de contacto",
}


def _e(valor: Any) -> str:
    return html.escape(str(valor), quote=True)


CSS = """
<style id="estilos-secciones">
.sx{padding:clamp(56px,8vw,110px) clamp(20px,6vw,90px)}
.sx h2{font-size:clamp(32px,4.6vw,64px);line-height:1.02;margin:0 0 28px;letter-spacing:-.02em}
.sx .sx-kicker{font-size:12px;letter-spacing:.24em;text-transform:uppercase;opacity:.7;margin:0 0 12px}
.sx-galeria{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}
.sx-galeria img{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:18px;display:block}
.sx-precios{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:18px}
.sx-plan{border:1px solid color-mix(in srgb,currentColor 18%,transparent);border-radius:20px;padding:28px;display:flex;flex-direction:column;gap:12px}
.sx-plan.destacado{outline:2px solid var(--sx-acento)}
.sx-plan .precio{font-size:40px;font-weight:700}
.sx-plan ul{margin:0;padding-left:18px;line-height:1.8}
.sx-plan a{align-self:flex-start;margin-top:auto;padding:12px 20px;border-radius:999px;background:var(--sx-acento);color:var(--sx-contraste);text-decoration:none;font-weight:600}
.sx-pasos{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:18px;counter-reset:paso}
.sx-pasos article{border-top:2px solid var(--sx-acento);padding-top:16px}
.sx-pasos article::before{counter-increment:paso;content:"0" counter(paso);display:block;font-size:13px;opacity:.7;margin-bottom:8px}
.sx-faq details{border-bottom:1px solid color-mix(in srgb,currentColor 16%,transparent);padding:16px 0}
.sx-faq summary{cursor:pointer;font-weight:600;font-size:18px}
.sx-faq p{margin:10px 0 0;opacity:.8}
.sx-cifras{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:18px;text-align:center}
.sx-cifras b{display:block;font-size:clamp(36px,5vw,64px);color:var(--sx-acento)}
.sx-contacto form{display:grid;gap:12px;max-width:560px}
.sx-contacto label{display:grid;gap:6px;font-size:14px}
.sx-contacto input,.sx-contacto textarea{font:inherit;color:inherit;background:transparent;border:1px solid color-mix(in srgb,currentColor 30%,transparent);border-radius:12px;padding:12px 14px}
.sx-contacto button{justify-self:start;border:0;border-radius:999px;padding:13px 24px;background:var(--sx-acento);color:var(--sx-contraste);font:inherit;font-weight:600;cursor:pointer}
.sx-contacto .sx-aviso{min-height:1.4em;font-size:14px}
@media (max-width:600px){.sx{padding:48px 18px}}
</style>
"""


def _galeria(p: Dict[str, Any], imagenes: List[str]) -> str:
    fotos = "".join(
        f'<img src="{_e(ruta)}" alt="Imagen {i} de {_e(p["marca"])}" loading="lazy">'
        for i, ruta in enumerate(dict.fromkeys(imagenes), 1)
    )
    return f'<section class="sx sx-seccion" id="galeria" data-seccion="galeria"><p class="sx-kicker">Galería</p><h2>Una mirada a {_e(p["marca"])}</h2><div class="sx-galeria">{fotos}</div></section>'


def _precios(p: Dict[str, Any]) -> str:
    planes = [
        ("Inicial", "Consulta el precio", ["Primera conversación", "Propuesta inicial", "Atención por correo"], False),
        ("Completo", "Consulta el precio", ["Todo lo del plan inicial", "Seguimiento durante el proceso", "Ajustes incluidos"], True),
        ("A medida", "Consulta el precio", ["Alcance definido contigo", "Entregas por etapas", "Soporte posterior"], False),
    ]
    tarjetas = "".join(
        f'<article class="sx-plan{" destacado" if destacado else ""}"><h3>{nombre}</h3><div class="precio">{precio}</div><ul>{"".join(f"<li>{item}</li>" for item in items)}</ul><a href="#contacto">{_e(p["accion"])}</a></article>'
        for nombre, precio, items, destacado in planes
    )
    return f'<section class="sx sx-seccion" id="precios" data-seccion="precios"><p class="sx-kicker">Planes</p><h2>Elige cómo empezar</h2><div class="sx-precios">{tarjetas}</div></section>'


def _proceso(p: Dict[str, Any]) -> str:
    pasos = [(s["titulo"], s["texto"]) for s in p.get("secciones", [])][:3]
    pasos.append(("Contacto", f"Cuando quieras avanzar, usa «{p['accion']}» y te respondemos con los siguientes pasos."))
    bloques = "".join(f"<article><h3>{_e(t)}</h3><p>{_e(x)}</p></article>" for t, x in pasos)
    return f'<section class="sx sx-seccion" id="proceso" data-seccion="proceso"><p class="sx-kicker">Proceso</p><h2>Cómo trabajamos</h2><div class="sx-pasos">{bloques}</div></section>'


def _preguntas(p: Dict[str, Any]) -> str:
    preguntas = [
        (f"¿Cómo empiezo con {p['marca']}?", f"Usa el botón «{p['accion']}» o el formulario de contacto y cuéntanos qué necesitas."),
        ("¿Puedo pedir algo a medida?", "Sí. Cada solicitud se revisa para adaptarla a lo que buscas."),
        ("¿Cuánto tarda la respuesta?", "Respondemos en un plazo breve durante los días laborables."),
    ]
    bloques = "".join(f"<details><summary>{_e(q)}</summary><p>{_e(r)}</p></details>" for q, r in preguntas)
    return f'<section class="sx sx-seccion sx-faq" id="preguntas-extra" data-seccion="preguntas"><p class="sx-kicker">Dudas</p><h2>Preguntas frecuentes</h2>{bloques}</section>'


def _cifras(p: Dict[str, Any]) -> str:
    cifras = [(f"{len(p.get('secciones', []))}", "áreas de trabajo")] + [(f"0{i}", s["titulo"]) for i, s in enumerate(p.get("secciones", [])[:3], 1)]
    bloques = "".join(f"<div><b>{_e(n)}</b><span>{_e(t)}</span></div>" for n, t in cifras)
    return f'<section class="sx sx-seccion" id="cifras" data-seccion="cifras"><h2>{_e(p["marca"])} en cifras</h2><div class="sx-cifras">{bloques}</div></section>'


def formulario(p: Dict[str, Any], slug: str) -> str:
    return f"""<section class="sx sx-seccion sx-contacto" id="contacto-formulario" data-seccion="contacto">
  <p class="sx-kicker">Contacto</p>
  <h2>Escríbenos</h2>
  <form id="formulario-contacto" data-pagina="{_e(slug)}" novalidate>
    <label>Nombre<input name="nombre" required maxlength="120" autocomplete="name"></label>
    <label>Correo<input name="correo" type="email" required maxlength="160" autocomplete="email"></label>
    <label>Mensaje<textarea name="mensaje" required maxlength="2000" rows="4"></textarea></label>
    <button type="submit">Enviar mensaje</button>
  </form>
  <p class="sx-aviso" id="aviso-contacto" role="status"></p>
</section>
<script>
(function () {{
  var form = document.getElementById('formulario-contacto');
  if (!form) return;
  var aviso = document.getElementById('aviso-contacto');
  form.addEventListener('submit', function (evento) {{
    evento.preventDefault();
    if (!form.checkValidity()) {{ aviso.textContent = 'Completa el nombre, un correo válido y el mensaje.'; form.reportValidity(); return; }}
    var datos = {{ pagina: form.dataset.pagina, nombre: form.nombre.value, correo: form.correo.value, mensaje: form.mensaje.value }};
    aviso.textContent = 'Enviando…';
    fetch('/api/contacto', {{ method: 'POST', headers: {{ 'Content-Type': 'application/json' }}, body: JSON.stringify(datos) }})
      .then(function (r) {{ return r.json().then(function (d) {{ return {{ ok: r.ok && d.ok, d: d }}; }}); }})
      .then(function (r) {{
        if (r.ok) {{ aviso.textContent = 'Gracias, ' + datos.nombre + '. Tu mensaje quedó guardado y te responderemos pronto.'; form.reset(); }}
        else aviso.textContent = r.d.error || 'No se pudo guardar el mensaje.';
      }})
      .catch(function () {{
        var asunto = encodeURIComponent('Contacto desde ' + datos.pagina);
        var cuerpo = encodeURIComponent('Nombre: ' + datos.nombre + '\\nCorreo: ' + datos.correo + '\\n\\n' + datos.mensaje);
        aviso.innerHTML = 'No hay conexión con el servidor local. <a href="mailto:?subject=' + asunto + '&body=' + cuerpo + '">Abrir el mensaje en tu correo</a>.';
      }});
  }});
}})();
</script>"""


def bloque(tipo: str, p: Dict[str, Any], imagenes: List[str], slug: str) -> str:
    if tipo == "galeria":
        return _galeria(p, imagenes)
    if tipo == "precios":
        return _precios(p)
    if tipo == "proceso":
        return _proceso(p)
    if tipo == "preguntas":
        return _preguntas(p)
    if tipo == "cifras":
        return _cifras(p)
    if tipo == "contacto":
        return formulario(p, slug)
    return ""


def añadir_atributo_pagina(pagina: str, slug: str) -> str:
    return re.sub(r"<body(?![^>]*data-pagina)", f'<body data-pagina="{_e(slug)}"', pagina, count=1)


def insertar(pagina: str, p: Dict[str, Any], imagenes: List[str], slug: str) -> str:
    tipos = list(dict.fromkeys(p.get("secciones_extra", [])))
    if "contacto" not in tipos:
        tipos.append("contacto")
    bloques = "\n".join(bloque(tipo, p, imagenes, slug) for tipo in tipos if tipo in TIPOS)
    c = p.get("colores", {})
    variables = f"<style>:root{{--sx-acento:{c.get('acento', '#333')};--sx-contraste:{c.get('contraste', '#fff')}}}</style>"
    contenido = variables + CSS + bloques
    if 'id="contacto"' in pagina:
        posicion = pagina.find('<section class="contacto" id="contacto">')
        if posicion < 0:
            posicion = pagina.find('id="contacto"')
            posicion = pagina.rfind("<section", 0, posicion)
        if posicion >= 0:
            return pagina[:posicion] + contenido + "\n" + pagina[posicion:]
    if "</main>" in pagina:
        return pagina.replace("</main>", contenido + "\n</main>", 1)
    return pagina.replace("</body>", contenido + "\n</body>", 1)
