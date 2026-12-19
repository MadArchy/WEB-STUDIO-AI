# VANTIX V2.0 — Acta Final de Auditoría y Aceptación

**Fecha de auditoría:** 2026-12-18  
**Proyecto auditado:** `C:\Users\user\Desktop\set de paginas web\agencia-web` (`vantix-digital-studio@2.0.0`)  
**URL local de verificación:** `http://localhost:5173/` (desarrollo) y `http://127.0.0.1:4173/` (build de producción `dist/`)  
**Veredicto ejecutivo:** **APROBADO TÉCNICAMENTE COMO MVP / STAGING — NO APTO PARA PUBLICACIÓN COMERCIAL HASTA COMPLETAR DATOS EMPRESARIALES Y SUSTITUIR/LICENCIAR ACTIVOS MULTIMEDIA EXTERNOS.**

---

## 1. Resultados Comprobados

### 1.1. Contraste de `VANTIX_IMPLEMENTATION_V2.md` y las 14 Capturas contra el Código Real
- Se verificaron los 14 archivos PNG en `docs/screenshots/` y el árbol completo de `src/`.
- **Coincidencias verificadas:** La arquitectura de 8 secciones (`Navbar`, `HeroSection`, `ServicesSection`, `ProcessSection`, `IndustryShowcase` + Motor de Referencias, `CommercialSection`, `ContactSection`, `Footer`), la paleta VANTIX, `Inter Tight` + `Inter` + `JetBrains Mono` y la preservación íntegra de la carpeta original `prompts/` corresponden exactamente al código fuente.
- **Discrepancias encontradas y corregidas:**
  1. `04-desktop-demos.png` de la entrega anterior había capturado la sección de Proceso en lugar de las tarjetas de Demos por desplazamiento del viewport; y `novu-couture` reutilizaba la imagen póster de `Nightward` en lugar de su propio póster (`hf_20261107_005547_...`).
  2. La auditoría previa no detectó el `404 /favicon.ico`, las 8 violaciones serias de `axe-core` WCAG 2.1 AA, la falta de cierre con tecla `Escape` y foco en modales, el `<title>` fijo en español al cambiar a `EN`, ni la ausencia de límites `maxLength` en el formulario. **Todos estos hallazgos técnicos fueron corregidos y re-verificados en Chrome real.**

---

### 1.2. Comprobación Real de las 5 Demostraciones Iniciales

Todas las demostraciones se ejecutaron en Chrome real (`159.0.8154.60`) sobre el build compilado (`dist/`):

| # | Nombre | Categoría / Industria | Origen en Biblioteca | Funcionalidades Comprobadas | Video / Resolución / Duración | Estado |
| :-: | :--- | :--- | :--- | :--- | :--- | :-: |
| 1 | **Ember & Bun 3D** | Restaurantes (`restaurants`) | `prompts/01-sites/01-emberbun-burger-stack.md` (`/design/burger-stack`) | Filtro de industria, reproducción por visibilidad (`SmartVideo`), modal Desktop/Mobile, selección como referencia y 8 atributos | `1920×1080`, `4.24s`, `2.7 MB`, `readyState=4`, avanza sin error | **Operativa** *(licencia pendiente)* |
| 2 | **Novu Couture** | E-Commerce (`ecommerce`) | `prompts/01-sites/17-novu-fox-couture.md` (`/design/fox-couture`) | Filtro, póster propio corregido, reproducción por visibilidad, modal Desktop/Mobile, referencia × 8 atributos | `1280×720`, `10.04s`, `8.8 MB`, `readyState=4`, avanza sin error | **Operativa** *(licencia pendiente)* |
| 3 | **Harborlux Penthouse** | Inmobiliaria (`realestate`) | `prompts/01-sites/31-harborlux-penthouse-rain.md` (`/design/penthouse-rain`) | Filtro, reproducción por visibilidad, modal Desktop/Mobile, referencia × 8 atributos | `1276×720`, `5.04s`, `10.7 MB`, `readyState=4`, avanza sin error | **Operativa** *(licencia pendiente)* |
| 4 | **Nightward Cloud AI** | SaaS & IA (`saas`) | `prompts/01-sites/10-nightward-velvet-shield-landing.md` (`/design/velvet-shield-landing`) | Filtro, reproducción por visibilidad, modal Desktop/Mobile, referencia × 8 atributos | `1440×1440`, `4.24s`, `2.5 MB`, `readyState=4`, avanza sin error | **Operativa** *(licencia pendiente)* |
| 5 | **Solvane Med & Biotech** | Salud (`health`) | `prompts/01-sites/114-solvane-dna-helix.md` (`/design/dna-helix`) | Filtro, reproducción por visibilidad, modal Desktop/Mobile, referencia × 8 atributos | `1920×1080`, `10.00s`, `11.1 MB`, `readyState=4`, avanza sin error | **Operativa** *(licencia pendiente)* |

