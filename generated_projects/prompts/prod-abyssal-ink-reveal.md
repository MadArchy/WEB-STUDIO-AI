# Abyssal Ink Reveal — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Abyssal Ink Reveal |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | Agency, Agency & Creative |
| **URL Original** | https://motionsites.ai/design/abyssal-ink-reveal |
| **Slug** | `/design/abyssal-ink-reveal` |
| **Longitud del Prompt** | 16,086 caracteres |

## Descripción

Free AI website template. A deep sea expedition website where your cursor paints navy ink that reveals hidden text over engraved sea creatures.

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# Abyssal — "Dive the Deep" ink-reveal hero: full build brief

Recreate this page exactly as described: a single full-screen hero for a fictional deep-sea expedition studio called **ABYSSAL**. It is a vintage engraving collage on warm sand paper: a giant extruded headline, six engraved sea creatures and objects, and three navy "ink" blobs full of tiny stars in the corners. The signature interaction is a **gooey ink cursor trail**. Wherever the mouse moves, navy ink pours out, merges with the corner blobs like liquid metaballs, and reveals a hidden second layer of copy ("Mystery: What lives below 6,000 m?"). Each stroke shrinks away about 4 seconds later, oldest first. A thin outline ring follows the cursor, and the normal arrow stays visible. On load the creatures drift into place from above, and the jellyfish sweeps in on an arc over the headline.

There is no scrolling. The page is exactly one viewport (`html, body { height:100%; overflow:hidden }`).

---

## 1. Colours

| Token | Hex | Use |
|---|---|---|
| `--sand` | `#E8E5D9` | page background, title fill, reveal text, stars |
| `--ink` | `#0B2238` | ink blobs and trail, title outline and extrusion, tagline, author |
| `--aqua` | `#B8E0EC` | accent (already present in the art as the jellyfish and submarine glow) |
| nav colour | `#F3FFFF` with `mix-blend-mode: difference` | reads as ≈ `#0B1A26` on sand and ≈ `#E8DCC7` on the ink |

**Paper grain:** the `.hero` background is `var(--sand)` plus a 220×220 SVG `feTurbulence` noise tile. The settings are `type=fractalNoise`, `baseFrequency=.85`, `numOctaves=3` and `stitchTiles=stitch`, passed through `feColorMatrix` `0 0 0 0 .2 / 0 0 0 0 .2 / 0 0 0 0 .25 / 0 0 0 .07 0`, which gives 7% alpha blue-grey speckle. It is inlined as a data-URI.

## 2. Fonts

All fonts are latin subsets, `font-display: block`. In the standalone HTML they are embedded as base64 woff2. Their sources:

- **Rubik 800** (title): https://fonts.google.com/specimen/Rubik. Google Fonts CSS: `https://fonts.googleapis.com/css2?family=Rubik:wght@800`
- **Rubik 500** (reveal layer text): `https://fonts.googleapis.com/css2?family=Rubik:wght@500`
- **Bebas Neue 400** (logo word and nav links): `https://fonts.googleapis.com/css2?family=Bebas+Neue`
- **Fira Mono 500** (tagline and author): `https://fonts.googleapis.com/css2?family=Fira+Mono:wght@500`

## 3. The design frame and scaling

Everything except the nav and the ring cursor is laid out in one fixed **1440 × 968 px design frame**. The `.copy` layer and the `.scene` layer each have `position:absolute; left:0; top:0; width:1440px; height:968px; transform-origin:0 0; transform: translate(var(--ox), var(--oy)) scale(var(--s))`.

JavaScript `layout()` runs on load and on resize. It sets `--s`, `--ox` and `--oy`, plus `--n` (the nav scale) and `--ring` (the ring size).

**Landscape** (`vw ≥ 820` and `vh ≤ vw × 1.05`):
- `s = max(vw/1440 × 0.88, vh/968)`
- `ox = (vw − 1440·s)/2`, which centres the frame horizontally. On wide screens the frame is narrower than the viewport, and the corner ink continues to the screen edges because its texture is sampled with CLAMP_TO_EDGE.
- `oy = min(0, vh − 968·s) × 0.3`. A slight vertical crop is taken mostly from the bottom.
- `--n = s`.

**Portrait** (`vw < 820` or `vh > vw × 1.05`): see section 9.

`--ring = max(46, 70·s)` px.

## 4. Layer stack, bottom to top, all inside `<main class="hero">` (position fixed, inset 0, `touch-action:none`)

1. `.copy`: the headline, tagline and author. This is the "first layer" that the ink covers.
2. `<canvas id="ink">`: a full-viewport WebGL2 canvas holding the corner blobs, the cursor ink, the stars and the hidden reveal text.
3. `.scene`: six engraved cut-outs. They always sit **above** the ink, so the ink flows *behind* them.
4. `<nav>`: logo and five links, pinned to the viewport, `mix-blend-mode: difference`.
5. `.ring`: the cursor ring.

