"""Aprende técnicas y metodologías a partir de los prompts y de las páginas construidas."""
from __future__ import annotations

import json
import re
import sqlite3
from collections import Counter, defaultdict
from datetime import datetime, timezone
from itertools import combinations
from pathlib import Path
from typing import Any, Dict, Iterable, List, Set

from .almacen import escribir_json, escribir_texto, leer_json
from .rutas import (
    BASE_DATOS,
    CONOCIMIENTO,
    METODOLOGIAS,
    OPINIONES,
    PROMPTS,
    PAGINAS,
    PROYECTOS,
    TECNICAS,
    TENDENCIAS,
    preparar_carpetas,
)

# Cada técnica se reconoce por expresiones del texto del prompt, por etiquetas
# de la base de datos o por rasgos del HTML ya construido.
TECNICAS_BASE: List[Dict[str, Any]] = [
    {
        "id": "narracion-por-scroll",
        "nombre": "Narración por desplazamiento",
        "familia": "movimiento",
        "descripcion": "La página cuenta una historia en escenas que cambian mientras la persona baja.",
        "cuando": "Cuando el producto, el proceso o el origen se entiende mejor por etapas.",
        "como": "Divide el relato en escenas con un título corto por escena. Mantén un elemento visual que avance con cada escena y deja espacio para leer antes del siguiente cambio.",
        "patrones": [r"scroll[- ](?:driven|animation|animated|trigger|story|sequence)", r"while scrolling", r"on scroll", r"scroll progress", r"layer[- ]scroll"],
        "etiquetas": [],
        "html": [r"scroll-story", r"data-scene"],
        "layouts": ["capitulos"],
    },
    {
        "id": "escena-fija",
        "nombre": "Escena fija",
        "familia": "composicion",
        "descripcion": "Una escena permanece fija en pantalla mientras el contenido que la acompaña sigue avanzando.",
        "cuando": "Cuando una imagen o un objeto debe seguir presente durante varias explicaciones.",
        "como": "Usa un contenedor alto y un bloque con position sticky. Cambia el texto o los detalles alrededor del bloque fijo.",
        "patrones": [r"\bsticky\b", r"position:\s*sticky"],
        "etiquetas": [],
        "html": [r"position:\s*sticky"],
        "layouts": ["capitulos"],
    },
    {
        "id": "video-ligado-al-scroll",
        "nombre": "Video ligado al desplazamiento",
        "familia": "movimiento",
        "descripcion": "El avance de un video o de una secuencia de fotogramas depende de la posición del desplazamiento.",
        "cuando": "Cuando el movimiento de un objeto es el centro de la experiencia.",
        "como": "Relaciona el progreso del desplazamiento con el tiempo del video local. Ofrece una imagen fija si el navegador reduce el movimiento.",
        "patrones": [r"scroll[- ]scrub", r"scrubb", r"video scrub", r"frame sequence", r"canvas video"],
        "etiquetas": ["Scroll-Scrubbing"],
        "html": [r"currentTime"],
        "layouts": ["capitulos", "cinematico"],
    },
    {
        "id": "parallax",
        "nombre": "Parallax por capas",
        "familia": "movimiento",
        "descripcion": "Las capas del fondo y del primer plano se mueven a velocidades distintas.",
        "cuando": "Para dar profundidad a paisajes, portadas y escenas con varios planos.",
        "como": "Separa fondo, plano medio y primer plano. Mueve cada capa una distancia distinta y limita el efecto en pantallas pequeñas.",
        "patrones": [r"parallax"],
        "etiquetas": [],
        "html": [r"parallax"],
        "layouts": ["cinematico", "editorial"],
    },
    {
        "id": "revelado-escalonado",
        "nombre": "Revelado escalonado",
        "familia": "movimiento",
        "descripcion": "Los elementos aparecen uno detrás de otro, con una pausa breve entre ellos.",
        "cuando": "Para presentar titulares, tarjetas y listas sin que todo aparezca a la vez.",
        "como": "Aplica una transición de opacidad y desplazamiento, y aumenta el retraso de cada elemento siguiente.",
        "patrones": [r"stagger", r"animation-delay", r"delay:\s*0\."],
        "etiquetas": ["Stagger Reveal"],
        "html": [r"animation-delay", r"transition-delay"],
        "layouts": ["bento", "editorial", "galeria", "tablero"],
    },
    {
        "id": "microinteracciones",
        "nombre": "Microinteracciones al pasar el cursor",
        "familia": "interaccion",
        "descripcion": "Botones, tarjetas y enlaces responden con cambios pequeños de escala, color o posición.",
        "cuando": "En cualquier página, para que los elementos accionables se sientan vivos.",
        "como": "Define estados hover y focus visibles. Usa transiciones cortas y conserva el mismo estado para el teclado.",
        "patrones": [r"hover", r"micro[- ]interaction"],
        "etiquetas": ["Hover Micro-interactions"],
        "html": [r":hover"],
        "layouts": ["bento", "editorial", "galeria", "tablero", "dividida", "cinematico", "capitulos"],
    },
    {
        "id": "seguimiento-del-cursor",
        "nombre": "Seguimiento del cursor",
        "familia": "interaccion",
        "descripcion": "Un elemento visual, una luz o una inclinación sigue la posición del puntero.",
        "cuando": "En portadas interactivas donde el visitante explora la escena.",
        "como": "Escucha el movimiento del puntero y traslada el efecto con suavidad. Desactívalo en dispositivos táctiles.",
        "patrones": [r"cursor[- ]track", r"follow(?:s|ing)? the (?:cursor|mouse)", r"mouse[- ](?:move|position|tracking)", r"mousemove"],
        "etiquetas": ["Cursor-Tracking"],
        "html": [r"mousemove", r"pointermove"],
        "layouts": ["cinematico", "tablero"],
    },
    {
        "id": "texto-escrito",
        "nombre": "Texto que se escribe",
        "familia": "movimiento",
        "descripcion": "Una frase aparece letra por letra, como si se estuviera escribiendo.",
        "cuando": "Para mensajes breves, conversaciones o titulares que cambian.",
        "como": "Muestra los caracteres con un intervalo corto. Deja el texto completo disponible para lectores de pantalla.",
        "patrones": [r"typewriter", r"typing effect", r"types? out"],
        "etiquetas": ["Typewriter"],
        "html": [r"typewriter"],
        "layouts": ["tablero", "editorial"],
    },
    {
        "id": "movimiento-3d",
        "nombre": "Movimiento tridimensional",
        "familia": "movimiento",
        "descripcion": "Objetos o tarjetas usan perspectiva, rotación o una escena tridimensional.",
        "cuando": "Para productos físicos, experiencias espaciales y portadas con volumen.",
        "como": "Usa perspectiva CSS para objetos simples. Reserva escenas 3D complejas para cuando el objeto sea el protagonista.",
        "patrones": [r"\bwebgl\b", r"three\.js", r"\b3d\b", r"perspective", r"rotate[xy]"],
        "etiquetas": ["3D / WebGL Motion", "3D Interactive"],
        "html": [r"perspective", r"rotate[XY]", r"<canvas"],
        "layouts": ["cinematico", "galeria"],
    },
    {
        "id": "cristal",
        "nombre": "Superficies de cristal",
        "familia": "estilo",
        "descripcion": "Paneles translúcidos dejan ver el fondo difuminado detrás de ellos.",
        "cuando": "Sobre fotografías, degradados o escenas con color, para colocar texto y controles.",
        "como": "Usa un fondo semitransparente, backdrop-filter y un borde claro fino. Comprueba el contraste del texto.",
        "patrones": [r"backdrop-filter", r"glassmorphism", r"liquid glass", r"frosted"],
        "etiquetas": ["Liquid Glass"],
        "html": [r"backdrop-filter"],
        "layouts": ["cinematico", "tablero", "bento"],
    },
    {
        "id": "tipografia-editorial",
        "nombre": "Tipografía editorial",
        "familia": "tipografia",
        "descripcion": "Titulares con serifas y tamaños grandes organizan la página como una revista.",
        "cuando": "Para marcas de autor, cultura, gastronomía, moda y relatos.",
        "como": "Combina un titular serif grande con texto de lectura en sans serif. Deja márgenes amplios y una jerarquía clara.",
        "patrones": [r"editorial serif", r"playfair", r"serif"],
        "etiquetas": ["Editorial", "Modern Editorial"],
        "html": [r"Playfair", r"Marcellus", r"font-family:\s*[^;]*serif"],
        "layouts": ["editorial", "capitulos", "galeria"],
    },
    {
        "id": "lujo-oscuro",
        "nombre": "Lujo oscuro",
        "familia": "estilo",
        "descripcion": "Fondos muy oscuros, acentos contenidos y mucho espacio alrededor de pocos elementos.",
        "cuando": "Para productos premium, cine, moda nocturna y tecnología de alta gama.",
        "como": "Usa un fondo casi negro, texto claro y un solo acento. Evita llenar la pantalla de adornos.",
        "patrones": [r"dark luxury", r"luxury", r"near[- ]black", r"background:\s*#0[0-9a-f]{5}"],
        "etiquetas": ["Dark Luxury"],
        "html": [],
        "layouts": ["cinematico", "editorial"],
    },
    {
        "id": "luz-limpia",
        "nombre": "Luz limpia",
        "familia": "estilo",
        "descripcion": "Fondos claros, contraste suave y componentes ordenados.",
        "cuando": "Para servicios, productos cotidianos y páginas que deben transmitir claridad.",
        "como": "Parte de un fondo claro, usa texto oscuro y reserva el color fuerte para acciones y detalles.",
        "patrones": [r"clean light", r"light background", r"off[- ]white"],
        "etiquetas": ["Clean Light"],
        "html": [],
        "layouts": ["bento", "tablero", "dividida"],
    },
    {
        "id": "minimalismo",
        "nombre": "Minimalismo",
        "familia": "estilo",
        "descripcion": "Pocos elementos, tipografía precisa y espacio vacío como parte del diseño.",
        "cuando": "Cuando el mensaje debe llegar sin distracciones.",
        "como": "Reduce la paleta, elimina decoración que no aporte y alinea todo a una cuadrícula sencilla.",
        "patrones": [r"minimalis", r"\bminimal\b"],
        "etiquetas": ["Minimalist"],
        "html": [],
        "layouts": ["editorial", "dividida"],
    },
    {
        "id": "futurista",
        "nombre": "Lenguaje futurista",
        "familia": "estilo",
        "descripcion": "Degradados luminosos, datos, retículas y detalles técnicos asociados a inteligencia artificial.",
        "cuando": "Para software, automatización, datos y productos tecnológicos.",
        "como": "Combina una interfaz oscura o clara con acentos luminosos, etiquetas pequeñas y paneles de datos.",
        "patrones": [r"futuristic", r"\bAI[- ](?:powered|assistant|agent|interface|dashboard|platform|startup|tool)", r"\bneon\b", r"holograph"],
        "etiquetas": ["Futuristic / AI"],
        "html": [],
        "layouts": ["tablero", "bento"],
    },
    {
        "id": "reticula-bento",
        "nombre": "Retícula bento",
        "familia": "composicion",
        "descripcion": "Tarjetas de distintos tamaños forman una cuadrícula que resume funciones o contenidos.",
        "cuando": "Para mostrar varias ventajas, servicios o características de un vistazo.",
        "como": "Define una cuadrícula con tarjetas de uno o dos módulos. Da más espacio a la idea principal.",
        "patrones": [r"\bbento\b"],
        "etiquetas": [],
        "componentes": ["Bento / Feature Grid"],
        "html": [r"bento"],
        "layouts": ["bento"],
    },
    {
        "id": "tablero-protagonista",
        "nombre": "Tablero como protagonista",
        "familia": "composicion",
        "descripcion": "Una vista de panel, métricas o aplicación muestra el producto en funcionamiento.",
        "cuando": "Para software, plataformas y herramientas cuyo valor se ve en su interfaz.",
        "como": "Coloca una maqueta de la interfaz cerca del titular, con datos de ejemplo claros y pocos indicadores.",
        "patrones": [r"dashboard", r"\bmetrics\b"],
        "etiquetas": [],
        "componentes": ["Dashboard / Metrics"],
        "html": [],
        "layouts": ["tablero"],
    },
    {
        "id": "carrusel",
        "nombre": "Carrusel",
        "familia": "composicion",
        "descripcion": "Una fila de piezas se recorre de lado para mostrar más contenido en el mismo espacio.",
        "cuando": "Para colecciones, testimonios, productos o trabajos.",
        "como": "Permite avanzar con botones y con desplazamiento horizontal. Indica la posición actual.",
        "patrones": [r"carousel", r"\bslider\b", r"swiper"],
        "etiquetas": [],
        "componentes": ["Carousel / Slider"],
        "html": [r"carousel"],
        "layouts": ["galeria"],
    },
    {
        "id": "portada-completa",
        "nombre": "Portada a pantalla completa",
        "familia": "composicion",
        "descripcion": "La primera escena ocupa toda la altura visible y concentra el mensaje principal.",
        "cuando": "Para abrir con una impresión fuerte antes de las secciones siguientes.",
        "como": "Usa min-height de 100svh, coloca navegación, titular y acción dentro de esa primera pantalla.",
        "patrones": [r"100vh", r"100svh", r"full[- ]viewport", r"full[- ]screen", r"h-screen"],
        "etiquetas": [],
        "componentes": ["Hero"],
        "html": [r"100svh", r"100vh"],
        "layouts": ["cinematico", "dividida", "editorial", "tablero", "bento", "galeria", "capitulos"],
    },
    {
        "id": "marquesina",
        "nombre": "Marquesina continua",
        "familia": "movimiento",
        "descripcion": "Una banda de palabras, nombres o imágenes se desplaza de forma continua.",
        "cuando": "Para listas de servicios, aliados, ingredientes o mensajes repetidos.",
        "como": "Duplica el contenido de la banda y anima su traslación en bucle. Detén la animación si se pide menos movimiento.",
        "patrones": [r"marquee"],
        "etiquetas": [],
        "html": [r"marquee"],
        "layouts": ["editorial", "galeria", "bento"],
    },
    {
        "id": "desplazamiento-horizontal",
        "nombre": "Desplazamiento horizontal",
        "familia": "movimiento",
        "descripcion": "El contenido avanza de lado, a veces mientras la página baja.",
        "cuando": "Para recorridos, galerías y secuencias que se leen como una tira.",
        "como": "En móvil permite deslizar la fila. En escritorio puede convertir el desplazamiento vertical en avance lateral.",
        "patrones": [r"horizontal(?:ly)? scroll", r"scroll(?:s|ing)? horizontal", r"overflow-x"],
        "etiquetas": [],
        "html": [r"overflow-x:\s*(?:auto|scroll)"],
        "layouts": ["galeria"],
    },
    {
        "id": "pantalla-dividida",
        "nombre": "Pantalla dividida",
        "familia": "composicion",
        "descripcion": "La portada separa el mensaje y la imagen en dos mitades.",
        "cuando": "Cuando el texto y una pieza visual tienen la misma importancia.",
        "como": "Usa dos columnas en escritorio y apílalas en móvil, con el mensaje antes de la imagen.",
        "patrones": [r"split[- ]screen", r"two[- ]column", r"left (?:half|column).{0,80}right (?:half|column)"],
        "etiquetas": [],
        "html": [],
        "layouts": ["dividida"],
    },
    {
        "id": "revelado-con-mascara",
        "nombre": "Revelado con máscara",
        "familia": "movimiento",
        "descripcion": "Texto o imágenes aparecen desde detrás de un recorte.",
        "cuando": "Para entradas de titulares e imágenes con un gesto preciso.",
        "como": "Encierra el elemento en un contenedor con overflow hidden o clip-path y anímalo desde fuera del recorte.",
        "patrones": [r"clip-path", r"mask-image", r"overflow:\s*hidden.{0,120}(?:reveal|translate)", r"text reveal"],
        "etiquetas": [],
        "html": [r"clip-path", r"mask-image"],
        "layouts": ["editorial", "cinematico"],
    },
    {
        "id": "textura-de-grano",
        "nombre": "Textura de grano",
        "familia": "estilo",
        "descripcion": "Una capa fina de ruido suaviza degradados y da carácter de película o papel.",
        "cuando": "Sobre fondos de color plano o degradados amplios.",
        "como": "Superpone un patrón SVG local de ruido con opacidad baja y sin bloquear los clics.",
        "patrones": [r"\bgrain\b", r"film noise", r"noise texture", r"feTurbulence"],
        "etiquetas": [],
        "html": [r"feTurbulence", r"grain"],
        "layouts": ["cinematico", "editorial"],
    },
    {
        "id": "capas-de-profundidad",
        "nombre": "Capas de profundidad",
        "familia": "composicion",
        "descripcion": "Elementos superpuestos con distinto orden crean planos delante y detrás del contenido.",
        "cuando": "Para portadas con objetos, recortes o imágenes que rodean el titular.",
        "como": "Asigna z-index a cada plano y comprueba que ningún elemento decorativo tape el texto ni los botones.",
        "patrones": [r"z-index", r"\blayered\b", r"foreground", r"overlapping"],
        "etiquetas": [],
        "html": [r"z-index"],
        "layouts": ["cinematico", "capitulos"],
    },
    {
        "id": "video-de-fondo",
        "nombre": "Video de fondo",
        "familia": "medios",
        "descripcion": "Un video local en bucle ocupa el fondo de una escena.",
        "cuando": "Cuando el ambiente o el movimiento real aporta más que una imagen fija.",
        "como": "Usa un archivo local, silenciado y en bucle, con una imagen de portada. Respeta la preferencia de movimiento reducido.",
        "patrones": [r"<video", r"background video", r"\.mp4", r"video background"],
        "etiquetas": [],
        "html": [r"<video"],
        "layouts": ["cinematico"],
    },
    {
        "id": "configurador",
        "nombre": "Configurador de producto",
        "familia": "interaccion",
        "descripcion": "La persona cambia opciones del producto y ve el resultado.",
        "cuando": "Para productos con variantes de color, modelo o composición.",
        "como": "Ofrece controles de opción y actualiza la vista del producto al elegir.",
        "patrones": [r"configurator", r"customize", r"choose (?:your )?(?:color|colour)"],
        "etiquetas": [],
        "componentes": ["3D / Product Configurator"],
        "html": [],
        "layouts": ["dividida", "galeria"],
    },
    {
        "id": "prueba-social",
        "nombre": "Prueba social",
        "familia": "contenido",
        "descripcion": "Testimonios, citas o valoraciones respaldan la propuesta.",
        "cuando": "Cuando la confianza influye en la decisión.",
        "como": "Usa citas breves con nombre y contexto ficticios o autorizados, cerca de la acción principal.",
        "patrones": [r"testimonial", r"\bquote\b"],
        "etiquetas": [],
        "componentes": ["Testimonials"],
        "html": [r"<blockquote"],
        "layouts": ["editorial", "bento", "tablero"],
    },
    {
        "id": "preguntas-desplegables",
        "nombre": "Preguntas desplegables",
        "familia": "contenido",
        "descripcion": "Las preguntas frecuentes se abren y se cierran para mantener la página ordenada.",
        "cuando": "Cuando hay dudas repetidas antes de comprar o registrarse.",
        "como": "Usa botones con aria-expanded y muestra la respuesta al activarlos.",
        "patrones": [r"accordion", r"\bfaq\b"],
        "etiquetas": [],
        "componentes": ["FAQ Accordion"],
        "html": [r"aria-expanded"],
        "layouts": ["bento", "tablero", "editorial"],
    },
    {
        "id": "planes-y-precios",
        "nombre": "Planes y precios",
        "familia": "contenido",
        "descripcion": "Los planes se comparan en tarjetas con precio y acción.",
        "cuando": "Para servicios por suscripción o paquetes.",
        "como": "Presenta pocos planes, destaca uno y repite la acción en cada tarjeta.",
        "patrones": [r"\bpricing\b", r"price card"],
        "etiquetas": [],
        "componentes": ["Pricing"],
        "html": [],
        "layouts": ["bento", "tablero"],
    },
    {
        "id": "tipografia-mascara-cinematografica",
        "nombre": "Tipografía gigante como máscara cinematográfica",
        "familia": "tipografia",
        "descripcion": "Letras enormes y condensadas dejan ver imágenes en blanco y negro. El recorrido cambia de frase con cortes diagonales, una franja vertical, interferencias en rojo y cian y un cierre con letras de grafiti. Se aprendió de la página Michael de 3i Baird Lab.",
        "cuando": "Cuando la marca necesita una presentación contundente, con una frase central y una secuencia que se descubre al desplazarse.",
        "como": "Usa una tipografía condensada a gran escala y rellena las letras con una imagen monocroma. Ordena frases cortas en escenas fijas que cambian con el desplazamiento. Entre escenas aplica una interferencia breve. Incluye una palabra vertical, un corte diagonal y un cierre con el nombre de la marca. Conserva el contraste del texto y una versión sin movimiento.",
        "patrones": [r"text(?:-| )mask", r"background-clip:\s*text", r"kinetic typograph", r"chromatic aberration", r"glitch"],
        "etiquetas": [],
        "html": [r"data-texto=", r"class=\"[^\"]*glitch", r"-webkit-background-clip:\s*text"],
        "layouts": ["tipografico"],
    },
]

