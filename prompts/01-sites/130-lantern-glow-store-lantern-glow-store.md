# Lantern Glow Store — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Lantern Glow Store |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | Stores & Fashion / E-commerce |
| **URL Original** | https://motionsites.ai/design/lantern-glow-store |
| **Slug** | `/design/lantern-glow-store` |
| **Longitud del Prompt** | 18,316 caracteres |

## Descripción

Free AI website template. A dark lantern shop where you click each lantern to turn its glow on and use a brightness slider to light up the product.

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# Lantern Glow Store — exact recreation prompt

Build a two-page lantern store for a fictional brand, **LANTERNA**, as one `index.html` (HTML + CSS + vanilla JS, no libraries). Both pages sit in one file and switch by URL hash.

1. **Home** (`#/`): a dark night studio with three handmade lanterns on a floor: a paper globe, a brass storm lantern and a dotted clay pot. Each lantern switches on and off when clicked, with a soft cross-fade into a lit photo of itself.
2. **Product** (`#/harbour-brass-lantern`): the brass storm lantern on the left, with light-tone swatches and a vertical brightness slider. The slider fades the lantern from cold to fully lit: the flame, glass glow and floor pool build up. A details column sits on the right.

Every timing below was measured frame by frame from a reference reel at 30 fps. Keep the numbers exactly.

---

## 1. Fonts

- **Outfit** variable (weight 100–900), latin subset, from Google Fonts: `https://fonts.gstatic.com/s/outfit/v15/QGYvz_MVcBeNP4NJtEtq.woff2`. Embed it as base64:
  `@font-face{font-family:"Outfit";src:url(data:font/woff2;base64,…) format("woff2");font-weight:100 900;font-display:block}`
- Every text uses Outfit: `font-family:"Outfit",system-ui,sans-serif`. The body weight is **300**, and small caps labels use **400**. Turn on `-webkit-font-smoothing:antialiased`.

## 2. Colours