## 5. Elements (frame px unless stated)

### Headline `<h1 class="title" aria-label="Dive the deep">`
- Two absolutely placed spans. Font Rubik 800, `line-height:1`, `white-space:nowrap`, fill `var(--sand)`.
  - `.l1` "DIVE THE": `left:71px; top:208px; font-size:118px`
  - `.l2` "DEEP": `left:68px; top:330px; font-size:136px; letter-spacing:.05em`
- Outline: `-webkit-text-stroke: .07em var(--ink); paint-order: stroke fill`, so only the outer half of the stroke shows.
- **3D extrusion** down and to the left: a stack of 66 hard `text-shadow`s in `var(--ink)` with zero blur. For i = 1…22, add three shadows:
  - `(-0.0028·i)em (0.0088·i)em`
  - `(-0.0028·i − 0.03)em (0.0088·i)em`
  - `(-0.0028·i + 0.03)em (0.0088·i + 0.01)em`

  The side offsets thicken the extrusion to match the outline. The deepest point is about (−0.06em, +0.19em).

### Tagline `<p class="tag">`
- `left:63px; top:516px`, Fira Mono 500, `17.7px/27.1px`, `letter-spacing:.06em`, colour ink, `nowrap`.
- Text: "Most of the ocean floor has never been seen by ⏎ human eyes, and that is where we go." The ⏎ is a `<br>` preceded by a space.

### Author `<p class="author">`
- `left:63px; top:601px`, Fira Mono 500, `15px/27.1px`, `letter-spacing:.06em`, ink. Text: "Mara Lindqvist".

### Nav (viewport-pinned, scales with `--n`)
- Container: `.nav { position:absolute; inset:0 0 auto 0; height: 96px·n; color:#F3FFFF; mix-blend-mode:difference; pointer-events:none }`. Its children have `pointer-events:auto` and `color:inherit`.
  - The blend makes every pixel of the nav dark on sand and light on navy ink. That includes ink the visitor paints under it, and a half-covered word splits cleanly into light and dark parts.
- Logo `<a class="logo">`:
  - `left: 47.8px·n; top: 32px·n`, flex with `gap: 13px·n`.
  - A 44×47·n SVG spiral: `viewBox 0 0 44 47`, stroke `currentColor`, `stroke-width 4.2`, round caps, path `M23 25.5c-1.6 1.2-4.2.2-4.2-2.2 0-3.3 3.9-4.9 6.7-3.1 3.9 2.5 3.3 8.6-.6 10.8-5.2 3-11.6-.6-12.3-6.4-.9-7.1 5.4-12.6 12.4-12 8.6.7 13.5 9.6 11.1 17.6-2.9 9.6-14.6 13.5-23.2 8.7C4.5 34.6 1.6 25.1 5.6 16.9 9 9.8 16.4 5.4 24.2 5.2`.
  - Then the word **ABYSSAL** in Bebas Neue, `24px·n`, `letter-spacing .02em`.
- Links `<ul class="links">`:
  - `right: 57.7px·n; top: 34px·n`, flex, `gap: 47px·n`.
  - Items: **DIVES, CREATURES, RESEARCH, CREW, ABOUT**, in Bebas Neue `24px·n`, `letter-spacing .01em`, `padding: 4px·n 0`, no underline.
  - No pills, buttons or extra tabs.

### Scene cut-outs (`.scene`, `aria-hidden`)
- Each object is a `<div class="obj o-NAME">` with an inner element that shows a crop of a transparent sheet.
- Both sheets are Higgsfield background-remover results, linked through images.higgs.ai, which keeps the alpha:

**Sheet A** (2048 × 2048: diver, jellyfish, submarine, anglerfish):
`https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261214_033353_86dbd0e6-6e51-442e-ba2b-4e1477ea2131.png&w=2048&q=85`

**Sheet B** (2048 × 1360: nautilus shell, anchor on rocks):
`https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261214_033413_e95e92e4-30c8-45cb-82cd-a5fcee33e2af.png&w=2048&q=85`

**Crop technique:** the inner element is `display:block; width:100%; aspect-ratio: w/h; background-repeat:no-repeat`, with:
- `background-size: (sheetW/w·100)% (sheetH/h·100)%`
- `background-position: (x/(sheetW−w)·100)% (y/(sheetH−h)·100)%`