METODOLOGIAS_BASE = [
    {
        "id": "de-la-idea-a-la-pagina",
        "nombre": "De la idea a la página",
        "descripcion": "Convierte una idea en una página local mediante decisiones ordenadas y revisables.",
        "pasos": [
            "Aclarar qué ofrece la idea, para quién es y qué acción debe lograr.",
            "Buscar en la vitrina páginas que ya resuelvan una necesidad parecida.",
            "Elegir una metodología y de tres a cinco técnicas respaldadas por la biblioteca.",
            "Definir estructura, paleta, tipografía, contenido y recursos locales.",
            "Presentar la propuesta y esperar aprobación.",
            "Construir la página, revisar escritorio y móvil, y registrar la opinión.",
        ],
        "tecnicas": ["portada-completa", "microinteracciones", "revelado-escalonado"],
    },
    {
        "id": "relato-por-escenas",
        "nombre": "Relato por escenas",
        "descripcion": "Organiza la página como una secuencia donde cada desplazamiento revela una etapa.",
        "pasos": [
            "Escribir la historia en tres o cuatro momentos.",
            "Asignar a cada momento una escena visual y un título breve.",
            "Mantener una escena fija o un objeto que evolucione entre momentos.",
            "Cerrar con la acción principal cuando termina el relato.",
        ],
        "tecnicas": ["narracion-por-scroll", "escena-fija", "capas-de-profundidad"],
    },
    {
        "id": "composicion-editorial",
        "nombre": "Composición editorial",
        "descripcion": "Trata la página como una pieza de revista, guiada por la tipografía y el ritmo de lectura.",
        "pasos": [
            "Elegir una frase principal con voz propia.",
            "Componer el titular con tipografía serif y escala grande.",
            "Alternar bloques de texto, imagen y citas con márgenes amplios.",
            "Usar revelados discretos para acompañar la lectura.",
        ],
        "tecnicas": ["tipografia-editorial", "revelado-con-mascara", "marquesina", "minimalismo"],
    },
    {
        "id": "producto-en-escena",
        "nombre": "Producto en escena",
        "descripcion": "Coloca el producto como centro visual y construye alrededor su presentación.",
        "pasos": [
            "Definir el objeto o servicio protagonista.",
            "Crear una portada donde el producto tenga presencia y profundidad.",
            "Mostrar variantes, detalles o beneficios en secciones posteriores.",
            "Terminar con una acción de compra, reserva o contacto.",
        ],
        "tecnicas": ["movimiento-3d", "capas-de-profundidad", "configurador", "lujo-oscuro"],
    },
    {
        "id": "interfaz-como-prueba",
        "nombre": "La interfaz como prueba",
        "descripcion": "Demuestra el valor de un software mostrando su interfaz junto a la promesa.",
        "pasos": [
            "Resumir el beneficio en un titular directo.",
            "Mostrar un tablero o una vista de la aplicación con datos de ejemplo.",
            "Ordenar las funciones en tarjetas.",
            "Añadir preguntas frecuentes y una acción para empezar.",
        ],
        "tecnicas": ["tablero-protagonista", "reticula-bento", "futurista", "luz-limpia", "preguntas-desplegables"],
    },
    {
        "id": "atmosfera-cinematografica",
        "nombre": "Atmósfera cinematográfica",
        "descripcion": "Construye una primera impresión envolvente con fondo, capas y movimiento lento.",
        "pasos": [
            "Elegir un ambiente visual que represente la idea.",
            "Ocupar la primera pantalla con ese ambiente.",
            "Superponer el mensaje con contraste suficiente.",
            "Añadir profundidad con capas, parallax o textura.",
        ],
        "tecnicas": ["portada-completa", "parallax", "textura-de-grano", "cristal", "video-de-fondo"],
    },
    {
        "id": "recorrido-de-coleccion",
        "nombre": "Recorrido de colección",
        "descripcion": "Presenta varias piezas como un recorrido que se explora de lado o en galería.",
        "pasos": [
            "Agrupar las piezas por tema.",
            "Dar a cada pieza imagen, nombre y una línea de descripción.",
            "Permitir recorrerlas en carrusel o desplazamiento horizontal.",
            "Enlazar cada pieza con su detalle o acción.",
        ],
        "tecnicas": ["carrusel", "desplazamiento-horizontal", "tipografia-editorial", "microinteracciones"],
    },
    {
        "id": "tipografia-cinematografica",
        "nombre": "Secuencia tipográfica cinematográfica",
        "descripcion": "Presenta la marca mediante frases enormes que funcionan como ventanas hacia imágenes, siguiendo el lenguaje visual de la página Michael.",
        "pasos": [
            "Elegir el nombre y las frases cortas que resumen la marca.",
            "Rellenar las letras grandes con imágenes en blanco y negro.",
            "Ordenar las frases como escenas que cambian al desplazarse, con interferencias entre ellas.",
            "Usar una palabra vertical, un corte diagonal y un cierre con grafiti.",
            "Aplicar el logo y los colores de la marca, y revisar la lectura en escritorio y móvil.",
        ],
        "tecnicas": ["tipografia-mascara-cinematografica", "revelado-con-mascara", "narracion-por-scroll", "escena-fija", "textura-de-grano"],
    },
]

