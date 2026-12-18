# WEB STUDIO AI 1.0 RC1 — Seguridad y estabilidad

**Fecha:** 2026-12-18  
**Alcance:** hallazgos A1, A2, A3, M1, M4, M5 y B1 de la auditoría del mismo día.  
**Escucha:** solo `127.0.0.1`. No se abrió ningún servicio fuera de localhost.

## Estado de los hallazgos

| Hallazgo | Estado | Qué lo demuestra |
| --- | --- | --- |
| A1 Autenticación y aislamiento | Resuelto en local | Sin cookie, `GET /api/projects` responde 401. `GET /previews/...` en el puerto 8000 responde 404. Las páginas se sirven en `127.0.0.1:8001` con `connect-src 'none'` y `frame-ancestors` limitado al estudio. La cookie `ws_session` es HttpOnly y SameSite=Strict; el token no va en la cookie, en el cuerpo ni en el ZIP. |
| A2 Rutas | Resuelto | `pathsafe.py` rechaza slugs absolutos, separadores, `..`, nombres reservados de Windows y enlaces que salen de la carpeta. La prueba crea el secreto en un directorio temporal y comprueba que sigue sin leerse. |
| A3 Editor | Resuelto | Colores, fuentes, URLs, secciones y logotipos se validan antes de escribir. Un acento `#fff;}` no sustituye el `index.html` anterior. Un SVG con `<script>` se rechaza. Un PNG se vuelve a codificar. |
| M1 Ingesta | Resuelto | Tope de 4 MB por archivo decodificado, 12 MB por solicitud, tope de píxeles, tipo comprobado tras decodificar y tiempo máximo de 8 s. Un archivo de 4 MB + 1 byte responde 413. |
| M4 Cola | Resuelto | `POST /api/jobs/process` y `POST /api/jobs/{id}/run` no lanzan Chrome. El trabajador corre en un hilo propio. La prueba deja el job en cola, responde la API y solo entonces el trabajador ejecuta el job. |
| M5 Reproducibilidad | Resuelto | `requirements.txt`, `README.md`, rutas por variables de entorno, `.gitignore` y git local. 20 pruebas de backend y 5 de frontend. |
| B1 Salud de la interfaz | Resuelto | Si la API no está autenticada, Biblioteca muestra `—` y no el número fijo 394. La pantalla pide el token o informa que no hay conexión, con botón Reintentar. |

## Arquitectura de seguridad

1. **Operador.** El secreto se crea en `backend/data/operator.token` o se toma de `WEB_STUDIO_OPERATOR_TOKEN`. No se imprime en el arranque. La sesión es un identificador aleatorio en memoria, no el secreto.
2. **API `127.0.0.1:8000`.** CORS solo para `localhost:5174`, `127.0.0.1:5174`, `localhost:8000` y `127.0.0.1:8000`. Se rechaza otro `Origin`, un `Host` que no sea local y `Sec-Fetch-Site: cross-site`. El cliente remoto tampoco pasa: solo `127.0.0.1` y `::1`.
3. **Vistas previas `127.0.0.1:8001`.** Ese proceso no tiene rutas `/api`, no pone cookies y añade CSP (`connect-src 'none'`, `form-action 'none'`, `frame-ancestors` del estudio). El iframe del estudio usa `sandbox="allow-scripts"` sin `allow-same-origin`.
4. **Archivos.** Toda lectura y escritura de un proyecto pasa por `validate_slug` y `safe_join`. La exportación ZIP solo incluye archivos cuyo `realpath` sigue dentro del proyecto y no sigue enlaces que escapen.
5. **Editor.** `content_safety.py` normaliza tokens. Si la entrada del editor visual es inválida, `apply_visual_editor_update` lanza error antes de reemplazar el HTML guardado.
6. **Producción.** `serve.py` arranca el trabajador. Al iniciar, los jobs que quedaron en `generating`, `compiling` o `validating` vuelven a `queued`. Pausa y reanudación se conservan. `python serve.py` sale si se pide un host distinto de `127.0.0.1`.

## Archivos