| Object | Sheet | Crop x, y, w, h (sheet px) | Frame placement |
|---|---|---|---|
| anchor | B | 900, 235, 1062, 833 | `left:562.5px; top:647px; width:441.5px` |
| nautilus | B | 161, 284, 705, 786 | `left:31px; top:697.5px; width:183px` |
| sub | A | 49, 1219, 942, 637 | `left:298px; top:596px; width:366px` |
| angler | A | 1161, 1196, 840, 648 | `left:1102.5px; top:700px; width:315px` |
| jelly | A | 1137, 61, 793, 954 | `left:644px; top:81.5px; width:360px` |
| diver | A | 41, 54, 977, 959 | `left:872px; top:124px; width:602px` |

DOM order (back to front): anchor, nautilus, sub, angler, jelly, diver. Every object has `will-change: transform`.

## 6. The ink: WebGL2 metaballs

One canvas the size of the viewport × devicePixelRatio (capped at 2), `premultipliedAlpha:true`, `alpha:true`, `antialias:false`. The page draws only when something changes. A rAF `tick` runs while trail points exist and during the intro.

### 6a. Corner blob field (static texture `blobs.png`, 1024 × 680, RGB)
- How it is made: take the Higgsfield background plate (navy blobs on flat sand): https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261214_033258_dca3157c-f4e4-4fb4-945b-b06e7a092a17.png
  1. Scale it to 1024×680 and threshold luminance below 120.
  2. Keep the 3 largest connected shapes.
  3. Store each one as a binary mask, then apply a gaussian blur (sigma 10 px at 1024 wide).
  4. Pack them into channels: **R** = top-left blob (behind the logo, reaching x ≈ 411, y ≈ 235 at the left edge, frame px), **G** = bottom-left blob (behind the nautilus), **B** = bottom-right blob (behind the anglerfish).
- The 0.5 level of each blurred channel is the original blob edge. The standalone embeds this PNG as base64.

### 6b. Trail field (offscreen)
- A quarter-resolution framebuffer (`RGBA16F` when `EXT_color_buffer_float` is available, otherwise RGBA8 with values ×0.25 and a ×4 read-back).
- It is cleared every frame, then each trail point is drawn as an instanced quad with additive blending (`ONE, ONE`).
  - Quad radius = `64 × 2.4` frame px.
  - Value = `weight × exp(−d²)`, where d is the distance in units of 64 frame px (so sigma ≈ 45 px).

### 6c. Final pass (full-screen quad). For each pixel:
```
f = blobTex.r(at TL transform − introOffset0) + blobTex.g(…1) + blobTex.b(…2) + trail
a = smoothstep(0.5 − aa, 0.5 + aa, f),  aa = max(fwidth(f)·0.75, 0.001)
colour = ink
stars: grid of 22-frame-px cells; hash(cell) > 0.8 → one dot at a random spot in the cell's middle 60%,
       radius mix(0.55,1.5,h)·scale + 0.35·dpr, soft 0.9·dpr edge, brightness mix(.45,1,h), colour sand
text  = reveal-text texture alpha → mix(colour, sand, text)
out   = vec4(colour·a, a)
```
Because the trail and the blobs are added together **before** the 0.5 threshold, a stroke that comes near a corner blob bulges out and fuses with it like liquid metaballs. Thin gaps between nearby strokes fill in on their own. Stars and reveal text show only inside the ink.

### 6d. Hidden reveal layer
A 2D canvas the size of the GL canvas, redrawn on every layout, uploaded as a texture. Text is white in the texture and drawn as sand inside the ink.
- **Heading**: two lines, "Mystery: What lives" / "below 6,000 m?", in Rubik 500.
  - Size = 0.56 × the on-screen height of the "DIVE THE" span; line height 1.12.
  - Left = the title's left + 2% of that height.
  - Vertically centred at 32% into the title block (the DIVE THE top to the DEEP bottom), so it sits where the headline is.
- **Body**: four lines at the tagline's left and top, in Rubik 500 at 1.04 × the tagline's on-screen size, line height 1.5:
  "Past six kilometres the floor drops into trenches" / "colder than a fridge and darker than any night." / "Snailfish and glass sponges still live there, and" / "we have mapped less of it than the Moon."
- Effect: inside the ink the sand headline disappears (the ink covers it) and this second text shows in its place, as if the ink were a window onto another page.

## 7. Cursor painting and the ring

- **Ring**:
  - A `div.ring`, `var(--ring)` square, `border:1.5px solid #fff`, round, `mix-blend-mode:difference`, `pointer-events:none`.
  - It follows `pointermove` with `transform: translate(x,y)` (centred with negative margins) and fades in over 0.25 s on the first move.
  - It hides on `pointerleave`, and on touch `pointerup`.
  - **The native arrow cursor stays visible** (no `cursor:none`).