LAYOUT_POR_METODOLOGIA = {
    "relato-por-escenas": "capitulos",
    "composicion-editorial": "editorial",
    "producto-en-escena": "cinematico",
    "interfaz-como-prueba": "tablero",
    "atmosfera-cinematografica": "cinematico",
    "recorrido-de-coleccion": "galeria",
    "de-la-idea-a-la-pagina": "dividida",
    "tipografia-cinematografica": "tipografico",
}


def _ahora() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _lista(valor: Any) -> List[str]:
    if not valor:
        return []
    if isinstance(valor, list):
        return [str(item) for item in valor]
    try:
        datos = json.loads(valor)
    except (TypeError, json.JSONDecodeError):
        return [str(valor)]
    if isinstance(datos, list):
        return [str(item) for item in datos]
    return [str(datos)]


def cargar_prompts() -> List[Dict[str, Any]]:
    filas: List[Dict[str, Any]] = []
    if BASE_DATOS.is_file():
        conexion = sqlite3.connect(f"file:{BASE_DATOS.as_posix()}?mode=ro", uri=True)
        conexion.row_factory = sqlite3.Row
        try:
            consulta = """
                select id, name, collection, category, source_file, description,
                       technologies_json, visual_components_json, colors_json,
                       typography_json, style_json, animations_json,
                       generation_status, preview_slug, resource_type, duplicate_of
                from prompts
            """
            for fila in conexion.execute(consulta):
                filas.append(dict(fila))
        finally:
            conexion.close()
    conocidos = {fila.get("source_file") for fila in filas}
    if PROMPTS.is_dir():
        for archivo in sorted(PROMPTS.rglob("*.md")):
            relativo = archivo.relative_to(PROMPTS).as_posix()
            if relativo in conocidos:
                continue
            filas.append({
                "id": relativo[:-3].replace("/", "__"),
                "name": archivo.stem,
                "collection": archivo.parent.name,
                "category": archivo.parent.name,
                "source_file": relativo,
                "description": "",
                "generation_status": "",
                "preview_slug": "",
                "resource_type": "",
                "duplicate_of": "",
            })
    for fila in filas:
        ruta = PROMPTS / (fila.get("source_file") or "")
        texto = ruta.read_text(encoding="utf-8", errors="ignore") if ruta.is_file() else ""
        # La ficha inicial contiene el nombre de la fuente y una descripción genérica.
        # Para reconocer técnicas se usa el contenido del prompt.
        marca = "## Copy Prompt"
        if marca in texto:
            texto = texto.split(marca, 1)[1]
        fila["texto"] = texto
    return filas


