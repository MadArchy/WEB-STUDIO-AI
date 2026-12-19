# VANTIX V2.0 RC1 — Informe de Production Readiness

**Fecha:** 2026-12-18  
**Proyecto:** `C:\Users\user\Desktop\set de paginas web\agencia-web` (`vantix-digital-studio@2.0.0`)  
**Staging local activo:** `http://localhost:5173/` (dev) · `http://127.0.0.1:4173/` (preview `dist/`)  
**Estado de compuerta `npm run check:prod`:** **12 bloqueos activos (6 datos empresariales pendientes del propietario + 6 videos MP4 pendientes de sustitución propia; 6/6 pósters externos ya sustituidos por activos locales propios de VANTIX).**

---

## 1. Estado Individual de los 12 Bloqueos

| ID | Bloqueo (`check-production-readiness.mjs`) | Categoría | Estado Actual | Qué Falta para Cerrarlo |
| :-: | :--- | :--- | :---: | :--- |
| **B01** | `VITE_WHATSAPP_PHONE` | Configuración empresarial | **Pendiente (propietario)** | Ingresar número comercial real en `.env.production` (8–15 dígitos, sin `+`). |
| **B02** | `VITE_CONTACT_EMAIL` | Configuración empresarial | **Pendiente (propietario)** | Ingresar correo corporativo real en `.env.production`. |
| **B03** | `VITE_SITE_URL` | Configuración empresarial | **Pendiente (propietario)** | Ingresar dominio final con `https://` y sin `/` final. |
| **B04** | `VITE_LEGAL_NAME` | Titularidad legal | **Pendiente (propietario)** | Ingresar razón social o nombre legal del titular. |
| **B05** | `VITE_LEGAL_TAX_ID` | Titularidad legal | **Pendiente (propietario)** | Ingresar NIT / RFC / EIN / CIF o identificación tributaria. |
| **B06** | `VITE_LEGAL_ADDRESS` | Titularidad legal | **Pendiente (propietario)** | Ingresar domicilio fiscal o dirección legal. |
| **B07** | Video del Hero (`agency.ts` · `mediaRights`) | Recursos multimedia | **Parcial (póster propio listo; MP4 pendiente)** | Producir `/media/videos/hero-scroll.mp4` propio, actualizar `heroScrollVideoUrl` y cambiar `status: 'cleared'`. |
| **B08** | Demo `emberbun` (`demos.ts` · `rights`) | Recursos multimedia | **Parcial (póster propio listo; MP4 pendiente)** | Producir `/media/videos/emberbun.mp4` propio, actualizar `videoUrl` y cambiar `status: 'cleared'`. |
| **B09** | Demo `novu-couture` (`demos.ts` · `rights`) | Recursos multimedia | **Parcial (póster propio listo; MP4 pendiente)** | Producir `/media/videos/novu-couture.mp4` propio, actualizar `videoUrl` y cambiar `status: 'cleared'`. |
| **B10** | Demo `harborlux` (`demos.ts` · `rights`) | Recursos multimedia | **Parcial (póster propio listo; MP4 pendiente)** | Producir `/media/videos/harborlux.mp4` propio, actualizar `videoUrl` y cambiar `status: 'cleared'`. |
| **B11** | Demo `nightward-saas` (`demos.ts` · `rights`) | Recursos multimedia | **Parcial (póster propio listo; MP4 pendiente)** | Producir `/media/videos/nightward-saas.mp4` propio, actualizar `videoUrl` y cambiar `status: 'cleared'`. |
| **B12** | Demo `solvane-health` (`demos.ts` · `rights`) | Recursos multimedia | **Parcial (póster propio listo; MP4 pendiente)** | Producir `/media/videos/solvane-health.mp4` propio, actualizar `videoUrl` y cambiar `status: 'cleared'`. |

---

## 2. Fase 1 — Configuración Empresarial Pendiente (6 Variables)

Todas las variables son **públicas de cliente** (se incrustan en el bundle de Vite); **no debe colocarse ninguna contraseña, token ni clave privada**. Se configuran copiando `.env.example` como `.env.production` (ignorado por `.gitignore`) o en el panel de variables de entorno del hosting (Vercel / Netlify / Cloudflare Pages).

