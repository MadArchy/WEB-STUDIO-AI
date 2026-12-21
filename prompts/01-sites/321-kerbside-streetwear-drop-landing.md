# Kerbside — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Kerbside |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | Ecommerce |
| **URL Original** | https://motionsites.ai/design/streetwear-drop-landing |
| **Slug** | `/design/streetwear-drop-landing` |
| **Longitud del Prompt** | 25,812 caracteres |

## Descripción

Free AI website template. A skate-label drop page: the headline inverts through the skater and splits on scroll, a draggable runway lineup and a pinned…

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# Kerbside — Skate the City: build brief

Build this page exactly as described: a four-section streetwear drop landing page for a fictional skate label, **KERBSIDE**. Make it one self-contained `index.html` with inline CSS and plain JavaScript, and no frameworks.

The sections, in order:
1. **Hero:** "SKATE THE CITY."
2. **Runway:** a three-model lineup carousel.
3. **Drop 01:** a pinned product track that slides sideways as you scroll.
4. **Campaign 02:** a poster with a split headline.

The page scrolls freely and smoothly, with the native scrollbar visible and draggable. It never snaps to sections.

---

## 1. Assets (use these exact URLs)

All four images are Higgsfield results served through the images.higgs.ai resizer, which returns WebP and keeps transparency. Put them in CSS custom properties on `:root`:

```
--img-hero:   url("https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261220_163946_0118aff2-07c8-4a38-999d-25cb84960565.png&w=1400&q=85");
--img-models: url("https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261220_164116_23d4b3d2-24a1-4514-9b83-ee5e2d3f4a3f.png&w=1360&q=85");
--img-drop:   url("https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261220_164006_4668780e-ba2a-48e9-b764-8c2886304528.png&w=1800&q=85");
--img-poster: url("https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261220_164011_9db6029e-1f82-44e5-8953-847f05e8b136.png&w=1200&q=85");
```