def cargar_paginas_construidas() -> List[Dict[str, str]]:
    paginas = []
    if not PROYECTOS.is_dir():
        return paginas
    for carpeta in sorted(PROYECTOS.iterdir()):
        indice = carpeta / "index.html"
        if not carpeta.is_dir() or not indice.is_file():
            continue
        if not carpeta.name.startswith(("prod-", "demo-")):
            continue
        tipo = ""
        meta = carpeta / "project.json"
        if meta.is_file():
            datos = leer_json(meta, {})
            tipo = str(datos.get("project_type") or "")
        paginas.append({
            "slug": carpeta.name,
            "tipo": tipo,
            "html": indice.read_text(encoding="utf-8", errors="ignore"),
        })
    if PAGINAS.is_dir():
        conocidos = {pagina["slug"] for pagina in paginas}
        for carpeta in sorted(PAGINAS.iterdir()):
            indice = carpeta / "index.html"
            nombre = f"agente-{carpeta.name}"
            if carpeta.is_dir() and indice.is_file() and nombre not in conocidos and f"prod-{carpeta.name}" not in conocidos:
                paginas.append({
                    "slug": nombre,
                    "tipo": "agente_diseno",
                    "html": indice.read_text(encoding="utf-8", errors="ignore"),
                })
    return paginas


