"""Composición tipográfica cinematográfica basada en el lenguaje visual de Michael."""
from __future__ import annotations

import html
import shutil
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

from .marca import contraste, mezclar
from .rutas import FUENTES, PROYECTOS

IMAGENES = ("laboratorio.jpg", "circuitos.jpg", "ciudad.jpg", "figura.jpg")


def _e(valor: Any) -> str:
    return html.escape(str(valor), quote=True)


def preparar_recursos(destino: Path, fuentes: Dict[str, List[str]], logo: Path | None, imagenes: List[str] | None = None) -> Dict[str, str]:
    assets = destino / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    origen = PROYECTOS / "prod-michael" / "assets"
    for indice, nombre in enumerate(IMAGENES):
        propia = destino / imagenes[indice] if imagenes and indice < len(imagenes) else None
        archivo = propia if propia and propia.is_file() else origen / nombre
        if archivo.is_file():
            shutil.copy2(archivo, assets / nombre)
    carpeta_fuentes = assets / "fonts"
    carpeta_fuentes.mkdir(parents=True, exist_ok=True)
    anton = PROYECTOS / "prod-michael" / "assets" / "fonts"
    for nombre in ("anton-f043da41c28a588a.woff2", "anton-9514cf6d61e9b22c.woff2",
                   "jetbrains-mono-2b05557b4bc77670.woff2", "jetbrains-mono-c8b23d7bdfd97c2e.woff2",
                   "inter-6327a85b529dde2b.woff2", "inter-493f806e55dbaf8a.woff2"):
        for base in (anton, FUENTES):
            if (base / nombre).is_file():
                shutil.copy2(base / nombre, carpeta_fuentes / nombre)
                familia = "Anton" if nombre.startswith("anton") else "Inter" if nombre.startswith("inter") else "JetBrains Mono"
                fuentes.setdefault(familia, [])
                if nombre not in fuentes[familia]:
                    fuentes[familia].append(nombre)
                break
    resultado = {}
    if logo and logo.is_file():
        nombre = "logo" + logo.suffix.lower()
        shutil.copy2(logo, assets / nombre)
        resultado["logo"] = f"assets/{nombre}"
    poster = origen / "hero-poster.jpg"
    if poster.is_file() and not (assets / "hero-poster.jpg").exists():
        pass
    return resultado


def _tamano(texto: str, maximo: float) -> str:
    largo = max(1, len(texto.strip()))
    vw = min(maximo, 150 / largo)
    return f"clamp({max(42, int(vw * 3.2))}px,{vw:.2f}vw,{int(maximo * 15)}px)"


def _fuentes(fuentes: Dict[str, List[str]]) -> str:
    latin = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"
    extendido = "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C4,U+2113,U+2C60-2C7F,U+A720-A7FF"
    reglas = []
    for familia, archivos in fuentes.items():
        for indice, archivo in enumerate(archivos):
            reglas.append(
                f"@font-face{{font-family:'{familia}';font-style:normal;font-weight:400 900;font-display:swap;"
                f"src:url('assets/fonts/{archivo}') format('woff2');unicode-range:{latin if indice == 0 else extendido};}}"
            )
    return "\n".join(reglas)


def _legible(color: str, fondo: str, minimo: float, hacia: str) -> str:
    for paso in range(0, 21):
        candidato = mezclar(color, hacia, paso / 20)
        if contraste(candidato, fondo) >= minimo:
            return candidato
    return hacia


