# Paris Bakery — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Paris Bakery |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | Website / Hero & Landing |
| **URL Original** | https://motionsites.ai/design/paris-bakery |
| **Slug** | `/design/paris-bakery` |
| **Longitud del Prompt** | 15,698 caracteres |

## Descripción

Free AI website template. A bakery website where scrolling flies the camera from Paris rooftops through the shop door to a torn croissant.

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# Maison Levain — Paris bakery scroll film (rebuild prompt)

Build a single-page website for a fictional Paris bakery, **Maison Levain**. The page opens on a rooftop hero. As the visitor scrolls, a pinned full-screen film dives from the Paris rooftops down to the street, glides to the bakery's storefront, goes through the open door, past the window seat to the counter, and ends on a macro of a torn croissant. Five big uppercase lines of text fade in and out over the film at fixed points. After the film unpins, four normal sections follow: menu, "slow dough" feature, visit, and footer. Build it as one `index.html` with inline CSS and JS. Only two external scripts are used: Lenis for smooth scrolling and mp4box.js, which a web worker loads to read the video frames.

---

## 1. Fonts

| Use | Family | File | Settings |
|---|---|---|---|
| Display: all uppercase headings, logo, labels, buttons, prices, stats | **Archivo** (variable, wdth 62–125, wght 100–900) | `https://fonts.gstatic.com` latin variable woff2 (self-host it; Google Fonts CSS: `https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900`) | `font-weight: 900`, condensed with `font-stretch` (values per element below), `text-transform: uppercase`, `line-height: .9`, `letter-spacing: -.005em` |
| Body: every paragraph, link and small text | **Figtree** (variable, wght 300–900) | `https://fonts.googleapis.com/css2?family=Figtree:wght@300..900` (self-host the latin woff2) | default weight **500** on `body` |

```css
@font-face { font-family:'Archivo'; src:url(archivo-var-latin.woff2) format('woff2'); font-weight:100 900; font-stretch:62% 125%; font-display:block; }
@font-face { font-family:'Figtree'; src:url(figtree-var-latin.woff2) format('woff2'); font-weight:300 900; font-display:swap; }
```
The standalone file embeds both fonts as base64 data URLs (`data:font/woff2;base64,...`).

A helper class `.d` = Archivo 900, `font-stretch:65%`, uppercase, line-height .9, letter-spacing -.005em.

## 2. Colours (palette "Butter & cocoa")

```
--cream  #FBF4E2   hero wordmark, "Good morning,", button text, footer text
--butter #F1D58A   menu section bg, beat-3 text, footer wordmark
--sky    #CFE0F4   visit section bg
--cocoa  #5A3418   headings, nav, buttons bg, prices
--ink    #2A1C12   body text, footer bg, html bg
--deep   #451E0F   feature section bg
--card   #F6EEDF   feature card bg
```
Rules and dividers: `1.5px solid rgba(90,52,24,.3–.4)`. Hero product card bg: `rgba(246,238,223,.94)`. The `.stage` bg under the film is `#c9b9a3`.

## 3. Units

- Hero/film units: `--v: min(100vw/1440, 100vh/712)`. Every hero size is written as `calc(N * var(--v))`, where N is pixels in a 1440 × 712 design frame.
- Section units: `--u: min(100vw,1680px)/1440`, used as `calc(N * var(--u))`.
- Small screens, under `@media (max-width:820px), (orientation:portrait) and (max-width:1100px)`: `--v` and `--u` both become `100vw/390`.

## 4. Assets (direct Higgsfield results)

The CDN prefix is `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/`. Load images through the resizer: `https://images.higgs.ai/?default=1&output=webp&url=<urlencoded CDN url>&w=<width>&q=85`.

| Key | File | Content | Where |
|---|---|---|---|
| hero | `hf_20261216_070327_a440d569-421d-4d66-9f86-f1d23a33a8c0.png` (2688×1520) | Paris zinc rooftops at sunrise, Eiffel Tower centre-right, big pastel sky | hero still (w=1920) and film frame 0 |
| shop | `hf_20261216_070433_d44be296-bb60-4963-9717-322e9ae9c174.png` | Storefront, gold "MAISON LEVAIN" fascia, open door | fallback still for film frame ~105 |
| room | `hf_20261216_070333_b79da4aa-c9e2-4828-8d96-78a5784b8f02.png` | Interior: window seat, marble counter, bread shelves | visit image (w=1280) |
| macro | `hf_20261216_070342_04dfb40b-2795-4d22-acd5-f20b4a17b9de.png` | Torn croissant macro, flying flakes | feature image (w=1280), film last frame |
| clipA | `hf_20261216_070548_3c087914-d487-4108-8b15-658b5e24a856.mp4` | MAGI-2, 1920×1080, 25 fps, 106 frames: rooftops → dive past dormers → street glide → stops on storefront | film frames 0–105 |
| clipB | `hf_20261216_070551_0752598b-fc9d-4f76-a667-813e73c2f9f7.mp4` | MAGI-2, 106 frames: storefront → through the door → counter → macro on torn croissant | film frames 106–211 |