def _coincide(patrones: Iterable[str], texto: str) -> bool:
    return any(re.search(patron, texto, re.IGNORECASE | re.DOTALL) for patron in patrones)


def detectar_en_prompt(tecnica: Dict[str, Any], prompt: Dict[str, Any]) -> bool:
    if tecnica["patrones"] and _coincide(tecnica["patrones"], prompt.get("texto", "")):
        return True
    estilos = set(_lista(prompt.get("style_json"))) | set(_lista(prompt.get("animations_json")))
    if estilos & set(tecnica.get("etiquetas", [])):
        return True
    componentes = set(_lista(prompt.get("visual_components_json")))
    if componentes & set(tecnica.get("componentes", [])):
        return True
    return False


def _pesos_opiniones() -> Dict[str, float]:
    opiniones = leer_json(OPINIONES / "opiniones.json", [])
    pesos: Dict[str, float] = defaultdict(float)
    for opinion in opiniones:
        valor = 1.0 if opinion.get("valor") == "gusta" else -1.0
        for tecnica in opinion.get("tecnicas", []):
            pesos[tecnica] += valor
    return dict(pesos)


def _tecnicas_de_tendencias() -> List[Dict[str, Any]]:
    aprobadas = []
    carpeta = TENDENCIAS / "aprobadas"
    if carpeta.is_dir():
        for archivo in sorted(carpeta.glob("*.json")):
            datos = leer_json(archivo, {})
            if datos.get("tipo") == "tecnica":
                aprobadas.append(datos)
    return aprobadas


