"""Propone y construye páginas nuevas a partir de una idea."""
from __future__ import annotations

import hashlib
import html
import json
import re
import shutil
import unicodedata
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple

from . import conocimiento, contenido, favoritos as favoritos_mod, imagenes, marca as marca_mod, opiniones, secciones, tipografico, vitrina
from .almacen import escribir_json, escribir_texto, leer_json
from .rutas import FUENTES, PAGINAS, PROPUESTAS, PROYECTOS, preparar_carpetas
from . import revision

PALETAS: Dict[str, Dict[str, str]] = {
    "lino": {"nombre": "Lino y café", "fondo": "#efe6d8", "superficie": "#f8f2e8", "texto": "#2b211a", "suave": "#6d5d50", "acento": "#a4512b", "contraste": "#fff8ef", "oscuro": "#2a1d15"},
    "cobalto": {"nombre": "Noche y cobalto", "fondo": "#07122b", "superficie": "#0f1f45", "texto": "#eef3ff", "suave": "#a9b8dc", "acento": "#4f8cff", "contraste": "#07122b", "oscuro": "#040b1c"},
    "bosque": {"nombre": "Bosque", "fondo": "#10241c", "superficie": "#183328", "texto": "#eef5e9", "suave": "#b3c7b4", "acento": "#c8e07a", "contraste": "#10241c", "oscuro": "#0a1812"},
    "ciruela": {"nombre": "Ciruela y albaricoque", "fondo": "#f6dcc4", "superficie": "#fff3e8", "texto": "#3b1730", "suave": "#7a4d63", "acento": "#7b2d55", "contraste": "#fff3e8", "oscuro": "#3b1730"},
    "arena": {"nombre": "Arena y oliva", "fondo": "#f3efe4", "superficie": "#ffffff", "texto": "#1f2418", "suave": "#5f6652", "acento": "#5d6b2f", "contraste": "#ffffff", "oscuro": "#1f2418"},
    "tinta": {"nombre": "Tinta y lima", "fondo": "#111214", "superficie": "#1c1e22", "texto": "#f4f4f0", "suave": "#a7a8a3", "acento": "#d6ff4b", "contraste": "#111214", "oscuro": "#0a0b0c"},
    "vino": {"nombre": "Crema y vino", "fondo": "#efdfcd", "superficie": "#f8ecdf", "texto": "#3a1d11", "suave": "#7a5446", "acento": "#75272f", "contraste": "#f8ecdf", "oscuro": "#3a1d11"},
    "bruma": {"nombre": "Bruma y azul", "fondo": "#e8eef2", "superficie": "#f7fafc", "texto": "#14202b", "suave": "#536575", "acento": "#1f6f8b", "contraste": "#ffffff", "oscuro": "#14202b"},
    "coral": {"nombre": "Coral y carbón", "fondo": "#1b1a1f", "superficie": "#26242c", "texto": "#fbf3ee", "suave": "#c4b6b0", "acento": "#ff7a59", "contraste": "#1b1a1f", "oscuro": "#121116"},
}

TEMAS: List[Dict[str, Any]] = [
    {
        "id": "mesa",
        "claves": ["comida", "restaurante", "panader", "bakery", "café", "cafe", "coffee", "postre", "pastel", "pizza", "cocina", "gastronom", "bebida", "vino", "chocolate", "pan ", "tarta", "helado"],
        "metodologia": "relato-por-escenas",
        "paletas": ["lino", "vino", "ciruela"],
        "marcas": ["Miga", "Sobremesa", "Horno Alto", "Cuchara"],
        "titular": ["Hecho despacio.", "Servido con calma."],
        "secciones": [("El origen", "Ingredientes elegidos por temporada y trabajados con paciencia."), ("La elaboración", "Cada pieza pasa por manos que conocen el oficio."), ("La mesa", "Un momento para compartir, sin prisa.")],
        "accion": "Reservar mesa",
        "navegacion": ["Carta", "Historia", "Visítanos"],
        "figura": "taza",
    },
    {
        "id": "moda",
        "claves": ["moda", "ropa", "fashion", "streetwear", "vestido", "colección", "coleccion", "zapat", "boutique", "joya"],
        "metodologia": "recorrido-de-coleccion",
        "paletas": ["tinta", "vino", "arena"],
        "marcas": ["Trama", "Hilo Norte", "Vértice", "Senda"],
        "titular": ["Una colección", "que se mueve contigo."],
        "secciones": [("Primera pieza", "Siluetas limpias y materiales que duran."), ("Segunda pieza", "Detalles pensados para el uso diario."), ("Tercera pieza", "Una edición corta, hecha para destacar.")],
        "accion": "Ver colección",
        "navegacion": ["Colección", "Lookbook", "Tienda"],
        "figura": "arco",
    },
    {
        "id": "tecnologia",
        "claves": ["software", "saas", "app", "aplicación", "aplicacion", "plataforma", "inteligencia artificial", " ia", "datos", "automatiza", "dashboard", "tecnolog", "startup", "api"],
        "metodologia": "interfaz-como-prueba",
        "paletas": ["bruma", "cobalto", "tinta"],
        "marcas": ["Nébula", "Clarion", "Pulso", "Trama Labs"],
        "titular": ["Todo tu trabajo,", "en un solo lugar."],
        "secciones": [("Organiza", "Reúne la información en vistas claras."), ("Automatiza", "Deja las tareas repetidas en manos del sistema."), ("Decide", "Consulta indicadores que ayudan a avanzar.")],
        "accion": "Empezar gratis",
        "navegacion": ["Producto", "Funciones", "Precios"],
        "figura": "panel",
    },
    {
        "id": "viaje",
        "claves": ["viaje", "turismo", "hotel", "destino", "aventura", "expedición", "expedicion", "tour", "alojamiento", "playa", "montaña"],
        "metodologia": "atmosfera-cinematografica",
        "paletas": ["bosque", "cobalto", "arena"],
        "marcas": ["Rumbo", "Orilla", "Cumbre", "Travesía"],
        "titular": ["El próximo destino", "empieza aquí."],
        "secciones": [("Llegada", "Un lugar que cambia el ritmo desde el primer día."), ("Recorrido", "Rutas elegidas para descubrir lo esencial."), ("Regreso", "Recuerdos que acompañan mucho después.")],
        "accion": "Planear viaje",
        "navegacion": ["Destinos", "Experiencias", "Reservas"],
        "figura": "montaña",
    },
    {
        "id": "estudio",
        "claves": ["agencia", "estudio", "diseño", "diseno", "portafolio", "portfolio", "creativ", "marca", "branding", "fotógraf", "fotograf"],
        "metodologia": "composicion-editorial",
        "paletas": ["arena", "tinta", "coral"],
        "marcas": ["Estudio Lado", "Forma", "Cuaderno", "Plano"],
        "titular": ["Ideas con forma.", "Trabajo con intención."],
        "secciones": [("Estrategia", "Entender el problema antes de dibujar la solución."), ("Diseño", "Dar forma a una identidad reconocible."), ("Entrega", "Piezas listas para usarse en todos los canales.")],
        "accion": "Iniciar proyecto",
        "navegacion": ["Trabajos", "Servicios", "Contacto"],
        "figura": "arco",
    },
    {
        "id": "bienestar",
        "claves": ["bienestar", "spa", "belleza", "cuidado", "piel", "yoga", "salud", "gimnasio", "fitness", "cosmética", "cosmetica", "clínica", "clinica"],
        "metodologia": "producto-en-escena",
        "paletas": ["arena", "ciruela", "bosque"],
        "marcas": ["Calma", "Raíz", "Alba", "Serena"],
        "titular": ["Un cuidado", "que se nota."],
        "secciones": [("Escucha", "Cada persona empieza con una valoración propia."), ("Ritual", "Rutinas sencillas con productos cuidados."), ("Resultado", "Bienestar que se mantiene en el tiempo.")],
        "accion": "Pedir cita",
        "navegacion": ["Servicios", "Productos", "Citas"],
        "figura": "gota",
    },
    {
        "id": "arquitectura",
        "claves": ["arquitectura", "inmobiliaria", "casa", "interior", "edificio", "construcción", "construccion", "hogar", "reforma"],
        "metodologia": "composicion-editorial",
        "paletas": ["arena", "bruma", "lino"],
        "marcas": ["Patio", "Umbral", "Línea", "Claro"],
        "titular": ["Espacios", "para vivir mejor."],
        "secciones": [("Lugar", "Leer el entorno antes de proponer."), ("Materia", "Materiales honestos y luz natural."), ("Uso", "Espacios que acompañan la vida diaria.")],
        "accion": "Ver proyectos",
        "navegacion": ["Proyectos", "Estudio", "Contacto"],
        "figura": "casa",
    },
    {
        "id": "cultura",
        "claves": ["arte", "galería", "galeria", "museo", "música", "musica", "cine", "libro", "cultura", "evento", "festival", "teatro"],
        "metodologia": "recorrido-de-coleccion",
        "paletas": ["coral", "tinta", "vino"],
        "marcas": ["Sala", "Eco", "Marco", "Escena"],
        "titular": ["Una experiencia", "para recordar."],
        "secciones": [("Programa", "Una selección preparada con criterio."), ("Encuentro", "Momentos para acercarse a cada obra."), ("Comunidad", "Personas que vuelven por lo que descubren.")],
        "accion": "Ver programa",
        "navegacion": ["Programa", "Agenda", "Entradas"],
        "figura": "onda",
    },
]