| Variable Exacta | Finalidad | Formato Requerido (`check-production-readiness.mjs`) | Archivo de Configuración | Dato que Debe Proveer el Propietario |
| :--- | :--- | :--- | :--- | :--- |
| `VITE_WHATSAPP_PHONE` | Destino de todos los enlaces `https://wa.me/<tel>?text=...` | Solo dígitos `^\d{8,15}$`, con indicativo de país, sin `+`, espacios ni guiones. Distinto al placeholder `573001234567`. | `.env.production` (leído en `src/config/agency.ts:7`) | Número oficial de WhatsApp Business de VANTIX. |
| `VITE_CONTACT_EMAIL` | Destino de enlaces `mailto:` en Contacto y Footer | Correo válido `^[^\s@]+@[^\s@]+\.[^\s@]{2,}$`. Distinto al placeholder `contacto@vantixstudio.com`. | `.env.production` (leído en `src/config/agency.ts:8`) | Casilla corporativa activa que atenderá cotizaciones. |
| `VITE_SITE_URL` | Dominio canónico de publicación y futuro sitemap | URL con `https://`, dominio con TLD y **sin** barra `/` final (`^https:\/\/[^\s/]+\.[^\s/]+`). | `.env.production` (leído en `src/config/agency.ts:9`) | Dominio oficial contratado (ej. `https://vantixstudio.com`). |
| `VITE_LEGAL_NAME` | Identificación del titular en Footer y avisos legales | Cadena no vacía. | `.env.production` (leído en `src/config/agency.ts:10`, mostrado en `Footer.tsx:148`) | Razón social o nombre legal completo del responsable. |
| `VITE_LEGAL_TAX_ID` | Identificación tributaria en Footer | Cadena no vacía. | `.env.production` (leído en `src/config/agency.ts:11`, mostrado en `Footer.tsx:149`) | NIT, RFC, EIN, CIF o documento tributario vigente. |
| `VITE_LEGAL_ADDRESS` | Domicilio legal en Footer | Cadena no vacía. | `.env.production` (leído en `src/config/agency.ts:12`, mostrado en `Footer.tsx:150`) | Ciudad, país y dirección comercial o fiscal. |

---

## 3. Fase 2 — Inventario de los 6 Recursos Audiovisuales Externos y Plan de Sustitución

### Evidencia de Autorización Comercial (común a los 6 videos MP4)
Al inspeccionar los Términos de Uso oficiales en `https://motionsites.ai/terms`:
- **Permitido:** *"You may copy prompt text and source code into your own projects, modify them, build with them, and publish or sell the websites and apps you create with them."*
- **Restringido:** *"The website itself — the prompt library, text, video backgrounds, design, and branding — is owned by MotionSites AI... Don't republish the prompt library or its content anywhere on the web."*
- **Conclusión jurídica/técnica:** No existe evidencia de autorización para hacer *hotlink* o redistribuir comercialmente los 6 archivos `.mp4` alojados en `d8j0ntlcm91z4.cloudfront.net` (además pesan **45.97 MB** combinados). Por ello **se mantiene `status: 'pending'`** hasta sustituir los 6 MP4 por videos propios alojados en `/public/media/videos/` o CDN propio.

---

### 3.1. Inventario Detallado de los 6 Recursos

| # | Recurso | URL Original del Video MP4 (CDN externo) | Ubicación en Proyecto | Formato / Dimensiones / Duración / Peso | Función Visual y Dependencias | Póster Propio Ya Integrado |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Hero 3D Scroll** | `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20260729_102822_0e6c87e8-c141-4744-bf32-ad30db296371.mp4` | `src/config/agency.ts:18` | `video/mp4` (H.264), `1920×1080`, `~5s`, `10.08 MB` | Fondo fijo a pantalla completa controlado por scroll (28 frames en `<canvas>`). Depende de `ScrollVideoBackground.tsx`, `useMotionPreference.ts`. | `/media/posters/hero-poster.svg` (`1.48 kB`, propio) |
| **2** | **Demo: Ember & Bun 3D** | `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261212_185835_f1253cbc-996a-490c-905d-677c6da14425.mp4` | `src/data/demos.ts:65` | `video/mp4` (H.264), `1920×1080`, `4.24s`, `2.73 MB` | Demo categoría *Restaurantes* en tarjeta y modal Desktop/Mobile. Depende de `SmartVideo.tsx`, `IndustryShowcase.tsx`. | `/media/posters/emberbun-poster.jpg` (`630 kB`, propio) |
| **3** | **Demo: Novu Couture** | `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261107_145142_a39216fc-13cf-4ce3-baf8-d9bdbfd5f955.mp4` | `src/data/demos.ts:90` | `video/mp4` (H.264), `1280×720`, `10.04s`, `8.77 MB` | Demo categoría *E-Commerce* en tarjeta y modal Desktop/Mobile. Depende de `SmartVideo.tsx`, `IndustryShowcase.tsx`. | `/media/posters/novu-poster.jpg` (`586 kB`, propio) |
| **4** | **Demo: Harborlux Penthouse** | `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261117_063355_a600befc-45d6-4a32-9db6-9d6565a89609.mp4` | `src/data/demos.ts:115` | `video/mp4` (H.264), `1276×720`, `5.04s`, `10.74 MB` | Demo categoría *Inmobiliaria* en tarjeta y modal Desktop/Mobile. Depende de `SmartVideo.tsx`, `IndustryShowcase.tsx`. | `/media/posters/harborlux-poster.jpg` (`755 kB`, propio) |
| **5** | **Demo: Nightward Cloud AI** | `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261205_061330_6f7ef758-7bc7-48b9-a65e-31c47deb6927.mp4` | `src/data/demos.ts:140` | `video/mp4` (H.264), `1440×1440`, `4.24s`, `2.53 MB` | Demo categoría *SaaS & IA* en tarjeta y modal Desktop/Mobile. Depende de `SmartVideo.tsx`, `IndustryShowcase.tsx`. | `/media/posters/nightward-poster.jpg` (`466 kB`, propio) |
| **6** | **Demo: Solvane Med & Biotech** | `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261201_153246_e82ad014-d624-4cfb-8c32-fa968f07f47f.mp4` | `src/data/demos.ts:165` | `video/mp4` (H.264), `1920×1080`, `10.00s`, `11.12 MB` | Demo categoría *Salud* en tarjeta y modal Desktop/Mobile. Depende de `SmartVideo.tsx`, `IndustryShowcase.tsx`. | `/media/posters/solvane-poster.jpg` (`515 kB`, propio) |