def aprender() -> Dict[str, Any]:
    preparar_carpetas()
    prompts = cargar_prompts()
    paginas = cargar_paginas_construidas()
    pesos = _pesos_opiniones()

    tecnicas: List[Dict[str, Any]] = []
    por_prompt: Dict[str, Set[str]] = {}
    for definicion in TECNICAS_BASE:
        evidencias = []
        categorias: Counter = Counter()
        for prompt in prompts:
            if detectar_en_prompt(definicion, prompt):
                evidencias.append({
                    "id": prompt["id"],
                    "nombre": prompt.get("name") or prompt["id"],
                    "coleccion": prompt.get("collection") or "",
                    "pagina": prompt.get("preview_slug") or "",
                })
                categorias[prompt.get("category") or "Sin categoría"] += 1
                por_prompt.setdefault(prompt["id"], set()).add(definicion["id"])
        construidas = [
            pagina["slug"] for pagina in paginas
            if definicion["html"] and _coincide(definicion["html"], pagina["html"])
        ]
        tecnicas.append({
            "id": definicion["id"],
            "nombre": definicion["nombre"],
            "familia": definicion["familia"],
            "descripcion": definicion["descripcion"],
            "cuando": definicion["cuando"],
            "como": definicion["como"],
            "layouts": definicion["layouts"],
            "origen": "biblioteca",
            "prompts": len(evidencias),
            "paginas_construidas": len(construidas),
            "categorias": [nombre for nombre, _ in categorias.most_common(5)],
            "ejemplos": evidencias[:8],
            "ejemplos_construidos": construidas[:8],
            "preferencia": pesos.get(definicion["id"], 0.0),
        })

    for tendencia in _tecnicas_de_tendencias():
        identificador = tendencia["id"]
        if any(t["id"] == identificador for t in tecnicas):
            continue
        tecnicas.append({
            "id": identificador,
            "nombre": tendencia.get("nombre", identificador),
            "familia": "tendencia",
            "descripcion": tendencia.get("resumen", ""),
            "cuando": tendencia.get("cuando", "Cuando la tendencia aprobada encaje con la idea."),
            "como": tendencia.get("como", "Aplica el principio descrito en la tendencia, con una ejecución original."),
            "layouts": tendencia.get("layouts") or ["editorial"],
            "origen": "tendencia aprobada",
            "fuente": tendencia.get("fuente", ""),
            "prompts": 0,
            "paginas_construidas": 0,
            "categorias": tendencia.get("categorias", []),
            "ejemplos": [],
            "ejemplos_construidos": [],
            "preferencia": pesos.get(identificador, 0.0),
        })

    for tecnica in tecnicas:
        escribir_json(TECNICAS / f"{tecnica['id']}.json", tecnica)
        ejemplos = "\n".join(
            f"- {ejemplo['nombre']} (`{ejemplo['id']}`)" + (f", página `{ejemplo['pagina']}`" if ejemplo["pagina"] else "")
            for ejemplo in tecnica["ejemplos"]
        ) or "- Sin ejemplos en la biblioteca."
        construidos = ", ".join(f"`{slug}`" for slug in tecnica["ejemplos_construidos"]) or "ninguna registrada"
        escribir_texto(TECNICAS / f"{tecnica['id']}.md", f"""# {tecnica['nombre']}

{tecnica['descripcion']}

- Familia: {tecnica['familia']}
- Origen: {tecnica['origen']}
- Prompts donde aparece: {tecnica['prompts']}
- Páginas construidas donde aparece: {tecnica['paginas_construidas']}
- Categorías frecuentes: {', '.join(tecnica['categorias']) or 'varias'}

## Cuándo usarla

{tecnica['cuando']}

## Cómo aplicarla

{tecnica['como']}

## Ejemplos de la biblioteca

{ejemplos}

Páginas construidas de ejemplo: {construidos}.
""")

    metodologias = []
    conteo = {tecnica["id"]: tecnica["prompts"] for tecnica in tecnicas}
    nombres = {tecnica["id"]: tecnica["nombre"] for tecnica in tecnicas}
    for base in METODOLOGIAS_BASE:
        respaldo = [pid for pid, conjunto in por_prompt.items() if len(conjunto & set(base["tecnicas"])) >= 2]
        metodologia = {
            **base,
            "origen": "biblioteca",
            "estado": "activa",
            "layout": LAYOUT_POR_METODOLOGIA.get(base["id"], "dividida"),
            "prompts_de_respaldo": len(respaldo),
            "ejemplos": respaldo[:8],
            "frecuencia_tecnicas": {tid: conteo.get(tid, 0) for tid in base["tecnicas"]},
        }
        metodologias.append(metodologia)
        escribir_json(METODOLOGIAS / f"{base['id']}.json", metodologia)
        pasos = "\n".join(f"{indice}. {paso}" for indice, paso in enumerate(base["pasos"], 1))
        usadas = "\n".join(f"- {nombres.get(tid, tid)}: {conteo.get(tid, 0)} prompts" for tid in base["tecnicas"])
        escribir_texto(METODOLOGIAS / f"{base['id']}.md", f"""# {base['nombre']}

{base['descripcion']}

Prompts que combinan al menos dos de sus técnicas: {len(respaldo)}.

## Pasos

{pasos}

## Técnicas

{usadas}
""")

    propuestas = proponer_metodologias(por_prompt, nombres, conteo)
    aprobadas_dir = METODOLOGIAS / "aprobadas"
    if aprobadas_dir.is_dir():
        for archivo in sorted(aprobadas_dir.glob("*.json")):
            datos = leer_json(archivo, {})
            if datos.get("id"):
                metodologias.append(datos)

    colecciones = Counter(prompt.get("collection") or "" for prompt in prompts)
    estados = Counter(prompt.get("generation_status") or "sin estado" for prompt in prompts)
    resumen = {
        "actualizado": _ahora(),
        "prompts_leidos": len(prompts),
        "prompts_por_coleccion": dict(colecciones),
        "prompts_por_estado": dict(estados),
        "paginas_construidas_leidas": len(paginas),
        "tecnicas": len(tecnicas),
        "metodologias_activas": len(metodologias),
        "metodologias_propuestas": len(propuestas),
        "tecnicas_mas_frecuentes": [
            {"id": t["id"], "nombre": t["nombre"], "prompts": t["prompts"]}
            for t in sorted(tecnicas, key=lambda item: item["prompts"], reverse=True)[:10]
        ],
    }
    escribir_json(CONOCIMIENTO / "indice.json", {
        **resumen,
        "lista_tecnicas": [
            {"id": t["id"], "nombre": t["nombre"], "familia": t["familia"], "prompts": t["prompts"], "origen": t["origen"], "preferencia": t["preferencia"]}
            for t in tecnicas
        ],
        "lista_metodologias": [
            {"id": m["id"], "nombre": m["nombre"], "estado": m.get("estado", "activa"), "origen": m.get("origen", ""), "tecnicas": m.get("tecnicas", [])}
            for m in metodologias
        ],
    })
    frecuentes = "\n".join(
        f"- {item['nombre']}: {item['prompts']} prompts" for item in resumen["tecnicas_mas_frecuentes"]
    )
    escribir_texto(CONOCIMIENTO / "RESUMEN.md", f"""# Conocimiento del agente de diseño

Actualizado: {resumen['actualizado']}

- Prompts leídos: {len(prompts)}
- Páginas construidas leídas: {len(paginas)}
- Técnicas: {len(tecnicas)}
- Metodologías activas: {len(metodologias)}
- Metodologías nuevas propuestas, pendientes de aprobación: {len(propuestas)}

## Técnicas más frecuentes

{frecuentes}

Las fichas están en `tecnicas/` y `metodologias/`. Las combinaciones nuevas están en `metodologias/propuestas/`.
""")
    return resumen