TEMA_GENERAL = {
    "id": "general",
    "metodologia": "de-la-idea-a-la-pagina",
    "paletas": ["bruma", "lino", "bosque", "coral"],
    "marcas": ["Origen", "Norte", "Punto", "Ladera"],
    "titular": ["Una propuesta clara.", "Hecha para ti."],
    "secciones": [("Qué ofrecemos", "Una respuesta concreta a lo que necesitas."), ("Cómo trabajamos", "Un proceso sencillo, con pasos visibles."), ("Por qué elegirnos", "Atención cercana y resultados cuidados.")],
    "accion": "Conocer más",
    "navegacion": ["Servicios", "Nosotros", "Contacto"],
    "figura": "arco",
}

LAYOUT_NOMBRES = {
    "capitulos": "Relato en capítulos con escena fija",
    "editorial": "Composición editorial con titular grande",
    "cinematico": "Portada cinematográfica con capas",
    "tablero": "Portada con interfaz como protagonista",
    "bento": "Portada con retícula de tarjetas",
    "galeria": "Recorrido horizontal de piezas",
    "dividida": "Portada dividida entre mensaje e imagen",
    "tipografico": "Secuencia tipográfica cinematográfica con letras gigantes",
}

LAYOUT_ALTERNATIVO = {
    "capitulos": "cinematico",
    "editorial": "dividida",
    "cinematico": "editorial",
    "tablero": "bento",
    "bento": "tablero",
    "galeria": "editorial",
    "dividida": "bento",
    "tipografico": "cinematico",
}


def _ahora() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _plegar(texto: str) -> str:
    return unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode("ascii").lower()


def slug(texto: str) -> str:
    base = re.sub(r"[^a-z0-9]+", "-", _plegar(texto)).strip("-")
    return base[:48] or "pagina"


def detectar_tema(texto: str) -> Dict[str, Any]:
    plano = " " + texto.lower() + " "
    mejor, puntos = TEMA_GENERAL, 0
    for tema in TEMAS:
        cuenta = sum(1 for clave in tema["claves"] if clave in plano)
        if cuenta > puntos:
            mejor, puntos = tema, cuenta
    return mejor


def extraer_marca(idea: str) -> str:
    patron = re.search(r"(?:llamad[oa]|marca|nombre|se llama)\s+[«\"']?([A-ZÁÉÍÓÚÑ][\wÁÉÍÓÚÑáéíóúñ&'-]*(?:\s+[A-ZÁÉÍÓÚÑ][\wÁÉÍÓÚÑáéíóúñ&'-]*){0,2})", idea)
    if patron:
        return patron.group(1).strip()
    return ""


def _hash(texto: str) -> int:
    return int(hashlib.sha256(texto.encode("utf-8")).hexdigest()[:8], 16)


def _usos_previos() -> Tuple[List[str], List[str]]:
    layouts, paletas = [], []
    if PAGINAS.is_dir():
        for meta in sorted(PAGINAS.glob("*/project.json"), key=lambda ruta: ruta.stat().st_mtime):
            datos = leer_json(meta, {})
            layouts.append(datos.get("layout", ""))
            paletas.append(datos.get("paleta", ""))
    return layouts, paletas


def _elegir_paleta(candidatas: List[str], semilla: str, preferencia: Dict[str, float]) -> str:
    _, usadas = _usos_previos()
    recientes = usadas[-4:]
    orden = sorted(
        candidatas + [p for p in PALETAS if p not in candidatas][:2],
        key=lambda p: (
            -preferencia.get(p, 0.0),
            p in recientes,
            p not in candidatas,
            (_hash(semilla + p) % 97),
        ),
    )
    return orden[0]


def _elegir_metodologia(tema: Dict[str, Any], idea: str, tono: str, preferencia: Dict[str, Dict[str, float]]) -> Dict[str, Any]:
    metodologias = {m["id"]: m for m in conocimiento.cargar_metodologias()}
    texto = _plegar(f"{idea} {tono}")
    elegida = tema["metodologia"]
    pistas = {
        "relato-por-escenas": ["historia", "proceso", "scroll", "etapas", "origen"],
        "composicion-editorial": ["editorial", "revista", "elegante", "tipografia"],
        "producto-en-escena": ["producto", "premium", "lujo", "objeto"],
        "interfaz-como-prueba": ["software", "plataforma", "panel", "app"],
        "atmosfera-cinematografica": ["cinematic", "inmersiv", "oscuro", "atmosfera", "video"],
        "recorrido-de-coleccion": ["coleccion", "galeria", "catalogo", "piezas"],
        "tipografia-cinematografica": ["letras gigantes", "letras enormes", "tipografia gigante", "tipografico", "cinematografic", "como michael", "estilo michael", "legado", "graffiti", "grafiti", "glitch"],
    }
    mejor = 0
    for ident, claves in pistas.items():
        puntos = sum(1 for clave in claves if clave in texto)
        if ident in metodologias and puntos > mejor:
            elegida, mejor = ident, puntos
    if elegida not in metodologias:
        elegida = next(iter(metodologias))
    ajuste = preferencia.get("metodologia", {})
    if ajuste.get(elegida, 0) < -1:
        alternativas = [m for m in metodologias if ajuste.get(m, 0) >= 0 and m != "de-la-idea-a-la-pagina"]
        if alternativas:
            elegida = max(alternativas, key=lambda m: ajuste.get(m, 0))
    return metodologias[elegida]


def _elegir_layout(metodologia: Dict[str, Any], preferencia: Dict[str, float]) -> str:
    layout = metodologia.get("layout") or "dividida"
    usados, _ = _usos_previos()
    if usados and usados[-1] == layout:
        layout = LAYOUT_ALTERNATIVO.get(layout, layout)
    if preferencia.get(layout, 0) < -1:
        layout = LAYOUT_ALTERNATIVO.get(layout, layout)
    return layout


def _elegir_tecnicas(metodologia: Dict[str, Any], layout: str) -> List[Dict[str, Any]]:
    tecnicas = {t["id"]: t for t in conocimiento.cargar_tecnicas()}
    elegidas: List[str] = []
    for tid in metodologia.get("tecnicas", []):
        if tid in tecnicas and tid not in elegidas:
            elegidas.append(tid)
    for base in ("portada-completa", "microinteracciones", "revelado-escalonado"):
        if base not in elegidas:
            elegidas.append(base)
    extra = sorted(
        (t for t in tecnicas.values() if t["id"] not in elegidas and layout in t.get("layouts", [])),
        key=lambda t: (t.get("origen") != "tendencia aprobada", -t.get("preferencia", 0), -t.get("prompts", 0)),
    )
    for tecnica in extra:
        if len(elegidas) >= 6:
            break
        if tecnica.get("preferencia", 0) < 0:
            continue
        elegidas.append(tecnica["id"])
    return [
        {"id": tid, "nombre": tecnicas[tid]["nombre"], "prompts": tecnicas[tid].get("prompts", 0), "origen": tecnicas[tid].get("origen", "")}
        for tid in elegidas[:6] if tid in tecnicas
    ]


def proponer(
    idea: str,
    publico: str = "",
    tono: str = "",
    marca: str = "",
    composicion: str = "",
    logo_id: str = "",
    color_fondo: str = "",
    color_acento: str = "",
    color_texto: str = "",
    imagenes_ids: Optional[List[str]] = None,
    estilo: str = "",
    con_variantes: bool = True,
) -> Dict[str, Any]:
    preparar_carpetas()
    idea = (idea or "").strip()
    if len(idea) < 12:
        return {"ok": False, "error": "Cuenta un poco más: qué ofrece la idea y para quién es."}
    tema = detectar_tema(" ".join([idea, publico, tono]))
    preferencias = opiniones.preferencias()
    metodologia = _elegir_metodologia(tema, idea, tono, preferencias)
    if composicion == "tipografico":
        disponibles = {m["id"]: m for m in conocimiento.cargar_metodologias()}
        metodologia = disponibles.get("tipografia-cinematografica", metodologia)
    layout = _elegir_layout(metodologia, preferencias.get("layout", {}))
    if composicion == "tipografico" or metodologia.get("id") == "tipografia-cinematografica":
        layout = "tipografico"
    elif composicion in LAYOUT_NOMBRES:
        layout = composicion
    paleta = _elegir_paleta(tema["paletas"], idea + tono, preferencias.get("paleta", {}))
    colores = dict(PALETAS[paleta])
    paleta_nombre = colores["nombre"]
    datos_logo = marca_mod.datos_logo(logo_id) if logo_id else {}
    usa_marca = bool(datos_logo or color_fondo or color_acento or color_texto)
    if usa_marca:
        try:
            colores = marca_mod.paleta_de_marca(color_fondo, color_acento, color_texto, datos_logo)
        except ValueError as exc:
            return {"ok": False, "error": str(exc)}
        paleta = "marca"
        paleta_nombre = colores["nombre"]
    favorito = favoritos_mod.obtener(estilo) if estilo else {}
    if favorito:
        if favorito.get("layout") in LAYOUT_NOMBRES and composicion != "tipografico":
            layout = favorito["layout"]
        if favorito.get("paleta") in PALETAS and not usa_marca:
            paleta = favorito["paleta"]
            colores = dict(PALETAS[paleta])
            paleta_nombre = colores["nombre"]
        elif favorito.get("paleta") == "marca" and favorito.get("colores") and not usa_marca:
            paleta = "marca"
            colores = dict(favorito["colores"])
            paleta_nombre = colores.get("nombre", "Colores de la marca")
    tecnicas = _elegir_tecnicas(metodologia, layout)
    nombre = (marca or extraer_marca(idea) or tema["marcas"][_hash(idea) % len(tema["marcas"])]).strip()[:40]
    texto = contenido.redactar(idea, publico, tono, tema["id"], nombre)
    subidas = [i for i in (imagenes_ids or []) if imagenes.leer_imagen(str(i))][:imagenes.MAX_IMAGENES]
    momento = datetime.now().strftime("%Y%m%d-%H%M%S")
    identificador = f"p-{momento}-{slug(nombre)[:20]}"
    opciones = vitrina.proponer(idea, publico, tono)
    propuesta = {
        "id": identificador,
        "idea": idea[:1500],
        "publico": publico.strip()[:300],
        "tono": tono.strip()[:200],
        "marca": nombre,
        "tema": tema["id"],
        "titular": texto["titular"],
        "descripcion": texto.get("descripcion") or _descripcion(idea, publico),
        "secciones": texto["secciones"],
        "accion": texto["accion"],
        "contenido_origen": texto["origen"],
        "asunto": texto.get("asunto", ""),
        "imagenes": subidas,
        "estilo": estilo if favorito else "",
        "secciones_extra": [],
        "navegacion": tema["navegacion"],
        "figura": tema["figura"],
        "metodologia": metodologia["id"],
        "metodologia_nombre": metodologia["nombre"],
        "pasos": metodologia.get("pasos", []),
        "layout": layout,
        "layout_nombre": LAYOUT_NOMBRES.get(layout, layout),
        "paleta": paleta,
        "paleta_nombre": paleta_nombre,
        "colores": colores,
        "logo": datos_logo.get("archivo", ""),
        "logo_id": logo_id if datos_logo else "",
        "tecnicas": [t["id"] for t in tecnicas],
        "tecnicas_detalle": tecnicas,
        "vitrina": opciones.get("picks", []),
        "estado": "pendiente",
        "creada": _ahora(),
    }
    escribir_json(PROPUESTAS / f"{identificador}.json", propuesta)
    escribir_texto(PROPUESTAS / f"{identificador}.md", prompt_de_produccion(propuesta))
    variantes = _crear_variantes(propuesta) if con_variantes else []
    return {"ok": True, "propuesta": propuesta, "variantes": variantes}