- **Painting**:
  - A mouse paints on every move. Touch and pen paint while pressed, since `touch-action:none` on the hero lets a finger drag paint.
  - Pointer positions are converted to frame px.
  - The first point gets weight 1.0. After that, points are dropped at fixed 16-frame-px steps (`R·0.25`) along the path, each with weight 0.31, so fast and slow strokes have the same thickness.
  - `pointerdown` and `pointerleave` reset the stroke.
  - At most 1400 live points; the oldest are dropped.
- **Point life**, as measured from the reference reel (paint 6.24–8.1 s, erase 10.3–11.8 s):
  - Grow over 0.35 s with ease-out cubic `1−(1−k)³`.
  - Hold to 4.0 s.
  - Shrink over 0.6 s with smoothstep `1−k²(3−2k)`.
  - The stroke therefore retracts in the order it was painted (FIFO), and the ink appears to withdraw back along its own path.

## 8. Load intro (Web Animations API, linear keyframes sampled from exponential curves)

The intro starts once the fonts, the blob texture and the art sheets have decoded.

- A helper `expo(tau, D)(t) = (1 − e^(−t/tau)) / (1 − e^(−D/tau))` is sampled into 49 keyframes of `translate(x,y) scale(s)`.
- Every animation: `delay 150 ms`, `easing:'linear'`, `fill:'backwards'`.

| Object | Start offset (frame px) | Start scale | tau | Duration |
|---|---|---|---|---|
| diver | +33, −173 | 1.20 | 1.27 s | 3.65 s |
| sub | +29, −105 | 1.10 | 1.15 s | 3.3 s |
| nautilus | +27, −86 | 1.06 | 1.3 s | 3.6 s |
| angler | 0, −19 | 1.0 | 0.4 s | 1.3 s |
| jelly | path: x = −619·(1 − jx), y = +151·(1 − jy), scale 0.5 + 0.5·jy, with jx = expo(0.38, 2.8) and jy = expo(0.6, 2.8) | 0.5 | — | 2.8 s |

- **Jellyfish:** it starts at half size, low and left of centre (over the headline). It sweeps right fast and rises a little slower, so it travels on an arc over the title, growing to full size.
- **Title:** opacity 0 → 1 over 700 ms, delay 300 ms, `cubic-bezier(.3,0,.4,1)`. A `.pre` class hides it until the intro starts (failsafe removal at 3 s).
- **Corner blobs ride with their creatures**, via shader offsets:
  - bottom-left blob from (+13, −43) with expo(1.3, 3.6);
  - bottom-right blob from (0, −19) with expo(0.4, 1.3);
  - top-left blob static.
- The nav, logo, tagline and author are static from the first frame. Everything is at rest by about 3.8 s, and there is no idle float after that.

## 9. Portrait / phone (`vw < 820` or `vh > vw × 1.05`)

- **Nav:**
  - `--n = clamp(0.62, vw/760, 1)`; link gap 18px·n.
  - At ≤ 560 px wide only DIVES and CREATURES show.
- **Top-left blob:** gets its own transform, `scale sT = min(0.75, vw·0.6/411)`, anchored at the viewport's top-left corner, so the logo always sits on ink.
- **Copy:**
  - It leaves the frame and flows normally: `padding-top = 222·sT + 14 px` (clears the blob) and `24px` side padding.
  - Title `.l1 font-size: min(17vw, 96px)`, `.l2: min(23.7vw, 134px)` (margin-top −0.04em).
  - Tagline and author: `font-size: max(13px, min(3.6vw, 18px))`, line-height 1.5, wrapping (the `<br>` is hidden). The tagline has margin-top `min(7vw,34px)` and the author `min(4vw,20px)`.
- **Scene:**
  - `s = min((vh − authorBottom − 8)/885, vw·2.2/1440)`, with the available space taking at least 40% of vh.
  - Bottom-anchored (`oy = vh − 968·s`).
  - Horizontally centred on frame x = 864 (the jellyfish/diver side) and clamped to the frame edges.
  - The jellyfish's top meets the author line, and the bottom blobs and creatures fill the rest.
- **Reveal text:**
  - The heading is rescaled so its longer line fits `vw − 44 px` (at most 1.25×).
  - The body wraps word by word to the tagline's width.
- **Painting:** a finger drag paints. The brush stays 64 frame px, so it scales with the scene.

## 10. Reduced motion and fallbacks

- `prefers-reduced-motion: reduce`: no intro (everything is in its final place at once) and no cursor ink. The corner blobs, stars and nav still render.
- If WebGL2 is not available, the canvas is hidden and the page shows the sand paper, headline, creatures and nav.

## 11. Accessibility

- The headline has `aria-label="Dive the deep"`.
- The scene and canvas are `aria-hidden`.
- The nav is a real `<nav>` with links.
- The reveal copy is decorative: it is canvas-only and repeats the theme of the visible copy.
````