---

### 3.2. Especificaciones y Prompts Originales para Producir los 6 Videos MP4 Propios

Los **5 pósters fotorrealistas ya generados en `public/media/posters/*.jpg`** están diseñados como **primer fotograma (*Image-to-Video*)** para herramientas con licencia comercial (Veo 3, Runway Gen-4, Kling Commercial o Blender/Cinema4D).

**Estándar técnico obligatorio para los 6 MP4 sustitutos (`public/media/videos/`):**
- **Resolución:** `1280×720` (16:9) · **Duración:** `5–6s` bucle suave · **FPS:** `24 fps` · **Audio:** sin pista de audio (`-an`) · **Peso objetivo:** `≤ 2.2 MB` por video (`~12 MB` totales en lugar de `46 MB`).
- **Comando `ffmpeg` recomendado (H.264 compatible universal + `faststart`):**
  ```bash
  ffmpeg -i input.mp4 -an -vf "scale=1280:-2" -r 24 -c:v libx264 -profile:v high -crf 24 -pix_fmt yuv420p -movflags +faststart public/media/videos/<slug>.mp4
  ```

**Prompts originales de producción (VANTIX propios):**
1. **`hero-scroll.mp4` (`public/media/videos/hero-scroll.mp4`):**
   > *"Cinematic slow dolly-in and gentle 30-degree orbital camera glide around a suspended obsidian glass hexagonal architectural monolith with thin luminous electric cyan (#22D3EE) and sky-blue (#38BDF8) fiber-optic light rings breathing softly in dark volumetric mist (#05060A). Keep left third dark and clean for typography. Seamless 6-second loop, 24fps, no text."*
2. **`emberbun.mp4` (Image-to-Video desde `public/media/posters/emberbun-poster.jpg`):**
   > *"Smooth dark-studio culinary commercial shot: subtle steam rising, gentle slow-motion camera orbit around the gourmet double smash burger on dark obsidian stone, warm amber rim light glinting off melted cheddar, crisp shallow depth of field, seamless 5-second loop, no text."*
3. **`novu-couture.mp4` (Image-to-Video desde `public/media/posters/novu-poster.jpg`):**
   > *"Luxury editorial fashion film: slow steady arc camera move around the sculptural ivory-and-obsidian avant-garde coat in a minimalist concrete gallery, subtle fabric motion and soft architectural light sweep, 24fps seamless 6-second loop, no text."*
4. **`harborlux.mp4` (Image-to-Video desde `public/media/posters/harborlux-poster.jpg`):**
   > *"Nocturnal luxury real-estate film: gentle rain streaks falling softly across a glowing metropolitan skyline seen from the wet basalt penthouse balcony, subtle shimmer on reflective dark stone, slow cinematic push-in, seamless 6-second loop, no text."*
5. **`nightward-saas.mp4` (Image-to-Video desde `public/media/posters/nightward-poster.jpg`):**
   > *"Enterprise SaaS 3D motion: translucent frosted-glass geometric security prism levitating gently while dark indigo and electric cyan (#22D3EE) satin light waves ripple smoothly underneath on a #05060A dark stage, seamless 5-second loop, no text."*