def _crear_variantes(base: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Crea dos alternativas de la propuesta con otra composición y otra paleta."""
    variantes = []
    layouts = [base["layout"]]
    candidatos = [LAYOUT_ALTERNATIVO.get(base["layout"], "editorial"), "tipografico", "editorial", "bento", "cinematico", "dividida"]
    for candidato in candidatos:
        if candidato not in layouts and len(layouts) < 3:
            layouts.append(candidato)
    paletas = [p for p in PALETAS if p != base["paleta"]]
    for indice, layout in enumerate(layouts[1:], 1):
        variante = json.loads(json.dumps(base))
        variante["id"] = f"{base['id']}-v{indice + 1}"
        variante["variante_de"] = base["id"]
        variante["layout"] = layout
        variante["layout_nombre"] = LAYOUT_NOMBRES.get(layout, layout)
        if layout == "tipografico":
            variante["metodologia"] = "tipografia-cinematografica"
            variante["metodologia_nombre"] = "Secuencia tipográfica cinematográfica"
        if base["paleta"] != "marca" and paletas:
            paleta = paletas[(_hash(base["id"] + layout) + indice) % len(paletas)]
            variante["paleta"] = paleta
            variante["colores"] = dict(PALETAS[paleta])
            variante["paleta_nombre"] = PALETAS[paleta]["nombre"]
        variante["tecnicas_detalle"] = _elegir_tecnicas(
            {"tecnicas": base.get("tecnicas", [])[:3]}, layout
        )
        variante["tecnicas"] = [t["id"] for t in variante["tecnicas_detalle"]]
        escribir_json(PROPUESTAS / f"{variante['id']}.json", variante)
        escribir_texto(PROPUESTAS / f"{variante['id']}.md", prompt_de_produccion(variante))
        variantes.append(variante)
    return variantes


def _descripcion(idea: str, publico: str) -> str:
    texto = idea.strip().rstrip(".")
    texto = re.sub(
        r"^(?:(?:quiero|necesito|me gustar[ií]a|quisiera)\s+)?(?:(?:crear|hacer|dise[nñ]ar)\s+)?(?:(?:una?|el|la)\s+)?(?:p[aá]gina(?:\s+web)?|sitio(?:\s+web)?|landing(?:\s+page)?|portafolio|web)?\s*(?:para\s+presentar|para|de|sobre)?\s*",
        "",
        texto,
        flags=re.IGNORECASE,
    ).strip()
    texto = re.sub(r"\s+(?:llamad[oa]|que se llama)\s+[«\"']?[^\s.,]+(?:\s+[A-ZÁÉÍÓÚÑ][^\s.,]*)*[»\"']?", "", texto).strip()
    if texto:
        texto = texto[0].upper() + texto[1:]
    frase = texto[:180] + ("." if texto and not texto.endswith((".", "!", "?")) else "")
    if publico.strip():
        frase += f" Pensado para {publico.strip().rstrip('.')}."
    return frase or "Una propuesta pensada para quienes la visitan."


def prompt_de_produccion(p: Dict[str, Any]) -> str:
    tecnicas = "\n".join(
        f"- {t['nombre']}" + (f" (presente en {t['prompts']} prompts de la biblioteca)" if t.get("prompts") else " (tendencia aprobada)")
        for t in p["tecnicas_detalle"]
    )
    secciones = "\n".join(f"- **{s['titulo']}**: {s['texto']}" for s in p["secciones"])
    pasos = "\n".join(f"{i}. {paso}" for i, paso in enumerate(p.get("pasos", []), 1))
    colores = p["colores"]
    vitrina_txt = "\n".join(f"- {o['name']} ({o['wave']}): {o['desc']}" for o in p.get("vitrina", [])) or "- Sin coincidencias."
    return f"""# {p['marca']} — prompt de producción

Propuesta `{p['id']}`

## Idea

{p['idea']}

{('Público: ' + p['publico']) if p['publico'] else ''}
{('Tono: ' + p['tono']) if p['tono'] else ''}

## Dirección

- Metodología: {p['metodologia_nombre']}
- Composición: {p['layout_nombre']}
- Paleta: {p['paleta_nombre']} — fondo {colores['fondo']}, texto {colores['texto']}, acento {colores['acento']}
- Titular: {' '.join(p['titular'])}
- Acción principal: {p['accion']}

## Técnicas

{tecnicas}

## Pasos de la metodología

{pasos}

## Contenido

{p['descripcion']}

{secciones}

## Recursos

Todo local: fuentes en `assets/fonts/`, ilustraciones en SVG dentro de la página. Sin CDN, sin Google Fonts y sin marcas de terceros.

## Páginas de la vitrina relacionadas

{vitrina_txt}

## Revisión

Comprobar la página en escritorio y en móvil, el menú móvil, el contraste del texto y que la composición sea distinta de las páginas anteriores.
"""


def cargar_propuesta(identificador: str) -> Dict[str, Any]:
    if not re.fullmatch(r"[A-Za-z0-9-]+", identificador or ""):
        return {}
    return leer_json(PROPUESTAS / f"{identificador}.json", {})


def ultima_pendiente() -> str:
    pendientes = []
    for archivo in PROPUESTAS.glob("p-*.json"):
        datos = leer_json(archivo, {})
        if datos.get("estado") == "pendiente":
            pendientes.append(datos)
    principales = [item for item in pendientes if not item.get("variante_de")] or pendientes
    principales.sort(key=lambda item: item.get("creada", ""))
    return principales[-1]["id"] if principales else ""


def elegir_variante(identificador: str) -> Dict[str, Any]:
    propuesta = cargar_propuesta(identificador)
    if not propuesta:
        return {"ok": False, "error": "No encuentro esa variante."}
    return {"ok": True, "propuesta": propuesta}


def variantes_de(identificador: str) -> List[Dict[str, Any]]:
    resultado = []
    for sufijo in ("-v2", "-v3"):
        variante = cargar_propuesta(f"{identificador}{sufijo}")
        if variante:
            resultado.append(variante)
    return resultado


def construir(identificador: str) -> Dict[str, Any]:
    propuesta = cargar_propuesta(identificador)
    if not propuesta:
        return {"ok": False, "error": "No encuentro esa propuesta."}
    if propuesta.get("estado") == "construida" and (PAGINAS / propuesta.get("slug", "") / "index.html").is_file():
        return {"ok": True, "slug": propuesta["slug"], "url": f"/paginas/{propuesta['slug']}/index.html", "ya_existia": True}
    base = slug(propuesta["marca"])
    nombre_slug = base
    contador = 2
    while (PAGINAS / nombre_slug).exists():
        nombre_slug = f"{base}-{contador}"
        contador += 1
    destino = PAGINAS / nombre_slug
    (destino / "assets" / "fonts").mkdir(parents=True, exist_ok=True)
    recursos = escribir_pagina(destino, propuesta, nombre_slug)
    escribir_json(destino / "propuesta.json", propuesta)
    escribir_texto(destino / "PROMPT.md", prompt_de_produccion(propuesta))
    escribir_json(destino / "project.json", {
        "slug": nombre_slug,
        "name": propuesta["marca"],
        "project_type": "agente_diseno",
        "propuesta": propuesta["id"],
        "idea": propuesta["idea"],
        "metodologia": propuesta["metodologia"],
        "layout": propuesta["layout"],
        "paleta": propuesta["paleta"],
        "tecnicas": propuesta["tecnicas"],
        "logo": recursos.get("logo", ""),
        "imagenes": recursos.get("imagenes", {}),
        "creada": _ahora(),
    })
    guardar_version(destino, "Versión inicial")
    informe = revision.revisar(destino)
    propuesta["estado"] = "construida"
    propuesta["slug"] = nombre_slug
    propuesta["construida"] = _ahora()
    escribir_json(PROPUESTAS / f"{identificador}.json", propuesta)
    return {
        "ok": True,
        "slug": nombre_slug,
        "url": f"/paginas/{nombre_slug}/index.html",
        "prompt_url": f"/paginas/{nombre_slug}/PROMPT.md",
        "descarga_url": f"/api/pagina/descargar?slug={nombre_slug}",
        "revision": informe,
    }


def escribir_pagina(destino, propuesta: Dict[str, Any], nombre_slug: str) -> Dict[str, Any]:
    """Genera index.html de la página con sus imágenes, logo y secciones."""
    (destino / "assets" / "fonts").mkdir(parents=True, exist_ok=True)
    fuentes = copiar_fuentes(destino / "assets" / "fonts")
    tema_imagen = contenido.tema_de_contenido(propuesta.get("tema", "general"), propuesta.get("idea", ""))
    medios = imagenes.preparar(destino, propuesta, tema_imagen, gris=propuesta.get("layout") == "tipografico")
    if propuesta.get("layout") == "tipografico":
        recursos = tipografico.preparar_recursos(destino, fuentes, marca_mod.leer_logo(propuesta.get("logo", "")), medios["rutas"])
        pagina = tipografico.renderizar(propuesta, fuentes, recursos)
    else:
        recursos = {}
        logo = marca_mod.leer_logo(propuesta.get("logo", ""))
        if logo:
            nombre_logo = "logo" + logo.suffix.lower()
            shutil.copy2(logo, destino / "assets" / nombre_logo)
            recursos["logo"] = f"assets/{nombre_logo}"
        pagina = renderizar(propuesta, fuentes)
        if recursos.get("logo"):
            pagina = pagina.replace(
                '<span class="punto"></span>',
                f'<img src="{recursos["logo"]}" alt="{html.escape(propuesta["marca"])}" style="height:34px;width:auto;max-width:130px;object-fit:contain">',
                1,
            )
        if medios["rutas"] and propuesta.get("layout") not in ("capitulos", "galeria"):
            foto = (
                f'<img class="foto-portada" src="{medios["rutas"][0]}" alt="Imagen de {html.escape(propuesta["marca"])}" '
                'style="width:100%;height:100%;min-height:320px;max-height:620px;object-fit:cover;border-radius:22px;display:block">'
            )
            pagina, cambios = re.subn(
                r'(<div class="marco">)<svg class="figura".*?</svg>(</div>)',
                lambda m: m.group(1) + foto + m.group(2),
                pagina,
                count=1,
                flags=re.DOTALL,
            )
            if cambios:
                pagina = pagina.replace(
                    "</style>",
                    ".marco:has(.foto-portada){padding:0;overflow:hidden;background:transparent}\n</style>",
                    1,
                )
        if medios["rutas"] and "galeria" not in propuesta.get("secciones_extra", []) and not propuesta.get("sin_galeria"):
            propuesta = {**propuesta, "secciones_extra": ["galeria"] + list(propuesta.get("secciones_extra", []))}
    if propuesta.get("layout") == "tipografico" and medios["rutas"] and "galeria" not in propuesta.get("secciones_extra", []) and not propuesta.get("sin_galeria"):
        propuesta = {**propuesta, "secciones_extra": ["galeria"] + list(propuesta.get("secciones_extra", []))}
    pagina = secciones.añadir_atributo_pagina(pagina, nombre_slug)
    pagina = secciones.insertar(pagina, propuesta, medios["rutas"], nombre_slug)
    if 'rel="icon"' not in pagina:
        pagina = pagina.replace(
            "<title>",
            '<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 32 32\'%3E%3Crect width=\'32\' height=\'32\' rx=\'8\' fill=\'%23111\'/%3E%3Ccircle cx=\'16\' cy=\'16\' r=\'7\' fill=\'%23f3efe6\'/%3E%3C/svg%3E">\n  <title>',
            1,
        )
    escribir_texto(destino / "index.html", pagina)
    recursos["imagenes"] = {"origen": medios["origen"], "cantidad": medios["cantidad"], "rutas": medios["rutas"]}
    return recursos


def guardar_version(destino, motivo: str) -> str:
    """Guarda una copia de la página actual para poder volver a ella."""
    versiones = destino / "versiones"
    versiones.mkdir(parents=True, exist_ok=True)
    existentes = sorted(p.name for p in versiones.iterdir() if p.is_dir())
    numero = len(existentes) + 1
    nombre = f"v{numero:03d}"
    carpeta = versiones / nombre
    carpeta.mkdir()
    for archivo in ("index.html", "PROMPT.md", "project.json", "propuesta.json"):
        if (destino / archivo).is_file():
            shutil.copy2(destino / archivo, carpeta / archivo)
    if (destino / "assets").is_dir():
        shutil.copytree(destino / "assets", carpeta / "assets")
    escribir_json(carpeta / "version.json", {"version": nombre, "motivo": motivo, "fecha": _ahora()})
    return nombre


def copiar_fuentes(destino) -> Dict[str, List[str]]:
    elegidas = {
        "Inter": ["inter-6327a85b529dde2b.woff2", "inter-493f806e55dbaf8a.woff2"],
        "Playfair Display": ["playfair-display-ca7410285362337c.woff2", "playfair-display-2d6d99f2fa29f254.woff2"],
        "Space Grotesk": ["space-grotesk-c0b2233dc1a136e3.woff2", "space-grotesk-4ecc7e89b711aba0.woff2"],
    }
    copiadas: Dict[str, List[str]] = {}
    for familia, archivos in elegidas.items():
        for archivo in archivos:
            origen = FUENTES / archivo
            if origen.is_file():
                shutil.copy2(origen, destino / archivo)
                copiadas.setdefault(familia, []).append(archivo)
    return copiadas


def _font_face(fuentes: Dict[str, List[str]]) -> str:
    latin = "U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD"
    extendido = "U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF"
    reglas = []
    for familia, archivos in fuentes.items():
        peso = "400 900" if familia != "Playfair Display" else "400 900"
        for indice, archivo in enumerate(archivos):
            rango = latin if indice == 0 else extendido
            reglas.append(
                f"@font-face{{font-family:'{familia}';font-style:normal;font-weight:{peso};font-display:swap;"
                f"src:url('assets/fonts/{archivo}') format('woff2');unicode-range:{rango};}}"
            )
    return "\n".join(reglas)


def figura_svg(tipo: str, colores: Dict[str, str], variante: int = 0) -> str:
    a, t, s, f = colores["acento"], colores["texto"], colores["superficie"], colores["fondo"]
    giro = (variante * 23) % 60 - 30
    figuras = {
        "taza": f"""<path d="M120 250h250v70c0 70-55 120-125 120S120 390 120 320z" fill="{s}" stroke="{t}" stroke-width="6"/>
<path d="M370 275h30c35 0 55 22 55 50s-22 50-55 50h-32" fill="none" stroke="{t}" stroke-width="6"/>
<ellipse cx="245" cy="252" rx="125" ry="22" fill="{a}"/>
<path d="M200 200c-25-30 25-50 0-85M250 205c-25-30 25-55 0-95M300 200c-25-30 25-50 0-85" fill="none" stroke="{a}" stroke-width="8" stroke-linecap="round"/>
<ellipse cx="245" cy="470" rx="190" ry="18" fill="{t}" opacity=".15"/>""",
        "arco": f"""<path d="M110 470V250a140 140 0 0 1 280 0v220z" fill="{a}"/>
<path d="M170 470V260a80 80 0 0 1 160 0v210z" fill="{s}"/>
<circle cx="250" cy="190" r="42" fill="{t}" transform="translate({giro} 0)"/>
<rect x="80" y="470" width="340" height="10" fill="{t}"/>""",
        "panel": f"""<rect x="70" y="90" width="360" height="300" rx="22" fill="{s}" stroke="{t}" stroke-width="4"/>
<rect x="70" y="90" width="360" height="44" rx="22" fill="{t}"/>
<circle cx="98" cy="112" r="7" fill="{a}"/><circle cx="120" cy="112" r="7" fill="{s}" opacity=".6"/>
<rect x="96" y="160" width="90" height="200" rx="12" fill="{f}"/>
<rect x="206" y="160" width="96" height="80" rx="12" fill="{a}"/>
<rect x="316" y="160" width="88" height="80" rx="12" fill="{f}"/>
<rect x="206" y="256" width="198" height="104" rx="12" fill="{f}"/>
<path d="M222 335l40-38 34 22 44-50 48 30" fill="none" stroke="{a}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>""",
        "montaña": f"""<circle cx="340" cy="150" r="58" fill="{a}"/>
<path d="M30 450L190 170l110 170 60-80 120 190z" fill="{t}"/>
<path d="M140 255l50-85 52 80-40-14-30 22z" fill="{s}"/>
<path d="M30 450h450" stroke="{t}" stroke-width="6"/>
<path d="M60 410c80-20 160 20 240 0s140-20 180 0" fill="none" stroke="{a}" stroke-width="5" opacity=".8"/>""",
        "gota": f"""<path d="M250 60c70 100 140 180 140 260a140 140 0 0 1-280 0c0-80 70-160 140-260z" fill="{a}"/>
<path d="M200 330c0 45 25 75 60 85" fill="none" stroke="{s}" stroke-width="12" stroke-linecap="round"/>
<circle cx="120" cy="150" r="26" fill="{t}" opacity=".7"/><circle cx="400" cy="420" r="18" fill="{t}" opacity=".5"/>""",
        "casa": f"""<path d="M80 250L250 100l170 150" fill="none" stroke="{t}" stroke-width="10" stroke-linejoin="round"/>
<rect x="115" y="245" width="270" height="215" fill="{s}" stroke="{t}" stroke-width="8"/>
<rect x="215" y="330" width="70" height="130" fill="{a}"/>
<rect x="145" y="285" width="50" height="50" fill="{a}" opacity=".6"/><rect x="305" y="285" width="50" height="50" fill="{a}" opacity=".6"/>
<path d="M60 462h380" stroke="{t}" stroke-width="6"/>""",
        "onda": f"""<path d="M40 250c50-120 110-120 160 0s110 120 160 0 90-100 110-40" fill="none" stroke="{a}" stroke-width="16" stroke-linecap="round"/>
<path d="M40 330c50-120 110-120 160 0s110 120 160 0 90-100 110-40" fill="none" stroke="{t}" stroke-width="10" stroke-linecap="round"/>
<circle cx="250" cy="120" r="44" fill="{s}" stroke="{t}" stroke-width="6"/>
<rect x="236" y="90" width="28" height="60" rx="14" fill="{a}"/>""",
    }
    dibujo = figuras.get(tipo, figuras["arco"])
    return f'<svg class="figura" viewBox="0 0 500 520" role="img" aria-label="Ilustración de {html.escape(tipo)}">{dibujo}</svg>'


