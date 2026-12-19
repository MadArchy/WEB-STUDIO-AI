# Investigación Completa de MotionSites.ai (`https://motionsites.ai/`)

## 1. Identidad, Propuesta de Valor y Estructura General

- **Nombre oficial:** MotionSites: Premium AI Website Prompts & 3D Templates
- **Dominio oficial único:** `https://motionsites.ai/` (subdominio de edición: `https://studio.motionsites.ai/`)
- **Operador:** Viktor Oddy (sole trader, contacto público: `viktoroddy@gmail.com`, redes enlazadas en footer: YouTube `@ViktorOddy` y X `@viktoroddy`)
- **Eslogan principal:** *"Fresh Drops Everyday — Unlock your AI Design Superpowers — Stop guessing prompts from scratch. Build award level websites in minutes with our copy-paste templates."*
- **Qué ofrece realmente la plataforma:**
  1. **Prompts de ingeniería inversa de ultra-precisión** (de 3,000 a más de 77,000 caracteres por prompt) que incluyen especificaciones exactas al píxel: tipografías, tokens CSS, curvas `cubic-bezier`, shaders WebGL / Three.js, scrubbing de video por scroll o cursor en `<canvas>`, efectos `.liquid-glass` y URLs directas a los assets reales en CloudFront (`d8j0ntlcm91z4.cloudfront.net`) e imágenes optimizadas (`images.higgs.ai`).
  2. **Secciones UI modulares (`/sections`)** listas para pegar en proyectos React + TypeScript + Tailwind CSS + Framer Motion / `motion/react`.
  3. **Dashboards & Apps (`/dashboards`, `/apps`)** tanto de escritorio como interfaces móviles dentro de frames interactivos.
  4. **Fondos animados en video MP4 (`/backgrounds`)** listos para descargar e incrustar como `<video autoPlay loop muted playsInline>`.
  5. **Servidor MCP oficial (`/mcp`)** para conectar agentes de código (Claude, Claude Code, Cursor, Codex).
  6. **Editor propio con IA (`studio.motionsites.ai`)** y **Academia gratuita (`/academy`)**.

---

## 2. Arquitectura Técnica de los Prompts y Progreso Acumulado de Extracción

Al inspeccionar las páginas de detalle (`/design/<slug>` y `/sections?prompt=<slug>`), cada diseño gratuito ofrece las siguientes capacidades e integraciones:

1. **`Copy full prompt` (Botón Copy Prompt):**
   - Copia al portapapeles el prompt técnico completo en Markdown.
   - Muchos prompts incluyen enlaces directos de producción a videos pre-renderizados en CloudFront (`https://d8j0ntlcm91z4.cloudfront.net/...`) para efectos 3D complejos.
2. **Integración directa con constructores de IA:**
   - **`Build with Google AI Studio`:** Enlace directo a `https://aistudio.google.com/apps?...#prompt=<URL_ENCODED_PROMPT>` con el prompt completo codificado en el hash cuando estás dentro de la cuota diaria gratuita.
   - **`Build with Manus`:** Llama a una función de servidor (`/_serverFn/...`) que genera un archivo temporal `.md` (`https://motionsites.ai/manus/p/<hash>.md`) y abre `manus.im/app` con el prompt adjunto.
   - **`Edit with AI in MotionSites Studio`:** Abre el diseño directamente en `https://studio.motionsites.ai/`.
3. **`Download HTML code` (`1 free Code`):**
   - Permite descargar 1 código fuente HTML gratuito de muestra antes de requerir cuenta/plan.
4. **Sistema multi-variante (`Appearances`):**
   - Varias plantillas incluyen un selector visual llamado **Appearances** que cambia la temática y el prompt del mismo patrón interactivo (`Blendy`, `Stride`, `Matcha Latte`, etc.).
5. **Límite / Cuota Diaria Pública Descubierta (100 prompts/día, reinicio a las `00:00 UTC`):**
   - MotionSites aplica en servidor un límite de **100 copias/vistas de prompts gratuitos por día UTC** para visitantes sin sesión iniciada (*"0 of 100 daily prompt copies left"*).
   - **Progreso acumulado actual (Lotes 1 + 2 + 3):** Ya se han generado **299 archivos `.md` individuales correspondientes a 293 prompts únicos completos (100% íntegros, sin truncar, sumando 4,747,252 caracteres)**:
     - **100%** de las **59 secciones gratuitas (`/sections`)**
     - **100%** de los **14 dashboards/apps gratuitos adicionales (`/dashboards` + `/apps`)**
     - **100%** de los **5 prompts de `/academy`**
     - **221 sitios gratuitos de `/templates/free`** (26 en el Lote 1 + 99 en el Lote 2 + 96 en el Lote 3; en total **226** ítems del catálogo `/templates/free` ya cuentan con su `.md` extraído y solo quedan **111** pendientes para la recta final).

