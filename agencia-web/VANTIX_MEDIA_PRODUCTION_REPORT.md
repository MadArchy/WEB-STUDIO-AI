# VANTIX RC1 — Informe de Producción Audiovisual Propia

**Fecha:** 2026-12-18  
**Proyecto:** `C:\Users\user\Desktop\set de paginas web\agencia-web` (`vantix-digital-studio@2.0.0`)  
**Staging local activo:** `http://localhost:5173/` (dev) · `http://127.0.0.1:4173/` (preview `dist/`)  
**Resultado:** **Bloqueos B07–B12 RESUELTOS al 100%** (`npm run check:prod` bajó de **12 bloqueos → 6 bloqueos**, restando únicamente las 6 variables empresariales de `.env.production` del propietario).

---

## 1. Auditoría de Hardware y Herramientas Locales

| Recurso Auditado | Estado Real Comprobado |
| :--- | :--- |
| **GPU** | `NVIDIA GeForce RTX 3050` (`6144 MiB` VRAM total, `5348 MiB` libres, driver `610.88`) — *nota: el equipo no cuenta con RTX 5060.* |
| **Python** | `Python 3.12.10` con `Pillow (PIL)`, `NumPy`, `SciPy` y `PyAV (av)` instalados. |
| **FFmpeg / FFprobe** | Instalados (`Gyan.FFmpeg` vía WinGet). |
| **ComfyUI / Blender / PyTorch / Diffusers** | No instalados en el equipo. |

### Selección Tecnológica Aplicada
Dado el límite real de 6 GB de VRAM y la ausencia de ComfyUI/Blender/PyTorch, se seleccionó un **pipeline local 100% propio y sin servicios de pago**:
- **5 Videos de Demostración (`emberbun`, `novu-couture`, `harborlux`, `nightward-saas`, `solvane-health`):** Composición cinematográfica 2.5D/óptica en **Python + NumPy + Pillow** sobre los 5 pósters originales propios de VANTIX (`public/media/posters/*.jpg`), con movimiento periódico continuo (`sin`/`cos` sin saltos de bucle), efectos atmosféricos dedicados por industria (vapor y brasas ámbar, barrido de luz arquitectónica, lluvia con paralaje y reflejos en basalto húmedo, ondas satinadas cian/índigo, pulso bioluminiscente y bokeh celular) y codificación **FFmpeg `libx264` High Profile `yuv420p` `+faststart` sin pista de audio (`-an`)**.
- **Video Hero 3D (`hero-scroll.mp4`):** Render procedural 3D nativo en **Python + NumPy + Pillow + FFmpeg** de un monolito arquitectónico hexagonal en obsidiana y anillos de fibra óptica `#22D3EE` / `#38BDF8` sobre `#05060A` con tercio izquierdo limpio para la legibilidad del titular, en bucle continuo de `6.00s` (`144` fotogramas a `24fps`).

---

## 2. Prueba Piloto y Producción de los 6 Archivos MP4

Se ejecutó primero la prueba piloto con `emberbun.mp4`, verificando metadatos `ffprobe` (`1280×720`, `24fps`, `5.00s`, `h264 yuv420p`, `826.2 KB`, 1 único stream de video) e inspección visual del fotograma intermedio (`t=2.5s`). Tras aprobar el piloto, se produjeron en paralelo los 5 videos restantes.

### Inventario Completo de los 6 Videos Generados (`public/media/videos/`)

| Bloqueo | Archivo Generado | Resolución | Codec / Formato | Duración | FPS | Streams | Peso Nuevo | Peso Externo Anterior | Reducción | Tiempo de Render |
| :-: | :--- | :---: | :---: | :---: | :---: | :-: | :---: | :---: | :---: | :---: |
| **B07** | `hero-scroll.mp4` | `1280×720` | `h264` / `yuv420p` | `6.00s` | `24` | 1 (video) | **`1,442.0 KB`** | `10,080 KB` | **-85.7%** | `22.8s` |
| **B08** | `emberbun.mp4` *(piloto)* | `1280×720` | `h264` / `yuv420p` | `5.00s` | `24` | 1 (video) | **`826.2 KB`** | `2,730 KB` | **-69.7%** | `44.4s` |
| **B09** | `novu-couture.mp4` | `1280×720` | `h264` / `yuv420p` | `6.00s` | `24` | 1 (video) | **`968.9 KB`** | `8,767 KB` | **-88.9%** | `21.7s` |
| **B10** | `harborlux.mp4` | `1280×720` | `h264` / `yuv420p` | `6.00s` | `24` | 1 (video) | **`1,829.8 KB`** | `10,737 KB` | **-83.0%** | `25.9s` |
| **B11** | `nightward-saas.mp4` | `1280×720` | `h264` / `yuv420p` | `5.00s` | `24` | 1 (video) | **`461.7 KB`** | `2,532 KB` | **-81.8%** | `18.4s` |
| **B12** | `solvane-health.mp4` | `1280×720` | `h264` / `yuv420p` | `6.00s` | `24` | 1 (video) | **`755.6 KB`** | `11,119 KB` | **-93.2%** | `21.4s` |
| **TOTAL** | **6 videos MP4 propios** | **`1280×720`** | **H.264 `+faststart`** | **`5–6s`** | **`24`** | **Sin audio** | **`6.14 MB`** | **`45.97 MB`** | **-86.6%** | **~2.5 min CPU** |

