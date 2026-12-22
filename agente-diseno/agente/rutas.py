"""Rutas del agente y de la biblioteca que consulta."""
from pathlib import Path

AGENTE = Path(__file__).resolve().parents[1]
ESPACIO = AGENTE.parent
# El agente puede estar junto a web-studio-ai o dentro del repositorio.
if (ESPACIO / "generated_projects").is_dir() and (ESPACIO / "backend").is_dir():
    ESTUDIO = ESPACIO
else:
    ESTUDIO = ESPACIO / "web-studio-ai"
PROMPTS = ESTUDIO / "prompts"
PROYECTOS = ESTUDIO / "generated_projects"
VITRINA = PROYECTOS / "index.html"
BASE_DATOS = ESTUDIO / "backend" / "data" / "web_studio.db"
BACKEND = ESTUDIO / "backend"
FUENTES = ESTUDIO / "frontend" / "public" / "fonts"

CONOCIMIENTO = AGENTE / "conocimiento"
TECNICAS = CONOCIMIENTO / "tecnicas"
METODOLOGIAS = CONOCIMIENTO / "metodologias"
TENDENCIAS = CONOCIMIENTO / "tendencias"
OPINIONES = CONOCIMIENTO / "opiniones"
PROPUESTAS = AGENTE / "propuestas"
PAGINAS = AGENTE / "paginas"
INTERFAZ = AGENTE / "interfaz"


def preparar_carpetas() -> None:
    for carpeta in (
        TECNICAS,
        METODOLOGIAS,
        TENDENCIAS,
        OPINIONES,
        PROPUESTAS,
        PAGINAS,
        CONOCIMIENTO / "tendencias" / "pendientes",
        CONOCIMIENTO / "tendencias" / "aprobadas",
        CONOCIMIENTO / "metodologias" / "propuestas",
    ):
        carpeta.mkdir(parents=True, exist_ok=True)