def _e(texto: Any) -> str:
    return html.escape(str(texto), quote=True)


def _nav(p: Dict[str, Any]) -> str:
    destinos = ["#s1", "#s2", "#contacto"]
    if p["layout"] in ("capitulos", "galeria"):
        destinos = ["#s1", "#s1", "#contacto"]
    enlaces = "".join(f'<a href="{destinos[i]}">{_e(nombre)}</a>' for i, nombre in enumerate(p["navegacion"][:3]))
    return f"""<header class="nav">
  <a class="marca" href="#inicio"><span class="punto"></span>{_e(p['marca'])}</a>
  <nav class="enlaces" aria-label="Principal">{enlaces}</nav>
  <a class="boton pequeno" href="#contacto">{_e(p['accion'])}</a>
  <button class="menu" id="menu" type="button" aria-label="Abrir menú" aria-expanded="false" aria-controls="menu-movil"><span></span><span></span></button>
</header>
<nav class="menu-movil" id="menu-movil" aria-label="Menú móvil">{enlaces}<a href="#contacto">{_e(p['accion'])}</a></nav>"""


def _portada(p: Dict[str, Any]) -> str:
    c = p["colores"]
    titulo = "".join(f'<span class="linea"><span>{_e(linea)}</span></span>' for linea in p["titular"])
    figura = figura_svg(p["figura"], c)
    acciones = f'<div class="acciones"><a class="boton" href="#contacto">{_e(p["accion"])}</a><a class="enlace" href="#s1">Descubrir más <span aria-hidden="true">↓</span></a></div>'
    layout = p["layout"]
    if layout == "capitulos":
        escenas = "".join(
            f'<article class="escena" data-escena="{i}"><p class="numero">0{i}</p><h2>{_e(s["titulo"])}</h2><p>{_e(s["texto"])}</p></article>'
            for i, s in enumerate(p["secciones"], 1)
        )
        return f"""<section class="portada" id="inicio">
  <div class="portada-texto">
    <p class="etiqueta">{_e(p['marca'])}</p>
    <h1>{titulo}</h1>
    <p class="bajada">{_e(p['descripcion'])}</p>
    {acciones}
  </div>
  <div class="portada-figura marco">{figura}</div>
</section>
<section class="relato" id="s1" aria-label="Relato">
  <div class="fija"><div class="lienzo" id="lienzo">{''.join(f'<div class="capa capa-{i}">{figura_svg(p["figura"], c, i)}</div>' for i in range(1, 4))}</div><p class="progreso"><span id="paso">01</span> / 03</p></div>
  <div class="escenas">{escenas}</div>
</section>"""
    if layout == "editorial":
        return f"""<section class="portada" id="inicio">
  <div class="meta"><span>Edición 01</span><span>{_e(p['tema'].capitalize())}</span><span>{_e(datetime.now().year)}</span></div>
  <h1>{titulo}</h1>
  <div class="fila-editorial">
    <p class="bajada">{_e(p['descripcion'])}</p>
    {acciones}
    <div class="marco">{figura}</div>
  </div>
</section>
<div class="cinta" aria-hidden="true"><div class="cinta-pista">{''.join(f'<span>{_e(n)}</span><i>✦</i>' for n in (p['navegacion'] + [p['marca']]) * 4)}</div></div>"""
    if layout == "cinematico":
        return f"""<section class="portada" id="inicio">
  <div class="fondo capa-fondo" data-profundidad="0.15"></div>
  <div class="orbe orbe-1" data-profundidad="0.35"></div>
  <div class="orbe orbe-2" data-profundidad="0.55"></div>
  <div class="grano" aria-hidden="true"></div>
  <div class="centro cristal">
    <p class="etiqueta">{_e(p['marca'])}</p>
    <h1>{titulo}</h1>
    <p class="bajada">{_e(p['descripcion'])}</p>
    {acciones}
  </div>
  <div class="objeto" data-profundidad="0.8">{figura}</div>
</section>"""
    if layout == "tablero":
        return f"""<section class="portada" id="inicio">
  <p class="etiqueta">✦ {_e(p['marca'])}</p>
  <h1>{titulo}</h1>
  <p class="bajada">{_e(p['descripcion'])}</p>
  {acciones}
  <div class="tablero cristal" aria-label="Vista de ejemplo de la interfaz">
    <div class="tablero-barra"><i></i><i></i><i></i><span>{_e(slug(p['marca']))}.local</span></div>
    <div class="tablero-cuerpo">
      <aside><b>{_e(p['marca'])}</b>{''.join(f'<span>{_e(n)}</span>' for n in p['navegacion'])}<span>Ajustes</span></aside>
      <div class="tablero-panel">
        <div class="metricas"><div><b>128</b><span>Activos</span></div><div><b>96%</b><span>Completado</span></div><div><b>24</b><span>Esta semana</span></div></div>
        <div class="grafico">{''.join(f'<i style="height:{h}%"></i>' for h in (38, 55, 46, 72, 64, 88, 76, 94))}</div>
      </div>
    </div>
  </div>
</section>"""
    if layout == "bento":
        tarjetas = "".join(
            f'<article class="tarjeta t{i} revela"><p class="numero">0{i}</p><h3>{_e(s["titulo"])}</h3><p>{_e(s["texto"])}</p></article>'
            for i, s in enumerate(p["secciones"], 1)
        )
        return f"""<section class="portada" id="inicio">
  <div class="texto">
    <p class="etiqueta">{_e(p['marca'])}</p>
    <h1>{titulo}</h1>
    <p class="bajada">{_e(p['descripcion'])}</p>
    {acciones}
  </div>
  <div class="bento">
    <article class="tarjeta principal revela"><div class="marco">{figura}</div></article>
    {tarjetas}
  </div>
</section>"""
    if layout == "galeria":
        piezas = "".join(
            f'<article class="pieza"><div class="marco variante-{i}">{figura_svg(p["figura"], c, i)}</div><p class="numero">0{i}</p><h3>{_e(s["titulo"])}</h3><p>{_e(s["texto"])}</p></article>'
            for i, s in enumerate(p["secciones"], 1)
        )
        return f"""<section class="portada" id="inicio">
  <div class="cabecera">
    <div><p class="etiqueta">{_e(p['marca'])} · Colección</p><h1>{titulo}</h1></div>
    <div class="lado"><p class="bajada">{_e(p['descripcion'])}</p>{acciones}</div>
  </div>
  <div class="galeria" id="s1" tabindex="0" aria-label="Piezas de la colección">{piezas}
    <article class="pieza final"><h3>{_e(p['accion'])}</h3><a class="boton" href="#contacto">{_e(p['accion'])}</a></article>
  </div>
  <div class="controles"><button type="button" id="anterior" aria-label="Anterior">←</button><button type="button" id="siguiente" aria-label="Siguiente">→</button></div>
</section>"""
    return f"""<section class="portada" id="inicio">
  <div class="texto">
    <p class="etiqueta">{_e(p['marca'])}</p>
    <h1>{titulo}</h1>
    <p class="bajada">{_e(p['descripcion'])}</p>
    {acciones}
  </div>
  <div class="visual"><div class="marco">{figura}</div><span class="sello">{_e(p['accion'])}</span></div>
</section>"""


