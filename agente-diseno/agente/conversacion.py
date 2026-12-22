"""Interpreta los mensajes y coordina las funciones del agente."""
from __future__ import annotations

import re
from typing import Any, Dict, List

from . import biblioteca, conocimiento, contacto, contenido, creacion, edicion, favoritos, opiniones, tendencias, vitrina
from .almacen import leer_json
from .rutas import CONOCIMIENTO

AYUDA = """Puedo ayudarte de estas formas:

- **Crear desde una idea:** escribe la idea, por ejemplo «Quiero una página para una panadería artesanal llamada Miga». Te muestro 5 páginas de la vitrina y una propuesta nueva.
- **Aprobar la propuesta:** escribe «aprueba la propuesta» para construir la página.
- **Ver la vitrina:** escribe «vitrina para una tienda de ropa».
- **Conocimiento:** escribe «técnicas», «metodologías» o «vuelve a aprender».
- **Metodologías nuevas:** escribe «aprueba la metodología <id>» o «rechaza la metodología <id>».
- **Tendencias:** escribe «tendencia: Nombre | descripción | https://fuente». Luego «aprueba la tendencia <id>» o «rechaza la tendencia <id>».
- **Fuentes de tendencias:** escribe «fuente: https://...» y «revisar fuentes».
- **Opiniones:** escribe «me gusta la propuesta <id>» o «no me gusta la propuesta <id>».
- **Variantes:** cada propuesta llega con dos alternativas de composición y paleta. Escribe «aprueba la propuesta <id>» con el identificador de la variante elegida.
- **Cambios después de construir:** escribe «cambia la página <nombre> | titular: Nuevo titular | descripción: Nuevo texto». También admite «acción», «paleta», «composición», «agregar sección: precios» y «quitar sección: galeria».
- **Versiones:** escribe «versiones de <nombre>» y «restaura la página <nombre> a v001».
- **Biblioteca:** escribe «biblioteca» o «busca en la biblioteca: video».
- **Favoritos:** escribe «favorito: <nombre>», «guardar estilo: <id de propuesta>» y «favoritos».
- **Mensajes de contacto:** escribe «mensajes».
- **Descarga:** cada página creada ofrece su prompt y un archivo ZIP con el código fuente.
- **Estado:** escribe «estado»."""


def _tarjeta_propuesta(p: Dict[str, Any]) -> str:
    tecnicas = ", ".join(t["nombre"] for t in p.get("tecnicas_detalle", []))
    return (
        f"**Propuesta nueva: {p['marca']}** (`{p['id']}`)\n\n"
        f"- Metodología: {p['metodologia_nombre']}\n"
        f"- Composición: {p['layout_nombre']}\n"
        f"- Paleta: {p['paleta_nombre']}\n"
        f"- Titular: {' '.join(p['titular'])}\n"
        f"- Técnicas: {tecnicas}\n\n"
        f"Escribe «aprueba la propuesta {p['id']}» para construirla. "
        f"[Ver el prompt de producción](/propuestas/{p['id']}.md)"
    )


def _tarjeta_vitrina(opciones: List[Dict[str, Any]]) -> str:
    if not opciones:
        return "No encontré páginas relacionadas en la vitrina."
    lineas = ["**5 opciones de la vitrina**", ""]
    for indice, opcion in enumerate(opciones, 1):
        marca = " — la más indicada" if opcion.get("best") else ""
        prompt = f" · [prompt]({opcion['prompt_url']})" if opcion.get("prompt_url") else ""
        motivo = opcion.get("reason", "")
        if opcion.get("desc") and opcion["desc"] in motivo:
            motivo = motivo.replace(opcion["desc"], "").strip()
        lineas.append(
            f"{indice}. [{opcion['name']}]({opcion['url']}) · {opcion['wave']} · {opcion['cat']}{marca}{prompt}  \n   {opcion['desc']} {motivo}".rstrip()
        )
    lineas.append("\n[Abrir la vitrina completa](/vitrina/index.html)")
    return "\n".join(lineas)