def colores_cinematograficos(colores: Dict[str, str]) -> Dict[str, str]:
    """La composición tipográfica usa un fondo oscuro; ajusta texto y acento para que se lean sobre él."""
    c = dict(colores)
    oscuro = c.get("oscuro") or "#0a0b0c"
    if luminancia_clara(oscuro):
        oscuro = mezclar(oscuro, "#000000", 0.82)
    c["oscuro"] = oscuro
    c["texto"] = _legible(c["texto"], oscuro, 7, "#f4f1ea")
    c["suave"] = _legible(c["suave"], oscuro, 4.5, c["texto"])
    c["acento"] = _legible(c["acento"], oscuro, 4.5, "#ffffff")
    c["logo_texto"] = c["texto"] if contraste(c["texto"], c["fondo"]) >= 4.5 else ("#111416" if contraste("#111416", c["fondo"]) >= contraste("#ffffff", c["fondo"]) else "#ffffff")
    # El bloque de contacto usa el color de fondo de la marca.
    hacia_contacto = "#111416" if contraste("#111416", c["fondo"]) >= contraste("#ffffff", c["fondo"]) else "#ffffff"
    c["contacto_texto"] = _legible(colores["texto"], c["fondo"], 7, hacia_contacto)
    c["contacto_suave"] = _legible(colores["suave"], c["fondo"], 4.5, hacia_contacto)
    c["contacto_acento"] = _legible(colores["acento"], c["fondo"], 4.5, hacia_contacto)
    return c


def luminancia_clara(color: str) -> bool:
    from .marca import luminancia

    return luminancia(color) > 0.2


