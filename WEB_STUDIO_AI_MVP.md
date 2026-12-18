# WEB STUDIO AI — FASE 01 (MVP OPERATIVO)

**Fecha:** 2026-12-18  
**Proyecto independiente:** `c:\Users\user\Desktop\set de paginas web\web-studio-ai`  
**URL Local (Frontend):** `http://localhost:5174/`  
**API Local (FastAPI):** `http://127.0.0.1:8000/` (`GET /api/health`)  
**Estado:** Operativo, compilado y validado extremo a extremo (`0` errores de consola, `0` errores de página, `0` desbordamiento horizontal en Desktop/Tablet/Móvil).

---

## 1. Integridad del Entorno y Aislamiento

- **Biblioteca original intacta:** `c:\Users\user\Desktop\set de paginas web\prompts` se lee únicamente en modo de solo lectura (`394` archivos `.md` intactos).
- **VANTIX intacto:** `c:\Users\user\Desktop\set de paginas web\agencia-web` no fue modificado.
- **Privacidad y derechos:** El texto completo de los prompts originales permanece estrictamente privado en disco local; la interfaz muestra únicamente metadatos técnicos estructurados, paletas y vistas previas generadas con visuales procedurales propios (Canvas/CSS/SVG) con `0` enlaces a CDNs externos sin licencia.

---

## 2. Auditoría e Indexación de la Biblioteca de Prompts

Se indexaron **394 archivos Markdown** en SQLite (`backend/data/web_studio.db`) agrupados en **4 colecciones** y **15 categorías**:

| Colección | Archivos `.md` |
| --- | ---: |
| `01-sites` | 316 |
| `03-sections` | 59 |
| `02-dashboards-apps` | 14 |
| `04-academy` | 5 |
| **Total indexado** | **394** |

### Distribución por categoría (15 categorías)

1. `Secciones UI` (59)
2. `SaaS & Tecnología` (49)
3. `Websites & Landing Pages` (45)
4. `E-Commerce & Moda` (45)
5. `Portafolios & Creativos` (35)
6. `Agencias & Estudios` (27)
7. `3D & Experiencias Interactivas` (26)
8. `Restaurantes & Gastronomía` (25)
9. `IA & Automatización` (20)
10. `Viajes & Hospitalidad` (17)
11. `Dashboards & Apps` (14)
12. `Salud & Bienestar` (13)
13. `Inmobiliaria & Arquitectura` (7)
14. `Finanzas & Fintech` (7)
15. `Academy Tutorials` (5)

### Metadatos extraídos por cada Markdown (11 campos)