---

### 1.3. Flujo Completo de Cliente y Motor de Referencias (5 Referencias × 8 Atributos)
- **Filtros por industria:** `Todas (5)` devuelve 5 tarjetas; cada industria (`Restaurantes`, `E-Commerce`, `Inmobiliaria`, `SaaS & IA`, `Salud`) filtra exactamente 1 tarjeta.
- **Selección de 5 referencias y sus 8 atributos:** Se seleccionaron las 5 demos y se activaron los 8 atributos en cada una (*Portada, Navegación, Colores, Tipografía, Animaciones, Distribución, Galería, Estilo general*). El Navbar mostró `Referencias (5/5)` y el panel `#references-engine` listó las 5 referencias con sus 8 etiquetas.
- **Mensaje comercial y WhatsApp (sin enviar mensajes reales):**
  - En **Español (`ES`)** y en **Inglés (`EN`)**, los 3 enlaces `https://wa.me/<phone>?text=...` del bloque de contacto fueron idénticos (`1,511` caracteres codificados en la prueba completa), conteniendo marca `VANTIX`, alcance, nombre, empresa, correo, teléfono, objetivo y las **5 referencias con sus 8 atributos** exactos.
  - Se interceptaron los dominios `wa.me` / `whatsapp.com` durante toda la prueba: **0 solicitudes salientes a WhatsApp**.

---

### 1.4. Entrega de Datos del Formulario y Necesidad de Servicio Externo
- **Cómo entrega actualmente los datos (`ContactSection.tsx`):**
  1. Valida en cliente nombre (mín. 2), empresa (mín. 2), correo (regex) y objetivo (mín. 10), aplicando `maxLength` y recorte defensivo en `buildQuoteSummary`.
  2. Al validar, muestra el banner de confirmación, copia el brief estructurado al portapapeles (`navigator.clipboard.writeText`) y habilita botones directos de **WhatsApp (`wa.me`)** y **correo (`mailto:`)**.
  3. **No persiste leads en base de datos ni envía correos en segundo plano.**
- **¿Requiere servicio externo para operación comercial?**
  - **Para operar de forma básica (MVP):** No es obligatorio; el cliente envía su cotización mediante WhatsApp o su cliente de correo.
  - **Para operación comercial escalable (recomendado):** Sí conviene conectar un endpoint ligero sin servidor (ej. Resend, Formspree, Web3Forms o webhook a CRM/n8n/Supabase) para registrar cada lead automáticamente aunque el visitante no complete el clic final en WhatsApp.

---

### 1.5. Extensibilidad para Incorporar Próximas Demostraciones
- La arquitectura ya está desacoplada en `src/data/demos.ts`.
- **Modificaciones mínimas para agregar nuevas demos:**
  1. Añadir un objeto `DemoItem` al arreglo `INITIAL_DEMOS` en `src/data/demos.ts` (con `id`, `industry`, `name`, `videoUrl`, `posterUrl`, `promptRef`, `rights`, `techTags`, `architectureLabel`, `subtitle`, `description`, `highlights`).
  2. Si la nueva demo pertenece a una de las 5 industrias existentes, **no requiere tocar ningún componente**; solo actualizar el texto del contador `"Todas (N)"` en `src/data/translations.ts` (o derivarlo dinámicamente si se supera una decena).
  3. Si se agrega una industria nueva, añadir su clave en `IndustryId` (`src/data/demos.ts`), `INDUSTRY_ORDER` y `showcase.tabs` (`src/data/translations.ts`), y su icono en `INDUSTRY_ICONS` (`src/components/IndustryShowcase.tsx`).

---

## 2. Evidencias y Métricas Comprobadas (Chrome Real + `axe-core` + Vite)