def proponer_metodologias(por_prompt: Dict[str, Set[str]], nombres: Dict[str, str], conteo: Dict[str, int]) -> List[Dict[str, Any]]:
    """Busca pares de técnicas frecuentes que casi nunca aparecen juntas."""
    carpeta = METODOLOGIAS / "propuestas"
    carpeta.mkdir(parents=True, exist_ok=True)
    decididas = set()
    for estado in ("aprobadas", "rechazadas"):
        ruta = METODOLOGIAS / estado
        if ruta.is_dir():
            decididas.update(archivo.stem for archivo in ruta.glob("*.json"))

    juntas: Counter = Counter()
    for conjunto in por_prompt.values():
        for par in combinations(sorted(conjunto), 2):
            juntas[par] += 1

    candidatas = []
    frecuentes = [tid for tid, cantidad in conteo.items() if cantidad >= 25 and tid in {t["id"] for t in TECNICAS_BASE}]
    familias = {t["id"]: t["familia"] for t in TECNICAS_BASE}
    layouts = {t["id"]: t["layouts"] for t in TECNICAS_BASE}
    for a, b in combinations(sorted(frecuentes), 2):
        if familias[a] == familias[b]:
            continue
        veces = juntas[(a, b)]
        esperado = conteo[a] * conteo[b] / max(1, len(por_prompt))
        if esperado <= 0:
            continue
        proporcion = veces / esperado
        if proporcion < 0.55:
            candidatas.append((proporcion, veces, a, b))
    candidatas.sort()

    elegidas = []
    usadas: Set[str] = set()
    for proporcion, veces, a, b in candidatas:
        if a in usadas or b in usadas:
            continue
        identificador = f"combinacion-{a}--{b}"
        if identificador in decididas:
            usadas.update((a, b))
            continue
        layout = next((item for item in layouts[a] if item in layouts[b]), layouts[a][0])
        propuesta = {
            "id": identificador,
            "nombre": f"{nombres[a]} con {nombres[b].lower()}",
            "descripcion": (
                f"Combina {nombres[a].lower()} y {nombres[b].lower()}. "
                f"Cada una aparece con frecuencia en la biblioteca, pero juntas solo están en {veces} {'prompt' if veces == 1 else 'prompts'}."
            ),
            "pasos": [
                f"Partir de la técnica «{nombres[a]}» como estructura principal.",
                f"Incorporar «{nombres[b]}» en un momento concreto de la página.",
                "Comprobar que ambas técnicas sirven a la misma idea y que la página sigue siendo legible.",
                "Comparar el resultado con las páginas de la vitrina para evitar repetir una composición.",
            ],
            "tecnicas": [a, b],
            "layout": layout,
            "origen": "combinación nueva propuesta por el agente",
            "estado": "pendiente",
            "apariciones_juntas": veces,
            "apariciones": {a: conteo[a], b: conteo[b]},
        }
        escribir_json(carpeta / f"{identificador}.json", propuesta)
        elegidas.append(propuesta)
        usadas.update((a, b))
        if len(elegidas) >= 6:
            break

    vigentes = {item["id"] for item in elegidas}
    for archivo in carpeta.glob("*.json"):
        if archivo.stem not in vigentes:
            archivo.unlink()
    return elegidas