| Variable | What it is | Source size | How it is used |
|---|---|---|---|
| `--img-hero` | Transparent cut-out of a young skater from behind: grey beanie, oversized washed-grey tee, baggy mid-blue jeans, grey sneakers, black skateboard in his right hand, a horizontal motion-blur smear trailing off his left side | 1792×2240 (4:5) | `.skater` background, `center/contain` |
| `--img-models` | Transparent sheet of three full-body runway models on a 2×2 grid: denim trucker + jeans (top-left), grey hoodie + cargo pants (top-right), boxy tee + beanie + baggy jeans (bottom-left) | 1360×2048 | `.model` sprite crops |
| `--img-drop` | 2×2 product sheet on a flat warm grey (#BFBAB6): baggy jeans (top-left), boxy tee (top-right), zip hoodie (bottom-left), denim trucker (bottom-right) | 2336×1744 | card photos and panel thumbnails by background-position |
| `--img-poster` | Overhead photo of a skater rolling across a zebra crossing between motion-blurred pedestrians | 2048×2048 | campaign poster, `center/cover` |

No video is used. Everything that moves is CSS or JS on these four images.

## 2. Fonts

All three fonts are Google Fonts with the latin subset, self-hosted as woff2. Use `font-display:block`. The links below are the current latin files from the Google Fonts CSS API (`css2?family=Archivo+Black`, `family=Archivo:wght@100..900`, `family=Bodoni+Moda:ital,opsz,wght@1,6..96,400..900`). The standalone file embeds the same faces as base64.

- **Archivo Black 400:** `https://fonts.gstatic.com/s/archivoblack/v23/HTxqL289NzCGg4MzN6KJ7eW6CYyF_g.woff2`. Used for the logo, "SKATE THE", "RUNWAY", "DROP 01", "KERBSIDE ON" and the poster wordmark. Class `.bk`, always uppercase.
- **Archivo, variable 100–900:** `https://fonts.gstatic.com/s/archivo/v25/k3kPo8UDI-1M0wlSV9XAw6lQkqWY8Q82sLydOxI.woff2`. This is the UI face (labels 700, card titles 800, Play 800). Set `font-family:"Archivo",system-ui,sans-serif` on `body`.
- **Bodoni Moda Italic, variable opsz and wght:** `https://fonts.gstatic.com/s/bodonimoda/v28/aFTS7PxzY382XsXX63LUYJSPeKrcWw.woff2`. Used for "CITY." and "CONCRETE.". Class `.it`: italic, weight 600, `font-optical-sizing:auto`, uppercase.

Body rendering: `-webkit-font-smoothing:antialiased; text-rendering:geometricPrecision`.

## 3. Colours (palette "Raw denim")

| Token | Hex | Use |
|---|---|---|
| `--bg` | #ECEAE7 | page, nav bar, hero and runway background, light button fill |
| `--card` | #C2BDB7 | reserve card tone |
| `--sheet` | #BFBAB6 | behind product photos (it matches the drop sheet, so crops have no seams) |
| `--ink` | #151919 | text, solid buttons, Drop and Campaign backgrounds |
| `--mid` | #565957 | secondary text, paused Play |
| `--accent` | #4F7FAE | star, squares, pager underline, progress fill, hover wipe, hotspot |
| `--line` | #3A3F3F | progress track |

Other colours:
- Intro overlay: #0D0D0D.
- Overlay star: #7A7C7B.
- Size pill border: #A9A7A3.
- Poster frame: #2A2D2D.
- Poster close button: #F4F3F1.
- Poster wordmark: #EFEDEA.
- Runway tag chips: #FFFFFF, with shadow `0 1px 2px rgba(0,0,0,.08)`.

## 4. Two layouts and their units

**Frame layout** applies under `@media (min-width:900px) and (min-height:560px) and (min-aspect-ratio:11/10)`:
- Each section is `100vh` tall. It holds a 1440×900 `.frame`, centred with `left:50%; top:50%; transform:translate(-50%,-50%)`.
- Size the frame with `--u: min(var(--cw)/1440, 100vh/900)`. `--cw` is `document.documentElement.clientWidth` in px, set from JS on load and on resize, so the scrollbar never causes sideways scroll.
- Every child of `.frame` is `position:absolute`, placed in `calc(N * var(--u))` units on the 1440×900 grid. All coordinates below are in these units.

**Stacked layout** is the default for phones, portrait tablets and short screens:
- Unit: `--s: min(var(--cw)/390, 1.6px, max(100vh,560px)/600)`.
- Sections flow vertically with padding. The Drop track becomes a native horizontal swipe strip with `scroll-snap-type:x mandatory`.

**Nav** has its own unit in both layouts: `--n: clamp(.78px, var(--cw)/1440, 1.25px)`.

Every small text size has a floor of `max(11px, …)`, and every button has a floor of at least 24 px.

## 5. Nav (fixed and solid in both layouts)

- **Bar:** `position:fixed; top:0; left:0; right:0; z-index:50; background:#ECEAE7`.
  - Height is 70n on desktop and 56 px stacked.
  - Horizontal padding is 48n.
  - Once `scrollY > 8` it gets a hairline: `box-shadow:0 1px 0 rgba(21,25,25,.12)`, transitioned over 0.3 s.
- **Logo:** "KERBSIDE" in Archivo Black at `max(17px, 31n)`, letter-spacing -0.01em, with 5 px vertical padding so the tap target clears 24 px. Clicking it smooth-scrolls to the hero.
- **Links** (desktop only): absolutely positioned from `left:451n`, gap 42n, Archivo 700 at `max(11px,15n)`, uppercase, letter-spacing .005em.
  - SHOP and COLLECTION go to Drop 01.
  - RUNWAY goes to Runway.
  - CAMPAIGNS and ABOUT go to Campaign.
- **Right group** (`margin-left:auto`, gap 34n):
  - A search icon: 26×26 viewBox, circle r8 at (11,11), plus a line from 17,17 to 24,24, stroke 1.8.
  - A bag icon: a trapezoid `M3 9h20l-1.5 17h-17z` plus a handle `M8.5 9V6.5a4.5 4.5 0 0 1 9 0V9`, followed by "(0)" in 700 with letter-spacing .18em.
  - Icons are `max(20px, 26n)` wide.

## 6. Section 1: Hero

Background #ECEAE7. The section is full-bleed and the nav floats over it.

### Frame layout positions (1440×900)

- **UI block** at left 48, top 300, width 260:
  - Label row: a 4-point star in the accent colour (path `M12 0c.9 6.3 5.7 11.1 12 12-6.3.9-11.1 5.7-12 12-.9-6.3-5.7-11.1-12-12C6.3 11.1 11.1 6.3 12 0z`) at 32×32 with margin-left -1. Then a 14 gap and "DROP 01" in Archivo 700 at `max(11px,15.5u)`, uppercase. Margin-bottom 10.
  - **SHOP COLLECTION:** a solid button, 238×60, padding 0 25, text 700 at `max(11px,14.6u)`. Text is #ECEAE7 on an #151919 fill. Top margin 14.
  - **RUNWAY:** an outlined button, same size, top margin 24. The ink shape sits behind and an #ECEAE7 fill is inset by `max(1.2px,1.6u)`, which draws a 1.6u ink border.
  - Both buttons have the bottom-right corner cut: `clip-path: polygon(0 0,100% 0,100% calc(100% - 13u),calc(100% - 13u) 100%,0 100%)`. The outlined button's inner fill uses 12.3u.
  - The arrow icon is 25×20u, path `M1 10h21M14 2l8 8-8 8`, stroke 2. Label left, arrow right (`justify-content:space-between`).
- **Skater** (`.skater`): 672×840 at left 396, top 66, z-index 2, background `var(--img-hero) center/contain no-repeat`.
- **Headline** (`h1`): covers the whole frame (top 0, height 100%), z-index 3, `pointer-events:none`.
  - Line 1 "SKATE THE": Archivo Black at 168u, letter-spacing -0.056em, line-height 1, absolute at left 3, top 727.7.
  - Line 2 "CITY.": Bodoni Moda Italic 600 at 170u, letter-spacing -0.06em, line-height 1, absolute at left 996.5, top 726. The full stop is its own inline-block `<span class="dot">`.
  - Markup: each line is `<span class="ln"><span class="sc">text</span></span>`. The `.sc` has `display:inline-block; transform-origin:50% 20%`.

### The hero effect: background, skater and headline together

The headline has `color:#fff; mix-blend-mode:difference` and sits **above** the skater, inside an isolated frame (`.hero .frame{background:#ECEAE7; isolation:isolate}`). The result:
- Over the light background, the letters render near-black (#131518).
- Wherever they cross the skater (shoes, jeans, board, blur smear), they invert to light, so the skater appears to walk through the type.

### Stacked layout

- Frame padding: 86s top, 20s sides. The label row and two buttons stack at top-left.
  - Buttons: width `max(178px,196s)`, height `max(44px,48s)`, font `max(12px,12.5s)`, 11 px corner cut, `white-space:nowrap`.
- Headline: centred and bottom-anchored at `--hlb: 30s`.
  - Line 1 at 63s, line-height .9.
  - Line 2 at 112s, line-height .86.
  - Both lines are `display:block`.
- Skater:
  - Height: `min(max(100svh,560px) - 250s - hlb - 100s, 140vw)`.
  - Aspect ratio 1792/2240, left 56%, `translateX(-50%)`.
  - Bottom: `hlb + 100s`.
  - It overlaps the headline's top line, with the same difference blend.
- Section minimum height: `max(100svh,560px)`.

## 7. Section 2: Runway

Background #ECEAE7.

### Frame layout

- **"RUNWAY":** Archivo Black at 52u, at left 48, top 128.
- **Ring** (`#ring`): covers the frame and holds three `.model` divs.
  - Each model is 241×595, left `505 − 120.5`, bottom 177, `transform-origin:50% 100%`.
  - Sprite: `background-image:var(--img-models); background-size:357.895% 217.872%` (a 380×940 source rect). Positions:
    - Denim (`data-i=0`): 15.306% 2.256%.
    - Hoodie (`data-i=1`): 83.878% 2.256%.
    - Tee (`data-i=2`): 15.408% 93.863%.
- **Slots** are the centre x positions: left 245, centre 505, right 770.
  - A model at x is placed with `translate3d((x−505)·u px,0,0) scale(s)` and `opacity o`.
  - With `k = min(1.25, |x−505|/262)`: `s = 1 − 0.2k` and `o = 1 − 0.4k`. The centre is at scale 1 and opacity 1; the sides at 0.8 and 0.6.
  - z-index: the centre model is 3, the sides 2, and the one travelling behind 1.
- **Look k** shows model `LM[k]` in the centre, with `LM = [1, 2, 0]`. The next model in index order sits on the right, the remaining one on the left.
- **Callout tags** (z-index 4): a white chip in Archivo 700 at `max(11px,12u)`, padding 6/8, uppercase, plus a 30u × 1 px ink leader line.
  - Tag 1 at left 545, top 345: the line sits left of the chip (pointing at the chest).
  - Tag 2 at right `1440−465`, top 575: reversed, line on the right (pointing at the legs).
- **Controls row** at left 364, top 762:
  - A 48u circle "previous" button: ink border 1.6 px, arrow `M19 11H4M10 4l-7 7 7 7`.
  - Pager "1 2 3": 34×40u each, Archivo 700 at `max(12px,19u)`, gap 14, margins 32 left and 34 right. The current number is accent-coloured with a 3 px accent underline.
  - A 48u "next" circle: arrow `M3 11h15M12 4l7 7-7 7`.
  - **PLAY**, absolute at left 484: a triangle `M0 0l16 9-16 9z` at 16×18u, gap 12, then "PLAY" in 800 at `max(12px,19u)`. It is ink while playing (`aria-pressed=true`) and #565957 when paused.
- **Panel** at left 1016, top 150, width 374:
  - Label: an 11u accent square and "LOOK 1 / DROP 01" in 700 at `max(11px,14u)`, #565957.
  - Name: "ARCHIVE HOODIE" in 800 at 27u, uppercase, margin-top 9.
  - Meta: "Example model  185 cm · 72 kg / Wears L tee / XL hoodie" at `max(11px,14.5u)`, line-height 1.42, #565957.
  - Product row 1 (margin-top 26, gap 22):
    - A 62u square thumbnail cut from the drop sheet (see section 9).
    - "ARCHIVE ZIP HOODIE" in 800 at `max(11px,17u)`.
    - "WASHED GREY · $165" in 700 at `max(11px,13.5u)`.
  - "SELECT SIZE" in 800 at `max(11px,13.5u)`, then a 5-column grid of size pills (XS S M L XL).
    - Each pill is 48u high, gap 7, with a 1 px #A9A7A3 border.
    - Text is 700 at `max(11px,16u)`.
    - Clicking a pill toggles `.on` (ink fill, light text) and clears the other pills in that row.
  - Product row 2: "BAGGY DENIM JEANS / MID BLUE · $175", then another size row.
  - CTA: a solid button, full width, 60u high, text "ADD LOOK – $340" in 700 at `max(11px,17u)`, margin-top 36, the same corner cut.

**Look data** (the panel and tags swap per look):

| Look | Centre model | Name | Meta | Tag 1 / Tag 2 | Product 1 | Product 2 | CTA |
|---|---|---|---|---|---|---|---|
| 1 | hoodie | ARCHIVE HOODIE | 185 cm · 72 kg / Wears L tee / XL hoodie | Archive hoodie / Cargo pant | Archive Zip Hoodie · Washed Grey · $165 (zip thumb) | Baggy Denim Jeans · Mid Blue · $175 | Add Look – $340 |
| 2 | tee | KERB SKATE TEE | 182 cm · 70 kg / Wears L tee / M jeans | Boxy tee / Baggy jeans | Boxy Tee · Washed Grey · $95 (tee thumb) | Baggy Denim Jeans · Mid Blue · $175 | Add Look – $270 |
| 3 | denim | DENIM TRUCKER | 184 cm · 74 kg / Wears L jacket / M jeans | Trucker jacket / Baggy jeans | Denim Trucker · Mid Blue · $185 (jacket thumb) | Baggy Denim Jeans · Mid Blue · $175 | Add Look – $360 |

### Ring step animation (the reel's moves as smooth curves, 0.85 s per step)

Each step runs one WAAPI animation per model: 850 ms, `easing:linear`, `fill:forwards`.
- There are 53 keyframes, one per 60 fps frame: `KT[i] = i/60` for i = 0…51, and `KT[52] = 0.867`. Offsets are `KT/0.867`, so the last offset is exactly 1.
- The x position at each keyframe comes from a path in reel time (s) → reel px. Reel slots are L 187, C 352, R 520.
- Each path is one or two phases `[t0, t1, x0, x1]`, each eased with sine in-out: `x = x0 + (x1 − x0)·(1 − cos(π·k))/2`, with `k = (t − t0)/(t1 − t0)`. After its last phase the path holds its end value.
- The speed therefore rises and falls smoothly, and only drops to zero where the move reverses.

The paths:
- **C2L** (centre to left, front): `[0, 0.5, 350, 149]`, `[0.5, 0.82, 149, 186]`. It sweeps out past the left slot and settles back.
- **R2C** (right to centre): `[0, 0.3, 520, 557]`, `[0.3, 0.82, 557, 354]`. It pulls back to the right first, then sweeps in.
- **L2R** (left to right, passing behind): `[0, 0.8, 187, 521]`.

Do not interpolate between raw per-frame measurements of the reel. They are motion-blurred, and joining them with straight lines makes the speed jump from frame to frame, which reads as a stutter.

To convert reel px to frame units: `x ≤ 352 → 505 + (x−352)·260/165`, otherwise `505 + (x−352)·265/168`.

- **Next step** (dir +1): the centre model uses C2L, the right model R2C, and the left model L2R (the back item).
- **Previous step** (dir −1): run the same tables mirrored in time (`tt = 0.867 − t`). The centre uses R2C, the left C2L, and the right L2R (the back item).
- **Front items:** scale and opacity follow the slot formula above.
- **Back item:** `s = 0.8 − 0.1·sin(π·t/0.867)` and `o = 0.6 − 0.42·sin(π·t/0.867)`, so it dips to about 0.18 opacity mid-pass, at z-index 1.
- **On step start:** the ring gets `.tags-off` and the panel `.panel-off`. The tags and every `.swap` element fade to 0 over 40 ms. The pager updates immediately.
- **When the animation finishes:** commit styles, cancel the animations, refill the panel and tags with the new look's data, and fade them back in over 150 ms.
- A click during a step is queued one deep.
- **Autoplay:** while the runway section is in view (its top above 60% of the viewport and its bottom below 40%), the first step fires after 520 ms and then one every 1550 ms. PLAY toggles autoplay. Prev, next, a pager click or a drag pause it.
- **Drag:** on pointerdown over the ring, record x and call `setPointerCapture` inside a try/catch. When the drag passes 40 px, take one step (left drag = next, right drag = previous) and end that drag, so one drag is one step.
  - The ring has `cursor:grab` (`grabbing` while active), `touch-action:pan-y` and `user-select:none`.

### Stacked layout

- Padding: 80s top, 20s sides, 40s bottom. "RUNWAY" at 34s.
- The ring is 360s tall, models 146×361s, centred.
- The stack offset uses scale `(modelHeight/595)·0.8`, so the side models stay inside the screen.
- Tags: 11 px text, 22s leader lines.
  - Tag 1 at `50% + 22s`, top 128s.
  - Tag 2 at `right: 50% + 22s`, top 262s.
- Controls are centred. Circles are 40 px and pager buttons 28×36.
- The panel flows below at full width.

## 8. Section 3: Drop 01 (pinned, scroll-scrubbed)

Background #151919, text #ECEAE7.

### Frame layout

- The section's height is set from JS: `innerHeight + trackMax`.
- Inside it, `.pin` is `position:sticky; top:0; height:100vh; overflow:hidden` and contains the frame.
- **Header** at left 48, right 52, top 240 (flex, centred vertically, space-between):
  - "DROP 01" in Archivo Black at 74u, line-height .8.
  - "SHOP ALL →" in 800 at `max(11px,16u)` with a 16×14u arrow.
- **Track** at left 44, top 317: a flex row, gap 19, of four cards, each 438u wide.
  - Photo: 438×273 on #BFBAB6, cut from `--img-drop`. With `--cw` = card width, `background-size: cw·1.66976 auto`. Positions:
    - Card 1: `cw·0.0822 0`.
    - Card 2: `cw·−0.75268 0`.
    - Card 3: `cw·0.0822 cw·−0.6233`.
    - Card 4: `cw·−0.75268 cw·−0.6233`.
  - Under the photo (all indented 5u):
    - Label: an 11u accent square and "1 / BOTTOMS" in 700 at `max(11px,15u)`, margin-top 17.
    - Title in 800 at 26u, uppercase.
    - Price in 700 at `max(11px,17u)`.
  - Cards:
    1. 1 / Bottoms — Baggy Denim Jeans — $175
    2. 2 / Tops — Boxy Tee — $95
    3. 3 / Hoodies — Archive Zip Hoodie — $165
    4. 4 / Outerwear — Denim Trucker — $185
- **Progress line** at left 58, top 723, width 1324, height 4.5u, colour #3A3F3F. The accent fill inside uses `transform-origin:0 50%`.
- **Scrub:**
  - `trackMax = track.scrollWidth − (frameWidth − 88u)`.
  - `p = clamp((scrollY − drop.offsetTop) / trackMax, 0, 1)`.
  - Track: `translate3d(−p·trackMax px,0,0)`. One pixel of vertical scroll moves the track one pixel left.
  - Fill: `scaleX(0.375 + 0.625·p)`.

### Stacked layout

- The track is a horizontal scroller (`overflow-x:auto`, mandatory snap, hidden scrollbar).
- Cards are 290s wide with a 12s gap.
- The fill follows `scrollLeft / (scrollWidth − clientWidth)`.

## 9. Garment thumbnails (runway panel)

Class `.th` uses the drop sheet. With `--tw` = thumbnail size:
- `background-size: tw·2336/sw auto`
- `background-position: −tw·sx/sw  −tw·sy/sw`

Crops:

| Class | sx | sy | sw |
|---|---|---|---|
| `.g-jeans` | 193 | 5 | 790 |
| `.g-tee` | 1354 | 0 | 820 |
| `.g-zip` | 247 | 893 | 720 |
| `.g-jacket` | 1369 | 870 | 760 |

The background colour is #BFBAB6.

## 10. Section 4: Campaign 02

Background #151919. It overlaps the drop section by `margin-top:-1px` to hide any seam.

### Frame layout

- **Poster** at left 120, top 184, size 530×532, `overflow:hidden`, background #2A2D2D.
  - Image layer `.pimg`: `inset:-2.2%`, `var(--img-poster) center/cover`.
  - Accent star at 4%/4%, 8% wide.
  - Close chip at right 4%, top 4%, 6% square (min 24 px), #F4F3F1 background with an ink "×" (stroke 2.2).
  - Hotspot box on the skater's chest at left 36%, top 35%, size 25%×16%, with a 1.5 px accent border. Its label chip "ARCHIVE TEE" (accent background, white 700 text at `max(11px,15u)`, padding 6/9) sits outside the box's right edge, 14% above its top.
  - Wordmark "KERBSIDE" in Archivo Black at 50u, #EFEDEA, centred, bottom 5.5%.
- **Copy block** at left 694, top 282:
  - Label: a 13u accent square, gap 13, then "CAMPAIGN 02" in 700 at `max(11px,17u)`.
  - Headline, margin-top 36:
    - Line 1 "KERBSIDE ON": Archivo Black at 92u, letter-spacing -0.03em, line-height .9.
    - Line 2 "CONCRETE.": Bodoni Moda Italic 600 at 122u, letter-spacing -0.05em, line-height .9, margin-top 2.
  - **VIEW CAMPAIGN:** a light solid button (#ECEAE7 fill, ink text), 240×60, padding 0 26, text `max(11px,16u)`, margin-top 40, the same corner cut and arrow.

### Stacked layout

- The copy comes first, then the poster at 100% width and 1:1 aspect.
- Headline sizes: 46s and 70s.
- Button: 206s wide.

## 11. Motion

### Load intro (one Web Animations timeline, run once)

- `html.intro` is set before the first paint: the hero `.sc` spans are at `scaleY(0)` and the dot at opacity 0.
- The intro starts when `document.fonts.ready` and the hero image's `decode()` have both resolved, or after 2.2 s, whichever is first.
- Two fixed overlay halves (#0D0D0D) cover the screen, each half showing half of a centred 26 px #7A7C7B star. The top half is `50% + 1px` tall so no seam shows.

Timeline (ms from start):

| Element | Delay | Duration | Easing | Keyframes |
|---|---|---|---|---|
| Top overlay | 425 | 380 | cubic-bezier(.25,1,.5,1) | translateX 0 → −100% |
| Bottom overlay | 425 | 380 | same | translateX 0 → +100% |
| Line 1 `.sc` | 550 | 300 | cubic-bezier(.22,1,.36,1) | scaleY 0 → 1 (origin 50% 20%) |
| Line 1 `.ln` | 550 | 550 | ease-out | translateY .085em → 0 |
| Line 2 `.sc` | 633 | 300 | cubic-bezier(.22,1,.36,1) | scaleY 0 → 1 |
| Line 2 `.ln` | 633 | 467 | ease-out | translateY .045em → 0 |
| Dot | 783 | 50 | linear | opacity 0 → 1, scale .4 → 1 |

- When every animation has finished: commit their styles, cancel them, clear the inline styles, then set `html.done` (the overlay becomes `display:none`) and unlock the page script.
- A failsafe runs the same finish at 2.6 s.

### Smooth free scroll

- Scrolling uses the native window scroll, so the scrollbar stays visible and draggable, and keyboard, scrollbar and touch all work.
- **Wheel:** call `preventDefault`. Normalise `deltaMode` (line = 16 px, page = innerHeight) and add the delta to a target clamped to `[0, scrollHeight − innerHeight]`.
  - A requestAnimationFrame loop eases toward the target: `cur += (target − cur)·(1 − e^(−6.3·dt))`, with dt capped at 50 ms. It snaps when within 0.4 px, then calls `scrollTo(0,cur)` and `update()`.
  - Ctrl-wheel (zoom) and horizontal-dominant wheels pass through untouched.
- **Native scroll events:** when the loop is idle, resync `cur = target = scrollY` and run `update()`.
- **Nav and CTA links** (`data-go` 0 hero, 1 runway, 2 drop, 4 campaign) tween `scrollY` to the section's `offsetTop` over 1150 ms with sine in-out: `−(cos(πk) − 1)/2`.
- **`update()`:**
  - Toggles the nav hairline.
  - Scrubs the Drop track (frame layout).
  - Runs `headings()`.
  - Starts or stops runway autoplay by visibility.

### Headings on scroll (`headings()`, run on every update after the intro)

With `vh = innerHeight`, `w = clientWidth` and `p = clamp(scrollY/vh, 0, 1)`:
- **Hero `h1`:** `translate3d(0, −0.4·p·vh, 0)`. Together with the page scroll, the headline rises 1.4× as fast as the page, as in the original: the headline moved 60 px while the buttons moved 43.
- **Hero line 1 "SKATE THE":** `translate3d(−p·0.14·w, 0, 0)`, sliding off to the left.
- **Hero line 2 "CITY.":** `translate3d(+p·0.14·w, 0, 0)`, sliding off to the right. The two lines part to opposite sides as you scroll down.
- **Campaign:** `q = easeOutCubic(clamp((vh − campaign.top)/(0.85·vh), 0, 1))`.
  - Line 1: `translate3d(−(1−q)·0.18·w, 0, 0)`, opacity `0.15 + 0.85q`.
  - Line 2: `translate3d(+(1−q)·0.18·w, 0, 0)`, same opacity.
  - The two lines arrive from opposite sides and meet as the section reaches the top.
- All five elements have `will-change:transform`.

### Hover

- **Buttons and size pills:** a 45° wipe. A pseudo-element holds `linear-gradient(45deg, #4F7FAE 50%, transparent 50.5%)` at `background-size:260% 260%`, resting at `background-position:100% 0`.
  - On hover it moves to `0 100%` in 0.05 s linear, and returns in 0.13 s.
  - The label blinks off for one frame (`animation: blink 17ms steps(1) 1`, with `opacity:0` at both keyframes).
  - Solid buttons wipe inside their clipped fill.

### Resize

- Re-measure `--cw`, the Drop section height (frame layout) and the ring placement.
- When the layout switches, re-run the same `layout()`.

### Reduced motion

`prefers-reduced-motion: reduce` turns everything off:
- All CSS transitions and animations are off.
- The intro jumps straight to the finished state.
- Wheel smoothing is off; native scroll is used.
- Links jump instead of tweening.
- Headings stay in place.
- Ring steps place the models instantly.
- Autoplay starts paused.

## 12. Responsive checks

These sizes have been verified with no sideways scroll, no overlap, the nav on one line, text at least 11 px and targets at least 24 px: 320×568, 360×740, 375×667, 390×844, 430×932, 844×390, 768×1024, 1024×768, 1024×1366, 1280×720, 1440×900, 1536×864, 1707×960, 1920×1080 and 2560×1440.

- Phones and portrait tablets use the stacked layout.
- Landscape screens of at least 900×560 with an aspect ratio of at least 1.1 use the frame layout.

## 13. Copy (exact strings)

**Nav:** KERBSIDE · SHOP · COLLECTION · RUNWAY · CAMPAIGNS · ABOUT · (0)

**Hero:** DROP 01 · SHOP COLLECTION · RUNWAY · SKATE THE · CITY.

**Runway:**
- RUNWAY · PLAY · 1 2 3 · SELECT SIZE · XS S M L XL
- Look strings as in the table in section 7.

**Drop:**
- DROP 01 · SHOP ALL
- Card labels, titles and prices as in section 8.

**Campaign:** CAMPAIGN 02 · KERBSIDE ON · CONCRETE. · VIEW CAMPAIGN · ARCHIVE TEE · KERBSIDE

KERBSIDE is a fictional brand; no real brands appear anywhere on the page.
````
