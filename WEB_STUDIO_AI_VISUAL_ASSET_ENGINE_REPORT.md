# WEB STUDIO AI — VISUAL ASSET ENGINE 1.0 (Informe de Ejecución y Validación)

- **Fecha:** 2026-12-18
- **Autorización aplicada:** `AUTHORIZE_WEB_STUDIO_AI_ORIGINAL_MEDIA_GENERATION_AND_VISUAL_ENHANCEMENT`
- **Entorno:** Localhost estricto (`127.0.0.1:8000` API protegida por cookie de operador RC1 + `127.0.0.1:8001` origen aislado de vistas previas)
- **Integridad preservada:** VANTIX intacto, 394 prompts originales en solo lectura (388 únicos + 6 duplicados detectados), 384 recursos ejecutables preservados con historial en `project_versions`, sin servicios de pago no autorizados.

---

## 1. Resumen Ejecutivo

Se desarrolló, integró y validó **Visual Asset Engine 1.0** dentro de Web Studio AI:

1. **Análisis individual de los 388 prompts únicos** (`backend/visual_engine.py → analyze_all_prompts()`, duración `914 ms`): se extrajo la especificación artística individual (estilo visual, paleta, iluminación, materiales, perspectiva, composición, movimiento de cámara, realismo, comportamiento al scroll y necesidades multimedia) y se almacenó en la nueva tabla SQLite `visual_specs` sin exponer los textos privados de los prompts.
2. **Motor multimedia original y exportador 3D GLB PBR** (`backend/visual_engine.py` + `backend/glb_builder.py`):
   - Optimización automática a **WebP** (`method=6`, formatos escritorio + móvil `4:5`).
   - Generación de videos **MP4 H.264 (`libx264`, `yuv420p`, `+faststart`)** y **WebM VP9** + **pósters WebP locales** mediante **FFmpeg 8.1** y telemetría con **ffprobe 8.1**.
   - Exportador nativo binario **glTF 2.0 (`.glb`) PBR** en Python/NumPy con puente JavaScript local para render WebGL2 interactivo sin CDNs externos.
   - Generación procedural de texturas tileables WebP e iconos vectoriales SVG sanitizados.
3. **Primer lote de mejora visual real (5 arquetipos representativos)** ejecutado, integrado con estructura `assets/`, comparado antes/después y validado en Chrome headless (`Desktop 1440×900`, `Tablet 768×1024`, `Mobile 390×844`):
   - `prod-prisma` (portada cinematográfica)
   - `prod-kilnhouse` (comercio electrónico + torno 3D GLB)
   - `prod-saltline` (inmobiliaria con transición arquitectónica sketch → villa terminada)
   - `prod-facet` (experiencia 3D WebGL2 PBR + modelo GLB binario + respaldo estático)
   - `prod-haven` (dashboard espacial smart-home con video ambiental y cámara por habitación)
4. **Integración completa en Web Studio AI (Sección 15)** manteniendo intactas las protecciones RC1:
   - Endpoints protegidos bajo `/api/visual/*` en `backend/main.py`.
   - CSP ampliada únicamente con `media-src 'self'` y tipos MIME `.webp/.mp4/.webm/.glb/.gltf` en `backend/preview_server.py` (manteniendo `connect-src 'none'` y `form-action 'none'`).
   - Nuevo panel interactivo **`VisualAssetPanel.tsx`** en `PromptDetailModal.tsx` (activos, preview inline de imágenes/videos, procedencia, regeneración, sustitución validada, edición de especificación artística, comparación antes/después, selector de calidad y recuperación de versiones).
   - **Reutilización física de activos propios en Design Composer** (`DesignComposerView.tsx` + `backend/design_composer.py`), copiando el activo seleccionado dentro de `assets/` del proyecto compuesto para mantener portabilidad total al exportar en ZIP.

---

## 2. Control de Hardware y Herramientas Locales (`nvidia-smi`)

| Métrica | Antes del Lote 1 | Después del Lote 1 |
|---|---|---|
| **GPU detectada (`nvidia-smi`)** | NVIDIA GeForce RTX 3050 | NVIDIA GeForce RTX 3050 |
| **VRAM total / libre** | `6144 MiB` / `4981 MiB` | `6144 MiB` / `5014 MiB` |
| **VRAM usada** | `1022 MiB` | `989 MiB` |
| **Utilización GPU** | `37%` | `4%` |
| **RAM total / libre** | `40,881 MiB` / `24,561 MiB` | `40,881 MiB` / `24,506 MiB` |
| **Errores de memoria (OOM)** | `0` | `0` |

### Perfil adaptativo aplicado según hardware
- Ancho máximo imágenes escritorio: `1600 px` (WebP `quality=84, method=6`)
- Ancho máximo imágenes móvil (`4:5`): `820 px` (WebP `quality=80, method=6`)
- Altura máxima video web: `720p` (`1280×720`, `24 fps`, `libx264 CRF 24 + VP9 WebM`)
- Concurrencia de codificación: `1` (evita picos de memoria en GPU/RAM)