def estado() -> Dict[str, Any]:
    indice = leer_json(CONOCIMIENTO / "indice.json", {})
    return {
        "conocimiento": {clave: indice.get(clave) for clave in (
            "actualizado", "prompts_leidos", "prompts_por_coleccion", "prompts_por_estado",
            "paginas_construidas_leidas", "tecnicas", "metodologias_activas", "metodologias_propuestas",
        )},
        "tecnicas": indice.get("lista_tecnicas", []),
        "metodologias": indice.get("lista_metodologias", []),
        "metodologias_propuestas": conocimiento.cargar_metodologias(True) and [
            m for m in conocimiento.cargar_metodologias(True) if m.get("estado") == "pendiente"
        ],
        "vitrina": vitrina.resumen(),
        "tendencias": tendencias.listar(),
        "fuentes": tendencias.fuentes(),
        "opiniones": len(opiniones.listar()),
        "lista_opiniones": list(reversed(opiniones.listar()))[:30],
        "ia": contenido.estado_ia(),
        "propuestas": [
            {clave: p.get(clave) for clave in ("id", "marca", "idea", "estado", "slug", "layout_nombre", "metodologia_nombre", "creada")}
            for p in creacion.listar_propuestas()[:20]
        ],
        "paginas": creacion.listar_paginas(),
    }


