# WEB STUDIO AI — FASE 02 (INFORME DE PRODUCCIÓN E IA)

**Fecha:** 2026-12-18  
**Proyecto:** `c:\Users\user\Desktop\set de paginas web\web-studio-ai`  
**URL Local (Frontend):** `http://localhost:5174/`  
**API Local (FastAPI):** `http://127.0.0.1:8000/`  
**Preservación:** `agencia-web/` (VANTIX) y `prompts/` (394 archivos originales) conservados **100% intactos**.

---

## 1. Arquitectura Implementada (Evolución Fase 02)

Se conservó íntegra la base de Fase 01 (`SQLite + FastAPI + React/TypeScript/Tailwind`) y se añadieron cuatro subsistemas productivos:

1. **Esquema SQLite extendido ([db.py](file:///c:/Users/user/Desktop/set%20de%20paginas%20web/web-studio-ai/backend/db.py)):**
   - Nuevas columnas en `prompts`: `resource_type`, `content_hash`, `duplicate_of`.
   - Nuevas columnas en `projects`: `generation_mode`, `version`, `validation_json`.
   - Nueva tabla `generation_jobs`: máquina de estados de 7 fases (`pending`, `queued`, `generating`, `compiling`, `validating`, `available`, `error`) con trazabilidad de `prompt_id`, `project_slug`, `technologies_json`, `version`, `logs_json`, `evidence_json`, `error_message` y `duration_ms`.
   - Nueva tabla `prompt_embeddings`: almacenamiento persistente de vectores semánticos locales (`768` dimensiones por prompt).
2. **Clasificación en 7 tipos y deduplicación ([indexer.py](file:///c:/Users/user/Desktop/set%20de%20paginas%20web/web-studio-ai/backend/indexer.py)):**
   - Clasificación automática de los `394` prompts en los 7 tipos solicitados y detección de duplicados mediante hash SHA-256 normalizado del cuerpo del prompt.
3. **Motor de Producción y Validador Headless ([production.py](file:///c:/Users/user/Desktop/set%20de%20paginas%20web/web-studio-ai/backend/production.py), [validator.mjs](file:///c:/Users/user/Desktop/set%20de%20paginas%20web/web-studio-ai/backend/validator.mjs)):**
   - Flujo completo por trabajo: lectura íntegra del prompt → extracción de módulos/paleta/tecnologías → generación diferenciada por tipo de recurso (`Dashboard`, `Aplicación`, `Componente UI / Hero`, `Landing / Sitio`) → compilación y verificación de `0` medios externos sin licencia → captura real de miniatura PNG (`1280×800`) y prueba responsive (`1440×900`, `768×1024`, `390×844`) en Chrome headless → registro automático en SQLite.
   - Controles operativos verificados: **Detener/Pausar**, **Reanudar**, **Reintentar fallidos**, y bloqueo de regeneración de recursos ya disponibles o duplicados.
4. **Recomendador Inteligente con Embeddings ([recommender.py](file:///c:/Users/user/Desktop/set%20de%20paginas%20web/web-studio-ai/backend/recommender.py)) + UI Fase 02 ([ProductionView.tsx](file:///c:/Users/user/Desktop/set%20de%20paginas%20web/web-studio-ai/frontend/src/components/ProductionView.tsx), [ComposerView.tsx](file:///c:/Users/user/Desktop/set%20de%20paginas%20web/web-studio-ai/frontend/src/components/ComposerView.tsx)):**
   - **388 prompts únicos** indexados con `nomic-embed-text:latest` en GPU (`21s` totales).
   - Combina similitud coseno (`65%`) + scoring de metadatos (`sector`, `público objetivo`, `identidad visual`, `funcionalidades`, `tecnologías`, `animaciones`) para presentar **5 recomendaciones justificadas** con reemplazo individual desde alternativas del ranking.

---

## 2. Clasificación de los 394 Recursos y Duplicados

| Tipo de Recurso | Cantidad |
| --- | ---: |
| `Landing page` | 218 |
| `Sitio completo` | 85 |
| `Componente UI` | 52 |
| `Hero section` | 14 |
| `Dashboard` | 14 |
| `Aplicación` | 6 |
| `Tutorial` | 5 |
| **Total indexado** | **394** |
| **Duplicados detectados** | **6** (`duplicate_of` asignado) |
| **Únicos con embeddings en SQLite** | **388** |

---

## 3. Primer Lote de Producción (Piloto Dashboard + 9 Recursos)

Se ejecutó primero el piloto **`prod-rime`** (Dashboard pendiente) validando el flujo completo y el mecanismo de reintento (`error` → `queued` → `available`), y a continuación los 9 recursos restantes priorizando dashboards, aplicaciones, páginas comerciales de categorías diversas y componentes reutilizables:

| # | Job ID | Prompt Origen | Tipo | Slug Generado | Modo | Tiempo (ms) | Miniatura | Responsive (1440/768/390) | Errores Consola |
| :-: | --- | --- | --- | --- | --- | ---: | ---: | :-: | :-: |
| 1 (Piloto) | `job-6c1ac8d9b2` | `02-dashboards-apps__06-rime-parka-3d-dashboard` | Dashboard | `prod-rime` | `ai_ollama` | 4,968 | PNG OK | OK | 0 |
| 2 | `job-a8b97176a4` | `02-dashboards-apps__01-pokepal-poke-builder` | Dashboard | `prod-pokepal` | `ai_ollama` | 4,446 | 62.5 KB | OK | 0 |
| 3 | `job-b464087ce6` | `01-sites__75-drift-adhd-planner` | Aplicación | `prod-drift` | `programmatic_composition` | 3,268 | 60.3 KB | OK | 0 |
| 4 | `job-216dc69423` | `01-sites__151-ostrel-finance-hand` | Landing / Fintech | `prod-ostrel` | `ai_ollama` | 4,667 | 63.6 KB | OK | 0 |
| 5 | `job-df41cdbc0b` | `01-sites__89-distill-distill-comparison` | Landing / IA | `prod-distill` | `programmatic_composition` | 3,008 | 64.6 KB | OK | 0 |
| 6 | `job-3c69d697e4` | `01-sites__115-mostar-mostar-guide` | Sitio / Viajes | `prod-mostar` | `ai_ollama` | 4,511 | 63.3 KB | OK | 0 |
| 7 | `job-cadf8dcca6` | `01-sites__99-kolibrie-video-studio` | Sitio / Agencia | `prod-kolibrie` | `programmatic_composition` | 3,007 | 70.6 KB | OK | 0 |
| 8 | `job-3750faa503` | `03-sections__50-vela-vela-ul` | Hero section | `prod-vela` | `ai_ollama` | 4,171 | 135.8 KB | OK | 0 |
| 9 | `job-0a84dacc6e` | `03-sections__59-wavebank-animated-cards` | Componente UI | `prod-wavebank` | `programmatic_composition` | 2,887 | 168.1 KB | OK | 0 |
| 10 | `job-bc06f7ab2d` | `03-sections__04-orrel-paper-cupboard` | Componente UI | `prod-orrel` | `programmatic_composition` | 2,880 | 138.8 KB | OK | 0 |

### Tiempos de generación medidos
- **Modo `ai_ollama` (`gemma4:e2b` en GPU + compilación + Chrome QA):** promedio **`4.55 s`** por recurso (`4,171–4,968 ms`).
- **Modo `programmatic_composition` (síntesis profunda + Chrome QA):** promedio **`3.01 s`** por recurso (`2,880–3,268 ms`).
- **Total catálogo ejecutable actual:** **15 recursos del catálogo** (`5` demos Fase 01 + `10` lote Fase 02) + proyectos empresariales generados (`17` proyectos totales en `generated_projects/`).

---

## 4. Capacidad Real de los Motores de IA (Evaluación Práctica)

| Motor / Herramienta | Resultado Práctico Verificado | Uso Recomendado en Producción |
| --- | --- | --- |
| **Antigravity CLI (`agy` / `antigravity`)** | **No instalado en el PATH local (`installed: false`)**. No existe interfaz CLI local soportada para automatizar generación sin intervención. | Mantener flujo asistido oficial: exportación de `SPECIFICATION.md` + `ANTIGRAVITY_PROMPT.md` e importación directa mediante `POST /api/projects/import`. |
| **Ollama `gemma4:e2b` (`5.1B Q4_K_M`)** | Corre **100% en GPU NVIDIA RTX 5060** (`1.7 GB` VRAM activos) a **`71.2–71.9 tokens/s`**. **Hallazgo crítico:** por defecto activa modo razonamiento (`thinking`), agotando timeouts en código largo (`>120s`); al enviar `"think": false` responde JSON/copy estructurado en **`1.6–2.6s`**. | Ideal para generar copy comercial, KPIs de dominio y bloques estructurados en tiempo real sobre una arquitectura validada. Para código HTML/React completo multi-archivo sigue siendo menos confiable que composición estructurada + Antigravity. |
| **Ollama `nomic-embed-text:latest` (`137M`)** | Corre **100% en GPU** (`335 MB` VRAM), `768` dimensiones. Indexó los **388 prompts únicos en `21s`** (~`54 ms/prompt`). | Excelente para búsqueda semántica y recomendaciones inteligentes en tiempo real. |

### Distinción explícita en la plataforma
Tanto el backend (`generation_mode`) como el frontend etiquetan transparentemente cada generación como:
1. **`IA Local (Ollama)`** (`ai_ollama`): inferencia LLM local en GPU + síntesis.
2. **`Composición Programática`** (`programmatic_composition`): extracción profunda del prompt y compilación determinista.
3. **`Plantilla Base`** (`template_blueprint`): estructura rápida sin inferencia LLM.

---

## 5. Validación del Generador con Empresa Nueva (`AetherGrid Energy`)

Se ejecutó una prueba automatizada completa (`verify-phase02.mjs`) creando un proyecto empresarial completamente nuevo:

- **Empresa:** `AetherGrid Energy` (`Energía & Tecnología Climática`).
- **Documento cargado:** `aethergrid-dossier.md` (microredes solares BESS, telemetría IA, certificación IEC 61850).
- **Recomendador IA:** generó **5 recomendaciones justificadas** con `nomic-embed-text:latest`, se reemplazó la recomendación #2 por una alternativa del ranking (`swappedRecommendation: true`) y se aplicaron **4 referencias** al proyecto.
- **Motor empleado:** `IA Local (Ollama)` (`gemma4:e2b` GPU).
- **Proyecto resultante:** `custom-aethergrid-energy` (`/previews/custom-aethergrid-energy/index.html`).
- **Comprobaciones verificadas:**
  - Nombre de empresa, 4 servicios propios (`Microredes Solares BESS`, etc.), puntos del dossier (`IEC 61850`), navegación y 4 tarjetas de referencias integradas: **OK (`true`)**.
  - Responsive del sitio generado (`1440×900`, `768×1024`, `390×844`): **OK (`0` desbordamiento horizontal)**.
  - Exportación ZIP independiente (`/api/projects/custom-aethergrid-energy/export`): **OK (`7,790 bytes`, cabecera `PK` válida)**.
  - Web Studio AI (compilación `npm run build` en `2.35s`, `0` errores de consola, `0` errores de página, `15/15` miniaturas cargadas, responsive `1440/768/390` OK).

---

## 6. Errores Encontrados, Correcciones y Limitaciones

### Errores reales detectados y corregidos durante la ejecución
1. **Resolución ESM de `puppeteer-core` en `validator.mjs`:** detectado en el primer intento del piloto (`job-6c1ac8d9b2` pasó a `error` con traza completa). Corregido usando `createRequire(import.meta.url)` y recuperado exitosamente mediante `POST /api/jobs/{id}/retry`.
2. **404 de `/favicon.ico` en páginas standalone:** detectado por el validador estricto de Chrome headless. Corregido inyectando `<link rel="icon" href="data:," />` en `production.py` y `generator.py`.
3. **Timeout de `gemma4:e2b` en modo razonamiento:** detectado en benchmark real (`>120s` en modo thinking por defecto). Corregido con `"think": false` bajando la latencia a `1.6–2.6s` a `71.2 tok/s` en GPU.

### Limitaciones actuales
- La generación de código completo multi-archivo con React/Vite por cada prompt individual requiere todavía plantillas/compilación asistida o un modelo local de codificación dedicado (`qwen2.5-coder:7b/14b`) si se desea 100% código libre generado por LLM local.
- Los documentos corporativos admitidos en navegador son texto estructurado (`.txt`, `.md`, `.json`, `.csv`); la ingesta de `.pdf`/`.docx` queda para Fase 03.

---

## 7. Plan de Ampliación de la Biblioteca (Fase 03)

1. **Lote 2 (25 recursos):** Completar los `12` dashboards/aplicaciones restantes + `13` componentes UI/Hero de mayor demanda usando la cola de producción con pausas controladas (~`2 min` totales en GPU).
2. **Lote 3 (50 páginas comerciales por industria):** Procesar 5–8 referentes por cada una de las 10 industrias principales (`Fintech`, `SaaS`, `IA`, `Salud`, `Inmobiliaria`, `E-Commerce`, `Gastronomía`, `Viajes`, `Agencias`, `Portafolios`).
3. **Modelo local de código opcional:** Evaluar `qwen2.5-coder:7b` en Ollama (cabe holgadamente en los 8 GB VRAM de la RTX 5060) para generación de componentes React/Tailwind a medida manteniendo el validador Chrome headless como compuerta obligatoria antes de marcar `Disponible`.
4. **Puente directo con VANTIX:** Conectar el resumen de cotización de `agencia-web` con `POST /api/recommendations` y `POST /api/projects/compose` para generar propuestas interactivas al instante.