### Inventario de herramientas y modelos en el equipo
- **Disponibles y usados:** Generador de imágenes original de la sesión (`session_image_gen_v1`), **Python 3.12** (`Pillow 12.3.0`, `NumPy 2.5.2`, `SciPy 1.18.1`), **FFmpeg 8.1** + **ffprobe 8.1**, exportador nativo **glTF 2.0 `.glb` PBR** (`backend/glb_builder.py`), **Ollama** (local), **Chrome headless + Puppeteer** (`backend/validator.mjs`).
- **No instalados localmente:** ComfyUI, Blender, PyTorch/Diffusers (detectados dinámicamente por `probe_hardware()` sin fallos; cuando se instalen, el motor los reconocerá automáticamente).

---

## 3. Análisis Individual de los 388 Prompts Únicos

Ejecutado en **`914 ms`** sobre los 388 prompts únicos (`duplicate_of IS NULL`) y persistido en `visual_specs`.

### Distribución por prioridad de producción
| Prioridad | Cantidad | Descripción |
|---|---:|---|
| `P1_specialized_media` | **75** | Recursos pendientes de multimedia especializada (WebGL/3D/Video) |
| `P2_human_review` | **12** | Recursos pendientes de revisión humana |
| `P2_high_visual_impact` | **294** | Recursos con alto impacto visual susceptibles de mejora |
| `P3_visual_upgrade` | **7** | Recursos de mejora visual incremental |
| **Total analizado** | **388** | **100% de los prompts únicos catalogados** |

### Necesidades multimedia identificadas en la biblioteca
| Tipo de recurso requerido | Prompts que lo requieren |
|---|---:|
| `animation` | 388 |
| `background` | 384 |
| `interactive_effect` | 362 |
| `icon` | 359 |
| `video` / `poster` / `cinematic_sequence` | 334 |
| `photography` | 321 |
| `model_3d` | 246 |
| `product_photo` | 220 |
| `texture` | 151 |
| `illustration` | 57 |

---

## 4. Primer Lote de Mejora Visual (5 Proyectos Reales)

Todos los proyectos del Lote 1 preservaron su implementación anterior en `project_versions` (`v1` original), incorporaron `assets/{images,videos,posters,models,textures,icons,fonts}/`, `components/`, `visual_specification.json`, `asset_manifest.json` y `README.md`, e incluyeron `before-snapshot.webp` y `after-snapshot.webp`.

| Proyecto | Arquetipo | Activos registrados | Peso total activos | Videos MP4+WebM | Modelos 3D `.glb` | Tiempo producción | Validación Chrome (`ANTES` → `DESPUÉS`) | Errores consola / Overflow | Estado de calidad |
|---|---|---:|---:|---:|---:|---:|---|---|---|
| **`prod-prisma`** | Portada cinematográfica | 8 | `1,107 KB` | 2 (`6.0s`, `5.0s`) | 0 | `7.63 s` | `ok: true` → `ok: true` | `0` / `false` (D/T/M) | `technically_integrated` (`pending_human_review`) |
| **`prod-kilnhouse`** | E-commerce artesanal | 6 | `851 KB` | 1 (`6.0s`) | 1 (`halden-vessel-turntable.glb`, `360v/648t`) | `5.85 s` | `ok: true` → `ok: true` | `0` / `false` (D/T/M) | `technically_integrated` (`pending_human_review`) |
| **`prod-saltline`** | Inmobiliaria costera | 6 | `1,349 KB` | 1 (`6.42s` morph xfade) | 0 | `7.27 s` | `ok: true` → `ok: true` | `0` / `false` (D/T/M) | `technically_integrated` (`pending_human_review`) |
| **`prod-facet`** | Experiencia WebGL2 / 3D | 3 | `41 KB` | 0 (WebGL2 real-time) | 1 (`facet-smoked-shards.glb`, `56v/92t`) | `6.44 s` | `ok: true` → `ok: true` | `0` / `false` (D/T/M) | `technically_integrated` (`pending_human_review`) |
| **`prod-haven`** | Dashboard espacial | 5 | `1,100 KB` | 1 (`6.0s` ambient pan) | 0 | `9.61 s` | `ok: true` → `ok: true` | `0` / `false` (D/T/M) | `technically_integrated` (`pending_human_review`) |
| **Total Lote 1** | **5 arquetipos** | **28** *(+ copias WebM y móviles)* | **`4.45 MB`** | **5 pares MP4+WebM** | **2 modelos `.glb` PBR** | **`36.80 s`** *(39.1 s fin a fin)* | **5/5 `ok: true`** | **0 errores / 0 overflow** | **Sin aprobación automática ciega** |

