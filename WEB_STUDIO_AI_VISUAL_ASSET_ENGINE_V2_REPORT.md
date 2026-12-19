# WEB STUDIO AI — VISUAL ASSET ENGINE 2.0 (Informe de Producción y Validación)

- **Fecha:** 2026-12-18
- **Autorización aplicada:** `AUTHORIZE_WEB_STUDIO_AI_PREMIUM_VISUAL_PRODUCTION_BATCH`
- **Base de continuidad:** `WEB_STUDIO_AI_VISUAL_ASSET_ENGINE_REPORT.md`
- **Seguridad y despliegue:** Localhost estricto (`127.0.0.1:8000` API con cookie de operador RC1 + `127.0.0.1:8001` origen aislado de vistas previas con CSP `connect-src 'none'`, `form-action 'none'`, `media-src 'self'`).
- **Integridad preservada:** `394` prompts originales en solo lectura (`388` únicos), `384` recursos ejecutables, VANTIX y versiones anteriores (`v1`+) preservados en `project_versions`, sin servicios de pago contratados.

---

## 1. Revisión del Lote Piloto (5 Proyectos)

Se auditaron los 5 proyectos piloto frente a su especificación artística original, se incorporaron capturas reales de vista móvil (`390×844` → `assets/posters/after-mobile.webp`) y se revalidaron todos en Chrome headless:

| Proyecto Piloto | Activos | Versiones preservadas | Vista móvil `390×844` | Hallazgo / Corrección aplicada en v2 | Validación Chrome (`D/T/M`) |
|---|---:|---:|---|---|---|
| `prod-prisma` | 8 | 3 (`v1` original intacta) | `after-mobile.webp` capturada | Composición, grano 35mm, iluminación dorada y video loop conformes | **`ok: true`**, `0` errores, `0` overflow |
| `prod-kilnhouse` | 6 | 3 (`v1` original intacta) | `after-mobile.webp` capturada | Cerámica artesanal, selector Ember/Ash, video turntable y `.glb` conformes | **`ok: true`**, `0` errores, `0` overflow |
| `prod-saltline` | 6 | 3 (`v1` original intacta) | `after-mobile.webp` capturada | **Corregido:** se eliminaron 3 `<link>` externos a Google Fonts bloqueados por CSP `style-src 'self'`, quedando 100% offline y con 0 errores de consola | **`ok: true`**, `0` errores, `0` overflow |
| `prod-facet` | 3 | 3 (`v1` original intacta) | `after-mobile.webp` capturada | WebGL2 PBR interactivo con cursor + `facet-smoked-shards.glb` + respaldo WebP conformes | **`ok: true`**, `0` errores, `0` overflow |
| `prod-haven` | 5 | 3 (`v1` original intacta) | `after-mobile.webp` capturada | Dashboard espacial frosted-glass + video ambiental + 3 habitaciones conformes | **`ok: true`**, `0` errores, `0` overflow |

---

## 2. Motor Permanente de Generación — Adaptadores Verificados (`backend/media_adapters.py`)

Expuesto en `GET /api/visual/adapters` (protegido por autenticación de operador RC1). Cada motor declara con transparencia su categoría real, si fue verificado en ejecución y sus limitaciones:

| Adaptador (`id`) | Categoría | Estado Real | Verificado | Detalle y Limitaciones Registradas |
|---|---|---|---|---|
| `ffmpeg_i2v` | `local_binary` | **`operational_local`** | Sí | FFmpeg 8.1 + ffprobe 8.1 locales (`libx264` MP4 + `libvpx-vp9` WebM + póster WebP). Sintetiza movimiento 2.5D cinematográfico (dolly, pan, spotlight, xfade); no genera física neuronal frame-a-frame. |
| `session_image_gen` | `session_ai` | **`operational_session`** | Sí | Generador de imágenes originales de la sesión verificado en 20 activos fuente (10 Piloto + 10 Lote 2) optimizados localmente a WebP escritorio/móvil. Requiere sesión activa; para regeneración offline autónoma usar ComfyUI o BYOK autorizado. |
| `python_glb_pbr` | `procedural_runtime` | **`operational_procedural`** | Sí | Exportador binario **glTF 2.0 (`.glb`) PBR** en Python 3.12 / NumPy + texturas WebP + SVG sanitizado (`backend/glb_builder.py`). Orientado a mallas paramétricas/ópticas/producto; no sustituye esculpido orgánico de personajes. |
| `webgl2_threejs` | `procedural_runtime` | **`operational_procedural`** | Sí | **WebGL2 nativo** verificado en Chrome headless con shaders GLSL propios y mallas `.glb` locales sin CDNs. `three` no está instalado como paquete local (se mantiene autonomía offline bajo CSP `connect-src 'none'`). |
| `comfyui_local` | `local_binary` | **`connector_only_unavailable`** | No | Conector HTTP preparado (`/prompt` + `/system_stats` hacia `127.0.0.1:8188`). ComfyUI **no está instalado** localmente. |
| `local_diffusion_models` | `local_binary` | **`connector_only_unavailable`** | No | Conector preparado para PyTorch/Diffusers (FLUX/SD). Ni `torch` ni `diffusers` están instalados en el intérprete local. |
| `blender_local` | `local_binary` | **`connector_only_unavailable`** | No | Conector CLI headless preparado (`blender --background --python`). Blender **no está instalado** en el equipo. |
| `external_byok_image` | `external_service` | **`connector_only_unavailable`** | No | Conector BYOK disponible en `/api/providers`, sin API keys activas habilitadas (no se contratan servicios externos de pago sin autorización). |

