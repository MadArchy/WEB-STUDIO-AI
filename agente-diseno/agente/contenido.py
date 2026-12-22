"""Redacta el contenido de una propuesta a partir de la idea.

Si la configuración de la vitrina tiene una clave de IA, se le pide el texto a esa IA.
Si no hay clave o la respuesta no sirve, se redacta localmente con frases propias del tema
y con las palabras de la idea.
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
import urllib.error
import urllib.request
from typing import Any, Dict, List, Optional

from .rutas import BACKEND

if str(BACKEND) not in sys.path:
    sys.path.insert(0, str(BACKEND))

PUNTOS_IA = {
    "openai": ("https://api.openai.com/v1/chat/completions", "gpt-4.1-mini"),
    "deepseek": ("https://api.deepseek.com/chat/completions", "deepseek-chat"),
    "openrouter": ("https://openrouter.ai/api/v1/chat/completions", "openai/gpt-4.1-mini"),
    "groq": ("https://api.groq.com/openai/v1/chat/completions", "llama-3.3-70b-versatile"),
    "xai": ("https://api.x.ai/v1/chat/completions", "grok-3-mini"),
    "mistral": ("https://api.mistral.ai/v1/chat/completions", "mistral-small-latest"),
}

# Frases por tema. {tema} se sustituye por lo que ofrece la idea.
TEXTOS = {
    "mesa": {
        "titular": ["{tema_titulo},", "para disfrutar sin prisa."],
        "secciones": [
            ("Lo que servimos", "Preparamos {tema} con ingredientes elegidos y recetas que cuidan cada detalle."),
            ("Cómo lo hacemos", "Cada preparación pasa por manos que conocen el oficio y respetan los tiempos."),
            ("Tu momento", "Ven a probar {tema} y comparte un rato tranquilo con quienes te acompañan."),
        ],
        "accion": "Reservar mesa",
    },
    "moda": {
        "titular": ["{tema_titulo},", "con estilo propio."],
        "secciones": [
            ("La colección", "Presentamos {tema} con siluetas limpias y materiales elegidos para durar."),
            ("Los detalles", "Cada pieza cuida costuras, acabados y combinaciones para el uso diario."),
            ("Tu estilo", "Encuentra las piezas de {tema} que acompañan tu forma de vestir."),
        ],
        "accion": "Ver colección",
    },
    "tecnologia": {
        "titular": ["{tema_titulo},", "más simple cada día."],
        "secciones": [
            ("Qué resuelve", "{tema_titulo} reúne en un solo lugar lo que antes estaba repartido en varias herramientas."),
            ("Cómo funciona", "Organiza la información, automatiza tareas repetidas y muestra lo importante de un vistazo."),
            ("Para tu equipo", "Pensado para que {publico} trabaje con menos pasos y decisiones más claras."),
        ],
        "accion": "Empezar gratis",
    },
    "viaje": {
        "titular": ["{tema_titulo},", "un viaje para recordar."],
        "secciones": [
            ("El destino", "Descubre {tema} a través de lugares elegidos por su carácter y su paisaje."),
            ("La experiencia", "Cada recorrido combina visitas, descanso y momentos para conocer el lugar."),
            ("Tu viaje", "Preparamos {tema} según tus fechas, tu ritmo y lo que quieres vivir."),
        ],
        "accion": "Planear viaje",
    },
    "estudio": {
        "titular": ["{tema_titulo},", "con intención."],
        "secciones": [
            ("Nuestro trabajo", "Creamos {tema} a partir de lo que cada proyecto necesita contar."),
            ("El proceso", "Escuchamos la idea, proponemos una dirección y la desarrollamos hasta el resultado final."),
            ("Trabajemos juntos", "Cuéntanos qué quieres lograr con {tema} y preparamos una propuesta."),
        ],
        "accion": "Iniciar proyecto",
    },
    "fotografia": {
        "titular": ["{tema_titulo}", "que guarda lo que importa."],
        "secciones": [
            ("La sesión", "Preparamos cada sesión de {tema} según las personas, el lugar y la historia que quieres conservar."),
            ("La mirada", "Buscamos luz natural, gestos espontáneos y encuadres que reflejen a quien está frente a la cámara."),
            ("La entrega", "Recibes una selección de fotografías editadas, lista para compartir, imprimir o guardar."),
        ],
        "accion": "Reservar sesión",
    },
    "bienestar": {
        "titular": ["{tema_titulo},", "un cuidado que se nota."],
        "secciones": [
            ("Te escuchamos", "Empezamos por conocer lo que necesitas antes de proponerte {tema}."),
            ("Tu rutina", "Diseñamos {tema} con pasos sencillos que puedes mantener en el tiempo."),
            ("Resultados", "Acompañamos tu avance para que el cuidado de {tema} se mantenga."),
        ],
        "accion": "Pedir cita",
    },
    "arquitectura": {
        "titular": ["{tema_titulo},", "espacios para vivir mejor."],
        "secciones": [
            ("El lugar", "Leemos el entorno y las necesidades de quienes usarán el espacio antes de proponer."),
            ("Los materiales", "Elegimos materiales honestos y luz natural para {tema}."),
            ("El proyecto", "Acompañamos {tema} desde el primer boceto hasta la obra terminada."),
        ],
        "accion": "Ver proyectos",
    },
    "cultura": {
        "titular": ["{tema_titulo},", "una experiencia para recordar."],
        "secciones": [
            ("El programa", "Reunimos {tema} en una selección preparada con criterio."),
            ("El encuentro", "Cada actividad abre un momento para acercarse a la obra y compartirla."),
            ("La comunidad", "Creamos un espacio al que {publico} quiere volver."),
        ],
        "accion": "Ver programa",
    },
    "educacion": {
        "titular": ["{tema_titulo},", "aprende a tu ritmo."],
        "secciones": [
            ("Qué aprenderás", "Con {tema} avanzas por contenidos claros, ordenados de lo básico a lo avanzado."),
            ("Cómo se aprende", "Practicas con ejercicios, ejemplos y seguimiento de tu progreso."),
            ("Para quién es", "Pensado para {publico} que quiere aprender con acompañamiento."),
        ],
        "accion": "Empezar a aprender",
    },
    "general": {
        "titular": ["{tema_titulo},", "a tu medida."],
        "secciones": [
            ("Qué ofrecemos", "Ofrecemos {tema} con una respuesta concreta a lo que necesitas."),
            ("Cómo trabajamos", "Seguimos un proceso sencillo, con pasos visibles de principio a fin."),
            ("Por qué elegirnos", "Cuidamos cada detalle de {tema} y mantenemos una atención cercana."),
        ],
        "accion": "Conocer más",
    },
}

CLAVES_TEMA = {
    "fotografia": ["fotograf", "retrato", "sesion de fotos", "sesiones de fotos", "boda", "photo"],
    "educacion": ["curso", "academia", "escuela", "clases", "aprender", "educacion", "idiomas", "taller"],
}


def _plegar(texto: str) -> str:
    return unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode("ascii").lower()


def tema_de_contenido(tema: str, idea: str) -> str:
    plegado = _plegar(idea)
    for nombre, claves in CLAVES_TEMA.items():
        if any(clave in plegado for clave in claves):
            return nombre
    return tema if tema in TEXTOS else "general"


def extraer_asunto(idea: str, marca: str = "") -> str:
    texto = " ".join((idea or "").split()).rstrip(".!?")
    texto = re.sub(
        r"^(?:(?:quiero|necesito|me gustar[ií]a|quisiera|deseo)\s+)?(?:(?:crear|hacer|dise[nñ]ar|tener|armar)\s+)?"
        r"(?:(?:una?|el|la)\s+)?(?:p[aá]gina(?:\s+web)?|sitio(?:\s+web)?|landing(?:\s+page)?|web|portafolio)?\s*"
        r"(?:para\s+presentar|para|de|sobre)?\s*",
        "",
        texto,
        flags=re.IGNORECASE,
    )
    texto = re.sub(r"^(?:una?|el|la|los|las)\s+", "", texto, flags=re.IGNORECASE)
    if marca:
        texto = re.sub(r"\s*,?\s*(?:llamad[oa]|que se llama|de nombre)\s+[«\"']?" + re.escape(marca) + r"[»\"']?", "", texto, flags=re.IGNORECASE)
    texto = re.sub(r"\s+(?:llamad[oa]|que se llama)\s+[«\"']?[^,.«»\"']+[»\"']?", "", texto, flags=re.IGNORECASE)
    texto = re.split(r"\s+(?:con|para que|donde|que)\s+(?:letras|un tono|tono|estilo|colores|logo)\b", texto, maxsplit=1, flags=re.IGNORECASE)[0]
    texto = texto.split(",")[0].split(";")[0].strip(" .")
    if len(texto) > 70:
        texto = texto[:70].rsplit(" ", 1)[0]
    return texto or "tu proyecto"


def _titulo(texto: str) -> str:
    return texto[:1].upper() + texto[1:] if texto else texto


def redactar_local(idea: str, publico: str, tema: str, marca: str) -> Dict[str, Any]:
    clave = tema_de_contenido(tema, idea)
    base = TEXTOS[clave]
    asunto = extraer_asunto(idea, marca)
    valores = {
        "tema": asunto.lower() if not asunto[:2].isupper() else asunto,
        "tema_titulo": _titulo(asunto),
        "publico": (publico or "quienes lo visitan").strip().rstrip("."),
        "marca": marca,
    }
    return {
        "titular": [linea.format(**valores) for linea in base["titular"]],
        "secciones": [{"titulo": titulo, "texto": texto.format(**valores)} for titulo, texto in base["secciones"]],
        "accion": base["accion"],
        "asunto": asunto,
        "origen": "redacción local a partir de la idea",
    }


def _configuracion_ia() -> Optional[Dict[str, str]]:
    try:
        from portal_config import load_saved_config
    except Exception:
        return None
    try:
        return load_saved_config()
    except Exception:
        return None


def _peticion(url: str, cabeceras: Dict[str, str], cuerpo: Dict[str, Any]) -> Dict[str, Any]:
    datos = json.dumps(cuerpo).encode("utf-8")
    solicitud = urllib.request.Request(url, data=datos, headers={"Content-Type": "application/json", **cabeceras}, method="POST")
    with urllib.request.urlopen(solicitud, timeout=45) as respuesta:
        return json.loads(respuesta.read().decode("utf-8"))


def _preguntar_ia(config: Dict[str, str], instruccion: str) -> str:
    proveedor = config.get("provider_id", "")
    clave = config.get("api_key", "")
    if proveedor in PUNTOS_IA:
        url, modelo = PUNTOS_IA[proveedor]
        respuesta = _peticion(
            url,
            {"Authorization": f"Bearer {clave}"},
            {
                "model": modelo,
                "messages": [
                    {"role": "system", "content": "Eres un redactor de páginas web. Respondes solo con JSON válido."},
                    {"role": "user", "content": instruccion},
                ],
                "temperature": 0.7,
            },
        )
        return respuesta["choices"][0]["message"]["content"]
    if proveedor == "gemini":
        respuesta = _peticion(
            f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={clave}",
            {},
            {"contents": [{"parts": [{"text": instruccion}]}], "generationConfig": {"responseMimeType": "application/json"}},
        )
        return respuesta["candidates"][0]["content"]["parts"][0]["text"]
    if proveedor == "claude":
        respuesta = _peticion(
            "https://api.anthropic.com/v1/messages",
            {"x-api-key": clave, "anthropic-version": "2023-06-01"},
            {"model": "claude-3-5-haiku-latest", "max_tokens": 1200, "messages": [{"role": "user", "content": instruccion}]},
        )
        return "".join(parte.get("text", "") for parte in respuesta.get("content", []))
    raise ValueError("La IA configurada no tiene conexión de redacción en el agente.")


def _json_de_texto(texto: str) -> Dict[str, Any]:
    texto = texto.strip()
    texto = re.sub(r"^```(?:json)?|```$", "", texto, flags=re.MULTILINE).strip()
    inicio, fin = texto.find("{"), texto.rfind("}")
    if inicio < 0 or fin <= inicio:
        raise ValueError("La respuesta no contiene JSON.")
    datos = json.loads(texto[inicio:fin + 1])
    if not isinstance(datos, dict):
        raise ValueError("La respuesta no es válida.")
    return datos


def _limpio(valor: Any, limite: int) -> str:
    texto = re.sub(r"<[^>]+>", "", str(valor or ""))
    return " ".join(texto.split())[:limite]


def redactar_con_ia(idea: str, publico: str, tono: str, marca: str) -> Optional[Dict[str, Any]]:
    config = _configuracion_ia()
    if not config:
        return None
    instruccion = (
        "Redacta en español el contenido de una página web.\n"
        f"Idea: {idea}\nMarca: {marca}\nPúblico: {publico or 'no indicado'}\nTono: {tono or 'no indicado'}\n\n"
        "Devuelve un JSON con estas claves:\n"
        '- "titular": lista de dos frases cortas, de hasta 6 palabras cada una, relacionadas con la idea.\n'
        '- "descripcion": una frase de hasta 180 caracteres que explique qué ofrece.\n'
        '- "secciones": lista de exactamente 3 objetos con "titulo" (hasta 4 palabras) y "texto" (hasta 200 caracteres), específicos de la idea.\n'
        '- "accion": texto del botón principal, de hasta 4 palabras.\n'
        "No uses nombres de marcas de terceros ni inventes cifras, premios o testimonios."
    )
    try:
        datos = _json_de_texto(_preguntar_ia(config, instruccion))
        titular = [_limpio(linea, 60) for linea in datos.get("titular", []) if _limpio(linea, 60)][:2]
        secciones = [
            {"titulo": _limpio(s.get("titulo"), 40), "texto": _limpio(s.get("texto"), 220)}
            for s in datos.get("secciones", []) if isinstance(s, dict)
        ]
        secciones = [s for s in secciones if s["titulo"] and s["texto"]][:3]
        accion = _limpio(datos.get("accion"), 30)
        if len(titular) < 1 or len(secciones) != 3 or not accion:
            return None
        return {
            "titular": titular,
            "secciones": secciones,
            "accion": accion,
            "descripcion": _limpio(datos.get("descripcion"), 200),
            "origen": f"redacción con {config.get('provider') or 'la IA configurada'}",
        }
    except (urllib.error.URLError, TimeoutError, KeyError, IndexError, ValueError, json.JSONDecodeError, OSError):
        return None


def redactar(idea: str, publico: str, tono: str, tema: str, marca: str) -> Dict[str, Any]:
    con_ia = redactar_con_ia(idea, publico, tono, marca)
    if con_ia:
        con_ia.setdefault("asunto", extraer_asunto(idea, marca))
        return con_ia
    return redactar_local(idea, publico, tema, marca)


def estado_ia() -> Dict[str, Any]:
    config = _configuracion_ia()
    if not config:
        return {"configurada": False, "proveedor": ""}
    return {"configurada": True, "proveedor": config.get("provider", "")}