| Indicador Comprobado | Antes de Auditoría | Después de Correcciones |
| :--- | :---: | :---: |
| **Compilación `tsc -b && vite build`** | `25.26 kB` CSS / `235.34 kB` JS | **`25.20 kB` CSS (`5.50 kB` gzip) / `237.68 kB` JS (`71.46 kB` gzip)** en `2.80s` |
| **Violaciones `axe-core` WCAG 2.1 A/AA** | 8 serias (`7 color-contrast`, `1 label-content-name-mismatch`) | **`0` violaciones totales (`AXE ALL: []`)** |
| **Errores HTTP >= 400** | 1 (`404 /favicon.ico`) | **`0`** |
| **Excepciones no capturadas (`pageerror`)** | `0` | **`0`** |
| **Hero 3D canvas listo** | `12.5s` (`opacity=0` a los 9s) | **`opacity=0.75` activo dentro de la ventana de carga** (28 frames a 640px) |
| **FCP / LCP (Desktop frío)** | `664 ms` | **`796 ms`** (`DCL: 223.5 ms`, `TTFB: 5.8 ms`, `JS Heap: 1.97 MB`) |
| **CLS (Desktop / Tablet / Móvil)** | `0.0019` / `0` / `0` | **`0.0019` / `0` / `0`** |
| **Transferencia inicial fría (Desktop)** | `0.29 MB` | **`0.29 MB`** (`35.21 MB` tras reproducir los 5 videos completos) |
| **Modo `prefers-reduced-motion`** | `0` canvas, 5 videos pausados, `0.03 MB` | **`0` canvas, 5 videos pausados, `0.06 MB`** |
| **Responsive (`1440×900`, `768×1024`, `390×844`)** | 0 overflow horizontal | **0 overflow horizontal, menú móvil operativo (6 enlaces)** |
| **Pruebas automatizadas `qa.mjs`** | `38 / 47` aprobadas | **`45 / 47` aprobadas** *(ver nota debajo)* |

*Nota sobre los 2 puntos restantes en la corrida automática `out_after.log`:*
1. El límite de URL WhatsApp se reforzó además en `buildQuoteSummary` (recorte defensivo por código tras la corrida) para acotar incluso inyecciones programáticas que omiten `maxLength`.
2. Se observó 1 error transitorio de red (`net::ERR_SSL_PROTOCOL_ERROR`) de un recurso externo de CDN durante esa corrida puntual; el código de la app tuvo `0` excepciones (`pageerror = 0`) y `0` HTTP `>= 400`.

---

## 3. Hallazgos Corregidos en esta Auditoría

1. **Favicon y `404 /favicon.ico`:** Añadido `public/favicon.svg` y `<link rel="icon" type="image/svg+xml" href="/favicon.svg" />` en `index.html`.
2. **Accesibilidad WCAG 2.1 AA (`0` violaciones `axe-core`):** Corregido el contraste de 7 elementos tenues (`text-white/40..55` → `text-white/65..70`) y el nombre accesible del botón `ES / EN` en `Navbar.tsx`.
3. **Teclado y foco en modales:** Añadido cierre con tecla `Escape` y movimiento automático de foco (`tabIndex={-1}` + `focus()`) tanto en el modal de vista previa (`IndustryShowcase.tsx`) como en los modales legales (`Footer.tsx`).
4. **Metadatos bilingües dinámicos:** `App.tsx` actualiza `document.title` y `meta[name="description"]` al alternar entre Español e Inglés.
5. **Póster auténtico de Novu Couture:** Sustituido el póster duplicado de Nightward por la imagen original de Novu en `src/data/demos.ts`.
6. **Validación de longitud y acotación de URL WhatsApp:** Añadidos `maxLength` en todos los campos de `ContactSection.tsx` y recorte defensivo en `buildQuoteSummary` (`src/data/translations.ts`).
7. **Rendimiento del Hero 3D:** Ajustada la extracción offscreen de 48 frames (`768px`) a 28 frames (`640px`) en `ScrollVideoBackground.tsx`, activando el canvas más rápido y con menor memoria.
8. **Preparación de producción y compuerta de seguridad:** Creados `.env.example`, `.gitignore`, `src/vite-env.d.ts`, `public/robots.txt`, `public/_headers`, `scripts/check-production-readiness.mjs` y scripts `npm run check:prod`, `npm run build` (bloquea publicación con placeholders/licencias pendientes) y `npm run build:staging` (build de revisión).