def _secciones(p: Dict[str, Any]) -> str:
    if p["layout"] in ("capitulos", "galeria", "bento"):
        contenido = ""
    else:
        tarjetas = "".join(
            f'<article class="bloque revela" id="s{i}"><p class="numero">0{i}</p><h3>{_e(s["titulo"])}</h3><p>{_e(s["texto"])}</p></article>'
            for i, s in enumerate(p["secciones"], 1)
        )
        contenido = f'<section class="bloques" aria-label="Detalles">{tarjetas}</section>'
    preguntas = "".join(
        f'<div class="pregunta"><button type="button" aria-expanded="false" aria-controls="r{i}">{_e(q)}<span aria-hidden="true">+</span></button><div class="respuesta" id="r{i}" hidden><p>{_e(r)}</p></div></div>'
        for i, (q, r) in enumerate([
            (f"¿Cómo empiezo con {p['marca']}?", f"Usa el botón «{p['accion']}» y cuéntanos qué necesitas. Te responderemos con los siguientes pasos."),
            ("¿Puedo pedir una propuesta a medida?", "Sí. Cada solicitud se revisa para adaptarla a lo que buscas."),
            ("¿Cuánto tarda la respuesta?", "Respondemos en un plazo breve durante los días laborables."),
        ], 1)
    )
    return f"""{contenido}
<section class="cita revela"><blockquote>“Una experiencia cuidada de principio a fin.”</blockquote><p>Opinión de ejemplo · Cliente de {_e(p['marca'])}</p></section>
<section class="preguntas" id="s{len(p['navegacion'])}"><h2>Preguntas frecuentes</h2>{preguntas}</section>
<section class="contacto" id="contacto">
  <h2>{_e(p['accion'])}</h2>
  <p>Déjanos tu correo y te escribimos.</p>
  <form id="formulario"><label class="oculto" for="correo">Correo</label><input id="correo" type="email" required placeholder="Tu correo"><button class="boton" type="submit">Enviar</button></form>
  <p class="aviso" id="aviso" role="status"></p>
</section>
<footer><span>{_e(p['marca'])}</span><span>© {datetime.now().year}</span></footer>"""