---

## 3. Segundo Lote Visual — 10 Proyectos de Alta Complejidad Procesados

Seleccionados entre los recursos prioritarios (`P1_specialized_media` y `P2_human_review`) cubriendo los 6 arquetipos solicitados y ejecutados íntegramente a través de la cola multimedia `visual_production_jobs` (`108.2 s` tiempo total extremo a extremo; **0 errores de memoria**, **RTX 3050 VRAM usada `970 → 1014 MiB` / `6144 MiB`**, RAM libre `24,262 MiB`):

| # | Proyecto (`slug`) | Arquetipo | Job ID (`visual_production_jobs`) | Activos registrados | Peso activos | Multimedia real producida | Tiempo real | Validación Chrome (`ANTES` → `DESPUÉS`, `D/T/M`) |
|---:|---|---|---|---:|---:|---|---:|---|
| 1 | **`prod-viva`** | Portada cinematográfica (Viajes) | `vjob-87ee1820d8` | 6 | `1,326 KB` | Video nocturno Habana MP4+WebM (`6s`) + póster + WebP D/M + grano 35mm + SVG | `9.03 s` | `ok: true` → **`ok: true`** (`0` err / `0` overflow) |
| 2 | **`prod-wildline`** | Portada cinematográfica (Documental) | `vjob-fcfdbf0a0b` | 4 | `612 KB` | Video dolly Ártico MP4+WebM (`6s`) + póster + WebP D/M + canvas de nieve | `8.86 s` | `ok: true` → **`ok: true`** (`0` err / `0` overflow) |
| 3 | **`prod-savarra`** | Sitio de lujo (Safari Lodge) | `vjob-06d8f38661` | 4 | `852 KB` | Video golden-hour sabana MP4+WebM (`6s`) + póster + WebP D/M + selector tramos | `9.18 s` | `ok: true` → **`ok: true`** (`0` err / `0` overflow) |
| 4 | **`prod-ostara`** | Sitio de lujo (Gastronomía) | `vjob-d4fa1de3a7` | 4 | `773 KB` | Video claroscuro bodega MP4+WebM (`6s`) + póster + WebP D/M + selector maduración | `8.36 s` | `ok: true` → **`ok: true`** (`0` err / `0` overflow) |
| 5 | **`prod-vellum`** | E-Commerce 3D (Moda Couture) | `vjob-fffc536e8f` | 5 | `371 KB` | Video turntable MP4+WebM (`6s`) + **modelo 3D `vellum-couture-plinth.glb`** + visor WebGL2 toggle + WebP D/M | `8.15 s` | `ok: true` → **`ok: true`** (`0` err / `0` overflow) |
| 6 | **`prod-jasmine`** | E-Commerce (Belleza editorial) | `vjob-8cdadc53e7` | 4 | `308 KB` | Video ondas en agua MP4+WebM (`6s`) + póster + WebP D/M + selector 75ml/150ml | `8.30 s` | `ok: true` → **`ok: true`** (`0` err / `0` overflow) |
| 7 | **`prod-aeris`** | Experiencia inmobiliaria | `vjob-f5b49e1cba` | 4 | `781 KB` | Video piscina infinita atardecer MP4+WebM (`6s`) + póster + WebP D/M + selector residencias | `9.70 s` | `ok: false` → **`ok: true`** (`0` err / `0` overflow) |
| 8 | **`prod-heliora`** | Animación 3D WebGL2 (Ciencia) | `vjob-53a3850d56` | 3 | `179 KB` | **WebGL2 esfera solar 3D interactiva** + **`heliora-solar-core.glb`** + scrubber 0–12.5 Gyr + respaldo WebP | `6.75 s` | `ok: true` → **`ok: true`** (`0` err / `0` overflow) |
| 9 | **`prod-halokit`** | Animación 3D WebGL2 (Diseño óptico) | `vjob-5a8d336b1d` | 3 | `49 KB` | **WebGL2 prisma óptico 3D interactivo** + **`halokit-optical-prism.glb`** + tokens OKLCH/HEX + respaldo WebP | `6.49 s` | `ok: true` → **`ok: true`** (`0` err / `0` overflow) |
| 10 | **`prod-vesper`** | Dashboard interactivo (IA) | `vjob-c673100986` | 4 | `791 KB` | Video onda de partículas monocromática MP4+WebM (`6s`) + póster + WebP D/M + cola viva interactiva | `8.49 s` | `ok: false` → **`ok: true`** (`0` err / `0` overflow) |
| **Total Lote 2** | **10 proyectos** | **6 arquetipos** | **10 / 10 `completed`** | **41 nuevos** | **`6.04 MB`** | **8 videos MP4+WebM, 3 nuevos `.glb` PBR, 20 WebP D/M, 30 capturas** | **`83.31 s`** *(108.2 s c/ auditoría piloto)* | **10 / 10 `ok: true`** (`0` errores) |

