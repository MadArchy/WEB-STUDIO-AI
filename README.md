# Web Studio AI 1.0 RC1

Estudio local para indexar prompts, componer sitios y exportarlos. La API y las vistas previas escuchan solo en localhost.

## Requisitos

- Python 3.12
- Node.js 20 o superior
- Ollama en `127.0.0.1:11434`, solo si se usan embeddings o edición por lenguaje natural

## Instalación

Desde esta carpeta:

```bash
python -m pip install -r requirements.txt
cd frontend
npm install
```

La biblioteca de prompts se lee desde `WEB_STUDIO_PROMPTS_ROOT`. Si no se define, el valor local es `c:\Users\user\Desktop\set de paginas web\prompts`.

## Ejecución

En una terminal, desde `backend`:

```bash
python serve.py
```

Eso abre la API en `http://127.0.0.1:8000` y las vistas previas en `http://127.0.0.1:8001`. No uses `--host 0.0.0.0`.

En otra terminal:

```bash
cd frontend
npm run dev
```

La interfaz queda en `http://127.0.0.1:5174`.

La primera vez, el servidor crea `backend/data/operator.token`. Ábrelo en esta máquina, cópialo en la pantalla de sesión y no lo pegues en el código, en un ZIP ni en una URL. El archivo está fuera de git.

## Pruebas

```bash
cd backend
python -m pytest
cd ../frontend
npm test
```

## Variables

| Variable | Uso |
| --- | --- |
| `WEB_STUDIO_PROMPTS_ROOT` | Carpeta de prompts, solo lectura |
| `WEB_STUDIO_DATA_DIR` | SQLite y token del operador |
| `WEB_STUDIO_GENERATED_DIR` | Proyectos generados |
| `WEB_STUDIO_THUMBNAILS_DIR` | Miniaturas |
| `WEB_STUDIO_PREVIEW_ORIGIN` | Origen de las vistas previas, por defecto `http://127.0.0.1:8001` |
| `WEB_STUDIO_OPERATOR_TOKEN` | Token del operador. Si existe, no se lee el archivo |
| `WEB_STUDIO_MAX_FILE_BYTES` | Tope por archivo de ingesta. Por defecto 4 MB |
| `WEB_STUDIO_MAX_REQUEST_BYTES` | Tope agregado por solicitud. Por defecto 12 MB |
| `WEB_STUDIO_MAX_PIXELS` | Tope de píxeles de una imagen |
| `WEB_STUDIO_INGEST_TIMEOUT` | Segundos máximos por archivo |

`WEB_STUDIO_BIND_HOST` solo acepta `127.0.0.1`.