def _css(p: Dict[str, Any], fuentes: Dict[str, List[str]]) -> str:
    c = p["colores"]
    layout = p["layout"]
    serif = layout in ("editorial", "capitulos", "galeria") or "tipografia-editorial" in p["tecnicas"]
    titulo_fuente = "'Playfair Display', Georgia, serif" if serif else "'Space Grotesk', 'Inter', 'Segoe UI', sans-serif"
    base = f"""{_font_face(fuentes)}
:root{{--fondo:{c['fondo']};--superficie:{c['superficie']};--texto:{c['texto']};--suave:{c['suave']};--acento:{c['acento']};--contraste:{c['contraste']};--oscuro:{c['oscuro']};}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{scroll-behavior:smooth}}
body{{background:var(--fondo);color:var(--texto);font-family:'Inter','Segoe UI',Arial,sans-serif;line-height:1.5;overflow-x:hidden}}
a{{color:inherit;text-decoration:none}}
button,input{{font:inherit;color:inherit}}
.oculto{{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}}
.nav{{position:relative;z-index:20;display:flex;align-items:center;justify-content:space-between;gap:20px;padding:20px clamp(20px,5vw,64px)}}
.marca{{display:flex;align-items:center;gap:10px;font-weight:650;font-size:18px;letter-spacing:-.01em}}
.punto{{width:12px;height:12px;border-radius:50%;background:var(--acento)}}
.enlaces{{display:flex;gap:28px;font-size:14px;color:var(--suave)}}
.enlaces a:hover,.enlaces a:focus-visible{{color:var(--texto)}}
.boton{{display:inline-flex;align-items:center;justify-content:center;gap:8px;background:var(--acento);color:var(--contraste);border:0;border-radius:999px;padding:14px 26px;font-weight:600;cursor:pointer;transition:transform .25s ease,box-shadow .25s ease,filter .25s ease}}
.boton:hover,.boton:focus-visible{{transform:translateY(-2px);box-shadow:0 12px 28px color-mix(in srgb,var(--acento) 35%,transparent);filter:brightness(1.05)}}
.boton.pequeno{{padding:9px 18px;font-size:14px}}
.menu{{display:none;width:44px;height:44px;border:1px solid color-mix(in srgb,var(--texto) 25%,transparent);border-radius:50%;background:transparent;cursor:pointer;flex-direction:column;align-items:center;justify-content:center;gap:5px}}
.menu span{{display:block;width:18px;height:2px;background:var(--texto)}}
.menu-movil{{display:none}}
h1{{font-family:{titulo_fuente};font-weight:{'500' if serif else '600'};font-size:clamp(44px,8vw,116px);line-height:.98;letter-spacing:-.035em}}
h1 .linea{{display:block;overflow:hidden;padding-bottom:.08em}}
h1 .linea span{{display:block;transform:translateY(110%);animation:subir .9s cubic-bezier(.2,.8,.2,1) forwards}}
h1 .linea:nth-child(2) span{{animation-delay:.14s}}
@keyframes subir{{to{{transform:none}}}}
h2{{font-family:{titulo_fuente};font-weight:500;font-size:clamp(32px,4.5vw,60px);line-height:1.05;letter-spacing:-.02em}}
h3{{font-family:{titulo_fuente};font-weight:500;font-size:clamp(22px,2.4vw,32px);line-height:1.15}}
.etiqueta{{font-size:13px;letter-spacing:.16em;text-transform:uppercase;color:var(--acento);font-weight:600;margin-bottom:20px}}
.bajada{{font-size:clamp(16px,1.4vw,19px);color:var(--suave);max-width:34em}}
.acciones{{display:flex;align-items:center;gap:22px;flex-wrap:wrap;margin-top:32px}}
.enlace{{font-weight:600;border-bottom:1px solid currentColor;padding-bottom:2px}}
.numero{{font-size:13px;letter-spacing:.14em;color:var(--acento);font-weight:600;margin-bottom:12px}}
.figura{{width:100%;height:auto;display:block}}
.marco{{border-radius:28px;background:color-mix(in srgb,var(--acento) 14%,var(--superficie));padding:clamp(20px,4vw,48px)}}
.cristal{{background:color-mix(in srgb,var(--superficie) 55%,transparent);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);border:1px solid color-mix(in srgb,var(--texto) 14%,transparent)}}
.revela{{opacity:0;transform:translateY(28px);transition:opacity .7s ease,transform .7s ease}}
.revela.visible{{opacity:1;transform:none}}
.bloques{{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;padding:clamp(48px,8vw,110px) clamp(20px,5vw,64px)}}
.bloque{{background:var(--superficie);border-radius:24px;padding:32px;transition:transform .3s ease,box-shadow .3s ease}}
.bloque:hover{{transform:translateY(-6px);box-shadow:0 20px 40px color-mix(in srgb,var(--texto) 12%,transparent)}}
.bloque p:last-child,.tarjeta p:last-child,.pieza p:last-child,.escena p:last-child{{color:var(--suave);margin-top:10px}}
.cita{{text-align:center;padding:clamp(48px,8vw,100px) 24px}}
.cita blockquote{{font-family:{titulo_fuente};font-size:clamp(28px,4vw,52px);line-height:1.15;max-width:18em;margin:0 auto 16px}}
.cita p{{color:var(--suave)}}
.preguntas{{max-width:820px;margin:0 auto;padding:40px 24px 80px}}
.preguntas h2{{margin-bottom:28px}}
.pregunta{{border-top:1px solid color-mix(in srgb,var(--texto) 16%,transparent)}}
.pregunta:last-child{{border-bottom:1px solid color-mix(in srgb,var(--texto) 16%,transparent)}}
.pregunta button{{width:100%;display:flex;justify-content:space-between;gap:16px;align-items:center;text-align:left;background:none;border:0;padding:22px 0;font-size:18px;font-weight:550;cursor:pointer}}
.pregunta button span{{font-size:26px;color:var(--acento);transition:transform .25s}}
.pregunta button[aria-expanded=true] span{{transform:rotate(45deg)}}
.respuesta{{padding:0 0 22px;color:var(--suave)}}
.contacto{{margin:20px clamp(20px,5vw,64px);padding:clamp(40px,7vw,88px) 24px;border-radius:32px;background:var(--oscuro);color:var(--superficie);text-align:center}}
.contacto p{{margin:14px 0 28px;opacity:.8}}
.contacto form{{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;max-width:520px;margin:0 auto}}
.contacto input{{flex:1;min-width:220px;border:1px solid color-mix(in srgb,var(--superficie) 30%,transparent);background:transparent;border-radius:999px;padding:14px 22px;color:var(--superficie)}}
.contacto input::placeholder{{color:color-mix(in srgb,var(--superficie) 60%,transparent)}}
.aviso{{min-height:1.5em;margin-top:14px!important}}
footer{{display:flex;justify-content:space-between;padding:28px clamp(20px,5vw,64px);color:var(--suave);font-size:14px}}
"""
    especifico = {
        "capitulos": """
.portada{min-height:calc(100svh - 84px);display:grid;grid-template-columns:1.45fr .8fr;gap:40px;align-items:center;padding:40px clamp(20px,5vw,64px)}
.portada h1{font-size:clamp(44px,7vw,104px)}
.portada h1{max-width:12em}
.portada-figura{max-width:460px;justify-self:end;width:100%}
.relato{display:grid;grid-template-columns:1.1fr 1fr;gap:40px;padding:0 clamp(20px,5vw,64px)}
.fija{position:sticky;top:0;height:100svh;display:flex;flex-direction:column;align-items:center;justify-content:center}
.lienzo{position:relative;width:min(100%,520px);aspect-ratio:500/520;border-radius:36px;background:var(--superficie);overflow:hidden}
.capa{position:absolute;inset:0;padding:40px;opacity:0;transform:scale(.94);transition:opacity .6s ease,transform .6s ease}
.capa.activa{opacity:1;transform:none}
.capa-1{background:color-mix(in srgb,var(--acento) 12%,var(--superficie))}
.capa-2{background:color-mix(in srgb,var(--acento) 26%,var(--superficie))}
.capa-2 .figura{transform:rotate(-6deg) scale(1.04)}
.capa-3{background:color-mix(in srgb,var(--acento) 42%,var(--superficie))}
.capa-3 .figura{transform:rotate(5deg) scale(1.08)}
.progreso{margin-top:18px;color:var(--suave);letter-spacing:.12em}
.escena{min-height:100svh;display:flex;flex-direction:column;justify-content:center;max-width:30em}
.escena h2{margin-bottom:16px}
""",
        "editorial": """
.portada{padding:clamp(20px,4vw,50px) clamp(20px,5vw,64px) 60px}
.meta{display:flex;justify-content:space-between;border-top:1px solid var(--texto);border-bottom:1px solid var(--texto);padding:10px 0;font-size:13px;letter-spacing:.14em;text-transform:uppercase;margin-bottom:36px}
.portada h1{font-size:clamp(56px,12vw,190px);font-style:italic}
.fila-editorial{display:grid;grid-template-columns:1fr auto 1.1fr;gap:40px;align-items:end;margin-top:36px;border-top:1px solid color-mix(in srgb,var(--texto) 30%,transparent);padding-top:30px}
.fila-editorial .acciones{margin-top:0;align-self:end}
.fila-editorial .marco{aspect-ratio:4/3}
.cinta{overflow:hidden;border-top:1px solid var(--texto);border-bottom:1px solid var(--texto);background:var(--texto);color:var(--fondo);padding:18px 0}
.cinta-pista{display:flex;gap:36px;width:max-content;animation:cinta 28s linear infinite;font-family:'Playfair Display',Georgia,serif;font-size:clamp(24px,3vw,40px);font-style:italic}
.cinta-pista i{font-style:normal;color:var(--acento)}
@keyframes cinta{to{transform:translateX(-50%)}}
""",
        "cinematico": """
.portada{position:relative;min-height:calc(100svh - 84px);overflow:hidden;display:flex;align-items:center;padding:40px clamp(20px,5vw,64px);isolation:isolate}
.fondo{position:absolute;inset:-10%;background:radial-gradient(circle at 70% 30%,color-mix(in srgb,var(--acento) 55%,transparent),transparent 45%),radial-gradient(circle at 20% 80%,color-mix(in srgb,var(--acento) 30%,var(--oscuro)),var(--fondo) 70%);z-index:-3}
.orbe{position:absolute;border-radius:50%;filter:blur(2px);z-index:-2}
.orbe-1{width:38vw;height:38vw;right:-6vw;top:-8vw;background:radial-gradient(circle at 35% 35%,color-mix(in srgb,var(--superficie) 70%,var(--acento)),var(--acento))}
.orbe-2{width:22vw;height:22vw;left:38%;bottom:-8vw;background:color-mix(in srgb,var(--acento) 60%,var(--oscuro));opacity:.7}
.grano{position:absolute;inset:0;z-index:-1;opacity:.16;pointer-events:none;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")}
.centro{position:relative;z-index:2;width:min(720px,58%);padding:clamp(28px,4vw,52px);border-radius:32px}
.centro h1{font-size:clamp(42px,6.2vw,92px)}
.objeto{transform:translateY(6%)}
.objeto{position:absolute;z-index:1;right:4vw;bottom:2vh;width:min(38vw,480px);opacity:.95}
""",
        "tablero": """
.portada{text-align:center;padding:clamp(30px,5vw,70px) 20px 0;background:radial-gradient(ellipse at 50% 0%,color-mix(in srgb,var(--acento) 22%,transparent),transparent 60%)}
.portada h1{max-width:14em;margin:0 auto}
.portada .bajada{margin:22px auto 0}
.portada .acciones{justify-content:center}
.tablero{width:min(980px,94%);margin:56px auto -60px;border-radius:22px 22px 0 0;overflow:hidden;text-align:left;box-shadow:0 -20px 80px color-mix(in srgb,var(--texto) 18%,transparent);background:var(--oscuro);color:var(--superficie);border-bottom:0}
.tablero-barra{display:flex;align-items:center;gap:8px;padding:12px 16px;background:color-mix(in srgb,var(--superficie) 8%,var(--oscuro))}
.tablero-barra i{width:11px;height:11px;border-radius:50%;background:var(--acento);opacity:.8}
.tablero-barra i:nth-child(2){opacity:.5}.tablero-barra i:nth-child(3){opacity:.3}
.tablero-barra span{margin:0 auto;font-size:12px;opacity:.6}
.tablero-cuerpo{display:grid;grid-template-columns:190px 1fr;min-height:320px}
.tablero-cuerpo aside{display:flex;flex-direction:column;gap:12px;padding:20px;font-size:13px;opacity:.85;border-right:1px solid color-mix(in srgb,var(--superficie) 10%,transparent)}
.tablero-panel{padding:24px}
.metricas{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.metricas div{padding:16px;border-radius:14px;background:color-mix(in srgb,var(--superficie) 6%,transparent)}
.metricas b{display:block;font-size:28px;font-family:'Space Grotesk','Inter',sans-serif}
.metricas span{font-size:12px;opacity:.6;text-transform:uppercase;letter-spacing:.08em}
.grafico{display:flex;align-items:flex-end;gap:12px;height:170px;margin-top:18px;padding:16px;border-radius:14px;background:color-mix(in srgb,var(--superficie) 4%,transparent)}
.grafico i{flex:1;border-radius:8px 8px 2px 2px;background:linear-gradient(var(--acento),color-mix(in srgb,var(--acento) 30%,transparent));transform-origin:bottom;animation:crecer 1s ease both}
.grafico i:nth-child(2n){animation-delay:.1s}.grafico i:nth-child(3n){animation-delay:.2s}
@keyframes crecer{from{transform:scaleY(0)}}
.bloques{padding-top:clamp(110px,12vw,160px)}
""",
        "bento": """
.portada{padding:clamp(20px,4vw,50px) clamp(20px,5vw,64px) 80px;display:grid;grid-template-columns:1fr 1.25fr;gap:clamp(28px,5vw,72px);align-items:center;min-height:calc(100svh - 84px)}
.portada h1{font-size:clamp(42px,6vw,88px)}
.bento{display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:minmax(150px,auto);gap:16px}
.tarjeta{background:var(--superficie);border-radius:24px;padding:26px;transition:transform .3s ease}
.tarjeta:hover{transform:translateY(-4px)}
.tarjeta.principal{grid-row:span 2;padding:0;overflow:hidden;background:transparent}
.tarjeta.principal .marco{height:100%;display:flex;align-items:center}
.tarjeta.t3{grid-column:span 2;background:var(--acento);color:var(--contraste)}
.tarjeta.t3 .numero,.tarjeta.t3 p:last-child{color:var(--contraste);opacity:.8}
.cita{display:none}
""",
        "galeria": """
.portada{padding:clamp(20px,4vw,50px) 0 60px;min-height:calc(100svh - 84px);display:flex;flex-direction:column;justify-content:center}
.cabecera{display:grid;grid-template-columns:1.4fr 1fr;gap:40px;align-items:end;padding:0 clamp(20px,5vw,64px) 40px}
.portada h1{font-size:clamp(48px,9vw,140px)}
.galeria{display:flex;gap:22px;overflow-x:auto;scroll-snap-type:x mandatory;padding:10px clamp(20px,5vw,64px) 30px;scrollbar-width:thin}
.pieza{flex:0 0 min(380px,80vw);scroll-snap-align:start}
.pieza .marco{aspect-ratio:4/5;margin-bottom:18px;display:flex;align-items:center;transition:transform .4s ease}
.pieza:hover .marco{transform:translateY(-6px) rotate(-1deg)}
.pieza .variante-1{background:color-mix(in srgb,var(--acento) 22%,var(--superficie))}
.pieza .variante-2{background:color-mix(in srgb,var(--texto) 88%,var(--acento))}
.pieza .variante-2 .figura path[stroke]{stroke:var(--fondo)}
.pieza .variante-3{background:color-mix(in srgb,var(--acento) 55%,var(--superficie))}
.pieza .variante-2 .figura{transform:scale(.82) rotate(-8deg)}
.pieza .variante-3 .figura{transform:scale(1.12) rotate(6deg)}
.pieza .marco .figura{transition:transform .4s ease}
.pieza.final{display:flex;flex-direction:column;justify-content:center;align-items:flex-start;gap:24px;background:var(--texto);color:var(--fondo);border-radius:28px;padding:36px}
.pieza.final .boton{background:var(--acento)}
.controles{display:flex;gap:10px;padding:0 clamp(20px,5vw,64px)}
.controles button{width:48px;height:48px;border-radius:50%;border:1px solid var(--texto);background:transparent;cursor:pointer;font-size:18px;transition:background .2s,color .2s}
.controles button:hover{background:var(--texto);color:var(--fondo)}
""",
        "dividida": """
.portada{display:grid;grid-template-columns:1fr 1fr;min-height:calc(100svh - 84px)}
.portada .texto{display:flex;flex-direction:column;justify-content:center;padding:40px clamp(20px,6vw,80px)}
.portada h1{font-size:clamp(44px,6.4vw,96px)}
.visual{position:relative;background:color-mix(in srgb,var(--acento) 18%,var(--superficie));display:flex;align-items:center;justify-content:center;padding:clamp(24px,5vw,72px);overflow:hidden}
.visual .marco{width:100%;max-width:560px;background:transparent}
.sello{position:absolute;right:28px;bottom:28px;background:var(--texto);color:var(--fondo);border-radius:999px;padding:12px 20px;font-size:14px;font-weight:600;animation:flotar 4s ease-in-out infinite}
@keyframes flotar{50%{transform:translateY(-10px)}}
""",
    }[layout]
    movil = """
@media (max-width: 860px){
  .enlaces,.nav .boton.pequeno{display:none}
  .menu{display:flex}
  .menu-movil.abierto{display:grid;gap:4px;position:relative;z-index:19;margin:0 16px;padding:12px;border-radius:20px;background:var(--superficie);box-shadow:0 16px 40px color-mix(in srgb,var(--texto) 15%,transparent)}
  .menu-movil a{padding:12px 14px;border-radius:12px}
  .bloques{grid-template-columns:1fr}
  .relato{grid-template-columns:1fr}
  .fija{position:relative;height:auto;padding:20px 0}
  .escena{min-height:auto;padding:48px 0}
  .fila-editorial,.cabecera,.portada.dividida,.bento-portada{grid-template-columns:1fr}
  .portada:has(.bento),.portada:has(.visual),.portada:has(.portada-figura){grid-template-columns:1fr}
  .portada-figura{justify-self:stretch;max-width:100%}
  .centro{width:100%}
  .objeto{width:70vw;right:-18vw;bottom:-2vh;opacity:.35;z-index:0}
  .portada:has(.visual) .visual{min-height:60vw}
  .fila-editorial{grid-template-columns:1fr}
  .centro{max-width:100%}
  .tablero-cuerpo{grid-template-columns:1fr}
  .tablero-cuerpo aside{display:none}
  .bento{grid-template-columns:1fr}
  .tarjeta.t3,.tarjeta.principal{grid-column:auto;grid-row:auto}
  .orbe-1{width:80vw;height:80vw}
}
@media (prefers-reduced-motion: reduce){
  *,*::before,*::after{animation-duration:.01ms!important;animation-iteration-count:1!important;transition-duration:.01ms!important;scroll-behavior:auto!important}
  h1 .linea span{transform:none}
  .revela{opacity:1;transform:none}
}
"""
    return base + especifico + movil