El indexador ([indexer.py](file:///c:/Users/user/Desktop/set%20de%20paginas%20web/web-studio-ai/backend/indexer.py)) extrae automáticamente y almacena en SQLite:
1. Nombre
2. Categoría (principal y secundarias)
3. Tecnologías
4. Componentes visuales
5. Colores (códigos HEX detectados)
6. Tipografías
7. Estilo
8. Animaciones
9. Dependencias
10. Estado de generación (`indexed` / `generated`)
11. Procedencia y permisos de uso

---

## 3. Cinco Páginas Ejecutables Generadas por Categoría

Se generaron 5 sitios web ejecutables aislados en `generated_projects/`, registrados automáticamente en SQLite (`generation_status = 'generated'`) y con miniaturas PNG reales capturadas en Chrome headless (`thumbnails/`):

| Slug | Nombre | Categoría | Miniatura PNG | Vista Aislada |
| --- | --- | --- | --- | --- |
| `demo-ember-bun` | Ember & Bun | Restaurantes & Gastronomía | `demo-ember-bun.png` (227 KB) | `/previews/demo-ember-bun/index.html` |
| `demo-novu-couture` | Novu Couture | E-Commerce & Moda | `demo-novu-couture.png` (256 KB) | `/previews/demo-novu-couture/index.html` |
| `demo-harborlux` | HarborLux | Inmobiliaria & Arquitectura | `demo-harborlux.png` (239 KB) | `/previews/demo-harborlux/index.html` |
| `demo-nightward` | Nightward | SaaS & Tecnología | `demo-nightward.png` (217 KB) | `/previews/demo-nightward/index.html` |
| `demo-solvane` | Solvane | Salud & Bienestar | `demo-solvane.png` (250 KB) | `/previews/demo-solvane/index.html` |

---

## 4. Arquitectura Técnica

```text
web-studio-ai/
├── backend/
│   ├── db.py                 # Esquema SQLite (tablas prompts y projects)
│   ├── indexer.py            # Parser e indexador de los 394 .md
│   ├── generator.py          # Generador standalone, 5 demos, conector Ollama
│   ├── main.py               # API REST FastAPI + montaje /previews y /thumbnails
│   └── data/web_studio.db    # Catálogo SQLite local
├── frontend/
│   ├── index.html            # Tipografías Inter Tight / Inter / JetBrains Mono + favicon SVG
│   ├── vite.config.ts        # Puerto 5174 + proxy /api, /previews, /thumbnails -> :8000
│   └── src/
│       ├── App.tsx           # Shell Liquid Glass, estado SQLite/Ollama y navegación
│       ├── api.ts            # Cliente REST tipado
│       ├── types.ts          # Interfaces TypeScript y rasgos de referencias
│       └── components/
│           ├── LibraryView.tsx        # Biblioteca visual, buscador, filtros y tarjetas
│           ├── PromptDetailModal.tsx  # Ficha de 11 campos + iframe Desktop/Móvil
│           ├── ComposerView.tsx       # Creador empresarial, carga de docs, 5 refs, motor IA
│           ├── StudioEditorView.tsx   # Vista previa sandboxed, editor HTML, Spec, ZIP
│           ├── ProjectsView.tsx       # Catálogo de proyectos generados/importados
│           └── ImportModal.tsx        # Flujo de importación de proyectos HTML externos
├── generated_projects/       # Directorios independientes por proyecto (index.html, SPECIFICATION.md, ANTIGRAVITY_PROMPT.md, project.json)
└── thumbnails/               # Miniaturas PNG capturadas (1280x800)
```

---

## 5. Funcionalidades Implementadas

1. **Biblioteca Visual (`LibraryView` + `PromptDetailModal`)**
   - Buscador en tiempo real, filtros por Categoría (15), Colección (4), Tecnología y Estado (`Demos` / `Indexados`).
   - Reindexación bajo demanda (`POST /api/reindex`).
   - Modal interactivo con los 11 metadatos extraídos y vista previa aislada en escritorio y móvil (`sandbox="allow-scripts"`).
2. **Creador de Proyectos Empresariales (`ComposerView`)**
   - Formulario empresarial completo (nombre, industria, tagline, propuesta de valor, servicios, contacto, paleta de color, idioma `ES`/`EN`).
   - Carga de hasta 5 documentos corporativos compatibles (`.txt`, `.md`, `.json`, `.csv`) cuyos puntos clave se integran en la web y en `SPECIFICATION.md`.
   - Selección de hasta **5 referencias visuales** con configuración granular por referencia: `Portada / Hero`, `Navegación`, `Colores`, `Tipografía`, `Animaciones`, `Distribución`, `Galería` y `Estilo general`.
3. **Motor Antigravity + Conectividad Local Ollama**
   - **Antigravity Local Builder:** Genera inmediatamente el sitio ejecutable aislado, `SPECIFICATION.md` y `ANTIGRAVITY_PROMPT.md` exportables.
   - **Ollama Local (`http://127.0.0.1:11434`):** Conectividad verificada en vivo (`online: true`, modelos detectados: `gemma4:e2b` y `nomic-embed-text:latest`), utilizable directamente desde el selector de motor para enriquecer el copy comercial localmente.
   - **Flujo Exportar / Importar:** Botón de copia de `ANTIGRAVITY_PROMPT.md` + modal de importación (`POST /api/projects/import`) para incorporar proyectos HTML externos.
4. **Editor en Vivo, Vista Previa Aislada y Exportación ZIP (`StudioEditorView`)**
   - Vista previa aislada con alternador Escritorio (`100%`) / Móvil (`390px`) y apertura en pestaña independiente.
   - Editor de código `index.html` con guardado inmediato (`PUT /api/projects/{slug}/code`) y recarga automática del iframe.
   - Exportación en paquete `.zip` (`GET /api/projects/{slug}/export`) incluyendo `index.html`, `SPECIFICATION.md`, `ANTIGRAVITY_PROMPT.md` y `project.json`.

---

## 6. Resultados de Validación Integral (E2E)

Se ejecutó una prueba automatizada completa en Chrome headless (`verify-web-studio.mjs`) cubriendo desde la consulta de la biblioteca hasta la creación, edición y exportación ZIP de un proyecto empresarial personalizado (**BioNova Diagnostics** con documento `bionova-brief.md` y 3 referencias visuales):

| Prueba | Resultado Verificado |
| --- | --- |
| Compilación TypeScript + Vite (`npm run build`) | **OK** (`2.89s`, `0` errores, `0` vulnerabilidades) |
| Salud del Backend (`/api/health`) | **OK** (`394` prompts, `15` categorías, `Ollama online: true`) |
| Miniaturas cargadas (`naturalWidth > 0`) | **5 / 5 OK** |
| Filtro de búsqueda (`"Ember"`) | **OK** (`6` coincidencias inmediatas) |
| Creación empresarial E2E (`BioNova Diagnostics` + `.md` + 3 refs) | **OK** (`custom-bionova-diagnostics` generado y registrado) |
| Edición de código en vivo (`Guardar y Recargar`) | **OK** (`PUT /api/projects/.../code`) |
| Exportación ZIP (`/api/projects/custom-bionova-diagnostics/export`) | **OK** (`7,352 bytes`, cabecera ZIP válida `PK`) |
| Errores de consola y de página | **0 errores de consola / 0 errores de página** |
| Responsive Desktop (`1440×900`) | **OK** (`horizontalOverflow: false`) |
| Responsive Tablet (`768×1024`) | **OK** (`horizontalOverflow: false`) |
| Responsive Móvil (`390×844`) | **OK** (`horizontalOverflow: false`) |

---

## 7. Limitaciones Actuales y Próximos Pasos (Fase 02)

### Limitaciones conocidas en Fase 01
- Los documentos cargables en el navegador son de texto estructurado (`.txt`, `.md`, `.json`, `.csv`); la extracción de `.pdf` y `.docx` requerirá añadir `pypdf`/`python-docx` en el backend.
- Las miniaturas PNG se generan al crear las demos mediante Chrome headless; los proyectos personalizados recién creados muestran una tarjeta tipográfica hasta ejecutar una captura automática en segundo plano.
- La generación con Ollama en Fase 01 enriquece el copy/tagline sobre la arquitectura determinista para garantizar velocidad y `0` roturas de HTML; la generación completa de código multi-archivo por LLM queda para Fase 02.

### Próximos pasos recomendados
1. **Generación por lotes controlada:** Añadir cola de generación asíncrona para expandir progresivamente las 5 demos iniciales a 25–50 demos ejecutables con captura automática de miniaturas.
2. **Ingesta de PDF/DOCX y embeddings locales:** Utilizar `nomic-embed-text:latest` (ya instalado en Ollama) para búsqueda semántica de los 394 prompts por intención comercial.
3. **Integración con VANTIX:** Conectar el motor de referencias de `agencia-web` con `POST /api/projects/compose` para generar prototipos en vivo a partir de las cotizaciones de clientes.
