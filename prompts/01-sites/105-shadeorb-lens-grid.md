# Shadeorb — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Shadeorb |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | E-commerce, Stores & Fashion / E-commerce |
| **URL Original** | https://motionsites.ai/design/lens-grid |
| **Slug** | `/design/lens-grid` |
| **Longitud del Prompt** | 23,256 caracteres |

## Descripción

Free AI website template. A clean 3D sunglasses shop where dozens of pairs float together in a big spinning ball, with filters for round, aviator and under…

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# Recreate "Lens Grid Sunglasses" exactly

Build a single-page sunglasses catalogue where about 80 product cut-outs sit on ONE infinite flat lattice. The page has three scroll sections that are really three camera states of the same WebGL scene: (1) the lattice seen through a round magnifying lens so it reads as a sphere of sunglasses, (2) the lattice flattened and zoomed into a free-pan canvas grid, and (3) a product focus view. There is no navbar, no headline and no logo on the page; only a small filter pill, a round "–" button, and the focus text. Everything below is taken from the shipped code and must be matched value for value.

## 1. Stack and loading

- One HTML file. Three.js 0.160.0 as an ES module through an import map: `three` → `https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js`.
- Lenis 1.1.13 smooth scroll from `https://unpkg.com/lenis@1.1.13/dist/lenis.min.js` (global `Lenis`). Create it with lerp 0.085, smoothWheel true, syncTouch false. Lenis 1.1.13 ignores autoRaf, so call `lenis.raf(now)` yourself at the top of your own requestAnimationFrame loop.
- Font: Inter 400, 500 and 600 from Google Fonts (`https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap`), with preconnects to fonts.googleapis.com and fonts.gstatic.com.
- Title tag: "Lumen Optics — Sunglasses". Viewport meta width=device-width, initial-scale=1.
- Products are drawn from four transparent 3840×2160 sprite sheets (listed in section 9). Load each one with THREE.TextureLoader, crossOrigin "anonymous", colorSpace SRGB, anisotropy 8. The scene starts rendering only after all four have loaded; then a global intro value damps from 0 to 1 (smoothTime 0.45 s) and multiplies every product's opacity and the pill's opacity, so the page fades in.
- WebGLRenderer: antialias true, alpha true, powerPreference high-performance, clear colour transparent, outputColorSpace SRGB, pixel ratio min(devicePixelRatio, 2).

## 2. Colours, type and the stage

| Token | Hex | Use |
|---|---|---|
| stage | #E4E8EC | page background and canvas fill |
| line | #C2C8CE | contour lines (drawn at rgba(194,200,206,.42)) |
| soft | #8EA8BE | reserved accent tint |
| accent | #334B61 | selected chip, Buy Now button |
| ink | #252B31 | all text and icon strokes |
| dark | #12171C | reserved |

- Body: background #E4E8EC, colour #252B31, font Inter, antialiased, overflow-x hidden. Reset margins and padding, box-sizing border-box.
- Two fixed full-viewport canvases: `#bg` (z-index 0) for the contour lines and `#gl` (z-index 1) for WebGL. `#gl` has touch-action pan-y normally; in the canvas (grid) state it gets class `free` → touch-action none and cursor grab, `free.hot` → pointer, `free.drag` → grabbing.
- Contour background: drawn once per resize on a 2D canvas at devicePixelRatio (max 2). Fill #E4E8EC, then run marching squares on a 6 px grid over a value-noise field (3 octaves: noise(x,y)·0.62 + noise(2.1x+7, 2.1y+3)·0.28 + noise(4.3x+1, 4.3y+9)·0.10, sample coordinates = pixel × 1/380 + (3.2, 1.7), smoothstep-interpolated hash noise where hash(x,y) = fract(sin(127.1x + 311.7y) · 43758.5453)). Iso levels from 0.18 to 0.90 in steps of 0.045. Stroke all segments once with rgba(194,200,206,.42), line width 0.7 px. The result is faint, wide topographic lines filling the whole screen.

## 3. Page structure (DOM order)