---

## 4. Inventario Consolidado en Web Studio AI (Lote Piloto + Lote 2)

- **Total de proyectos mejorados y verificados:** **15 proyectos** (`5` Piloto + `10` Lote 2), todos con `v1` original preservada y **3 capturas comparativas** (`before-snapshot.webp`, `after-snapshot.webp` escritorio y `after-mobile.webp` móvil `390×844`).
- **Activos propios registrados en `visual_assets`:** **`69` activos** (`14` backgrounds, `12` imágenes escritorio/móvil, `13` videos MP4 + sus equivalentes WebM VP9, `12` pósters locales WebP, `5` modelos 3D binarios `.glb` PBR válidos, `4` texturas WebP, `4` iconos SVG sanitizados, `3` fotografías, `1` foto de producto, `1` ilustración arquitectónica).
- **Modelos 3D binarios glTF 2.0 (`.glb`) verificados con cabecera `glTF` v2:**
  1. `prod-facet/assets/models/facet-smoked-shards.glb`
  2. `prod-kilnhouse/assets/models/halden-vessel-turntable.glb`
  3. `prod-vellum/assets/models/vellum-couture-plinth.glb`
  4. `prod-heliora/assets/models/heliora-solar-core.glb`
  5. `prod-halokit/assets/models/halokit-optical-prism.glb`
- **Estado de calidad visual:** Todos los activos mantienen **`pending_human_review`** hasta aprobación explícita del operador en la interfaz (`VisualAssetPanel`).

---

## 5. Automatización, Vista Comparativa y Reutilización en Design Composer

1. **Cola multimedia auditable (`backend/visual_queue.py` + tabla `visual_production_jobs`):**
   - Endpoints protegidos: `GET /api/visual/queue`, `POST /api/visual/queue/pause`, `POST /api/visual/queue/resume`, `POST /api/visual/queue/enqueue-next` y `POST /api/visual/queue/{job_id}/retry`.
   - Registra estado, motor, modelo, prompt artístico, archivos producidos, duración real en ms, consumo de hardware GPU/RAM, errores, estado de calidad y procedencia.
2. **Vista comparativa ampliada (`frontend/src/components/VisualAssetPanel.tsx`):**
   - Comparación visual **Antes · Después Escritorio (`1440×900`) · Después Móvil (`390×844`)**, inspección inline de imágenes/videos/modelos 3D, edición de especificación artística, regeneración/sustitución validada, panel de adaptadores verificados y controles de pausa/reanudar/encolar de la cola.
3. **Design Composer con reutilización de imágenes, videos y modelos 3D `.glb` (`backend/design_composer.py` + `DesignComposerView.tsx`):**
   - Permite seleccionar imágenes, videos o modelos 3D `.glb` propios desde la biblioteca multimedia; al compilar el sitio empresarial se copian físicamente el `.glb` y su puente WebGL2 dentro de `generated_projects/<slug>/assets/models/`, garantizando exportación en **ZIP 100% independiente**.

---

## 6. Pruebas Técnicas, Seguridad RC1 y Capacidad de Continuidad

| Verificación | Resultado | Evidencia |
|---|---|---|
| **Backend `pytest -v`** | **30 / 30 PASS** (`2.73 s`) | 20 pruebas RC1 + 10 pruebas de Engine 1.0 y 2.0 en `backend/tests/test_visual_engine.py` |
| **Frontend `npm test`** | **6 / 6 PASS** (`94 ms`) | Sesión segura, origen aislado `127.0.0.1:8001` y bloqueo de path traversal |
| **Frontend `tsc -b && vite build`** | **PASS** (`2.15 s`) | Compilación TypeScript estricta sin errores |
| **Chrome headless (`validator.mjs`)** | **15 / 15 PASS** | 5 Piloto + 10 Lote 2 con `0` console errors, `0` page errors y `0` overflow (`D/T/M`) |
| **Seguridad RC1** | **Intacta** | Cookie de operador requerida (`401` sin sesión en `/api/visual/adapters` y `/api/visual/queue`), localhost-only, previews aislados en `:8001` |

### Recursos pendientes y continuidad por lotes
- **Pendientes prioritarios `P1_specialized_media`:** `64` proyectos (ya con especificación artística en `visual_specs`).
- **Pendientes prioritarios `P2_human_review`:** `9` proyectos.
- **Total de diseños pendientes sin activos multimedia aún:** `369` de `384` ejecutables.
- **Continuidad operativa:** Desde la UI (`Encolar +5 prioritarios`) o vía `POST /api/visual/queue/enqueue-next` es posible encolar, pausar, reanudar y reintentar los siguientes lotes progresivamente con total trazabilidad.