*Consumo de hardware durante la producción:* Renderizado 100% en CPU + RAM del sistema sin saturar la VRAM de la RTX 3050 (`6 GB`), ejecutando los 5 videos post-piloto en 2 procesos paralelos en **67 segundos** de reloj total.

---

## 3. Integración y Actualización de Derechos

- **`src/config/agency.ts`:** `heroScrollVideoUrl` actualizado a `'/media/videos/hero-scroll.mp4'`, `heroPosterUrl` en `'/media/posters/hero-poster.svg'`, y `mediaRights.status` actualizado a **`'cleared'`** con evidencia de producción local propia.
- **`src/data/demos.ts`:** Los 5 registros (`emberbun`, `novu-couture`, `harborlux`, `nightward-saas`, `solvane-health`) apuntan a `'/media/videos/<id>.mp4'` y `'/media/posters/<id>-poster.jpg'`, con `rights.status: 'cleared'` y trazabilidad de procedencia propia.
- **Respaldo de pósters locales:** Todos los `<video>` conservan su póster local propio para `prefers-reduced-motion`, carga diferida y fallback inmediato.

---

## 4. Validación en Chrome Real, `build:staging` y `check:prod`

| Verificación | Resultado | Evidencia Medida |
| :--- | :---: | :--- |
| **Dependencias externas eliminadas** | **APROBADO** | `hasCloudfront: false`, `hasHiggs: false`. Únicos hosts de red: `127.0.0.1` + Google Fonts. |
| **Activación del Hero 3D (`hero-scroll.mp4`)** | **APROBADO** | Canvas activo (`opacity > 0.5`) en **`3.35s`** (frente a `12.5s` antes — **3.7× más rápido**). |
| **Reproducción de las 5 demos locales** | **APROBADO** | `allDemosPlaying: true` (`readyState: 4`, `1280×720`, `advancing: true`, `err: null` en las 5). |
| **Transferencia total de sesión completa** | **APROBADO** | **`7.74 MB`** totales (reducción del **78.0%** frente a los `35.21 MB` anteriores). |
| **Memoria JS Heap en Chrome** | **APROBADO** | **`3.83 MB`** tras reproducir los 6 videos. |
| **Consola, `pageerror` y HTTP >= 400** | **APROBADO** | **`0`** errores/advertencias de consola, **`0`** excepciones, **`0`** respuestas `>= 400`. |
| **Responsive (`1440×900`, `768×1024`, `390×844`)** | **APROBADO** | `0` desbordamiento horizontal en las 3 resoluciones (`1440/1440`, `768/768`, `390/390`). |
| **`npm run build:staging`** | **APROBADO (exit `0`)** | `tsc -b && vite build` en **`2.65s`** (`25.20 kB` CSS / `236.57 kB` JS). |
| **`npm run check:prod`** | **6 bloqueos restantes** | **B07–B12 resueltos**; únicamente restan `B01–B06` (las 6 variables de `.env.production` del propietario). |

---

## 5. Estado Final de Bloqueos

- **Resueltos en esta etapa (6/12):** `B07` (`hero-scroll.mp4`), `B08` (`emberbun.mp4`), `B09` (`novu-couture.mp4`), `B10` (`harborlux.mp4`), `B11` (`nightward-saas.mp4`), `B12` (`solvane-health.mp4`).
- **Pendientes del propietario (6/12):** `B01–B06` (`VITE_WHATSAPP_PHONE`, `VITE_CONTACT_EMAIL`, `VITE_SITE_URL`, `VITE_LEGAL_NAME`, `VITE_LEGAL_TAX_ID`, `VITE_LEGAL_ADDRESS`) en `.env.production`.

El sitio permanece operativo en **staging** (`http://localhost:5173/` y `http://127.0.0.1:4173/`) sin publicar hasta recibir los 6 datos empresariales del propietario.