1. `canvas#bg`, `canvas#gl`.
2. `div#shadow`: fixed, z-index 1, an ellipse 1.5·Rs wide and 60 px tall, centred horizontally, top = viewport centre − cy + 1.02·Rs. Background radial-gradient(closest-side, rgba(37,43,49,.16), transparent). Opacity = homeVis × (1 − flat) × 0.9, so it only shows under the sphere.
3. `nav#pill` (filters), fixed top 26 px, right 28 px, z-index 5: a flex row (gap 4 px, padding 5 px) with background rgba(255,255,255,.72), backdrop-filter blur(14px) saturate(1.2), radius 999 px, shadow 0 1px 2px rgba(18,23,28,.06) + 0 6px 22px rgba(18,23,28,.06), font 12 px. Contents in order:
   - A round 30×30 white "+" button (shadow 0 1px 3px rgba(18,23,28,.12), right margin 4 px) with a 12 px plus icon (stroke #252B31, 1.5 px, round caps). When the flat layout is on it gets class `on` and the icon rotates 45° over 0.45 s cubic-bezier(.2,.8,.2,1), so it reads as ×.
   - Three text toggles: "Round", "Aviator", "Under $150" (padding 7 px 12 px, radius 999 px). Active state: background rgba(51,75,97,.10), colour #334B61, weight 500.
   - A segmented group (left margin and padding 6 px, gap 2 px): "All", "Acetate", "Metal" (padding 7 px 11 px). Selected: background #334B61, white text, weight 500. "All" starts selected.
   - All buttons transition background and colour over 0.25 s.
   - The pill's opacity is homeVis and it slides up by (1 − homeVis)·8 px; pointer events only when homeVis > 0.5.
4. `button#minus`: fixed, bottom 7vh, centred, 38×38 white circle, shadow 0 1px 3px rgba(18,23,28,.12) + 0 6px 18px rgba(18,23,28,.08), with a 12 px minus icon (stroke 1.6). Visible only in the grid state (see section 6).
5. `div#focus`: fixed full-width overlay, pointer-events none. Inside: `.name` (centred, 15 px, letter-spacing .005em) and `.row` (flex, centred, gap 44 px) holding `.price` (15 px) and a `.buy` button "Buy Now" (Inter 500 12.5 px, white on #334B61, radius 999 px, padding 9 px 22 px).
6. `div#hoverTag`: fixed, z-index 4, translateX(−50%), centred text, 10.5 px, line-height 1.45, colour rgba(37,43,49,.55), two stacked spans: product name, then price.
7. `button#close`: fixed 26×26, 1 px solid #252B31 border, radius 4 px, transparent, with a 10 px × icon (stroke 1.3).
8. `main` with three `section.sec` blocks, each 100vh tall and pointer-events none, holding visually-hidden headings: "Sunglasses collection", "Browse the grid", "Product focus". The page is therefore 300vh tall and the scroll position drives the state.

## 4. The lattice and the product data

- 80 products, each `{ id, name, price, round, aviator, metal, acetate, under150 }`. Name = `${model} ${style} ${size} ${colour}` with model = ['Vela','Orla','Nimo','Seren','Arlo','Juno','Kite','Lumen','Rhea','Tova','Ines','Calder','Mara'][id mod 13], style = Round (ids 0–19), Pilot (20–39), Frame (40–59), Edit (60–79), size = 48 + (7·id mod 9), colour from the table in section 9. Price = 78 + ((37·id) mod 19)·10 dollars; under150 = price < 150. Tag sets are in section 9.
- The visible set (all 80, or the filtered subset) is shuffled into a fixed order by sorting on hash(id, 17). With n items the lattice period is C = max(1, round(√(1.25n))) columns by R = ceil(n / C) rows. The item at lattice cell (i, j) is subset[(mod(j,R)·C + mod(i,C)) mod n], so the set tiles the plane forever in both directions.
- Each product is a camera-facing plane (PlaneGeometry 1×1, MeshBasicMaterial transparent, depthWrite false, depthTest false). Its texture is a clone of its sheet's texture (clones share the GPU upload) with repeat = (w/3840, h/2160) and offset = (x/3840, 1 − (y+h)/2160), using the pixel rectangle from section 9. A plane's width is the slot width × (w/850) and its height is width × h/w, so every pair keeps its true relative size from the sheet.
- Meshes come from a pool reused every frame; only slots with opacity above 0.003 are drawn. Draw order: focused pair 100000, otherwise round(10·z) + round(5000·g), where g is the cursor magnifier weight (section 5), so magnified pairs draw on top.

## 5. State 1: the lens (sphere)

Layout (world units are CSS pixels; a perspective camera with FOV 35° sits at z = (VH/2)/tan(17.5°), so z = 0 is 1:1 with the screen):
- Lens radius Rs = min(VW·0.36, VH·0.37) on desktop and tablet, min(VW·0.44, VH·0.30) below 700 px wide. Lens centre y offset cy = −0.02·VH (slightly below the middle).
- Lattice spacing on the lens: s0 = 0.30·Rs horizontally (about ten columns across) and s0·0.72 vertically.
- For a cell at lattice offset (u, v) = (i + ox, j + oy): surface distance a = (u·s0, v·s0·0.72), d = |a|, angle θ = d/Rs. Cells with θ > 1.62 are skipped. s = sin θ / θ (1 at the centre). Screen position = (a.x·s, cy − a.y·s). Radial squash k = max(0, cos θ)/s. With unit direction (ux, uy) = a/d: width = 0.86·s0·s·(1 − (1−k)·ux²) and height factor = s·(1 − (1−k)·uy²). Opacity = clamp((1.5 − θ)/0.32, 0, 1), a rim fade. Depth z = cos(min(θ, 1.57))·Rs for draw order. This is an azimuthal-equidistant lattice seen orthographically: big pairs in the middle, squashed and fading pairs at the rim, a round silhouette.
- Slow idle turn: while the sphere shows, add dt·0.06·(1 − cursorPresence) lattice cells per second to both the pan and its target, so the ball turns slowly and pauses while the cursor is on the page.
- Rim turning: when the cursor is over the ball area, with m = (cursor − lens centre)/Rs and r = |m|, weight w = smoothstep((r − 0.85)/0.3) · clamp((1.45 − r)/0.25, 0, 1). The hover target offset is −m·2.4·w cells, damped with smoothTime 0.55 s. Only the outer rim turns the ball; the middle stays still so any pair there can be hovered.
- Cursor magnifier (sphere and grid): the cursor position is damped (smoothTime 0.10 s) and a presence value damps to 1 while the pointer is on the page, not dragging and not in focus (smoothTime 0.25 s). For each pair, with r = distance from the damped cursor, R0 = lerp(1.25·s0, 0.55·grid spacing, zoom) and amp = lerp(0.55, 0.16, zoom): g = exp(−(r/R0)²)·presence, width × (1 + amp·g), and the pair moves outward from the cursor point by (offset)·amp·g·0.55. The pair under the cursor stays exactly under it and grows the most (about 1.55× on the sphere, 1.16× in the grid); its neighbours grow less and spread out.
- Drag on the sphere turns it: the pan follows the pointer at 1 cell per s0 px horizontally and per 0.72·s0 px vertically.

## 6. State 2: the canvas grid

- Grid spacing sp = VW/4.6 on desktop, VW/3.5 on tablet (700–1099 px) and VW/2.35 on phones; row spacing = max(0.29·VH, 0.62·sp); slot width = 0.78·sp. A cell sits at (u·sp, −v·rowSp + 0.02·VH) and is drawn if it is within one spacing of the screen.
- Zoom transition: every pair interpolates position, width, height factor and opacity from its lens value to its grid value with easeInOutCubic(zoom). Because the grid is the same lattice, the sphere unwraps and flattens into the grid with every pair keeping its neighbours.
- Scroll mapping: s = lenis.scroll / VH. zoom target = clamp(s, 0, 1) and focus target = clamp(s − 1, 0, 1), each damped with smoothTime 0.16 s using a critically damped spring (the maath easing.damp maths: ω = 2/smoothTime, x = ω·dt, e = 1/(1 + x + 0.48x² + 0.235x³)). If the wheel stops for 220 ms between sections, Lenis scrolls to the nearest whole section in 0.55 s (easeInOutCubic).
- Once the page sits on section 2, the page scroll is parked (lenis.stop()) and the grid becomes a free canvas: wheel and trackpad deltaX/deltaY pan it in both directions (pan −= delta/sp horizontally and −= delta/rowSp vertically; shift + wheel pans sideways; deltaMode lines × 32 px, pages × VH). Pointer drag pans 1:1 in both directions, with a throw of velocity × 0.22 on release (velocity clamped to ±2400 px/s). Arrow keys pan one whole cell. The pan damps to its target with smoothTime 0.28 s. The lattice is infinite, so there are no edges.
- Leaving the canvas: the "–" button, Esc or a trackpad pinch-out (ctrl + wheel with deltaY > 4) scroll back to section 1 over 0.9 s. Every programmatic move restarts Lenis first and uses scrollTo with force true.
- The "–" button's opacity = clamp((zoom − 0.7)/0.3, 0, 1) × clamp(1 − 3·focus, 0, 1), clickable above 0.5.
- Hover tag: in the grid (zoom > 0.9, focus < 0.05) the hovered pair shows its name and price 10 px under its bottom edge, fading with a 0.09 s time constant.

## 7. State 3: focus

- Click any pair (sphere or grid): the clicked lattice cell becomes the focus, the pan target is set to (−i, −j) so that cell is the grid centre, and the page scrolls to section 3 over 1.05 s from the sphere or 0.7 s from the grid. Scrolling into section 3 without a click focuses the cell nearest the grid centre.
- The focused pair moves to (0, 0.05·VH), its width goes to fw = min(0.27·VW, 420) on desktop (0.45·VW on tablet, min(0.78·VW, 360) on phones) × (w/850), its height factor to 1 and opacity to 1, all with easeInOutCubic(focus). It is never dimmed.
- Every other pair dims to 25% (lerp(1, 0.25, focus)). Pairs whose grid position sits under the focused pair (|x| < 0.75·fw and |y − focusY| < 0.9·fw·aspect) fade to 0, so no copy hides behind it.
- Text: the focus overlay's opacity = clamp((focus − 0.55)/0.45, 0, 1) and it rises 8 px as it appears. The name sits 26 px under the pair's bottom edge; the price + Buy Now row sits 62 px under it. The close box sits at the pair's top-right corner (left = centre + fw/2 − 6, top = top edge − 34).
- In focus: clicking another (dimmed) pair switches the focus to it (the grid pans so it is centred); clicking empty space, the ✕ or Esc goes back to the grid over 0.7 s.

## 8. Filters and the flat layout

- Filter logic: Round, Aviator and Under $150 toggle independently; All, Acetate and Metal is single-select. The visible set is products matching every active toggle and the material. If a combination would be empty, the material falls back to All; if it is still empty, the click is ignored.
- Change animation (from the reel, 12.47–13.4 s): phase "out" lasts 0.45 s. Every drawn pair moves outward from the lens centre by Rs·(0.35 + 0.45·hash(i, j)) × easeInOutCubic(t) while the global fade goes 1 → 0 (smoothstep of 1.1·t). Then the new set is installed (new C, R and order), and phase "in" fades it in over 0.4 s (smoothstep), already in lens formation. Small sets still fill the whole ball because the lattice repeats.
- "+" (flat layout): flat damps to 1 (smoothTime 0.3 s). The lens switches off and exactly one copy of the set is laid out as a centred block: the tile whose centre is nearest the lattice centre, cell width fs = min(0.2·Rs, 0.84·VW/11), columns spaced 1.22·fs, rows 0.7·fs, short last row centred. Cells outside that tile fade to 0. The shadow fades out with it.

## 9. Assets (exact URLs and crop rectangles)

The four sheets are Higgsfield GPT Image 2.5 results (4K, transparent background), loaded through the Higgsfield image proxy:

| Sheet | Theme | URL |
|---|---|---|
| 0 | Round acetate | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261201_071427_37674baf-49d2-4843-ba36-ec950b721853.png&w=3840&q=85 |
| 1 | Aviator and metal | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261201_072038_69d2fb68-588a-4346-b90b-8aef7a23605c.png&w=3840&q=85 |
| 2 | Square and cat-eye acetate | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261201_072039_4871323d-ce73-4288-91b6-947d2b798f8f.png&w=3840&q=85 |
| 3 | Sport and mixed | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261201_072041_a66a9de9-b1cb-4245-ad4f-5486caba45f4.png&w=3840&q=85 |

Each product is a pixel rectangle of its sheet (x, y = top-left, w × h). Tags: R = round, A = aviator, M = metal, C = acetate.

| id | Name | Price | Sheet | x | y | w | h | Tags |
|---|---|---|---|---|---|---|---|---|
| 0 | Vela Round 48 Havana Green | $78 | 0 | 63 | 69 | 843 | 341 | R C |
| 1 | Orla Round 55 Dark Havana | $258 | 0 | 1021 | 71 | 843 | 340 | R C |
| 2 | Nimo Round 53 Honey Green | $248 | 0 | 1986 | 72 | 836 | 336 | R C |
| 3 | Seren Round 51 Black Smoke | $238 | 0 | 2942 | 67 | 831 | 344 | R C |
| 4 | Arlo Round 49 Crystal Green | $228 | 0 | 63 | 501 | 839 | 350 | R C |
| 5 | Juno Round 56 Smoke Crystal | $218 | 0 | 1023 | 502 | 837 | 345 | R C |
| 6 | Kite Round 54 Steel Blue | $208 | 0 | 1983 | 506 | 836 | 348 | R C |
| 7 | Lumen Round 52 Champagne Fade | $198 | 0 | 2942 | 504 | 833 | 352 | R C |
| 8 | Rhea Round 50 Cream Brown | $188 | 0 | 64 | 925 | 842 | 352 | R C |
| 9 | Tova Round 48 Tortoise Green | $178 | 0 | 1028 | 933 | 835 | 335 | R C |
| 10 | Ines Round 55 Espresso Oval | $168 | 0 | 1984 | 953 | 841 | 298 | R C |
| 11 | Calder Round 53 Black Oval | $158 | 0 | 2943 | 962 | 832 | 285 | R C |
| 12 | Mara Round 51 Slate Oval | $148 | 0 | 63 | 1369 | 843 | 309 | R C |
| 13 | Vela Round 49 Honey Oval | $138 | 0 | 1022 | 1369 | 843 | 312 | R C |
| 14 | Orla Round 56 Crystal Blue Fade | $128 | 0 | 1982 | 1358 | 841 | 338 | R C |
| 15 | Nimo Round 54 Olive Green | $118 | 0 | 2942 | 1366 | 834 | 331 | R C |
| 16 | Seren Round 52 Havana Fade | $108 | 0 | 64 | 1758 | 843 | 339 | R C |
| 17 | Arlo Round 50 Grey Crystal | $98 | 0 | 1021 | 1767 | 846 | 327 | R C |
| 18 | Juno Round 48 Cream Green | $88 | 0 | 1982 | 1770 | 840 | 332 | R C |
| 19 | Kite Round 55 Dark Tortoise | $78 | 0 | 2945 | 1770 | 831 | 333 | R C |
| 20 | Lumen Pilot 53 Silver Smoke | $258 | 1 | 53 | 80 | 854 | 313 | A M |
| 21 | Rhea Pilot 51 Gunmetal Green | $248 | 1 | 1011 | 77 | 867 | 311 | A M |
| 22 | Tova Pilot 49 Gold Octagon | $238 | 1 | 1987 | 92 | 838 | 289 | M |
| 23 | Ines Pilot 56 Rose Gold Fade | $228 | 1 | 2958 | 99 | 838 | 291 | R M |
| 24 | Calder Pilot 54 Black Browline | $218 | 1 | 56 | 521 | 853 | 294 | M |
| 25 | Mara Pilot 52 Steel Shield | $208 | 1 | 1014 | 530 | 874 | 301 | M |
| 26 | Vela Pilot 50 Silver Octagon Fade | $198 | 1 | 1987 | 533 | 866 | 304 | A M |
| 27 | Orla Pilot 48 Mirror Shield | $188 | 1 | 2950 | 545 | 850 | 290 | M |
| 28 | Nimo Pilot 55 Gold Green | $178 | 1 | 44 | 936 | 882 | 328 | A M |
| 29 | Seren Pilot 53 Gunmetal Fade | $168 | 1 | 990 | 947 | 893 | 313 | A M |
| 30 | Arlo Pilot 51 Gold Round Green | $158 | 1 | 1992 | 954 | 849 | 305 | R M |
| 31 | Juno Pilot 49 Steel Rectangle | $148 | 1 | 2950 | 984 | 850 | 266 | A M |
| 32 | Kite Pilot 56 Black Hexagon | $138 | 1 | 52 | 1396 | 852 | 285 | M |
| 33 | Lumen Pilot 54 Silver Mirror | $128 | 1 | 1006 | 1377 | 865 | 309 | A M |
| 34 | Rhea Pilot 52 Havana Browline | $118 | 1 | 1967 | 1386 | 859 | 295 | M |
| 35 | Tova Pilot 50 Gunmetal Blue | $108 | 1 | 2960 | 1390 | 838 | 295 | R A M |
| 36 | Ines Pilot 48 Gold Shield Fade | $98 | 1 | 54 | 1781 | 853 | 303 | M |
| 37 | Calder Pilot 55 Gold Hexagon Fade | $88 | 1 | 1008 | 1787 | 874 | 306 | M |
| 38 | Mara Pilot 53 Gunmetal Pilot Blue | $78 | 1 | 1987 | 1793 | 842 | 296 | A M |
| 39 | Vela Pilot 51 Silver Oval Smoke | $258 | 1 | 2949 | 1809 | 851 | 257 | R A M |
| 40 | Orla Frame 49 Black Square | $248 | 2 | 66 | 77 | 831 | 331 | C |
| 41 | Nimo Frame 56 Havana Slim | $238 | 2 | 1013 | 135 | 850 | 249 | C |
| 42 | Seren Frame 54 Steel Blue Square | $228 | 2 | 1988 | 87 | 840 | 319 | C |
| 43 | Arlo Frame 52 Tortoise Oversize | $218 | 2 | 2971 | 64 | 816 | 356 | C |
| 44 | Juno Frame 50 Black Cat-Eye | $208 | 2 | 64 | 476 | 840 | 344 | C |
| 45 | Kite Frame 48 Ivory Cat-Eye | $198 | 2 | 1023 | 501 | 839 | 322 | C |
| 46 | Lumen Frame 55 Olive Cat-Eye | $188 | 2 | 1991 | 501 | 837 | 336 | C |
| 47 | Rhea Frame 53 Wine Butterfly | $178 | 2 | 2963 | 488 | 821 | 356 | C |
| 48 | Tova Frame 51 Black Two-Tone | $168 | 2 | 62 | 902 | 838 | 323 | C |
| 49 | Ines Frame 49 Crystal Square | $158 | 2 | 1023 | 903 | 841 | 338 | C |
| 50 | Calder Frame 56 Havana Square | $148 | 2 | 1984 | 908 | 847 | 327 | C |
| 51 | Mara Frame 54 Slate Rectangle | $138 | 2 | 2950 | 934 | 839 | 282 | C |
| 52 | Vela Frame 52 Ivory Square | $128 | 2 | 68 | 1305 | 834 | 338 | C |
| 53 | Orla Frame 50 Crystal Cat-Eye | $118 | 2 | 1027 | 1330 | 833 | 321 | C |
| 54 | Nimo Frame 48 Black Bold | $108 | 2 | 1986 | 1303 | 847 | 348 | C |
| 55 | Seren Frame 55 Tortoise Cat-Eye | $98 | 2 | 2955 | 1311 | 839 | 345 | C |
| 56 | Arlo Frame 53 Olive Square | $88 | 2 | 55 | 1723 | 848 | 336 | C |
| 57 | Juno Frame 51 Wine Rectangle | $78 | 2 | 1018 | 1745 | 852 | 316 | C |
| 58 | Kite Frame 49 Ivory Two-Tone | $258 | 2 | 1986 | 1718 | 846 | 352 | C |
| 59 | Lumen Frame 56 Champagne Crystal | $248 | 2 | 2961 | 1723 | 832 | 362 | C |
| 60 | Rhea Edit 54 Ice Mirror Shield | $238 | 3 | 85 | 66 | 797 | 359 | – |
| 61 | Tova Edit 52 Black Sport Wrap | $228 | 3 | 1037 | 94 | 806 | 288 | – |
| 62 | Ines Edit 50 Navy Square | $218 | 3 | 2000 | 87 | 799 | 330 | C |
| 63 | Calder Edit 48 Silver Oval | $208 | 3 | 2950 | 113 | 822 | 286 | R M |
| 64 | Mara Edit 55 Black Clubline | $198 | 3 | 68 | 502 | 821 | 326 | C |
| 65 | Vela Edit 53 White Ice Shield | $188 | 3 | 1039 | 484 | 810 | 356 | – |
| 66 | Orla Edit 51 Tortoise Block | $178 | 3 | 1987 | 494 | 817 | 344 | C |
| 67 | Nimo Edit 49 Amber Rimless | $168 | 3 | 2949 | 511 | 824 | 313 | M |
| 68 | Seren Edit 56 Graphite Shield | $158 | 3 | 77 | 914 | 811 | 342 | – |
| 69 | Arlo Edit 54 Grey Ice Sport | $148 | 3 | 1035 | 951 | 815 | 287 | – |
| 70 | Juno Edit 52 Black Butterfly | $138 | 3 | 1996 | 915 | 804 | 354 | C |
| 71 | Kite Edit 50 Black Green Shield | $128 | 3 | 2953 | 912 | 820 | 362 | – |
| 72 | Lumen Edit 48 Blue Oval | $118 | 3 | 57 | 1339 | 840 | 331 | R C |
| 73 | Rhea Edit 55 Gunmetal Half-Rim | $108 | 3 | 1034 | 1351 | 816 | 304 | M |
| 74 | Tova Edit 53 White Fire Shield | $98 | 3 | 2002 | 1339 | 801 | 352 | – |
| 75 | Ines Edit 51 Matte Grey Square | $88 | 3 | 2951 | 1367 | 825 | 320 | C |
| 76 | Calder Edit 49 Tortoise Kitten | $78 | 3 | 67 | 1744 | 829 | 324 | C |
| 77 | Mara Edit 56 Graphite Mirror | $258 | 3 | 1031 | 1748 | 821 | 335 | – |
| 78 | Vela Edit 54 Silver Ice Pilot | $248 | 3 | 2000 | 1769 | 794 | 319 | A M |
| 79 | Orla Edit 52 Sand Square | $238 | 3 | 2957 | 1765 | 817 | 331 | C |

## 10. Responsive behaviour

- Breakpoints: phones under 700 px, tablet 700–1099 px, desktop from 1100 px; everything is recomputed on resize (layout constants, camera, renderer size, contour redraw).
- At 760 px and below the pill centres at the top (top 14 px, right 50%, translateX(50%)), font 11 px, gap 0, padding 4 px, buttons padding 6 px 8 px, "+" 26×26, segment margin and padding 2 px; the focus row gap is 28 px and the name and price are 14 px.
- Touch: a one-finger drag pans the grid (touch-action none on the canvas there) and turns the ball on the sphere; taps select pairs. There is no hover on touch, so the lens only does its slow idle turn.

## 11. Acceptance checklist

- First screen: a round ball of about 100 visible sunglasses on #E4E8EC with faint contour lines, big pairs in the middle and squashed, fading pairs at the rim, the filter pill top-right and a soft shadow under the ball.
- Hovering any pair keeps it under the cursor and magnifies it about 1.55× with a soft falloff on its neighbours; hovering the rim turns the ball.
- Scrolling down unwraps the ball into a grid of about 4.6 columns with outer columns cut by the screen edges, then parks the page: the wheel, trackpad, drag and arrow keys pan the grid freely in every direction.
- Clicking a pair always focuses that exact pair: centred, full brightness, others at 25%, name, price, Buy Now and a square ✕.
- Filters scatter and re-form the ball in under a second; "+" collapses it into one flat block of the set.
- Works at 1440×900, 768×1024 and 390×844 with no console errors.
````