def cargar_tecnicas() -> List[Dict[str, Any]]:
    if not any(TECNICAS.glob("*.json")):
        aprender()
    return [leer_json(archivo, {}) for archivo in sorted(TECNICAS.glob("*.json"))]


def cargar_metodologias(incluir_propuestas: bool = False) -> List[Dict[str, Any]]:
    if not any(METODOLOGIAS.glob("*.json")):
        aprender()
    resultado = [leer_json(archivo, {}) for archivo in sorted(METODOLOGIAS.glob("*.json"))]
    aprobadas = METODOLOGIAS / "aprobadas"
    if aprobadas.is_dir():
        resultado.extend(leer_json(archivo, {}) for archivo in sorted(aprobadas.glob("*.json")))
    if incluir_propuestas:
        propuestas = METODOLOGIAS / "propuestas"
        if propuestas.is_dir():
            resultado.extend(leer_json(archivo, {}) for archivo in sorted(propuestas.glob("*.json")))
    return [item for item in resultado if item.get("id")]


def decidir_metodologia(identificador: str, aprobar: bool) -> Dict[str, Any]:
    origen = METODOLOGIAS / "propuestas" / f"{identificador}.json"
    if not origen.is_file() or not re.fullmatch(r"[a-z0-9-]+", identificador):
        return {"ok": False, "error": "No encuentro esa metodología propuesta."}
    datos = leer_json(origen, {})
    datos["estado"] = "activa" if aprobar else "rechazada"
    datos["decidida"] = _ahora()
    destino = METODOLOGIAS / ("aprobadas" if aprobar else "rechazadas") / origen.name
    escribir_json(destino, datos)
    origen.unlink()
    actualizar_indice_metodologias()
    return {"ok": True, "metodologia": datos}


def actualizar_indice_metodologias() -> None:
    """Refleja en el índice las metodologías aprobadas y las que siguen pendientes."""
    indice_ruta = CONOCIMIENTO / "indice.json"
    indice = leer_json(indice_ruta, {})
    if not indice:
        return
    metodologias = cargar_metodologias()
    pendientes = [m for m in cargar_metodologias(True) if m.get("estado") == "pendiente"]
    indice["metodologias_activas"] = len([m for m in metodologias if m.get("estado", "activa") == "activa"])
    indice["metodologias_propuestas"] = len(pendientes)
    indice["lista_metodologias"] = [
        {"id": m["id"], "nombre": m["nombre"], "estado": m.get("estado", "activa"), "origen": m.get("origen", ""), "tecnicas": m.get("tecnicas", [])}
        for m in metodologias
    ]
    escribir_json(indice_ruta, indice)
    resumen = CONOCIMIENTO / "RESUMEN.md"
    if resumen.is_file():
        texto = resumen.read_text(encoding="utf-8")
        texto = re.sub(r"- Metodologías activas: \d+", f"- Metodologías activas: {indice['metodologias_activas']}", texto)
        texto = re.sub(
            r"- Metodologías nuevas propuestas, pendientes de aprobación: \d+",
            f"- Metodologías nuevas propuestas, pendientes de aprobación: {len(pendientes)}",
            texto,
        )
        escribir_texto(resumen, texto)