Nuevos: `backend/pathsafe.py`, `backend/content_safety.py`, `backend/operator_auth.py`, `backend/preview_server.py`, `backend/job_worker.py`, `backend/serve.py`, `backend/tests/`, `requirements.txt`, `README.md`, `.gitignore`, `frontend/src/previewUrl.ts`, `frontend/src/connectionState.ts`, `frontend/src/security.test.ts`.

Modificados: `backend/main.py`, `backend/db.py`, `backend/ingestion.py`, `backend/generator.py`, `backend/ai_editor.py`, `backend/design_composer.py`, `backend/modular_generator.py`, `backend/production.py`, `backend/recommender.py`, `frontend/src/App.tsx`, `frontend/src/api.ts`, `frontend/vite.config.ts`, `frontend/package.json`, `frontend/tsconfig.app.json` y las vistas que abrían `/previews` en el mismo origen.

No se modificaron los 394 prompts originales, VANTIX ni el HTML ya generado de los proyectos.

## Pruebas ejecutadas

Backend, desde `backend`:

```text
python -m pytest tests
20 passed, 1 warning in 0.80s
```

El aviso es de Starlette sobre `httpx` y `TestClient`. No es un fallo.

Frontend, desde `frontend`:

```text
npm test
5 passed, 0 failed
```

`npx tsc -b` del frontend terminó sin errores. `python -m compileall` del backend también.

La prueba de enlace cubre un symlink o junction creado en un directorio temporal. En esta máquina pasó, sin leer el archivo exterior.

## Evidencia de aislamiento en el proceso local

Tras reiniciar el API que ya escuchaba en `127.0.0.1:8000` con `python serve.py`:

- `GET /api/live` → 200, sin conteos.
- `GET /api/projects` sin sesión → 401.
- `GET /previews/composed-vantix-digital-pilot/index.html` en el puerto 8000 → 404.
- Login → cookie HttpOnly, SameSite=Strict. El token no aparece en la cookie ni en el JSON.
- `GET /api/health` con esa cookie → 200 y los conteos de abajo.
- `GET http://127.0.0.1:8001/p/composed-vantix-digital-pilot/index.html` → 200, CSP con `connect-src 'none'` y `frame-ancestors`, sin `Set-Cookie`.

La interfaz en `http://localhost:5174/` muestra «Sesión del operador» y Biblioteca (`—`). No muestra 394 mientras no hay sesión.

## Consistencia de la base

Copia consistente previa a los cambios:

`backend/data/backups/web_studio_20261218-rc1-pre.db`  
SHA-256 `dc033319b53495e2613ebaa652c9a48a05ca4c01a0fd46c2fc28a3abfac6a739`  
7 135 232 bytes.

Después de las pruebas y del arranque, el `web_studio.db` en uso tiene el mismo SHA-256 y el mismo tamaño. La salud autenticada devolvió:

- 394 prompts
- 384 con recurso ejecutable
- 388 embeddings
- 390 proyectos

El estado inicial también está en `backend/data/backups/initial_state_20261218-rc1-pre.json`. Las copias y el token no entran en git.

## Limitaciones que siguen abiertas

- El formulario de los sitios compuestos sigue validando en el navegador y no envía a un correo o CRM.
- La barra todavía tiene «Crear Proyecto» y «Design Composer». El motor por lotes se conserva a propósito.
- El campo `score` del recomendador puede seguir por encima de 1 porque suma bonuses al 65 % del coseno. `semantic_similarity` queda entre 0 y 1. La interfaz aún puede mostrar el score compuesto.
- 75 prompts siguen en medio especializado y 12 en revisión humana. Esta entrega no los reclasifica.
- La sesión vive en memoria: reiniciar `serve.py` pide entrar de nuevo.
- El CSP de la vista previa impide `fetch` desde el documento. Los scripts inline del diseño siguen permitidos.

## Estado del MVP

El catálogo, los embeddings, los proyectos empresariales, Design Composer, la cola de producción y el historial de versiones siguen en su sitio. El estudio queda usable en localhost con sesión de operador. No está publicado y no escucha en una interfaz de red.