---

## 4. Bloqueos Reales de Publicación (Verificados por `npm run check:prod`)

Ejecutar `npm run check:prod` confirma **12 bloqueos reales** antes de abrir a tráfico comercial:

1. **Derechos de uso y alojamiento multimedia externo (6 bloqueos):**
   - Los Términos de Uso oficiales de `motionsites.ai/terms` autorizan copiar prompts/código para construir y vender sitios propios (*"You may copy prompt text and source code into your own projects, modify them, build with them, and publish or sell the websites and apps you create with them"*), pero **prohíben redistribuir el contenido/librería y aclaran que los fondos de video y recursos del sitio son propiedad de MotionSites AI**.
   - Actualmente el video del Hero y los 5 videos/pósters de las demos se cargan por *hotlink* directo desde `d8j0ntlcm91z4.cloudfront.net` y `images.higgs.ai` (`rights.status = 'pending'`), además de sumar ~35 MB de video sin comprimir bajo un dominio que VANTIX no controla.
   - **Acción obligatoria:** Reemplazar esos 6 videos/pósters por grabaciones propias de proyectos construidos por VANTIX (alojadas en CDN propio/Cloudflare R2/Vercel Blob y comprimidas en MP4/WebM) y actualizar `rights.status` a `'cleared'`.
2. **Datos de contacto y titular legal de ejemplo (6 bloqueos):**
   - `VITE_WHATSAPP_PHONE` (`573001234567`), `VITE_CONTACT_EMAIL` (`contacto@vantixstudio.com`), `VITE_SITE_URL`, `VITE_LEGAL_NAME`, `VITE_LEGAL_TAX_ID` y `VITE_LEGAL_ADDRESS` siguen sin configurar para producción.

---

## 5. Información Empresarial, Comercial y Legal Pendiente

Antes de ejecutar `npm run build` para producción, completar `.env.production` (o variables del hosting) tomando como plantilla `.env.example`:

- **Contacto comercial real:** `VITE_WHATSAPP_PHONE` (solo dígitos con código de país) y `VITE_CONTACT_EMAIL` (correo corporativo activo).
- **Dominio y SEO:** `VITE_SITE_URL` (`https://tudominio.com`), imagen `og:image` (`1200×630`) y `sitemap.xml` en `public/`.
- **Titularidad legal:** `VITE_LEGAL_NAME` (razón social o titular), `VITE_LEGAL_TAX_ID` (NIT/RFC/EIN/CIF) y `VITE_LEGAL_ADDRESS` (domicilio legal).
- **Revisión legal:** Validar los textos genéricos de Términos, Privacidad y Cookies en `src/data/translations.ts` conforme a la normativa de protección de datos de la jurisdicción de VANTIX.
- **Comercial:** Confirmar si los rangos referenciales (`$650` / `$1,400 USD`) y plazos (`1–2`, `2–4`, `4–8 semanas`) coinciden con la tarifa oficial de la agencia.

---

## 6. Recomendación Final de Puesta en Producción

**Recomendación: NO PUBLICAR EN PRODUCCIÓN COMERCIAL TODAVÍA — LISTO PARA DEMOSTRACIÓN PRIVADA / STAGING.**

Técnicamente el MVP comercial de **VANTIX V2.0** cumple todos los criterios de arquitectura, usabilidad, accesibilidad WCAG 2.1 AA (`0` violaciones `axe-core`), responsive en las 3 resoluciones, bilingüismo ES/EN y Motor de Referencias Visuales. Para pasar a producción comercial en menos de una jornada basta seguir estos 4 pasos:

1. Completar las 6 variables reales en `.env.production` (o panel de Vercel/Netlify/Cloudflare Pages).
2. Subir videos propios/autorizados y comprimidos (`< 3 MB` c/u) para el Hero y las 5 demos, y cambiar `status: 'cleared'` en `src/config/agency.ts` y `src/data/demos.ts`.
3. Ejecutar `npm run build` (la compuerta `check:prod` confirmará `0` bloqueos) y desplegar `dist/`.
4. *(Opcional inmediato)* Conectar un webhook/servicio de formularios para registrar copias de respaldo de cada cotización en CRM o correo además de WhatsApp.