### Conteo real de activos producidos en `visual_assets`
- **Imágenes originales generadas y optimizadas a WebP:** `11` activos registrados (`4` backgrounds, `3` fotografías, `2` imágenes escritorio/móvil, `1` foto de producto, `1` ilustración arquitectónica) + `4` variantes móviles adicionales (`4:5`) y `10` capturas antes/después.
- **Videos originales generados (FFmpeg 8.1):** `5` videos MP4 H.264 (`1280×720`, `5.0s–6.42s`, peso `282 KB–913 KB`) con sus `5` equivalentes **WebM VP9** y `4` pósters locales WebP + pausa automática fuera de viewport (`IntersectionObserver`) y soporte `prefers-reduced-motion`.
- **Objetos 3D producidos:** `2` modelos binarios válidos **glTF 2.0 (`.glb`) PBR** (`facet-smoked-shards.glb` de `2,944 B` y `halden-vessel-turntable.glb` de `13,556 B`), ambos verificados con cabecera mágica `glTF` v2 y puente WebGL2 local (sin sustituir la interacción 3D por un video plano; en `prod-facet` los fragmentos de vidrio ahumado rotan y se fracturan interactivamente con el cursor en WebGL2 y degradan elegantemente al fondo estático WebP si WebGL no está disponible).
- **Texturas procedurales e iconos SVG:** `3` texturas WebP tileables (`512×512`) y `3` iconos SVG sanitizados.

### Hallazgos corregidos durante la validación del Lote 1
1. **Duración desbordada en `xfade` (`prod-saltline`):** En la primera corrida, `-loop 1` combinado con `zoompan=d=frames` generó un archivo de `24.5 MB` (`1227 s`). Se eliminó `-loop 1` en las entradas de `zoompan` y se limitó la duración con `-t`, reduciendo `saltline-build.mp4` a **`913 KB` (`6.42 s`)** y el tiempo total del lote de `181 s` a **`39.1 s`**.
2. **Error 404 por `/favicon.ico` en vistas previas:** Chrome solicitaba `/favicon.ico` en `127.0.0.1:8001` generando un 404 en consola. Se añadió respuesta `204 No Content` en `backend/preview_server.py`, dejando los 5 proyectos con **`0` errores de consola**.

---

## 5. Control de Calidad Visual y Estado de Revisión

Siguiendo la regla de la Sección 14 (**no aprobar automáticamente un diseño únicamente porque contenga una imagen o video**):
- Todos los activos del Lote 1 quedan clasificados como **`technically_integrated`** en integración y **`pending_human_review`** en calidad visual.
- El operador puede revisar las capturas lado a lado (Antes vs. Después), inspeccionar cada imagen/video inline y promover explícitamente cada activo a `visually_approved` mediante el selector en `PromptDetailModal → Motor Visual · Activos y Antes/Después` (`PUT /api/visual/assets/{asset_id}/quality`).

---

## 6. Recursos Pendientes (Hoja de Ruta de Producción)

Sobre los **384 diseños ejecutables** del catálogo:
- **Mejorados e integrados en Lote 1:** `5` proyectos (`prod-prisma`, `prod-kilnhouse`, `prod-saltline`, `prod-facet`, `prod-haven`).
- **Pendientes prioritarios P1 (`pending_specialized_media`):** `71` restantes de `75` (ya analizados con especificación artística en `visual_specs`).
- **Pendientes prioritarios P2 (`pending_human_review`):** `11` restantes de `12` (ya analizados en `visual_specs`).
- **Resto del catálogo (`P2_high_visual_impact` + `P3_visual_upgrade`):** `297` diseños con especificación artística lista para producción progresiva por lotes.

---

## 7. Resultados de Validación y Seguridad RC1

| Suite / Verificación | Resultado | Detalle |
|---|---|---|
| **Backend `pytest -v`** | **27 / 27 PASS** (`1.52 s`) | 20 pruebas de seguridad/estabilidad RC1 + 7 nuevas pruebas en `tests/test_visual_engine.py` |
| **Frontend `npm test`** | **6 / 6 PASS** (`94 ms`) | Estado de sesión, origen aislado `127.0.0.1:8001` y bloqueo de traversal en `previewAssetUrl` |
| **Frontend `tsc -b && vite build`** | **PASS** (`2.18 s`) | Compilación TypeScript estricta + bundle de producción limpio |
| **Chrome headless (`validator.mjs`)** | **5 / 5 PASS** | Desktop `1440×900`, Tablet `768×1024`, Mobile `390×844`; `0` console errors, `0` page errors, `0` overflow horizontal |
| **Exportación ZIP independiente** | **PASS** | Verificado que `/api/projects/{slug}/export` empaqueta `index.html`, `asset_manifest.json` y el árbol completo `assets/` |
| **Integridad del repositorio y BD** | **PASS** | `394` prompts totales, `388` únicos con `visual_specs`, `384` generados, VANTIX y versiones anteriores preservados |