6. **`solvane-health.mp4` (Image-to-Video desde `public/media/posters/solvane-poster.jpg`):**
   > *"Macro biomedical 3D studio render: translucent obsidian-and-pearl glass DNA double helix rotating slowly like a precision glass sculpture with warm amber internal glow and soft cyan rim light, subtle floating micro-particles, seamless 6-second loop, no text."*

---

## 4. Recursos Sustituidos en esta Fase (RC1)

Se eliminaron al **100%** las dependencias externas de imágenes (`images.higgs.ai`) creando e integrando **7 recursos propios locales** en `public/`:

| Archivo Local Creado | Peso | Destino en Código | Resultado |
| :--- | :---: | :--- | :---: |
| `public/media/posters/hero-poster.svg` | `1.48 kB` | `src/config/agency.ts:19` | HTTP `200 OK` |
| `public/media/posters/emberbun-poster.jpg` | `630 kB` | `src/data/demos.ts:66` | HTTP `200 OK` |
| `public/media/posters/novu-poster.jpg` | `586 kB` | `src/data/demos.ts:90` | HTTP `200 OK` |
| `public/media/posters/harborlux-poster.jpg` | `755 kB` | `src/data/demos.ts:114` | HTTP `200 OK` |
| `public/media/posters/nightward-poster.jpg` | `466 kB` | `src/data/demos.ts:138` | HTTP `200 OK` |
| `public/media/posters/solvane-poster.jpg` | `515 kB` | `src/data/demos.ts:162` | HTTP `200 OK` |
| `public/og-vantix.jpg` | `418 kB` | `index.html` (`meta property="og:image"`) | HTTP `200 OK` |

---

## 5. Fase 3 — Evidencias de Validación y Resultado de Compilación

| Comando / Prueba | Resultado | Evidencia Comprobada |
| :--- | :---: | :--- |
| `npm run check:prod` | **BLOQUEADO (esperado, exit `1`)** | Reporta exactamente los **12 bloqueos reales** sin relajar ninguna regla. |
| `npm run build` | **DETENIDO POR COMPUERTA (exit `1`)** | Impide publicar accidentalmente con placeholders o videos `status: 'pending'`. |
| `npm run build:staging` | **APROBADO (exit `0`)** | `tsc -b && vite build` en **`2.65s`** (`dist/index.html` `1.65 kB`, CSS `25.20 kB` / `5.50 kB` gzip, JS `236.96 kB` / `71.24 kB` gzip). |
| **Prueba de carga multimedia (`verify-rc1.mjs` en Chrome)** | **APROBADO** | `higgsRequests: false` (**0 peticiones** a `images.higgs.ai`), `allLocal200: true`, `bad: []`. Las 3 demos visibles cargaron video + póster local; las 2 demos fuera de pantalla cargaron solo póster local (`SmartVideo` lazy loading confirmado). |
| **Verificación de enlaces comerciales (sin envío)** | **APROBADO** | `og:image = "/og-vantix.jpg"`, enlaces `wa.me` y `mailto:` coherentes con `AGENCY_CONFIG` y `footer` renderizando identidad VANTIX sin errores. |

---

## 6. Recomendación Final de Publicación

**Recomendación: MANTENER EN STAGING — NO PUBLICAR AÚN EN PRODUCCIÓN COMERCIAL.**

La aplicación VANTIX V2.0 RC1 está **técnicamente terminada y estabilizada** en staging (`http://localhost:5173/` y `http://127.0.0.1:4173/`), con **0 errores TypeScript**, **0 violaciones WCAG 2.1 AA**, **0 dependencias de imágenes externas** y compuerta estricta de producción operativa.

**Pasos finales que solo dependen del propietario para liberar producción (`npm run build` → exit `0`):**
1. Crear `.env.production` (o cargar en el hosting) con los 6 datos empresariales y legales reales (`VITE_WHATSAPP_PHONE`, `VITE_CONTACT_EMAIL`, `VITE_SITE_URL`, `VITE_LEGAL_NAME`, `VITE_LEGAL_TAX_ID`, `VITE_LEGAL_ADDRESS`).
2. Generar/grabar los 6 videos MP4 propios usando los pósters ya creados en `public/media/posters/` y los prompts de la Sección 3.2, guardarlos en `public/media/videos/`, actualizar sus URLs en `src/config/agency.ts` y `src/data/demos.ts`, y marcar `status: 'cleared'`.
3. Ejecutar `npm run build` (verificará `0` bloqueos y generará `dist/` listo para publicar).