def responder(mensaje: str) -> Dict[str, Any]:
    texto = (mensaje or "").strip()
    bajo = texto.lower()
    if not texto or bajo in ("ayuda", "help", "/ayuda"):
        return {"texto": AYUDA}

    if bajo in ("estado", "resumen"):
        datos = estado()
        c = datos["conocimiento"]
        pendientes = [t for t in datos["tendencias"] if t.get("estado") == "pendiente"]
        return {"texto": (
            f"He leído **{c.get('prompts_leidos')} prompts** y **{c.get('paginas_construidas_leidas')} páginas construidas**.\n\n"
            f"- Técnicas: {c.get('tecnicas')}\n"
            f"- Metodologías activas: {c.get('metodologias_activas')}\n"
            f"- Metodologías nuevas pendientes: {c.get('metodologias_propuestas')}\n"
            f"- Páginas en la vitrina: {datos['vitrina']['paginas']}\n"
            f"- Tendencias pendientes de aprobación: {len(pendientes)}\n"
            f"- Fuentes de tendencias: {len(datos['fuentes'])}\n"
            f"- Páginas creadas por el agente: {len(datos['paginas'])}\n"
            f"- Opiniones registradas: {datos['opiniones']}"
        )}

    if re.search(r"vuelve a aprender|actualiza (el )?conocimiento|aprende de (los|todos)", bajo):
        resumen = conocimiento.aprender()
        return {"texto": (
            f"Volví a leer **{resumen['prompts_leidos']} prompts** y **{resumen['paginas_construidas_leidas']} páginas**. "
            f"Tengo {resumen['tecnicas']} técnicas, {resumen['metodologias_activas']} metodologías activas y "
            f"{resumen['metodologias_propuestas']} metodologías nuevas propuestas."
        ), "actualizar": True}

    if bajo.startswith(("técnicas", "tecnicas", "lista de técnicas", "lista de tecnicas")):
        tecnicas = sorted(conocimiento.cargar_tecnicas(), key=lambda t: t.get("prompts", 0), reverse=True)
        lineas = ["**Técnicas aprendidas**", ""]
        for t in tecnicas:
            lineas.append(f"- [{t['nombre']}](/conocimiento/tecnicas/{t['id']}.md): {t['prompts']} prompts · {t['origen']}")
        return {"texto": "\n".join(lineas)}

    coincidencia = re.search(r"(aprueba|aprobar|rechaza|rechazar)\s+(?:la\s+)?metodolog[ií]a\s+([a-z0-9-]+)", bajo)
    if coincidencia:
        aprobar = coincidencia.group(1).startswith("aprob")
        resultado = conocimiento.decidir_metodologia(coincidencia.group(2), aprobar)
        if not resultado["ok"]:
            return {"texto": resultado["error"]}
        nombre = resultado["metodologia"]["nombre"]
        return {"texto": f"La metodología «{nombre}» quedó {'activa' if aprobar else 'rechazada'}.", "actualizar": True}

    if bajo.startswith(("metodologías", "metodologias")):
        lineas = ["**Metodologías**", ""]
        for m in conocimiento.cargar_metodologias(True):
            estado_m = m.get("estado", "activa")
            lineas.append(f"- **{m['nombre']}** (`{m['id']}`) · {estado_m} · {m.get('origen', '')}  \n  {m.get('descripcion', '')}")
        lineas.append("\nPara aceptar una metodología nueva escribe «aprueba la metodología <id>».")
        return {"texto": "\n".join(lineas)}

    coincidencia = re.search(r"(aprueba|aprobar|rechaza|rechazar)\s+(?:la\s+)?tendencia\s+([a-z0-9-]+)", bajo)
    if coincidencia:
        aprobar = coincidencia.group(1).startswith("aprob")
        resultado = tendencias.decidir(coincidencia.group(2), aprobar)
        if not resultado["ok"]:
            return {"texto": resultado["error"]}
        return {"texto": f"La tendencia «{resultado['tendencia']['nombre']}» quedó {'aprobada e incorporada al conocimiento' if aprobar else 'rechazada'}.", "actualizar": True}

    coincidencia = re.match(r"(?:agrega(?:r)?\s+)?tendencia\s*:\s*(.+)", texto, re.IGNORECASE | re.DOTALL)
    if coincidencia:
        partes = [parte.strip() for parte in coincidencia.group(1).split("|")]
        nombre = partes[0] if partes else ""
        resumen = partes[1] if len(partes) > 1 else ""
        fuente = next((parte for parte in partes[2:] if parte.startswith("http")), "")
        tipo = "metodologia" if any(parte.lower() in ("metodologia", "metodología") for parte in partes[2:]) else "tecnica"
        resultado = tendencias.agregar(nombre, resumen, fuente, tipo)
        if not resultado["ok"]:
            return {"texto": resultado["error"]}
        t = resultado["tendencia"]
        return {"texto": f"Registré la tendencia «{t['nombre']}» como pendiente (`{t['id']}`). Escribe «aprueba la tendencia {t['id']}» para incorporarla.", "actualizar": True}

    coincidencia = re.match(r"(?:agrega(?:r)?\s+)?fuente\s*:\s*(\S+)", texto, re.IGNORECASE)
    if coincidencia:
        resultado = tendencias.agregar_fuente(coincidencia.group(1))
        if not resultado["ok"]:
            return {"texto": resultado["error"]}
        return {"texto": f"Fuente registrada. Ahora tengo {len(resultado['fuentes'])} fuentes. Escribe «revisar fuentes» para leerlas.", "actualizar": True}

    if "revisar fuentes" in bajo or "revisa las fuentes" in bajo:
        resultado = tendencias.revisar_fuentes()
        if not resultado["fuentes"]:
            return {"texto": "Todavía no hay fuentes registradas. Agrega una con «fuente: https://...»."}
        nombres = "\n".join(f"- {t['nombre']} (`{t['id']}`)" for t in resultado["nuevas"]) or "- Ninguna novedad."
        errores = "\n".join(f"- {e['url']}: {e['error']}" for e in resultado["errores"])
        return {"texto": f"Revisé {resultado['fuentes']} fuentes.\n\nTendencias nuevas pendientes:\n{nombres}" + (f"\n\nProblemas:\n{errores}" if errores else ""), "actualizar": True}

    if bajo.startswith(("tendencias", "lista de tendencias")):
        lista = tendencias.listar()
        if not lista:
            return {"texto": "No hay tendencias registradas. Agrega una con «tendencia: Nombre | descripción | https://fuente»."}
        return {"texto": "**Tendencias**\n\n" + "\n".join(f"- {t['nombre']} (`{t['id']}`) · {t['estado']}" for t in lista)}

    coincidencia = re.search(r"(no me gusta|me gusta)\s+(?:la\s+)?(?:propuesta|p[aá]gina)?\s*([A-Za-z0-9-]+)?", bajo)
    if coincidencia and ("propuesta" in bajo or "página" in bajo or "pagina" in bajo or coincidencia.group(2)):
        valor = "no gusta" if coincidencia.group(1).startswith("no") else "gusta"
        referencia = coincidencia.group(2) or ""
        if not referencia.startswith("p-"):
            propuestas = creacion.listar_propuestas()
            referencia = propuestas[0]["id"] if propuestas else ""
        resultado = opiniones.registrar(referencia, valor, texto)
        if not resultado["ok"]:
            return {"texto": resultado["error"]}
        return {"texto": f"Guardé tu opinión sobre `{referencia}`. La tendré en cuenta en las próximas propuestas.", "actualizar": True}

    coincidencia = re.match(r"cambia(?:r)?\s+(?:la\s+)?p[aá]gina\s+([a-z0-9-]+)\s*\|\s*(.+)", texto, re.IGNORECASE | re.DOTALL)
    if coincidencia:
        cambios: Dict[str, Any] = {}
        nombres = {
            "titular": "titular", "descripcion": "descripcion", "descripción": "descripcion",
            "accion": "accion", "acción": "accion", "nombre": "marca", "marca": "marca",
            "paleta": "paleta", "composicion": "layout", "composición": "layout",
            "fondo": "color_fondo", "acento": "color_acento", "texto": "color_texto",
            "tipografia": "fuente", "tipografía": "fuente",
            "agregar seccion": "agregar_seccion", "agregar sección": "agregar_seccion",
            "quitar seccion": "quitar_seccion", "quitar sección": "quitar_seccion",
        }
        for parte in coincidencia.group(2).split("|"):
            if ":" not in parte:
                continue
            clave, valor = parte.split(":", 1)
            campo = nombres.get(clave.strip().lower())
            if campo:
                cambios[campo] = valor.strip()
        resultado = edicion.modificar(coincidencia.group(1).lower(), cambios)
        if not resultado["ok"]:
            return {"texto": resultado["error"]}
        return {
            "texto": f"Actualicé **{resultado['slug']}**: {', '.join(resultado['cambios'])}. Guardé la versión {resultado['version']}.\n\n[Abrir la página]({resultado['url']})",
            "pagina": resultado,
            "actualizar": True,
        }

    coincidencia = re.match(r"versiones\s+de\s+(?:la\s+p[aá]gina\s+)?([a-z0-9-]+)", bajo)
    if coincidencia:
        lista = edicion.versiones(coincidencia.group(1))
        if not lista:
            return {"texto": "Esa página todavía no tiene versiones guardadas."}
        return {"texto": "**Versiones**\n\n" + "\n".join(f"- [{v.get('version')}]({v['url']}): {v.get('motivo', '')}" for v in lista)}

    coincidencia = re.match(r"restaura(?:r)?\s+(?:la\s+)?p[aá]gina\s+([a-z0-9-]+)\s+(?:a\s+)?(v\d{3})", bajo)
    if coincidencia:
        resultado = edicion.restaurar(coincidencia.group(1), coincidencia.group(2))
        if not resultado["ok"]:
            return {"texto": resultado["error"]}
        return {"texto": f"Restauré **{resultado['slug']}** desde {coincidencia.group(2)}. [Abrir la página]({resultado['url']})", "actualizar": True}

    if bajo.startswith(("biblioteca", "busca en la biblioteca", "buscar en la biblioteca")):
        consulta = re.sub(r"^(?:busca(?:r)? en la biblioteca|biblioteca)\s*:?\s*", "", texto, flags=re.IGNORECASE).strip()
        datos = biblioteca.buscar(consulta)
        conteo = ", ".join(f"{biblioteca.TIPOS[t]}: {n}" for t, n in datos["conteo"].items())
        lineas = [f"**Biblioteca** ({conteo})", ""]
        for e in datos["elementos"][:15]:
            enlace = e.get("url") or e.get("prompt_url") or ""
            lineas.append(f"- [{e['nombre']}]({enlace}) · {e['tipo_nombre']} · {e.get('formato', '')}")
        return {"texto": "\n".join(lineas)}

    coincidencia = re.match(r"(?:agrega(?:r)?\s+(?:a\s+)?)?favorito\s*:\s*([A-Za-z0-9-]+)", texto, re.IGNORECASE)
    if coincidencia:
        resultado = favoritos.marcar_pagina(coincidencia.group(1))
        return {"texto": "Guardé la página en favoritos." if resultado["ok"] else resultado["error"], "actualizar": True}

    coincidencia = re.match(r"guardar\s+estilo\s*:\s*([A-Za-z0-9-]+)(?:\s*\|\s*(.+))?", texto, re.IGNORECASE)
    if coincidencia:
        resultado = favoritos.guardar_estilo(coincidencia.group(1), coincidencia.group(2) or "")
        if not resultado["ok"]:
            return {"texto": resultado["error"]}
        return {"texto": f"Guardé el estilo «{resultado['estilo']['nombre']}» (`{resultado['estilo']['id']}`). Puedes elegirlo al crear una propuesta.", "actualizar": True}

    if bajo in ("favoritos", "ver favoritos", "estilos"):
        datos = favoritos.listar()
        paginas = "\n".join(f"- [{p['nombre']}]({p['url']})" for p in datos["paginas"]) or "- Ninguna página."
        estilos = "\n".join(f"- {e['nombre']} (`{e['id']}`): {e.get('layout_nombre')} · {e.get('paleta_nombre')}" for e in datos["estilos"]) or "- Ningún estilo."
        return {"texto": f"**Páginas favoritas**\n\n{paginas}\n\n**Estilos guardados**\n\n{estilos}"}

    if bajo in ("mensajes", "mensajes de contacto", "ver mensajes"):
        mensajes = contacto.listar()
        if not mensajes:
            return {"texto": "Todavía no hay mensajes de contacto."}
        return {"texto": "**Mensajes de contacto**\n\n" + "\n".join(
            f"- {m['fecha'][:16].replace('T', ' ')} · {m['pagina']} · {m['nombre'] or 'sin nombre'} · {m['correo']}: {m['mensaje'][:160]}"
            for m in mensajes[:30]
        )}

    coincidencia = re.search(r"(aprueba|aprobar|construye|construir)\s+(?:la\s+)?(?:propuesta|p[aá]gina)\s*(p-[a-z0-9-]+)?", bajo)
    if coincidencia:
        identificador = coincidencia.group(2) or creacion.ultima_pendiente()
        if not identificador:
            return {"texto": "No hay una propuesta pendiente. Escribe primero una idea."}
        resultado = creacion.construir(identificador)
        if not resultado["ok"]:
            return {"texto": resultado["error"]}
        return {
            "texto": f"Construí la página **{resultado['slug']}**.\n\n[Abrir la página]({resultado['url']})" + (f" · [Prompt]({resultado['prompt_url']})" if resultado.get("prompt_url") else "") + f" · [Descargar código fuente](/api/pagina/descargar?slug={resultado['slug']})",
            "pagina": resultado,
            "actualizar": True,
        }

    coincidencia = re.match(r"(?:ver\s+)?vitrina(?:\s+(?:para|de|con))?\s*:?\s*(.*)", texto, re.IGNORECASE | re.DOTALL)
    if coincidencia:
        idea = coincidencia.group(1).strip()
        if len(idea) < 3:
            resumen = vitrina.resumen()
            return {"texto": f"La vitrina tiene **{resumen['paginas']} páginas**. [Abrir la vitrina]({resumen['url']})\n\nEscribe «vitrina para ...» y te propongo 5 opciones."}
        resultado = vitrina.proponer(idea)
        if not resultado.get("ok"):
            return {"texto": resultado.get("error", "No pude consultar la vitrina.")}
        return {"texto": _tarjeta_vitrina(resultado["picks"]), "vitrina": resultado["picks"]}

    publico = ""
    tono = ""
    idea = texto
    encontrado = re.search(r"p[uú]blico\s*:\s*([^.;\n]+)", texto, re.IGNORECASE)
    if encontrado:
        publico = encontrado.group(1).strip()
    encontrado = re.search(r"tono\s*:\s*([^.;\n]+)", texto, re.IGNORECASE)
    if encontrado:
        tono = encontrado.group(1).strip()
    resultado = creacion.proponer(idea, publico, tono)
    if not resultado["ok"]:
        return {"texto": resultado["error"] + "\n\nEscribe «ayuda» para ver lo que puedo hacer."}
    propuesta = resultado["propuesta"]
    return {
        "texto": _tarjeta_vitrina(propuesta["vitrina"]) + "\n\n---\n\n" + _tarjeta_propuesta(propuesta),
        "propuesta": propuesta,
        "variantes": resultado.get("variantes", []),
        "vitrina": propuesta["vitrina"],
        "actualizar": True,
    }