def renderizar(p: Dict[str, Any], fuentes: Dict[str, List[str]], recursos: Dict[str, str]) -> str:
    c = colores_cinematograficos(p["colores"])
    marca = p["marca"]
    marca_mayus = marca.upper()
    titular = [linea.strip() for linea in p["titular"] if linea.strip()]
    frase = " ".join(titular) or marca
    secciones = p["secciones"]
    logo = recursos.get("logo", "")
    logo_cabecera = (
        f'<a class="logo" href="#inicio" aria-label="{_e(marca)}, inicio"><img src="{_e(logo)}" alt="{_e(marca)}"></a>'
        if logo else f'<a class="logo logo-texto" href="#inicio">{_e(marca)}</a>'
    )
    logo_final = f'<img src="{_e(logo)}" alt="{_e(marca)}">' if logo else ""
    enlaces = [("Inicio", "#inicio"), ("Proyecto", "#proyecto"), ("Áreas", "#areas"), ("Contacto", "#contacto")]
    nav = "".join(f'<a href="{destino}">{nombre}</a>' for nombre, destino in enlaces)
    primera = secciones[0]["titulo"].upper() if secciones else "IDEAS"
    segunda = secciones[1]["titulo"].upper() if len(secciones) > 1 else "AVANZAN"
    zoom = secciones[2]["titulo"].upper() if len(secciones) > 2 else marca_mayus
    areas = "".join(
        f'<article class="area"><span class="num">0{i}</span><h3>{_e(s["titulo"])}</h3><p>{_e(s["texto"])}</p></article>'
        for i, s in enumerate(secciones, 1)
    )
    fondo = c["fondo"]
    acento = c["acento"]
    texto = c["texto"]
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{_e(p['descripcion'])}">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='{_e(fondo).replace('#', '%23')}'/%3E%3Ccircle cx='16' cy='16' r='7' fill='{_e(acento).replace('#', '%23')}'/%3E%3C/svg%3E">
  <title>{_e(marca)} — {_e(frase)}</title>
  <style>
{_fuentes(fuentes)}
:root{{--negro:{c['oscuro']};--fondo-logo:{fondo};--teal:{acento};--blanco:{texto};--gris:{c['suave']};--display:'Anton','Arial Narrow',Impact,sans-serif;--texto:'Inter','Segoe UI',Arial,sans-serif;--mono:'JetBrains Mono',Consolas,monospace}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{background:var(--negro);scroll-behavior:smooth}}
body{{background:var(--negro);color:var(--blanco);font-family:var(--texto);overflow-x:hidden}}
a{{color:inherit;text-decoration:none}}
button{{font:inherit;color:inherit}}
img{{display:block;max-width:100%}}
.sr{{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}}
.cabecera{{position:fixed;inset:0 0 auto 0;z-index:50;display:flex;align-items:center;justify-content:space-between;gap:20px;padding:16px clamp(16px,4vw,48px);background:linear-gradient(180deg,rgba(0,0,0,.72),rgba(0,0,0,0))}}
.logo{{display:block;background:var(--fondo-logo);border-radius:10px;padding:4px 8px;border:1px solid color-mix(in srgb,var(--teal) 30%,transparent)}}
.logo img{{width:132px;height:auto;max-height:56px;object-fit:contain}}
.logo-texto{{font-family:var(--display);font-size:26px;text-transform:uppercase;letter-spacing:.04em;color:{c['logo_texto']}}}
.nav{{display:flex;gap:26px;font-family:var(--mono);font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--gris)}}
.menu{{display:none;width:46px;height:46px;border-radius:50%;border:1px solid color-mix(in srgb,var(--blanco) 30%,transparent);background:rgba(0,0,0,.6);cursor:pointer}}
.menu span{{display:block;width:18px;height:2px;background:var(--blanco);margin:4px auto}}
.menu-movil{{display:none}}
.recorrido{{position:relative;height:720vh}}
.escenario{{position:sticky;top:0;height:100svh;overflow:hidden;background:radial-gradient(ellipse at 50% 45%,var(--fondo-logo) 0%,var(--negro) 70%)}}
.escenario::after{{content:"";position:absolute;inset:0;pointer-events:none;z-index:30;opacity:.18;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")}}
.escena{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;opacity:0;visibility:hidden}}
.escena.activa{{visibility:visible}}
.mascara{{font-family:var(--display);font-weight:400;text-transform:uppercase;line-height:.86;color:transparent;background-size:cover;background-position:center;-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;white-space:nowrap;position:relative}}
.img-lab{{background-image:linear-gradient(rgba(255,255,255,.12),rgba(255,255,255,.12)),url('assets/laboratorio.jpg')}}
.img-circuito{{background-image:linear-gradient(rgba(255,255,255,.18),rgba(255,255,255,.18)),url('assets/circuitos.jpg')}}
.img-ciudad{{background-image:linear-gradient(rgba(255,255,255,.1),rgba(255,255,255,.1)),url('assets/ciudad.jpg')}}
.img-figura{{background-image:linear-gradient(rgba(255,255,255,.08),rgba(255,255,255,.08)),url('assets/figura.jpg')}}
.glitch::before,.glitch::after{{content:attr(data-texto);position:absolute;inset:0;pointer-events:none;opacity:0;font:inherit;letter-spacing:inherit;text-transform:inherit;line-height:inherit;-webkit-text-fill-color:currentColor}}
.glitch::before{{color:#ff2e63;mix-blend-mode:screen}}
.glitch::after{{color:#22e0ff;mix-blend-mode:screen}}
.escenario.interferencia .glitch::before{{opacity:.75;transform:translate(-7px,2px);clip-path:inset(12% 0 55% 0)}}
.escenario.interferencia .glitch::after{{opacity:.75;transform:translate(7px,-2px);clip-path:inset(48% 0 14% 0)}}
.bloque{{display:flex;flex-direction:column;align-items:center;text-align:center;padding:0 16px}}
.palabra-1{{font-size:{_tamano(marca_mayus, 22)}}}
.sub,.linea-mono{{margin-top:18px;font-family:var(--mono);font-size:clamp(11px,1.1vw,14px);letter-spacing:.3em;text-transform:uppercase;color:var(--teal)}}
.palabra-2{{font-size:{_tamano(frase, 18)}}}
.acento{{font-family:var(--display);font-size:clamp(40px,8vw,120px);line-height:.9;color:var(--teal);text-transform:uppercase}}
.lateral{{position:absolute;left:clamp(110px,12vw,210px);top:50%;transform:translateY(-50%) rotate(-90deg);font-family:var(--display);font-size:clamp(28px,4vw,56px);color:color-mix(in srgb,var(--blanco) 78%,transparent);letter-spacing:.08em;text-transform:uppercase}}
.composicion{{display:grid;grid-template-columns:auto auto;align-items:center;gap:clamp(8px,2vw,28px)}}
.limites{{font-size:clamp(64px,15vw,230px)}}
.sin{{writing-mode:vertical-rl;transform:rotate(180deg);font-size:clamp(44px,9vw,140px)}}
.barra{{grid-column:1 / -1;height:clamp(18px,3vw,42px);background:linear-gradient(90deg,var(--teal),var(--blanco),var(--teal));transform-origin:left}}
.este{{font-family:var(--display);font-size:clamp(40px,8vw,120px);text-transform:uppercase;color:var(--blanco)}}
.mi{{font-size:clamp(110px,30vw,460px)}}
.e5 .fondo{{position:absolute;inset:0;background:url('assets/figura.jpg') center/cover;filter:grayscale(1) contrast(1.15)}}
.e5 .velo{{position:absolute;inset:0;background:var(--negro)}}
.e5 .palabra{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:var(--display);font-size:{_tamano(zoom, 22)};text-transform:uppercase}}
.e5 .palabra span{{color:transparent;background:url('assets/laboratorio.jpg') center/cover;-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;white-space:nowrap}}
.e5 .franjas{{position:absolute;inset:0;display:flex}}
.e5 .franjas i{{flex:1;background:url('assets/ciudad.jpg') center/cover;filter:grayscale(1);border-right:2px solid #000}}
.e6 .base{{position:absolute;inset:0;background:url('assets/ciudad.jpg') center/cover;filter:grayscale(1) brightness(.45) blur(3px)}}
.e6 .diagonal{{position:absolute;inset:0;background:url('assets/laboratorio.jpg') center/cover;filter:grayscale(1) contrast(1.2) brightness(1.15);clip-path:polygon(0 78%,100% 18%,100% 62%,0 100%)}}
.e6 .texto{{position:relative;z-index:2;text-align:center;padding:0 20px}}
.e6 .texto p{{font-family:var(--mono);letter-spacing:.3em;font-size:12px;color:var(--teal);text-transform:uppercase;margin-bottom:12px}}
.e6 .texto h2{{font-family:var(--display);font-weight:400;font-size:{_tamano(frase, 11)};line-height:.9;text-transform:uppercase;text-shadow:0 6px 30px rgba(0,0,0,.6)}}
.e7 .base{{position:absolute;inset:0;background:url('assets/figura.jpg') center 30%/cover;filter:grayscale(1) brightness(.38) blur(6px)}}
.e7 .grafiti{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;z-index:1;transform:rotate(-6deg)}}
.e7 .grafiti span{{font-family:var(--display);text-transform:uppercase;line-height:.82;filter:url(#rugoso);text-shadow:0 10px 0 rgba(0,0,0,.35)}}
.e7 .g1{{font-size:{_tamano(primera, 14)};color:var(--blanco)}}
.e7 .g2{{font-size:{_tamano(segunda, 19)};color:var(--teal)}}
.e7 .gotas{{position:absolute;left:0;right:0;top:64%;height:120px;display:flex;justify-content:center;gap:clamp(18px,5vw,70px)}}
.e7 .gotas i{{width:clamp(5px,.7vw,10px);height:var(--h);border-radius:0 0 8px 8px;background:var(--teal);opacity:.75}}
.e7 .franja{{position:absolute;top:92px;bottom:-5%;left:80%;width:clamp(70px,10vw,160px);transform:translateX(-50%) rotate(9deg);transform-origin:bottom center;overflow:hidden;z-index:3;border-left:2px solid rgba(255,255,255,.85);border-right:2px solid rgba(255,255,255,.85)}}
.e7 .franja img{{width:100vw;max-width:none;height:100%;object-fit:cover;position:absolute;left:50%;top:0;transform:translateX(-50%) rotate(-9deg) scale(1.15);filter:grayscale(1) contrast(1.2)}}
.e8{{background:radial-gradient(ellipse at 50% 50%,var(--fondo-logo),var(--negro) 70%)}}
.e8 .final{{position:relative;text-align:center;display:flex;flex-direction:column;align-items:center;gap:22px;padding:24px}}
.e8 .final img{{width:min(320px,72vw);border-radius:14px}}
.e8 .nombre{{font-family:var(--display);font-size:{_tamano(marca_mayus, 19)};line-height:.85;text-transform:uppercase;color:transparent;background:linear-gradient(180deg,var(--blanco) 20%,var(--teal) 100%);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}}
.boton{{display:inline-flex;align-items:center;justify-content:center;padding:14px 26px;border-radius:999px;background:var(--teal);color:{'#ffffff' if contraste(c['acento'], '#ffffff') >= 4.5 else '#0a0d0e'};font-weight:700}}
.boton.linea{{background:transparent;color:var(--blanco);border:1px solid color-mix(in srgb,var(--blanco) 35%,transparent)}}
.acciones{{display:flex;gap:14px;flex-wrap:wrap;justify-content:center}}
.indicador{{position:absolute;z-index:35;left:clamp(16px,4vw,48px);right:clamp(16px,4vw,48px);bottom:22px;display:flex;align-items:center;gap:20px;font-family:var(--mono);font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--gris)}}
.progreso{{flex:1;height:2px;background:rgba(255,255,255,.14);position:relative;overflow:hidden}}
.progreso i{{position:absolute;inset:0;background:var(--teal);transform-origin:left;transform:scaleX(0)}}
.contenido{{position:relative;z-index:2;background:var(--negro)}}
.intro{{display:grid;grid-template-columns:1.1fr .9fr;gap:clamp(28px,6vw,90px);align-items:center;padding:clamp(80px,12vw,160px) clamp(20px,6vw,90px)}}
.kicker{{font-family:var(--mono);font-size:12px;letter-spacing:.28em;text-transform:uppercase;color:var(--teal);margin-bottom:20px}}
.intro h2,.areas h2,.contacto h2{{font-family:var(--display);font-weight:400;text-transform:uppercase;font-size:clamp(44px,7vw,110px);line-height:.94}}
.intro p{{margin-top:24px;color:var(--gris);font-size:clamp(16px,1.3vw,19px);line-height:1.65;max-width:38em}}
.intro figure{{margin:0;border-radius:4px;overflow:hidden;aspect-ratio:4/5}}
.intro figure img{{width:100%;height:100%;object-fit:cover;filter:grayscale(1)}}
.areas{{padding:clamp(60px,9vw,120px) clamp(20px,6vw,90px)}}
.areas-lista{{margin-top:48px;border-top:1px solid color-mix(in srgb,var(--blanco) 14%,transparent)}}
.area{{display:grid;grid-template-columns:90px 1fr 1.2fr;gap:24px;align-items:center;padding:30px 0;border-bottom:1px solid color-mix(in srgb,var(--blanco) 14%,transparent)}}
.area .num{{font-family:var(--mono);color:var(--teal)}}
.area h3{{font-family:var(--display);font-weight:400;text-transform:uppercase;font-size:clamp(34px,5vw,72px);line-height:.95;color:var(--blanco)}}
.area p{{color:var(--gris);line-height:1.6}}
#proyecto,#areas,#contacto{{scroll-margin-top:88px}}
.contacto{{margin:20px clamp(16px,4vw,48px) 40px;padding:clamp(50px,8vw,110px) clamp(20px,5vw,70px);border-radius:18px;background:var(--fondo-logo);text-align:center}}
.contacto img{{width:190px;margin:0 auto 28px}}
.contacto p{{max-width:36em;margin:20px auto 32px;color:{c['contacto_suave']}}}
.contacto{{color:{c['contacto_texto']}}}
.contacto h2{{color:{c['contacto_texto']}}}
.contacto .kicker{{color:{c['contacto_acento']}}}
.contacto .boton.linea{{color:{c['contacto_texto']};border-color:color-mix(in srgb,{c['contacto_texto']} 35%,transparent)}}
footer{{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;padding:24px clamp(20px,6vw,90px) 36px;font-family:var(--mono);font-size:12px;color:var(--gris)}}
@media (max-width:820px){{
  .nav{{display:none}}
  .menu{{display:block}}
  .menu-movil.abierto{{display:grid;gap:2px;position:fixed;z-index:49;top:84px;left:16px;right:16px;padding:12px;border-radius:16px;background:var(--fondo-logo);border:1px solid color-mix(in srgb,var(--teal) 30%,transparent);font-family:var(--mono);font-size:13px;text-transform:uppercase}}
  .menu-movil a{{padding:14px}}
  .logo img{{width:108px}}
  .lateral{{display:none}}
  .e7 .franja{{left:91%;width:58px;top:96px}}
  .intro{{grid-template-columns:1fr}}
  .area{{grid-template-columns:48px 1fr}}
  .area p{{grid-column:2}}
}}
@media (prefers-reduced-motion:reduce){{
  html{{scroll-behavior:auto}}
  .recorrido{{height:auto}}
  .escenario{{position:relative;height:auto;overflow:visible}}
  .escena{{position:relative;inset:auto;min-height:100svh;opacity:1!important;visibility:visible!important;transform:none!important}}
}}
  </style>
</head>
<body>
  <svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="rugoso"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="4" result="ruido"/><feDisplacementMap in="SourceGraphic" in2="ruido" scale="14" xChannelSelector="R" yChannelSelector="G"/></filter></svg>
  <header class="cabecera">
    {logo_cabecera}
    <nav class="nav" aria-label="Principal">{nav}</nav>
    <button class="menu" id="menu" type="button" aria-label="Abrir menú" aria-expanded="false" aria-controls="menu-movil"><span></span><span></span><span></span></button>
  </header>
  <nav class="menu-movil" id="menu-movil" aria-label="Menú móvil">{nav}</nav>
  <main>
    <section class="recorrido" id="inicio" aria-label="Presentación de {_e(marca)}">
      <div class="escenario" id="escenario">
        <h1 class="sr">{_e(marca)} — {_e(frase)}</h1>
        <div class="escena e1"><div class="bloque"><div class="mascara img-lab palabra-1 glitch" data-texto="{_e(marca_mayus)}">{_e(marca_mayus)}</div><p class="sub">{_e(frase)}</p></div></div>
        <div class="escena e2"><span class="lateral">{_e(primera)}</span><div class="bloque"><div class="mascara img-ciudad palabra-2 glitch" data-texto="{_e(frase.upper())}">{_e(frase.upper())}</div><div class="acento">{_e(p['accion'])}</div></div></div>
        <div class="escena e3"><div class="composicion"><div class="mascara img-circuito sin glitch" data-texto="SIN">SIN</div><div class="mascara img-circuito limites glitch" data-texto="LÍMITES">LÍMITES</div><div class="barra" id="barra"></div></div></div>
        <div class="escena e4"><div class="bloque"><div class="este glitch" data-texto="ESTE ES">ESTE ES</div><div class="mascara img-figura mi glitch" data-texto="{_e(marca_mayus)}">{_e(marca_mayus)}</div><p class="linea-mono">{_e(segunda)} · {_e(marca_mayus)}</p></div></div>
        <div class="escena e5"><div class="franjas" id="franjas"><i></i><i></i><i></i><i></i><i></i><i></i></div><div class="fondo" id="fondo5"></div><div class="velo" id="velo5"></div><div class="palabra" id="palabra5"><span class="glitch" data-texto="{_e(zoom)}">{_e(zoom)}</span></div></div>
        <div class="escena e6"><div class="base"></div><div class="diagonal" id="diagonal"></div><div class="texto"><p>{_e(marca)}</p><h2 class="glitch" data-texto="{_e(frase.upper())}">{_e(frase)}</h2></div></div>
        <div class="escena e7"><div class="base"></div><div class="grafiti"><span class="g1">{_e(primera)}</span><span class="g2">{_e(segunda)}</span><div class="gotas"><i style="--h:46px"></i><i style="--h:78px"></i><i style="--h:32px"></i><i style="--h:64px"></i><i style="--h:40px"></i></div></div><div class="franja" id="franja"><img src="assets/figura.jpg" alt=""></div></div>
        <div class="escena e8"><div class="final">{logo_final}<div class="nombre">{_e(marca_mayus)}</div><p class="linea-mono">{_e(frase)}</p><div class="acciones"><a class="boton" href="#proyecto">Conocer el proyecto</a><a class="boton linea" href="#contacto">Contacto</a></div></div></div>
        <div class="indicador" aria-hidden="true"><span><b id="numero">01</b> / 08</span><span class="progreso"><i id="progreso"></i></span></div>
      </div>
    </section>
    <div class="contenido">
      <section class="intro" id="proyecto">
        <div><p class="kicker">{_e(marca)}</p><h2>{_e(frase)}</h2><p>{_e(p['descripcion'])}</p></div>
        <figure><img src="assets/laboratorio.jpg" alt="Imagen de {_e(marca)}"></figure>
      </section>
      <section class="areas" id="areas"><p class="kicker">Áreas</p><h2>Tres caminos, un mismo impulso</h2><div class="areas-lista">{areas}</div></section>
      <section class="contacto" id="contacto">{logo_final}<p class="kicker">Contacto</p><h2>{_e(p['accion'])}</h2><p>{_e(p['descripcion'])}</p><a class="boton" href="#inicio">Volver al inicio</a></section>
      <footer><span>{_e(marca)}</span><span>© {datetime.now().year}</span></footer>
    </div>
  </main>
  <script>
    const menu = document.getElementById('menu');
    const menuMovil = document.getElementById('menu-movil');
    menu.addEventListener('click', () => {{
      const abierto = menuMovil.classList.toggle('abierto');
      menu.setAttribute('aria-expanded', abierto ? 'true' : 'false');
      menu.setAttribute('aria-label', abierto ? 'Cerrar menú' : 'Abrir menú');
    }});
    menuMovil.querySelectorAll('a').forEach(enlace => enlace.addEventListener('click', () => {{
      menuMovil.classList.remove('abierto');
      menu.setAttribute('aria-expanded', 'false');
      menu.setAttribute('aria-label', 'Abrir menú');
    }}));
    const reducido = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const recorrido = document.querySelector('.recorrido');
    const escenario = document.getElementById('escenario');
    const escenas = Array.from(document.querySelectorAll('.escena'));
    const total = escenas.length;
    const limitar = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
    const suave = v => v * v * (3 - 2 * v);
    function pintar() {{
      if (reducido) return;
      const largo = recorrido.offsetHeight - innerHeight;
      const p = limitar((scrollY - recorrido.offsetTop) / largo);
      const posicion = p * total;
      const indice = Math.min(total - 1, Math.floor(posicion));
      const local = posicion - indice;
      document.getElementById('progreso').style.transform = 'scaleX(' + p + ')';
      document.getElementById('numero').textContent = String(indice + 1).padStart(2, '0');
      escenario.classList.toggle('interferencia', (local < .08 || local > .92) && indice > 0 && indice < total - 1 && p < .999);
      escenas.forEach((escena, i) => {{
        const distancia = i - indice;
        let opacidad = 0, escala = 1;
        if (distancia === 0) {{
          opacidad = local > .86 ? 1 - suave((local - .86) / .14) : 1;
          if (i === 0 && local < .1) opacidad = 1;
          escala = i === 4 ? 1 : 1 + local * .18;
          escena.classList.add('activa');
        }} else if (distancia === 1) {{
          opacidad = local > .86 ? suave((local - .86) / .14) : 0;
          escala = 1.25 - .25 * limitar((local - .86) / .14);
          escena.classList.toggle('activa', opacidad > 0);
        }} else escena.classList.remove('activa');
        if (i === total - 1 && indice === total - 1) opacidad = 1;
        escena.style.opacity = opacidad;
        escena.style.transform = 'scale(' + escala + ')';
      }});
      if (indice === 2) document.getElementById('barra').style.transform = 'scaleX(' + limitar(local * 1.4) + ')';
      if (indice === 4) {{
        const zoom = 1 + suave(limitar(local / .75)) * 7;
        document.getElementById('palabra5').style.transform = 'scale(' + zoom + ')';
        document.getElementById('palabra5').style.opacity = local > .7 ? 1 - limitar((local - .7) / .2) : 1;
        document.getElementById('velo5').style.opacity = 1 - suave(limitar((local - .35) / .4));
        document.getElementById('franjas').style.opacity = local > .55 && local < .8 ? .55 : 0;
      }}
      if (indice === 5) {{
        const apertura = suave(limitar(local / .6));
        document.getElementById('diagonal').style.clipPath = 'polygon(0 ' + (78 - apertura * 50) + '%, 100% ' + (18 - apertura * 10) + '%, 100% ' + (62 + apertura * 30) + '%, 0 ' + (100 - apertura * 12) + '%)';
      }}
    }}
    if (!reducido) {{
      addEventListener('scroll', () => requestAnimationFrame(pintar), {{ passive: true }});
      addEventListener('resize', pintar);
      pintar();
    }} else escenas.forEach(e => e.classList.add('activa'));
  </script>
</body>
</html>
"""
