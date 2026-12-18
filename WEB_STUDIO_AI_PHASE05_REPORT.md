# WEB STUDIO AI — FASE 05 (AMPLIACIÓN DE BIBLIOTECA — LOTE 03)

**Fecha:** 2026-12-18  
**Proyecto:** `c:\Users\user\Desktop\set de paginas web\web-studio-ai`  
**URL Local (Frontend):** `http://localhost:5174/`  
**API Local (FastAPI):** `http://127.0.0.1:8000/api/health`  
**Preservación intacta:** `agencia-web/` (VANTIX), `VL CONSULTING PARTNERS` y los `394` archivos originales de `prompts/` se conservan **100% sin modificaciones**.

---

## 1. Conciliación del Inventario y Cobertura Efectiva

Partiendo de la base de Fases 01–04 (`40` recursos ejecutables + `4` proyectos empresariales personalizados), se procesó el **Lote 03 de 50 recursos pendientes** sin duplicados ni regeneraciones:

| Tipo de Recurso | Total Únicos | Disponibles Antes | Procesados Lote 03 | Disponibles Ahora | Pendientes | Cobertura |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `Dashboard` | 14 | 7 | +7 | **14** | 0 | **100.0%** |
| `Aplicación` | 6 | 4 | +2 | **6** | 0 | **100.0%** |
| `Hero section` | 11 | 2 | +6 | **8** | 3 | **72.7%** |
| `Componente UI` | 50 | 6 | +8 | **14** | 36 | **28.0%** |
| `Landing page` | 218 | 15 | +20 | **35** | 183 | **16.1%** |
| `Sitio completo` | 85 | 6 | +7 | **13** | 72 | **15.3%** |
| `Tutorial` | 4 | 0 | 0 | **0** | 4 | 0.0% |
| **Total Únicos** | **388** | **40** | **+50** | **90** | **298** | **23.2%** |

- **Proyectos totales registrados en SQLite (`projects`):** **94** (`90` recursos del catálogo + `BioNova Diagnostics`, `AetherGrid Energy`, `NovaSolar Industrial` y `VL Consulting Partners`).
- **Duplicados preservados sin regeneración:** `6` (verificados por hash SHA-256).

---

## 2. Métricas de Producción y Consumo de Hardware (Lote 03)

| Métrica | Valor Medido |
| --- | --- |
| Recursos seleccionados / procesados | **50 / 50** |
| Recursos compilados y validados técnicamente (`available`) | **50 / 50 (100%)** |
| Recursos fallidos (`error`) | **0** |
| Miniaturas PNG reales verificadas (`1280×800`) | **50 / 50 (`0` faltantes)** |
| Tiempo total del Lote 03 (50 recursos + Chrome QA 3 viewports) | **169.03 s** (`2m 49s`) |
| Tiempo promedio por recurso | **3,357 ms** (`3.36 s`) |
| GPU física medida (`nvidia-smi`) | **NVIDIA GeForce RTX 3050 (6,144 MiB VRAM)** |
| Consumo VRAM antes → durante/después del lote | **2,538 MiB → 5,341 MiB** (`+2.80 GB`, uso residual `5%`) |

---

## 3. Control de Calidad Visual y Diferenciación Artística