def _js(p: Dict[str, Any]) -> str:
    return """
const menu = document.getElementById('menu');
const movil = document.getElementById('menu-movil');
menu.addEventListener('click', () => {
  const abierto = movil.classList.toggle('abierto');
  menu.setAttribute('aria-expanded', abierto ? 'true' : 'false');
  menu.setAttribute('aria-label', abierto ? 'Cerrar menú' : 'Abrir menú');
});
movil.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
  movil.classList.remove('abierto');
  menu.setAttribute('aria-expanded', 'false');
}));
document.querySelectorAll('.pregunta button').forEach(boton => {
  boton.addEventListener('click', () => {
    const abierto = boton.getAttribute('aria-expanded') === 'true';
    boton.setAttribute('aria-expanded', abierto ? 'false' : 'true');
    document.getElementById(boton.getAttribute('aria-controls')).hidden = abierto;
  });
});
const formularioCorreo = document.getElementById('formulario');
if (formularioCorreo) formularioCorreo.addEventListener('submit', evento => {
  evento.preventDefault();
  const correo = document.getElementById('correo').value;
  const aviso = document.getElementById('aviso');
  aviso.textContent = 'Enviando…';
  fetch('/api/contacto', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ pagina: document.body.dataset.pagina || location.pathname.split('/')[2] || '', nombre: '', correo: correo, mensaje: 'Solicitud desde el formulario de correo.' })
  }).then(r => r.json()).then(d => {
    if (d.ok) { aviso.textContent = 'Gracias. Guardamos tu correo y te escribiremos pronto.'; evento.target.reset(); }
    else aviso.textContent = d.error || 'No se pudo guardar el correo.';
  }).catch(() => {
    aviso.innerHTML = 'No hay conexión con el servidor local. <a href="mailto:?subject=' + encodeURIComponent('Contacto') + '&body=' + encodeURIComponent(correo) + '">Abrir tu correo</a>.';
  });
});
const reducido = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const revelables = document.querySelectorAll('.revela');
if ('IntersectionObserver' in window && !reducido) {
  const observador = new IntersectionObserver(entradas => {
    entradas.forEach((entrada, indice) => {
      if (entrada.isIntersecting) {
        entrada.target.style.transitionDelay = (indice * 90) + 'ms';
        entrada.target.classList.add('visible');
        observador.unobserve(entrada.target);
      }
    });
  }, { threshold: 0.15 });
  revelables.forEach(elemento => observador.observe(elemento));
} else {
  revelables.forEach(elemento => elemento.classList.add('visible'));
}
const escenas = document.querySelectorAll('.escena');
if (escenas.length) {
  const capas = document.querySelectorAll('.capa');
  const paso = document.getElementById('paso');
  const activar = numero => {
    capas.forEach((capa, indice) => capa.classList.toggle('activa', indice === numero - 1));
    paso.textContent = '0' + numero;
  };
  activar(1);
  const verEscena = new IntersectionObserver(entradas => {
    entradas.forEach(entrada => {
      if (entrada.isIntersecting) activar(Number(entrada.target.dataset.escena));
    });
  }, { rootMargin: '-45% 0px -45% 0px' });
  escenas.forEach(escena => verEscena.observe(escena));
}
const galeria = document.querySelector('.galeria');
if (galeria) {
  const mover = direccion => galeria.scrollBy({ left: direccion * galeria.clientWidth * 0.7, behavior: reducido ? 'auto' : 'smooth' });
  document.getElementById('anterior').addEventListener('click', () => mover(-1));
  document.getElementById('siguiente').addEventListener('click', () => mover(1));
}
const capasProfundidad = document.querySelectorAll('[data-profundidad]');
if (capasProfundidad.length && !reducido && window.matchMedia('(pointer: fine)').matches) {
  window.addEventListener('pointermove', evento => {
    const x = (evento.clientX / window.innerWidth - 0.5);
    const y = (evento.clientY / window.innerHeight - 0.5);
    capasProfundidad.forEach(capa => {
      const fuerza = Number(capa.dataset.profundidad) * 30;
      capa.style.translate = (-x * fuerza) + 'px ' + (-y * fuerza) + 'px';
    });
  });
  window.addEventListener('scroll', () => {
    capasProfundidad.forEach(capa => {
      const fuerza = Number(capa.dataset.profundidad);
      capa.style.marginTop = (window.scrollY * fuerza * 0.25) + 'px';
    });
  }, { passive: true });
}
"""


