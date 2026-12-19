# Web Studio AI — Etapa 2: Proveedores de IA Externos (BYOK)

## Resumen
Se implementó el módulo **APIs IA (BYOK — Bring Your Own Key)** en Web Studio AI, permitiendo conectar claves propias de proveedores externos para:
1. **Potenciar código HTML/CSS/JS** de cualquier proyecto existente (creando una nueva versión reversible en el historial de versiones).
2. **Generar fotografía editorial HD** guardada directamente en `generated_projects/<slug>/assets/` (con Google Gemini Imagen 3 u OpenAI GPT-Image-1 / DALL·E 3).
3. **Conservar Ollama GPU local** como motor gratuito siempre disponible sin necesidad de clave externa.

---

## Proveedores Soportados

| Proveedor | ID | Código HTML/CSS/JS | Imágenes HD | Modelos por defecto |
| :--- | :--- | :---: | :---: | :--- |
| **Google Gemini API** | `gemini` | Sí | Sí | `gemini-2.5-pro` / `imagen-3.0-generate-002` |
| **Anthropic Claude API** | `claude` | Sí | No | `claude-sonnet-4-20250514` |
| **OpenAI API** | `openai` | Sí | Sí | `gpt-4.1` / `gpt-image-1` |
| **OpenRouter (Multi-Modelo)** | `openrouter` | Sí | No | `anthropic/claude-sonnet-4` (+ Gemini, GPT, Qwen, DeepSeek) |
| **Ollama Local GPU** | `local` | Sí | No | Modelos locales en RTX 3050 (sin costo) |

---

## Arquitectura y Archivos Implementados

- **Base de datos (`backend/db.py`)**: Tabla `ai_provider_configs` en SQLite local (`backend/data/web_studio.db`).
- **Gestor seguro (`backend/ai_providers.py`)**:
  - `list_providers()` — siembra los 4 proveedores y devuelve siempre la clave enmascarada (`xxxx...yyyy`).
  - `save_provider_config()` — guarda/actualiza o elimina (`clear_key=True`) la API Key y modelos.
  - `test_provider_connection()` — prueba de conectividad real contra `/models` de cada proveedor.
  - `enhance_project_with_external_ai()` — envía el HTML actual + instrucción al proveedor elegido, valida documento completo y guarda una nueva versión en `project_versions`.
  - `generate_image_with_external_ai()` — genera imagen en base64 y la guarda en `generated_projects/<slug>/assets/<filename>`.
- **Endpoints FastAPI (`backend/main.py`)**:
  - `GET /api/providers`
  - `POST /api/providers/save`
  - `POST /api/providers/{provider_id}/test`
  - `POST /api/projects/{slug}/enhance-external`
  - `POST /api/projects/{slug}/generate-image`
- **Interfaz Web (`frontend/src/components/ProvidersView.tsx`, `frontend/src/api.ts`, `frontend/src/App.tsx`)**:
  - Nueva pestaña **APIs IA** en la barra de navegación superior.
  - Tarjetas de configuración con campos `type="password"`, selector de modelos, botón **Probar Conexión** y **Limpiar Key**.
  - Dos estudios integrados: **Potenciar Código de un Proyecto** y **Generar Fotografía Editorial (`assets/`)**.

---

## Garantías de Seguridad Verificadas

| Validación | Resultado |
| :--- | :--- |
| Compilación frontend (`tsc -b && vite build`) | **OK (0 errores)** en 3.96s |
| Rutas Stage 2 activas en OpenAPI (`127.0.0.1:8000`) | **5 / 5 activas** |
| Protección de sesión local (`operator_auth`) sin login | `GET /api/providers` → **401 Unauthorized** |
| Enmascaramiento de API Key en respuestas GET | `sk-test-dummy-1234567890abcd` → **`sk-t...abcd`** (`plaintext_leaked_in_list: false`) |
| Limpieza completa de API Key (`clear_key=True`) | **`has_key: false`, `enabled: false`, `masked_key: ""`** |
| Aislamiento en exportación ZIP | Las keys residen en `backend/data/web_studio.db` y nunca se empaquetan en `generated_projects/<slug>` |
| Integridad de proyectos previos | `prompts/`, `agencia-web/` (VANTIX) y proyectos existentes intactos |

---

## Cómo Usarlo

1. Abre **Web Studio AI** en `http://localhost:5174/` (inicia sesión con tu token local de `backend/data/operator.token`).
2. Haz clic en la pestaña **APIs IA**.
3. Pega tu API Key de **Gemini**, **Claude**, **OpenAI** u **OpenRouter**, haz clic en **Guardar** y luego en **Probar Conexión**.
4. Usa **Potenciar Código de un Proyecto** para elevar cualquier sitio (incluyendo las 5 páginas cinematográficas de la Etapa 1) o **Generar Fotografía Editorial** para producir nuevas imágenes HD en `assets/`.