---

## 3. Ecosistema Completo de Páginas y Subpáginas de MotionSites.ai

| Ruta / Subdominio | Nombre | Qué contiene | Estado de Acceso |
| :--- | :--- | :--- | :--- |
| `/` | **Sites (Galería Principal)** | +500 Hero sections y Landing pages filtrables por 16 temas, tipo y precio | Mixto (Gratis + Pro) |
| `/templates/free` | **Free AI Website Templates** | Listado dedicado con **338 diseños gratuitos** (226 extraídos + 111 pendientes + 1 URL `/design/saas-value` 404) | Gratis (límite anónimo 100 copias/día UTC) |
| `/templates/<categoria>` | **12 Páginas SEO por Industria** | `saas` (123), `ecommerce` (92), `agency` (75), `portfolio` (63), `ai` (58), `3d` (56), `restaurant` (38), `finance` (38), `health` (32), `travel` (28), `real-estate` (22), `automotive` (17) | Mixto (Gratis + Pro) |
| `/dashboards` | **Dashboards** | 58 paneles de control e interfaces de software | Mixto (Gratis + Pro) |
| `/apps` | **Apps** | 41 interfaces de aplicaciones web y móviles | Mixto (Gratis + Pro) |
| `/sections` | **Sections Prompt Library** | 130 componentes/secciones UI en 14 categorías (`?prompt=<slug>`) | **59 Gratis (100% extraídos)** / 71 Pro |
| `/backgrounds` | **Animated Backgrounds** | 96 videos MP4 en bucle divididos en 13 temas visuales | **48 MP4 Gratis** / 48 Pro (sin prompts) |
| `/3d-websites` | **3D Websites** | 15 experiencias WebGL / 3D avanzadas destacadas | 100% Pro (`Go Unlimited`) |
| `/templates` | **AI Ready Templates** | 40 plantillas completas multipágina (estilo Lovable) | 100% Pro (redirige a `/unlimited`) |
| `/mcp` | **MotionSites AI MCP** | Servidor MCP (`https://studio.motionsites.ai/api/mcp`) para Claude, Claude Code, Cursor, Codex y otros agentes | Conexión gratuita; catálogo completo requiere plan pago + OAuth |
| `/academy` | **MotionSites Academy** | 6 tutoriales escritos/en video + 4 videos adicionales en YouTube para crear webs 3D y animadas con IA | **100% Gratis (5 prompts extraídos)** |
| `studio.motionsites.ai` | **MotionSites Studio** | Editor visual asistido por IA para personalizar plantillas directamente | Freemium / Créditos incluidos en planes anuales y Lifetime |
| `/unlimited` | **Planes y Precios** | Suscripciones trimestrales, anuales, Lifetime y paquetes sueltos de prompts | Página pública de precios |
| `/affiliates` | **Programa de Afiliados** | 40% de comisión, ventana de atribución de 30 días, registro $0, pagos por Wise / PayPal / SWIFT / transferencia local | Público |
| `/public-contact` | **Contacto** | Formulario oficial de soporte y consultas | Público |

---

## 4. Planes, Precios, Paquetes y Cupones Detectados (`/unlimited`)

### Suscripciones y Acceso Total
| Plan | Precio | Condiciones y Beneficios Incluidos |
| :--- | :--- | :--- |
| **3 Months (Trimestral)** | **$129 USD** cada 3 meses | Uso justo de 3 copias Pro/día, código fuente HTML/React, Apps, Animated Backgrounds, Sections, +40 Lovable Templates, MotionSites MCP, Comunidad y soporte prioritario. |
| **Yearly Access (Anual)** | **$279 USD / año** | **Prompts ilimitados** + **$10 USD en créditos de MotionSites Studio** + todo lo incluido en el plan trimestral. |
| **Lifetime Access (Vitalicio)** | **$399 USD** pago único *(precio regular $759)* | 1 miembro, **prompts ilimitados de por vida**, **$10 USD en créditos de Studio**, actualizaciones vitalicias y acceso anticipado. |

### Paquetes Sueltos (`Prompt Packs` — Pago único sin suscripción)
- **2 prompts:** `$49 USD`
- **5 prompts:** `$99 USD`
- **10 prompts:** `$149 USD`

### Promociones / Banners Observados en Vivo
- **Descuento por Paridad de Poder Adquisitivo Local (30% OFF):** Código promocional visible en barra superior: `pdycpaao30`.
- **Banner promocional en pie de página:** `Black Friday 50% off` apuntando a `/unlimited`.