Clip A's last frame and clip B's first frame are the same picture, so the two clips join into one 212-frame film with no visible cut.

## 5. Page structure

```
section#film (height: 100vh + 440vh; mobile 100vh + 380vh)
  div.stage (position:sticky; top:0; height:100vh; overflow:hidden)
    img.still   (hero plate, object-fit:cover)
    canvas#cv   (film frames, opacity 0 until the first frame is drawn)
    div.shade   (linear-gradient(180deg, transparent 55%, rgba(30,18,10,.28) 100%))
    div.hero-ui (nav, intro, product card, "Good morning,", giant wordmark)
    div.beat ×5 (text beats)
section#menu.menu
section#bakery.feature
section#visit.visit
footer.foot
```

## 6. Hero (inside the stage; positions in the 1440 × 712 frame, `--v` units)

- **Nav** (`left/right 44, top 26, height 32`, flex, centred):
  - logo `MAISON LEVAIN`: `.d`, size 32, stretch 72%, cocoa, links to `#film`
  - links `MENU` / `OUR BAKERY` / `VISIT` (to #menu, #bakery, #visit): Archivo 800, stretch 96%, size 14.5, uppercase, letter-spacing .01em, cocoa, 57 apart, starting 88 after the logo; hover opacity .7
  - no button or pill in the nav
- **Intro** at left 45, top 115, width 440: Figtree 25, line-height 1.28, letter-spacing -.005em, ink. Text: "A Paris bakery for bread, viennoiserie, and good mornings. Naturally leavened, baked fresh each day in the city."
- **Product card** at right 36, top 94, width 372, padding 22 56 26 24, bg `rgba(246,238,223,.94)`:
  - `h3.d` 44 / line-height .98: "THE MORNING" / "CROISSANT · 3.20"
  - p: Figtree 20.4, line-height 1.24, margin-top 16: "Our signature croissant: buttery, light and richly layered."
  - meta: border-top 1px rgba(90,52,24,.35), margin-top 14, padding-top 14, Archivo 800, stretch 92%, size 13.5: "VIENNOISERIE · WITH A COFFEE"
- **"Good morning,"** at left 24, bottom 174: Figtree 500, size 46, letter-spacing -.01em, cream, text-shadow `0 2px 18px rgba(30,18,10,.25)`
- **Wordmark** `h1.d` "MAISON LEVAIN" at left 20, bottom -2: size 196, stretch 63.4%, cream, nowrap, text-shadow `0 4px 30px rgba(30,18,10,.2)`

**Load entrance:** each of intro, card, "Good morning," and wordmark plays a WAAPI animation from `opacity 0, translateY(16px), blur(6px)` to none. Duration 1000 ms, easing `cubic-bezier(.2,.7,.2,1)`, delay `120 + i*90` ms, `fill: backwards`.

## 7. The scroll film

**Frame cache.** The MAGI clips have a single keyframe, so seeking a `<video>` is far too slow. For each clip, spawn an inline Blob worker that:
1. runs `importScripts('https://unpkg.com/mp4box@0.5.2/dist/mp4box.all.min.js')`
2. fetches the mp4 (CORS is open) and demuxes every sample with mp4box (`setExtractionOptions(track, null, {nbSamples:100000})`)
3. builds the avcC description (`box.write(DataStream)`, then slice off the first 8 bytes)
4. configures a `VideoDecoder` and decodes all chunks
5. draws each frame to an `OffscreenCanvas(1600, 900)`, converts it to a JPEG blob at quality .88, and posts `{i: round(timestamp*25) + offset, blob}` (offset 0 for A, 106 for B)

On the main thread, keep `frames[212]` of blobs. Create ImageBitmaps on demand in an LRU of 48 with 6 frames of look-ahead in the scroll direction. If a frame isn't ready, use the nearest decoded frame within ±8. While frames are still decoding, fall back to the nearest of three key stills (hero = frame 0, shop = 105, macro = 211).

**Draw.** Paint the frame on a full-viewport canvas at DPR `min(devicePixelRatio, 1.5)` with object-fit-cover math: `s = max(W/iw, H/ih)`, centred. The film frame is fractional: draw frame `floor(f)`, then draw frame `floor(f)+1` over it with `globalAlpha = f - floor(f)`, so slow scrubbing glides instead of stepping. Redraw whenever f changes by more than 0.02.

**Scroll → reel time.** Lenis runs with `duration 1.2` and easing `t => min(1, 1.001 - 2^(-10t))`, driven by `lenis.raf(now)` inside your own rAF loop. In every rAF:
- `p = clamp(scrollY / (film.offsetHeight - innerHeight))`
- `t = p × 7.9` (seconds of the original reel)

**Reel time → film frame.** Use these anchors `[t, frame]`:
`[0,0] [0.4,3] [1.3,34] [2.0,66] [4.27,105.5] [5.45,156] [6.8,184] [7.9,211]`

Between two anchors, `u = (t - t0)/(t1 - t0)`. The frame is `f0 + (f1 - f0) × (0.6u + 0.4·smoothstep(u))`, with `smoothstep = u²(3 - 2u)`.

Result: a near-still opening, the dive during 1.3–2.0, street level for beat 1, the storefront held by 4.27, the interior for beat 3, the counter for beat 4, and the macro from 6.8. Redraw only when the rounded frame changes.

**Hero UI out.** `q = clamp((t - 1.30)/0.13)`. Set opacity `1 - q`, `filter: blur(10q px)`, and `visibility: hidden` at q = 1. There is no translate.

## 8. Text beats

All beats are `.d` (Archivo 900, 65% stretch, uppercase), white, with text-shadow `0 3px 26px rgba(25,14,6,.32)`. Every line is a `span.ln` (display block). Each line is driven by reel time `t`:
- `pin = clamp((t - tin - i·stagger) / d0)`, where `d0 = 0.27 - stagger·(n-1)` for staggered beats, else 0.13
- `pout = clamp((t - tout) / 0.13)`
- `e = 1 - (1 - pin)³`
- opacity `e·(1 - pout)`, blur `(1 - e)·14 + pout·12` px, `translateY((1 - e)·0.32em)`

| # | Text (lines) | tin | tout | stagger | Position / size (--v) |
|---|---|---|---|---|---|
| 1 | THE CITY / IS ASLEEP, / AND WE'RE UP. | 1.97 | 3.20 | 0.067 | left 24, top 318, size 84 |
| 2 | WE KNEAD. | 3.47 | 4.27 | 0 | left 780, top 392, size 132 |
| 3 | GRAB THE WINDOW SEAT. / STAY UNTIL THAT / LAST ONE'S GONE. | 4.80 | 5.30 | 0.03 | left 24, top 430, size 68; colour butter #F1D58A, shadow alpha .45 |
| 4 | SHAPED THE / MINUTE / YOU'RE UP. + stats row | 5.75 | 6.60 | 0.03 | left 24, top 300, size 80 |
| 5 | THIS IS THE BITE / WE GOT UP FOR. | 6.83 | never | 0 | centred, top 150, size 124 |

Beat 4 stats row: flex, gap 44, margin-top 28. There are three `.ln` items, each with a small label (Figtree 600, size 13, letter-spacing .08em, uppercase, white at 85%) over a value (Archivo 900, stretch 70%, size 44, white): **RISE 72 h**, **OVEN 212 °C**, **LAYERS 27**.

Beat 5 stays on screen. When the sticky stage reaches the end of `#film`, it scrolls up with the film's last frame.

## 9. Sections (`--u` units; reveal on scroll)

**Reveal:** every `.rv` element starts at `opacity 0, translateY(18px)` and transitions to none over 1 s `cubic-bezier(.2,.7,.2,1)`. An IntersectionObserver with rootMargin `0 0 -8% 0` adds the class once, and siblings are staggered by 0.08 s each.

**Button `.pill`:** height 46, padding 0 36, radius 999, cocoa bg, cream text, Archivo 800, stretch 88%, size 17, uppercase, letter-spacing .02em. Hover bg is ink over .3 s.

### Menu (`#menu`, bg butter, padding 40 50 30 66, height ≈ 640)
- Top row (flex, space-between):
  - h2.d, size 94, stretch 71%, cocoa: "WARM AT SEVEN." / "GONE BY NOON."
  - p at width 400, margin-top 22, size 18.2, line-height 1.32, ink: "A daytime selection of classic Parisian bakes, made in small batches with French butter, seasonal ingredients and a slow, natural rise."
- Two columns (grid 612 | 619, gap 85, margin 24 0 0 8). Each item has border-top 1.5px rgba(90,52,24,.4), padding 16 0 14, and a grid `1fr auto`:
  - name: h4.d 31, stretch 69%
  - price: Archivo 800, stretch 85%, size 25
  - description: size 18.2, line-height 1.22, max-width 450
  - min-height 95 (left) / 103 (right)
- Left: CROISSANT 3.20 "Buttery, flaky and deeply aromatic." · PAIN AU CHOCOLAT 3.60 "Laminated dough with a rich dark chocolate core." · BAGUETTE 2.80 "A classic Parisian baguette with a crisp crust / and a creamy, open crumb." Then the "SEE THE BAKES" pill, 34 below.
- Right: KOUIGN-AMANN 4.50 "Caramelized, crisp and tender, with layers of butter and a hint of sea salt." · CANELÉ 3.00 "A Bordeaux classic: a caramelized shell and a soft, custardy centre." · CAFÉ CRÈME 3.80 "Rich espresso with steamed milk and a light, velvety foam."

### Feature (`#bakery`, bg deep #451E0F, height 474, overflow hidden)
- Macro image absolutely placed top 0 / right 0, width 830, full height, object-fit cover, object-position 62% 46%.
- Card at left 34, top 20, 640 × 420, bg #F6EEDF, padding 32 46:
  - eyebrow: Archivo 800, stretch 90%, size 15, "OUR SIGNATURE DOUGH"
  - h2.d: size 72, stretch 74.5%, margin-top 14, "SLOW DOUGH." / "EARLY CITY."
  - p: size 18.2, line-height 1.4, nowrap, margin-top 22, three lines: "A long, natural fermentation for deeper flavour, / a lighter texture and a better bread. It's the time, / the temperature and the early morning hands that make it."
  - stats row: border-top, margin-top 18, padding-top 20. Columns are 160 and 191 wide, each with a right divider and 42 gap:
    - values: Archivo 900, stretch 70%, size 38
    - labels: Archivo 800, size 12, uppercase, margin-top 10
    - **72 h** NATURAL RISE · **212 °C** BAKE TEMPERATURE · **5:00** OVENS ON

### Visit (`#visit`, bg sky, padding 26 40 32 60, grid 616 | 648, gap 76)
- Left column:
  - h2.d: size 77, stretch 76%, margin-top 8, "COME HUNGRY." / "LEAVE WARM."
  - Info row: border-top, margin-top 28, padding-top 20.
    - First column is 318 wide with a right divider, then 46 gap.
    - Labels are h5 (Archivo 800, stretch 88%, size 17); text is p (size 19.6, line-height 1.33).
    - **OUR BAKERY** "9 Passage des Fournées / 75011 Paris, France" · **HOURS** "Tue – Sun  7:00 – 18:00 / Closed Monday"
  - Pill "GET DIRECTIONS", margin-top 42.
- Right column: the room image at width 100%, height 375, object-fit cover.

### Footer (bg ink, cream text, padding 36 62 0)
- Row (space-between):
  - "Ovens on at five." in Archivo 800, stretch 78%, size 38
  - link grid with columns 220 | 193 | 124. Headings are Archivo 800, size 15, uppercase; links are Figtree size 17, line-height 1.41, opacity .92, hover .65.
  - Columns: EXPLORE (Menu, Our bakery, Journal) · VISIT (Directions, Hours, Contact) · FOLLOW (Instagram, Newsletter)
- Giant wordmark `.d` "MAISON LEVAIN": size 196, butter, nowrap, line-height .8, margin 10 0 0 -10, padding-bottom 24.

Every in-page link scrolls with `lenis.scrollTo(target, {duration: 1.6})`.

## 10. Small screens (≤ 820 px, or portrait ≤ 1100 px; units are px of a 390-wide frame)

- Film: height 100vh + 380vh.
- Nav: left/right 18, top 16; logo 24; links pushed right with gap 16, size max(11px, 11.5).
- Intro: top 70, width 330, size max(13px, 15).
- Product card: moves to the left (left 18, top 160, width 250, padding 14 16); h3 28; p 13.
- "Good morning,": size 26, bottom 96.
- Wordmark: `font-size: 15.6vw`, left 3.5vw, bottom 18.
- Beats:
  - b1: left 16, top 34vh, 54
  - b2: right 16, top 40vh, 76
  - b3: left 16, top 52vh, 35
  - b4: top 30vh, 54, stat values 30
  - b5: top 18vh, 54
- Menu:
  - padding 36 18; h2 60
  - the columns become one flex column (`.col {display: contents}`), with the pill last (`order: 1`)
  - item h4 24, price 20, description 14
  - pills: height clamp(44px, 30u, 60px)
- Feature: the photo sits on top (height 240), the card follows with margin -30 14 18 and padding 22 20; h2 54, text wraps normally (the `<br>`s are hidden), stats 28.
- Visit: one column, padding 36 18, h2 58, image height 220.
- Footer: stacked, the three link columns side by side, wordmark 15.6vw.

## 11. Reduced motion

With `prefers-reduced-motion: reduce`:
- `#film` is only 100vh, so the hero still shows with no film.
- Beats are hidden, the worker isn't started, and Lenis is off (native scroll).
- `.rv` elements show immediately, with no load animation.
````