| Token | Value | Use |
|---|---|---|
| `--bg` | `#050911` | page / wall (sampled from the photos' edges) |
| `--text` | `#F1F2F6` | main text, icons |
| `--muted` | `#A9AEBD` | home subline |
| `--line` | `rgba(241,242,246,.2)` | hairlines |
| category labels | `#C9CCD5` | PAPER LANTERN etc. |
| rule label | `#D9DCE4` | FEATURED LANTERNS |
| control labels | `#D4D7DF` | ADJUST … |
| paragraph | `#C9CDD6` | product description |
| accordion labels | `#DADCE3` | |
| quantity | `#D7DAE1` | |
| tone 1 Warm | `#F2B260` | swatch + slider fill |
| tone 2 Candle | `#FFCF7A` | |
| tone 3 Moon white | `#DDE6FF` | |
| slider knob | `#616064`, hover/drag `#838387` | |
| tooltip | `rgba(14,17,26,.62)` + `backdrop-filter:blur(6px)`, text `#E4E6EC` | |

`html,body{height:100%;background:#050911;color:#F1F2F6;overflow:hidden}`. Links inherit their colour and have no underline. Buttons have no background or border, use `font:inherit` and `cursor:pointer`. **Never hide the cursor.**

## 3. Assets (direct Higgsfield result links)

All six photos are 2048×1360 (3:2) PNGs with the same camera and framing. Load each one through the image CDN as WebP:
`https://images.higgs.ai/?default=1&output=webp&url=<encodeURIComponent(result_url)>&w=2048&q=85`

| Key | Picture | result_url |
|---|---|---|
| `h0` | home, all three lanterns **off** | `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261215_193003_1ab1f2ec-5dc8-4414-bb21-f06010ee0857.png` |
| `h1` | home, all three lanterns **lit** (warm amber, floor pools) | `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261215_193113_b63ee473-084f-494b-a168-23fa2b417fa1.png` |
| `p0` | product, storm lantern **off** (left third of frame) | `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261215_193004_de82cb8e-770d-4abd-9564-fefa41674c33.png` |
| `p1` | product, lit **warm** | `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261215_193115_a4585316-9dd5-4c77-bdcc-3fffd4de9ef6.png` |
| `p2` | product, lit **candle** | `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261215_193117_7f598ca1-d303-4b61-a131-9ecd92eb8df2.png` |
| `p3` | product, lit **moon white** (brass reads silver) | `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261215_193119_fffaf182-f1d3-4a84-baad-01980cd5790f.png` |

Measured lantern boxes in the 2048×1360 plates:
- **Paper:** x 252–614, y 377–806.
- **Storm:** x 886–1167, y 261–823.
- **Ceramic:** x 1455–1731, y 413–798.
- **Product lantern:** x 455–926, y 189–1200.

`p2` and `p3` sit 1 plate px higher than `p1`, so shift them down with `translate:0 1.4px` (design px).

Preload all six at start (`new Image()` + `decode()`). A page fades in only after its own plates are decoded, with a 2.5 s cap.

## 4. Icons (inline SVG `<symbol>`s, stroke `#F1F2F6`, no fill)

- **menu** (viewBox 0 0 34 34): `M3 9h28M3 17h28M3 25h28`, stroke-width 1.6.
- **bag** (34×34): body `M7 11h20l-1.4 18H8.4z` (linejoin round) and handle `M12.5 13V9.5a4.5 4.5 0 0 1 9 0V13`, stroke 1.6.
- **lantern logo** (0 0 22 32), stroke 1.4:
  - ring `M8 3.2a3 3 0 0 1 6 0`;
  - cap `M5.5 7h11l1.6 3H3.9z`;
  - body `rect x3.4 y10 w15.2 h18 rx3.6`;
  - base `M2.5 30.5h17`.
- **arrow** (0 0 17 17): `M2 8.5h12.5M9.5 3.5l5 5-5 5`, stroke 1.5.
- **chevron** (0 0 16 16): `M3.5 6l4.5 4.5L12.5 6`, stroke `#DADCE3` 1.5.
- **minus** `M3 8h10`; **plus** `M3 8h10M8 3v10` (16×16, stroke 1.5).
- **small bag** (17×17), stroke 1.3: body `M3.2 5.5h10.6l-.8 9.5H4z`, handle `M6.2 6.5V4.6a2.3 2.3 0 0 1 4.6 0v1.9`.

## 5. Layout system

- **Landscape tier** (width ≥ 820 and width/height ≥ 1.05): each page has a `.frame` that is exactly **1440×900 design px**. It is scaled by `s = min(innerWidth/1440, innerHeight/900)` with `transform: translate((W-1440s)/2, (H-900s)/2) scale(s)` and origin 0 0, so the frame is contained and centred.
  - Set `--ox = ((W-1440s)/2)/s` px: the side gap in design px.
  - The nav is **outside** the frame and pinned to the viewport edges. Its sizes are multiplied by `--s` (= s).
- **Portrait tier** (width < 820 or width/height < 1.05): the frame is hidden and a stacked `.flow` layout is shown (section 10).
- On resize, recompute everything.

### Full-screen backdrop (no visible photo edges)

The photos' wall is one flat colour (#050911) and their floor is a soft horizontal band. Behind every plate, inside the frame, draw a `.bd` layer that reaches past both screen edges: `left/right: calc(-1*var(--ox) - 4px)`, top 0, height 1600px. Paint it with the same band, so the photo melts into a backdrop that spans the whole width.

- **Home** (`linear-gradient(180deg, …)`): `#050911 0`, `#050810 471px`, `rgb(9,12,17) 480px`, `rgb(14,16,21) 497px`, `rgb(19,21,25) 514px`, `rgb(24,26,30) 527px` (brightest horizon), `rgb(21,23,28) 539px`, `rgb(17,19,25) 556px`, `rgb(14,17,23) 573px`, `rgb(12,15,22) 590px`, `rgb(10,14,21) 607px`, `rgb(8,12,20) 632px`, `rgb(7,11,19) 657px`, `rgb(6,10,18) 719px`, `#050911 804px`.
- **Product**, base layer: `#050911 0`, `#050911 680px`, `rgb(6,9,18) 697px`, `rgb(8,11,20) 708px`, `rgb(11,15,23) 730px`, `rgb(14,18,26) 753px`, `rgb(14,17,25) 787px`, `rgb(12,16,24) 820px`, `rgb(10,14,22) 843px`, `rgb(8,12,20) 865px`, `rgb(7,11,19) 899px`, `#050911 1000px`.
- **Product**, a second darker layer for the right half, masked with `linear-gradient(90deg, transparent 45%, #000 70%)`: `#050911 0`, `#040811 680px`, `rgb(4,8,17) 697px`, `rgb(7,10,19) 753px`, `rgb(7,11,19) 787px`, `rgb(5,9,17) 843px`, `rgb(3,6,15) 899px`, `#050911 1000px`.

### Plates

- Every `.plate` is `position:absolute; left:0; top:-40px; width:1440px; height:956px; background-size:100% 100%`. This cover-fits 3:2 into 1440×900, cropping 28 px top and bottom; the extra 12 px of offset lifts the scene.
- Mask: `linear-gradient(90deg, transparent, #000 9%, #000 91%, transparent)` **intersected** with `linear-gradient(transparent, #000 5%, #000 95%, transparent)`. Use `-webkit-mask-composite:source-in`.
- When the viewport is exactly 16:10 (|W/H − 1.6| < .02), drop the mask.

## 6. Nav (both pages)

- `position:absolute; top:0; left:0; right:0; height:82·s px; padding 0 48·s px; flex; space-between; z-index 20`.
- **Left:** menu button, 34·s px square.
- **Right:** bag button, 34·s px square.
- **Centre:** logo, absolutely centred (`left:50%;top:50%;translate(-50%,-50%)`). It is a link to `#/`: the lantern icon (22·s × 32·s, margin-right 4·s) followed by **LANTERNA**.
  - Wordmark: 26·s px, weight 300, `letter-spacing:.32em`, `padding-left:.32em` so the tracking stays optically centred.
  - Gap between icon and wordmark: 14·s px.

## 7. Home page (design px inside the 1440×900 frame)

Layers, back to front: `.bd` backdrop → plate `h0` → three `h1` plates (one per lantern) → UI.

- **Per-lantern lit layers.** Use `h1` three times, each masked to one lantern with horizontal gradients:
  - Paper: `linear-gradient(90deg, #000 33.1%, transparent 38%)`.
  - Storm: `linear-gradient(90deg, transparent 33.1%, #000 38%, #000 61.5%, transparent 66.3%)`.
  - Ceramic: `linear-gradient(90deg, transparent 61.5%, #000 66.3%)`.

  Each starts at `opacity:0`. Use `mask-composite:add` for these, so they don't intersect with the edge mask.
- **Rule.** `top:104px`, `left/right: calc(48px - var(--ox))`, so it spans the full screen. It is a flex row with gap 30, centred text **FEATURED LANTERNS** (17px, weight 400, `letter-spacing:.32em`, `#D9DCE4`) and two 1px `--line` bars (`flex:1;min-width:0`).
- **Click zones** (transparent, `cursor:pointer`):
  - Paper: `left 160, top 205, 290×345`.
  - Storm: `left 606, top 128, 232×422`.
  - Ceramic: `left 1000, top 232, 240×318`.
- **Tooltips.** One per lantern, centred with `translateX(-50%)`: paper at (304, 403), storm at (721, 396), ceramic at (1120, 405).
  - Size and type: 242×31 px, radius 4, 13.5px weight 400, `letter-spacing:.01em`, `white-space:nowrap`.
  - Text: **"Tap to turn the lantern on or off"**.
  - `opacity:0; pointer-events:none`.
- **Labels** (centred on x 304 / 721 / 1120, `top:556px`, `translateX(-50%)`, nowrap):
  - Category: 15px, weight 400, `letter-spacing:.2em`, `#C9CCD5`. Values: PAPER LANTERN / STORM LANTERN / CERAMIC LANTERN.
  - Name: 25px, weight 300, `#EEF0F4`, margin-top 9. Values: Moon Paper Lantern / **Harbour Brass Lantern** (a link to `#/harbour-brass-lantern`) / Dotted Clay Lantern.
  - Price: 22px, margin-top 6. Values: $45 / $75 / $55.
- **Hero block** (`top:686px`, full width, centred):
  - `h1` **"Glow That Welcomes Every Night"**: 54px, weight 300, `letter-spacing:-.003em`, line-height 1.1.
  - Paragraph **"Handmade lanterns to bring warmth and calm to your space."**: 21px, `--muted`, margin-top 16.
  - Outlined button **Shop now →** (a link to `#/harbour-brass-lantern`): `inline-flex`, gap 10, height 48, padding 0 33, margin-top 26, border `1.5px solid rgba(241,242,246,.55)`, radius 3, 19px weight 400. The arrow icon is 17×17.

### Home interactions

- **Tooltip.** `pointerenter` on a zone adds `.show`: opacity 1 over **0.15 s** `cubic-bezier(.25,.46,.45,.94)`. `pointerleave` removes it: opacity 0 over **0.1 s** ease-in. While shown, the tooltip stays in place and does not follow the mouse.
- **Click toggles that lantern** on its own; the others are unaffected. Animate its `h1` layer with WAAPI from its current computed opacity:
  - On: to 1 over **470 ms** (14 frames at 30 fps), easing `cubic-bezier(.25,.46,.45,.94)`.
  - Off: to 0 over **470 ms**, easing `cubic-bezier(.4,0,.3,1)` (slower start).

  Set the end value inline and cancel any running animation first.

## 8. Product page (design px inside the frame)

Layers: two `.bd` backdrops → plate `p0` → for each tone t (p1, p2, p3), two layers:
- a **full** layer with no extra mask;
- a **body** layer masked with `radial-gradient(ellipse 17% 42% at 33.7% 51%, #000 55%, transparent 100%)`. This ellipse covers just the lantern.

All tone layers start at opacity 0. The whole stage fades in as one block.

- **Control labels** (`left:72px`, 15px, weight 400, `letter-spacing:.2em`, `#D4D7DF`): **ADJUST THE LIGHT TONE** at `top:131`, **ADJUST BRIGHTNESS** at `top:263`.
- **Swatches.** Three buttons at `top:165`, centred on x 96 / 156 / 216.
  - Each is 44×44 and round. Inner dot inset 4.5px, coloured `#F2B260` / `#FFCF7A` / `#DDE6FF`. aria-labels Warm / Candle / Moon white.
  - Selection ring: `::after`, inset 0, `1.5px solid #B9BCC4`, opacity 0 → 1 over **0.1 s** linear on `.sel`. The first swatch starts selected.
- **Vertical slider.** Centred on x 107, `top:325`, 44×269 hit area, `touch-action:none`, `role="slider"`, aria 0–100, tabindex 0.
  - Track: 3px wide, `rgba(241,242,246,.14)`, radius 2.
  - Fill: from the bottom up to the knob, 3px wide, background `var(--tone)`, `box-shadow: 0 0 6px var(--tone), 0 0 14px color-mix(in srgb, var(--tone) 55%, transparent)`, transition 0.25 s on background and shadow.
  - Knob: 31px circle `#616064`, centred on the value (`bottom: p%`, `translate(-50%,50%)`), shadow `0 2px 8px rgba(0,0,0,.45)`. It turns `#838387` on hover or drag over 0.15 s.
  - Starts at **0** (off, knob at the bottom).
- **Info column** (`left:893px`, width 497):
  - Category **STORM LANTERN** at top 131: 15px, weight 400, `.2em`, `#C9CCD5`.
  - `h2` **Harbour Brass Lantern** at top 150: 44px, weight 300, nowrap.
  - **$75** at top 218: 31px.
  - Hairlines (1px `--line`, full 497 width) at tops 282, 466, 584, 645, 711.
  - Paragraph at top 310: 17.5px, line-height 27.5px, `#C9CDD6`. **"The Harbour Brass Lantern is a handcrafted classic that brings timeless character and a warm, steady glow to any space. Made from solid brass with a clear glass chimney, it blends durability with refined style for everyday use or special evenings."**
  - Buy row at top 508, height 45, flex:
    - minus button 47×45;
    - quantity number 75 wide, 17px, `#D7DAE1`;
    - plus button 47×45;
    - then, pushed right with `margin-left:auto`, **Add to Cart** 278×45 with the small bag icon, 18px weight 400.

    All have border `1.5px solid rgba(241,242,246,.6)` and radius 3. The stepper never goes below 1.
  - Accordions (rows with a chevron on the right, 15.5px weight 400, `.2em`, `#DADCE3`): **KEY FEATURES** at top 603, **SPECIFICATIONS** at top 669. They don't open.

### Product interactions

- **Brightness.**
  - Pointerdown on the slider captures the pointer. The value is `p = (rect.bottom - clientY) / rect.height`, clamped 0–1, and it follows the pointer while dragging.
  - ArrowUp/Right adds 0.05; ArrowDown/Left subtracts 0.05.
  - The knob and fill jump to `p` right away. The light **trails**: each rAF, `shown += (target - shown) * (1 - 0.75^(dt/16.67))`, so it settles about 0.15–0.2 s after release. Snap when the gap is under 0.002.
- **Light mapping.** Each tone t has a weight w_t (0–1).
  - Full layer opacity: `shown² · w_t` (floor pool and halo come in late).
  - Body layer opacity: `shown/(1+shown) · w_t` (the flame and glass light up early).
- **Tone change.** Clicking a swatch moves the ring and sets `--tone`. The weights cross-fade from their current values to one-hot over **250 ms**, easing `e = k·(2−k)` (ease-out quad). Clicking the current tone does nothing.
- The rAF loop runs only while something is changing.

## 9. Page switching and load fade

- `hashchange` (and first load, after `document.fonts.ready`): `#/harbour…` shows the product page, anything else shows home. It is a **hard cut**: the old page hides at once and the new page starts blank.
- Every element marked `data-r` starts at opacity 0. Once the page's plates are decoded (or after 2.5 s), each one fades 0→1 with WAAPI, easing `cubic-bezier(.25,.46,.45,.94)`, `fill:forwards`:

| group | delay | duration | home | product |
|---|---|---|---|---|
| 0 | 30 ms | 330 ms | nav, base plate | nav, photo stage, controls |
| 1 | 130 ms | 270 ms | rule, three labels | category, title, price |
| 2 | 230 ms | 270 ms | headline | paragraph |
| 3 | 330 ms | 270 ms | subline + button | buy row, accordions |

- Opacity only: no movement.
- Failsafe: 1200 ms after the reveal starts, finish every animation and set opacity 1, so a stalled timeline never leaves a blank page.
- Lit states are kept when you switch pages and back.

## 10. Portrait / phones and tablets

- The nav is 64px tall with padding 0 20. Icons are 28px, the wordmark 19px with gap 10, and the logo icon 16×24. Its background is `linear-gradient(#050911 70%, transparent)`.
- `.flow` fills the screen under the nav (`padding-top:64px`) and scrolls vertically.

**Home.** The flow is a flex column, vertically centred: a spacer before and after, the bottom one with flex-grow 1.4.

1. Rule row: margin 14/20/8, 12px, `.3em`.
2. A **shelf**: one continuous strip of the same photo, no tiles.
   - Strip width `W = innerWidth / 0.83` and `k = W/2048`. The strip is `2048k` wide and `780k` tall, showing plate rows 180–960: the plate is placed at `top:-180k`, height `1360k`.
   - It sits in an `overflow:hidden` row scrolled to `0.501·W − innerWidth/2`, so all three lanterns show in one line, centred on the storm lantern.
   - The strip window has a 5% side fade.
   - The three `h1` lit layers use the same masks as desktop.
   - Click hit boxes (in % of strip width; top and height in `k` units):
     - Paper: left 11.5%, w 19.5%, top 360k, h 470k.
     - Storm: left 42.5%, w 15%, top 240k, h 590k.
     - Ceramic: left 70%, w 15.5%, top 390k, h 430k.
   - The shelf background repeats the floor band in strip coordinates: the home stops above, minus 180, times `k`, ending `#050911` at 1020k. It continues under the labels.
3. Labels: a 3-column grid (padding 8 6 0, centred, nowrap).
   - Category `clamp(8px,2.3vw,12px)` with `.16em`.
   - Name `clamp(10px,3vw,19px)`.
   - Price `clamp(10px,2.8vw,16px)`.
4. Hero: padding 22/22/32.
   - `h1` `clamp(30px,8.6vw,46px)`, line-height 1.12.
   - Subline 16px.
   - Button 44 high, 16px, padding 0 26.

**Product:**
- **Photo block.** Full width, `aspect-ratio:940/1160`, max-height 72vh. Plates use `background-size:217.9% auto; background-position:5.4% 60%`, with a bottom fade `linear-gradient(#000 82%, transparent)`. The body mask is `radial-gradient(ellipse 25% 44% at 67% 49%, …)`.
- **Controls** overlay the top-left of the photo (left 20, top 16):
  - Labels 11px.
  - Swatches 34px in a row, gap 10.
  - Slider 36 wide, `min(42vh,300px)` tall, knob 26px.
- **Details** below the photo (padding 26/22/40):
  - Category 12px.
  - Title `clamp(28px,7.6vw,40px)`.
  - Price 24px.
  - Hairlines with margin 18 0.
  - Paragraph 15.5px, line-height 1.6.
  - The buy row fills the width, with Add to Cart flexing.
  - Accordions 13px with 16px padding.

## 11. Reduced motion

With `prefers-reduced-motion: reduce`:
- no CSS transitions;
- reveals set opacity 1 at once;
- lantern toggles jump;
- the slider light follows the knob without trailing;
- the tone switches instantly.
````