def renderizar(p: Dict[str, Any], fuentes: Dict[str, List[str]]) -> str:
    titulo = f"{p['marca']} — {' '.join(p['titular'])}"
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{_e(p['descripcion'])}">
  <title>{_e(titulo)}</title>
  <style>
{_css(p, fuentes)}
  </style>
</head>
<body class="layout-{_e(p['layout'])}">
{_nav(p)}
<main>
{_portada(p)}
{_secciones(p)}
</main>
<script>
{_js(p)}
</script>
</body>
</html>
"""


def listar_paginas() -> List[Dict[str, Any]]:
    """Lista las páginas del agente, incluidas las que tienen index.html sin project.json."""
    paginas = []
    if PAGINAS.is_dir():
        carpetas = [
            carpeta for carpeta in PAGINAS.iterdir()
            if carpeta.is_dir() and (carpeta / "index.html").is_file()
        ]
        for carpeta in sorted(carpetas, key=lambda ruta: ruta.stat().st_mtime, reverse=True):
            meta = carpeta / "project.json"
            datos = leer_json(meta, {}) if meta.is_file() else {}
            if datos.get("slug") and datos["slug"] != carpeta.name:
                datos.setdefault("vitrina_slug", datos["slug"])
            datos["slug"] = carpeta.name
            if not datos.get("name"):
                titulo = re.search(
                    r"<title>(.*?)</title>",
                    (carpeta / "index.html").read_text(encoding="utf-8", errors="ignore"),
                    re.IGNORECASE | re.DOTALL,
                )
                datos["name"] = html.unescape(titulo.group(1).strip()) if titulo else carpeta.name
            datos.setdefault("layout", "página propia")
            datos.setdefault("paleta", "")
            datos["url"] = f"/paginas/{carpeta.name}/index.html"
            prompt = carpeta / "PROMPT.md"
            datos["prompt_url"] = f"/paginas/{carpeta.name}/PROMPT.md" if prompt.is_file() else ""
            if not prompt.is_file() and (PROYECTOS / "prompts" / f"prod-{carpeta.name}.md").is_file():
                datos["prompt_url"] = f"/vitrina/prompts/prod-{carpeta.name}.md"
            datos["en_vitrina"] = (PROYECTOS / f"prod-{carpeta.name}" / "index.html").is_file()
            revision = carpeta / "revision.json"
            datos["revision"] = leer_json(revision, {}) if revision.is_file() else {}
            paginas.append(datos)
    return paginas


def listar_propuestas() -> List[Dict[str, Any]]:
    propuestas = [leer_json(archivo, {}) for archivo in PROPUESTAS.glob("p-*.json")]
    propuestas = [p for p in propuestas if p and not p.get("variante_de")]
    propuestas.sort(key=lambda item: item.get("creada", ""), reverse=True)
    return propuestas