Antes de ejecutar el Lote 03, se amplió [production.py](file:///c:/Users/user/Desktop/set%20de%20paginas%20web/web-studio-ai/backend/production.py) para que cada recurso respete la **polaridad cromática** (`Clean Light` / `Editorial` claro vs `Dark Luxury` oscuro), la **tipografía** (`Editorial Serif` vs sans-serif geométrica vs mono), **layouts diferenciados** (centrado editorial, split-screen, dashboard de comando, showcase interactivo) y **5 motores procedurales Canvas** (`orbital`, `wave`, `particles`, `grid3d`, `bars`).

### Auditoría cuantitativa de diversidad visual (sobre las 50 miniaturas PNG)
- **Temas claros vs oscuros:** `7` recursos en tema claro editorial y `43` en tema oscuro (`brillo medio` entre `7.6` y `231.8`).
- **Colores de acento distintos:** **`48`** colores de acento únicos entre los 50 recursos.
- **Firmas visuales distintas (RGB + motor Canvas):** **`42`** firmas visuales diferenciadas.
- **Errores de consola y desbordamiento responsive (`1440 / 768 / 390`):** **`0` errores / `0` desbordamientos** en los 50 recursos.

### Clasificación Artística: Aprobados vs Revisión Visual Humana
No se considera suficiente compilar sin errores para aprobar la calidad artística:
- **Aprobados técnica y artísticamente (`approved`):** **38 / 50 (76%)** — listos para reutilizarse directamente desde el Creador de Proyectos.
- **Marcados para revisión visual humana (`needs_human_visual_review`):** **12 / 50 (24%)** — funcionan sin errores y son responsive, pero sus prompts originales solicitan escenas WebGL/3D a medida o video *scroll-scrubbing* propietario que una síntesis procedural no sustituye con fidelidad fotográfica al 100%:

| # | Slug | Nombre | Categoría | Motivo de Revisión Humana |
| :-: | --- | --- | --- | --- |
| 1 | `prod-vibecraft` | Vibecraft | Secciones UI | Video scroll-scrubbing propietario (Canvas procedural) |
| 2 | `prod-myth` | Myth | 3D & Experiencias Interactivas | Escena WebGL/3D a medida |
| 3 | `prod-driftlab` | Driftlab | 3D & Experiencias Interactivas | Escena WebGL/3D a medida |
| 4 | `prod-solarly` | Solarly | 3D & Experiencias Interactivas | Escena WebGL/3D a medida |
| 5 | `prod-reelcut` | Reelcut | SaaS & Tecnología | Escena WebGL/3D a medida |
| 6 | `prod-orbe` | Orbe | E-Commerce & Moda | Escena WebGL/3D a medida |
| 7 | `prod-stride` | Stride | Restaurantes & Gastronomía | WebGL/3D + video scroll-scrubbing |
| 8 | `prod-mina` | Mina | Portafolios & Creativos | WebGL/3D + video scroll-scrubbing |
| 9 | `prod-vesper` | Vesper | IA & Automatización | Escena WebGL/3D a medida |
| 10 | `prod-savarra` | Savarra | Viajes & Hospitalidad | WebGL/3D + video scroll-scrubbing |
| 11 | `prod-alpine-tower-ride` | Alpine Tower Ride | Inmobiliaria & Arquitectura | Video scroll-scrubbing propietario |
| 12 | `prod-saltline` | Saltline | Inmobiliaria & Arquitectura | Video scroll-scrubbing propietario |

---

## 4. Administración de la Biblioteca y Reutilización

Cada uno de los 90 recursos ejecutables conserva en SQLite (`prompts`, `projects`, `generation_jobs`) y en su carpeta `generated_projects/<slug>/`:
- Identificador, prompt de origen, categoría, tecnologías, motor utilizado, miniatura (`/thumbnails/<slug>.png`), vista previa (`/previews/<slug>/index.html`), componentes disponibles, estado de validación (`evidence_json` + `visual_qa`), procedencia/permisos y tiempo de generación (`duration_ms`).
- Todos los recursos aprobados están inmediatamente disponibles en `http://localhost:5174/` para seleccionarse como referencias (hasta 5) en el Creador de Proyectos y en el Recomendador Semántico.

---

## 5. Limitaciones Detectadas y Capacidad de Procesar la Colección Restante

### Limitaciones detectadas
1. **Activos 3D GLTF y videos scroll-scrubbing:** Los 12 prompts marcados arriba requieren producción multimedia/3D dedicada (como la realizada en VANTIX RC1) si se desea replicar su propuesta visual exacta sin depender de CDNs externos sin licencia.
2. **Memoria VRAM (RTX 3050 6 GB):** Al combinar Ollama GPU (`1.7 GB`) + Chrome headless, el uso pico llegó a `5,341 / 6,144 MiB` (`86.9%`). Se recomienda procesar la cola de forma secuencial (como ya hace `process_queued_jobs`) y nunca en paralelo con múltiples instancias de Chrome/LLM.

### Capacidad proyectada para los 298 recursos pendientes
- Al ritmo medido real (**`3.36 s/recurso`** en promedio):
  - **298 recursos restantes ≈ `16.7 minutos`** de procesamiento automatizado total, divisibles limpiamente en **6 lotes controlados de 50 recursos** (`~2.8 min` por lote) usando la cola existente con pausa/reanudación y QA visual automático tras cada lote.
