# Mint Tin — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Mint Tin |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | Stores & Fashion / E-commerce |
| **URL Original** | https://motionsites.ai/design/mint-tin |
| **Slug** | `/design/mint-tin` |
| **Longitud del Prompt** | 22,904 caracteres |

## Descripción

Free AI website template. A playful product page for sugar-free mints where each flavour bursts out of the tin in its own colour. Includes the full code.

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# Sugar-free mint tin — five-flavour product hero with burst transitions

Build a single-page, single-screen product hero for an invented sugar-free mint brand called **Cluley**. It is one HTML file with inline CSS and JS, plus GSAP 3.12.5 from a CDN. The page never scrolls: it is a full-viewport "flavour carousel". An open tin sits bottom-right with its lid leaning against it; a juice splash erupts from the tin mouth across the page to the left, carrying ten mint tablets; a fruit floats above; a giant two-line tilted headline names the flavour. Switching flavour sucks everything back into the tin, the lid snaps shut and spins, a new background colour floods out of the tin as an expanding circle, and the new flavour bursts out again. Recreate it exactly as specified below.

## 1. Tech and fonts

- **Animation library:** GSAP 3.12.5, loaded from `https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js`. No plugins. Everything else is plain DOM, CSS and one `requestAnimationFrame` loop.
- **Fonts (Google Fonts):** `https://fonts.googleapis.com/css2?family=Archivo:ital,wdth,wght@1,62..125,900&family=DM+Sans:wght@500;700;800&display=swap`
  - **Archivo** italic, weight 900, variable width axis 62–125. Used for the headline (width 74) and the sticker text (width 100). Fallback `"Arial Black", sans-serif`.
  - **DM Sans** 500 / 700 / 800 for all UI text. Fallback `system-ui, sans-serif`.
- **Viewport meta:** `width=device-width, initial-scale=1, viewport-fit=cover`. Title: "Cluley — Sugar-free mints".
- `html, body`: height 100%, `overflow: hidden`, `touch-action: none`, antialiased text, body font DM Sans 500 15px/1.4.

## 2. Colours

| Token | Value | Use |
|---|---|---|
| cream | `#fff5ea` | pills (My tin, quantity, Add to tin), headline, sticker text |
| ink | `#2b1014` | all dark text, icons, outlines, counter chip |
| sticker | `#3a0b10` | starburst sticker fill |
| c1 / c2 | per flavour | background gradient stops |

The background is `radial-gradient(120% 120% at 8% 0%, c1 0%, c2 78%)` on a fixed full-screen layer. The `html` background is the flavour's c2. Over it sits a fixed grain layer: an inline SVG `feTurbulence` (fractalNoise, baseFrequency .9, 2 octaves) tiled 160×160, opacity .06, `mix-blend-mode: multiply`, no pointer events.

## 3. Assets (all hosted; use these exact URLs)

All art is transparent WebP served through an image proxy.

**Sprite sheets, one per flavour.** Each holds the juice splash, the open tin body filled with mints, and the ten loose mint tablets, already coloured for that flavour. The watermelon sheet is taller and also holds the watermelon slice, the brand logo, five watermelon seeds and the five small selector tins.

- **Watermelon sheet** (1818 px wide): https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2F7a34f458-876c-4863-94cc-d36c060442f5.png&w=1818&q=90
- **Lemon sheet** (1818 px wide): https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2F6aaedd1c-2375-4f7b-a427-f1d24107dbd8.png&w=1818&q=90
- **Mint sheet** (1818 px wide): https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2F3e570240-8bdf-4c25-aa9d-319d2de39b45.png&w=1818&q=90
- **Blueberry sheet** (1818 px wide): https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2F1a3769d1-1294-4b73-9b03-d65050f39a0c.png&w=1818&q=90
- **Orange sheet** (1818 px wide): https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fe3fba32c-73de-485a-a7e3-a266e89c767f.png&w=1818&q=90

**Lids, one per flavour.** A full round tin lid seen slightly from the side, with the Cluley wordmark, "SUGAR-FREE MINTS", a fruit illustration and the flavour name, water droplets on the surface.

- **Watermelon lid** (1000×1000): https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261213_094127_b4cc5119-c6f1-49e2-b482-68c2d89dfd44.png&w=1000&q=90
- **Lemon lid** (1000×1000): https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261213_094128_c4e528b0-0349-4541-957a-956b02d0d4bd.png&w=1000&q=90
- **Mint lid** (1000×1000): https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261213_094129_741f134b-ca51-4251-afbc-1acb354dc0d2.png&w=1000&q=90
- **Blueberry lid** (1000×1000): https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261213_094129_ad0376f9-227d-4c20-98a9-ccb6607b20eb.png&w=1000&q=90
- **Orange lid** (1000×1000): https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261213_094128_35d4514d-59c8-4964-bee4-d8adc44cfd6b.png&w=1000&q=90

**Fruit, for the four non-watermelon flavours** (the watermelon slice comes from its sheet): a lemon wedge, a sprig of mint leaves, a cluster of blueberries, an orange wedge.

- **Lemon fruit** (900×900): https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261213_094126_e915152a-dc9e-4c6c-9a0b-0216eb1ec3f7.png&w=900&q=90
- **Mint fruit** (900×900): https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261213_094128_c4b242c8-5da4-437f-a297-96c07f7e0b03.png&w=900&q=90
- **Blueberry fruit** (900×900): https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261213_094127_f4755a31-ea87-44f7-bc99-cc355b82dd9e.png&w=900&q=90
- **Orange fruit** (900×900): https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261213_094226_629140f2-b329-4c07-9bee-44de323f88c7.png&w=900&q=90

**Crop rectangles inside every sheet** (pixels, sheet is 1818 wide). The first twelve rows are identical in all five sheets; the rows from `fruit` down exist only in the watermelon sheet.

| Sprite | x | y | w | h |
|---|---|---|---|---|
| splash | 0 | 0 | 1818 | 1130 |
| tin | 0 | 1138 | 963 | 1188 |
| mint0 | 971 | 1138 | 253 | 268 |
| mint1 | 1232 | 1138 | 264 | 210 |
| mint2 | 1504 | 1138 | 263 | 515 |
| mint3 | 971 | 1661 | 252 | 272 |
| mint4 | 1231 | 1661 | 261 | 261 |
| mint5 | 1500 | 1661 | 259 | 223 |
| mint6 | 971 | 1941 | 251 | 209 |
| mint7 | 1230 | 1941 | 256 | 207 |
| mint8 | 1494 | 1941 | 167 | 211 |
| mint9 | 971 | 2160 | 235 | 195 |
| fruit | 971 | 2363 | 672 | 750 |
| logo | 0 | 3121 | 561 | 150 |
| seed0 | 569 | 3121 | 92 | 85 |
| seed1 | 669 | 3121 | 124 | 73 |
| seed2 | 801 | 3121 | 54 | 47 |
| seed3 | 863 | 3121 | 87 | 93 |
| seed4 | 958 | 3121 | 103 | 91 |
| sel0 | 1069 | 3121 | 219 | 196 |
| sel1 | 1296 | 3121 | 219 | 197 |
| sel2 | 1523 | 3121 | 219 | 198 |
| sel3 | 0 | 3327 | 219 | 200 |
| sel4 | 227 | 3327 | 219 | 201 |

**How the sheets are used.** At load, each sheet image is loaded and decoded, then every sprite is cut out into its own `<canvas>` with `drawImage(sheet, x, y, w, h, 0, 0, w, h)`. Those canvases are the on-page elements (styled `width:100%; height:100%; display:block`). Lids and generated fruit are plain `<img>` elements, also pre-decoded. All five flavours are prepared up front, so a flavour change only swaps ready-made elements with `replaceChildren` and never decodes anything mid-animation. The logo, seeds and selector tins are drawn once from the watermelon sheet.

## 4. Stage and responsive model

Everything lives in a `<main class="stage">`, `position: fixed; left: 0; top: 0; transform-origin: 0 0`, laid out in **design pixels** and scaled to the viewport by script on load and on every resize. Reference design size: **1344 × 752**.

Inside the stage, all product art (fruit, splash, seeds, headline, mints, tin, lid, sticker) sits in one `.art` group (`position:absolute; left:0; top:0; transform-origin:0 0`) that gets its own translate + scale, so the art can shrink and move independently of the UI.

Let W, H be the viewport size.

**Wide / fluid layout** (used when `W/H ≥ 0.8` and `W ≥ 560`):
- `Wd = max(900, 752 × W / H)`; `scale = min(H / 752, W / Wd)`.
- Stage size in design px: `Ws = min(W / scale, 1560)`, `Hs = H / scale`. Stage transform: `translate((W − Ws×scale)/2, 0) scale(scale)`.
- So on 16:9 screens the stage is 1337–1344 × 752; on squarer windows it narrows to 900 design px wide and grows taller.
- UI is pinned to corners (see section 5). The nav links are hidden when `Ws < 1130`.
- Art scale `artS = min(1, (Ws − 527) / 592)`; art offset `x = (Ws − 81) − 1263 × artS`, `y = Hs − 752 × artS`. This keeps the lid's right edge 81 px from the right and the tin sitting on the bottom edge, and shrinks the art so the tin never covers the buttons.
- Headline is kept at stage position left 60, top 158, font-size 166 px regardless of art scale (its position and size are divided by `artS` and offset by the art translate, because it lives inside the art group).

**Phone / portrait layout** (when `W/H < 0.8` or `W < 560`; adds class `m` on `<html>`):
- Design width `Dw = max(430, 760 × W / H)`; `scale = W / Dw`; stage is `Dw × (H/scale)`, transform `scale(scale)`.
- Bottom safe area: measure `env(safe-area-inset-bottom)` with a hidden probe element and expose it (in design px) as `--sb`.
- Art: `bottom = Hs − 212 − sb`; `artS = clamp(0.44, (bottom − 395) / 466, 0.62)`; offset `x = Dw + 6 − 1263 × artS`, `y = bottom − 847 × artS`. The lid ends just above the bottom controls and the splash runs off the left edge.
- Headline: stage position left 26, top 166. Font size is fitted per flavour: set 100 px, measure the widest line (including the second line's indent), then `size = min(122, 100 × (Dw − 60) / width)`.
- UI changes: nav links, the two round arrows and the "Ingredients & nutrition" link are hidden. Logo 128×34 at left 22, top 20. "My tin" becomes icon + counter only (text font-size 0), right 20, top 14, height 46, padding 0 12px 0 14px. Label at left 24, top 84, 10.5 px, gap 10. Description at left 24, bottom 150 + sb, width 290, 14px/1.38, min-height 58. Selector becomes a horizontal row at left 20, bottom 84 + sb, gap 4, each button 52×48, active dot centred under the tin (bottom −6). Controls row at left 24, right 24, bottom 20 + sb, gap 12: quantity pill 118×52 fixed, "Add to tin" fills the rest (height 52, padding 0 18, centred), with its hover state disabled.

## 5. UI elements (design px, wide layout)

- **Logo** (from the watermelon sheet, cream script wordmark "Cluley" with ®): left 55, top 15, 187×50, wrapped in a link.
- **Nav**: left 519, top 34, flex gap 47, DM Sans 700 15.5 px, letter-spacing −.01em. Links: "Flavours" (active), "Our story", "Delivery". Each link has 10 px bottom padding and an absolutely placed 7 px-high SVG squiggle underline (path `M1 4c5-5 8 5 13 0s8 5 13 0 8 5 13 0 8 5 13 0 8 5 13 0`, viewBox 0 0 68 7, stretched to the link width, stroke ink 1.8, round caps) that fades in over .3 s on hover and is always visible on the active link.
- **"My tin" pill**: right 83, top 16, 166×53, radius 99, cream, centred row with gap 10: a 24 px outlined box icon (stroke ink 1.7), the text "My tin" (800, 15.5 px), and a counter chip (min-width 28, height 28, radius 99, ink background, cream 13 px text) starting at "0". Hover scales it 1.04 over .4 s.
- **Label row**: left 56, top 94, flex gap 12, DM Sans 800 11.5 px, letter-spacing .17em, uppercase: an 18 px 8-point star icon in ink, "SUGAR-FREE MINTS", a 32×1.5 px ink rule, then the counter "01 / 05" (updates to 02…05 per flavour).
- **Headline** (`<h1>`): Archivo italic 900, `font-variation-settings: "wdth" 74`, 166 px, line-height .88, letter-spacing −.02em, uppercase, colour cream, `white-space: nowrap`, rotated **−9.5°** around its top-left corner, at left 60, top 158. Two lines; each line is a block with `overflow: hidden` (padding .09em .12em .02em .02em, with matching negative margins so the mask does not clip the italic overhang), and the second line is indented `margin-left: .26em`. Every letter is its own inline-block span.
- **Description**: left 56, bottom 105, width 360, DM Sans 500 15.5 px/1.42. Paragraph height 44. Below it, 13 px down, a link "Ingredients & nutrition" (800, 14 px, underlined with 4 px offset and 1.5 px thickness) followed by a "+", gap 12.
- **Controls**: left 56, bottom 25, flex gap 16.
  - Quantity pill: 124×53, radius 99, cream, padding 0 18, "−", the number, "+" spaced apart; 800 16 px; the − / + buttons are 26×26 with 24 px glyphs and shrink to .8 while pressed.
  - "Add to tin" pill: height 53, padding 0 30, radius 99, cream, 800 16 px, content "Add to tin", a 1.5×20 px divider at 60% opacity, then the price "£2.90". Hover: background ink, text cream, lifts 2 px (.4 s, `cubic-bezier(.2,.7,.1,1)`); active scales .96.
- **Flavour selector** (right edge): a column at right 34, top 216, width 73, gap 5, of five buttons 73×68, each showing one small tin from the watermelon sheet (`sel0`…`sel4`, object-fit contain) in the order watermelon, lemon, mint, blueberry, orange. Hover: tin scales 1.1 and rotates −6°. Active: scales 1.18 and a 5 px ink dot appears 10 px to its left (scale 0→1, .4 s). Inactive tins get `saturate(.85)`.
- **Arrows**: two 42 px circles with a 1.6 px ink outline at right 51, top 171 (up arrow) and top 583 (down arrow); icon stroke 2. Hover fills ink with a cream icon; active scales .9. Aria labels "Previous flavour" / "Next flavour".

## 6. Product art placement (design px inside the art group)

Layer order, back to front: fruit, splash, seeds, headline, mints, tin, lid, sticker. Then the UI.

| Element | x | y | w | h |
|---|---|---|---|---|
| Splash | 0 | 117 | 909 | 565 |
| Tin body | 671 | 356 | 321 | 396 |
| Lid | 797 | 381 | 466 | 466 |
| Sticker | 1044 | 315 | 105 | 104 |
| Fruit — watermelon | 617 | 102 | 224 | 250 |
| Fruit — lemon | 610 | 96 | 240 | 240 |
| Fruit — mint | 606 | 86 | 250 | 250 |
| Fruit — blueberry | 606 | 92 | 244 | 244 |
| Fruit — orange | 608 | 94 | 242 | 242 |

The lid deliberately overflows the bottom of the stage, so about a fifth of it is cut by the page edge.

**Mints** (mint0…mint9, nearest the tin first): (778.7, 434, 84.3×89.3), (581, 578, 88×70), (697, 458.7, 87.7×171.7), (521.7, 492, 84×90.7), (601.3, 356.7, 87×87), (476.3, 370, 86.3×74.3), (519, 252.7, 83.7×69.7), (337.3, 394.3, 85.3×69), (353, 317.7, 55.7×70.3), (180, 251, 78.3×65).

**Seeds** (seed0…seed4; shown only for watermelon): (598, 184.7, 30.7×28.3), (845.3, 307.3, 41.3×24.3), (267, 432, 18×15.7), (289, 438.7, 29×31), (432, 505.7, 34.3×30.3).

**Sticker**: an inline SVG starburst, viewBox −52 −52 104 104, a 32-point polygon alternating radius 51 and 43, fill `#3a0b10`. Centred on it, live two-line text in Archivo italic 900 (width 100), 22 px, line-height .92, cream, uppercase, rotated −6°.

**Tin mouth point** (where mints leave and return): (800, 500).

## 7. The five flavours

| # | Headline lines | c1 | c2 | Sticker | Description |
|---|---|---|---|---|---|
| 01 | WATER / MELON | `#ffcdc9` | `#f0847c` | ZERO / SUGAR | Juicy watermelon, a cool mint finish and absolutely no sugar. 50 mints in a pocket tin. |
| 02 | SOUR / LEMON | `#ffe680` | `#ffc21f` | EXTRA / ZING | Sharp Sicilian lemon with an icy mint snap and absolutely no sugar. 50 mints in a pocket tin. |
| 03 | COOL / MINT | `#d3f7e3` | `#5fcf9c` | ICE / COLD | Garden mint, a blast of menthol and absolutely no sugar. 50 mints in a pocket tin. |
| 04 | BLUE / BERRY | `#dcdeff` | `#8c92ee` | NEW / DROP | Ripe blueberry, a soft mint finish and absolutely no sugar. 50 mints in a pocket tin. |
| 05 | JUICY / ORANGE | `#ffdcb0` | `#ff9440` | VIT / C+ | Sun-ripe orange, a cool mint finish and absolutely no sugar. 50 mints in a pocket tin. |

Headline colour is `#fff5ea` for all (lemon uses `#fff9ee`). Price is £2.90 per tin.

## 8. Animations

All timings in seconds; GSAP easing names.

### 8.1 Burst-in (on load and after every flavour change)

The headline is rebuilt (letters re-split), then one timeline with default ease `power3.out`:

| Start | Element | From → to | Duration | Ease |
|---|---|---|---|---|
| 0 | Lid | x −118, y −22 (shut over the tin; on first load also rotation −40°) → x 0, y 0, rotation 0 | .9 | `back.out(1.6)` |
| .08 | Splash | `clip-path: circle(0% at 97% 88%)`, scale .86 → `circle(150% at 97% 88%)`, scale 1; transform-origin 97% 88% (the tin mouth) | 1.05 | `power2.out` |
| .14 + i×.045 | Mint i | translated so its centre is at the tin mouth, scale .25, rotation −160 − i×30°, opacity 0 → home position, scale 1, rotation 0, opacity 1 | .95 + i×.03 | `back.out(1.25)` |
| .22 | Fruit | scale 0, rotation −70°, x 120, y 190 → rest | 1.0 | `back.out(1.5)` |
| .35 + i×.06 | Seed i | scale 0, rotation −200° → scale 1, rotation 0 | .8 | `back.out(2)` |
| .12 | Headline letters | yPercent 115, rotation 9° → 0, 0, stagger .035 (rising out of the line masks) | .8 | `power4.out` |
| .55 | Sticker | scale 0, rotation −200° → 1, 0 | .8 | `back.out(2.2)` |
| .3 | Description, "0n / 05" counter | y 14, opacity 0 → 0, 1, stagger .06 | .5 | `power3.out` |

Until the first flavour's art and the fonts are ready the art group is hidden; then the art is set and the burst-in plays.

### 8.2 Pull-back (first half of a flavour change), default ease `power3.in`

- Mints fly back to the tin mouth, farthest first: mint i starts at (9 − i)×.022, to scale .25, rotation 140°, opacity 0, duration .42, `power2.in`.
- Seeds scale to 0 in .25 at 0.
- Splash retracts at .05: clip-path back to `circle(0% at 97% 88%)`, scale .9, .5, `power2.in`.
- Fruit at .02: scale 0, rotation 60°, x 120, y 190, .42.
- Headline letters at 0: yPercent −115, rotation −6°, .4, stagger .018 (they leave upward).
- Sticker at 0: scale 0, rotation 160°, .35. Description and counter: y −12, opacity 0, .25.
- Lid at .16: slides to x −118, y −22 (shut over the tin), .42, `power3.inOut`.

### 8.3 Colour flood and lid spin (middle of a flavour change)

- A second full-screen background layer (same gradient formula, new flavour's c1/c2) sits above the first with `clip-path: circle(0px at …)`. It expands from the centre of the shut lid (lid box centre shifted by −118, −22, converted to screen px through the stage and art transforms) to a radius reaching the farthest viewport corner + 40 px, over .85, `power2.inOut`. On completion the base layer and the `html` background take the new colours and the top layer's circle resets to 0.
- At the same time the lid rotates 0 → 180° and scales to .94 in .28 (`power2.in`); at that instant all art is swapped to the new flavour (splash, tin, lid, fruit, ten mints, sticker text, description, counter, selector state, seeds visibility); then the lid continues 180 → 360° and back to scale 1 in .34 (`power2.out`) and its rotation is reset to 0.
- Then the burst-in (8.1) plays. Input is ignored while a change is running.

### 8.4 Idle float and pointer parallax (one rAF loop)

- **Parallax:** the pointer position is normalised to −.5…+.5 on both axes and eased (`value += (target − value) × .06` per frame). Each art layer is wrapped in a parallax wrapper with a depth d and translated by `(−mx × d × 2, −my × d × 1.4)` px. Depths: fruit 18, splash 6, seeds 12, headline −5 (moves the opposite way), tin 9, lid 14, sticker 22, mint i = 10 + i×2.6.
- **Float:** each floating piece has an extra inner wrapper (so the float never fights the GSAP tweens) driven by `a = t × speed + phase` (t in seconds): `translate(cos(a×.8) × amp × .5, sin(a) × amp) rotate(sin(a×.7) × rot°)`.
  - Mint i: amp 5 + (i mod 3)×2.5, rot 5, phase i×1.7, speed .7 + (i mod 4)×.13.
  - Seed i: amp 7, rot 14, phase i×2.3, speed 1.1.
  - Fruit: amp 8, rot 3.5, phase 1.2, speed .55. Sticker: amp 3, rot 5, phase .4, speed .8. Splash: amp 2.5, rot .5, phase 2, speed .45.
  - Tin and lid do not float.

### 8.5 Small interactions

- **Headline letters:** when the pointer enters a letter (and no change is running) it squashes: scaleY .78, scaleX 1.12 → 1, 1 over .9 with `elastic.out(1, .35)`, transform-origin bottom centre.
- **Lid click:** the lid rattles (rotation −5° → 0, 1 s, `elastic.out(1.2, .25)`) and every mint hops (y −22 − (i mod 3)×10, rotation ±18° alternating → 0, 1.1 s, `elastic.out(1, .4)`, delay i×.02).
- **Quantity:** − / + change the number between 1 and 9; the price updates to quantity × £2.90 with two decimals; the number pops (scale 1.5 → 1, .4, `back.out(3)`).
- **Add to tin:** up to five mint sprites (mints 4, 0, 6, 3, 5 of the current flavour, 64 px wide, one per unit of quantity) are spawned at the button and fly to the "My tin" counter, staggered .07: fade/scale in over .15, then over .8 x eases `power1.inOut`, y eases `back.in(1.1)` (a dip then a lob), while rotating 540° and shrinking to .35 (`power1.in`); each is removed on arrival. At .8 the counter increases by the quantity, the pill bounces (scale 1.14 → 1, .7, `elastic.out(1, .4)`) and the quantity resets to 1.
- **Changing flavour:** click a selector tin; the up/down arrows; keyboard Arrow keys (Down/Right next, Up/Left previous); mouse wheel (accumulate deltaY, trigger past 60, reset after 300 ms of silence); touch swipe of more than 50 px on either axis (left/up = next), ignored when it starts on a button. The order wraps around.

## 9. Accessibility and reduced motion

- Selector buttons carry the flavour name as `aria-label`; arrows and − / + have labels; the logo link is labelled "Cluley".
- With `prefers-reduced-motion: reduce`: no burst-in, no float, no flood layer; a flavour change swaps art, copy and colours instantly. Pointer parallax remains.

## 10. Acceptance checks

- At 1600×900 the watermelon screen shows: logo top-left, three nav links, "My tin 0" top-right, tilted cream "WATER / MELON" at left, red splash from the tin across to the left edge with ten pink mints on it, watermelon slice above the tin, dark "ZERO SUGAR" starburst, five small tins on the right edge between two round arrows, description and two cream pills bottom-left, and the pink tin with its lid cut by the bottom edge.
- Clicking the second small tin: mints return, lid shuts, yellow floods from the tin, lid spins once, "SOUR / LEMON" bursts out with yellow mints and a lemon wedge.
- At 375×812 the layout is the stacked phone layout with the row of five tins above a full-width "Add to tin".
- No scrollbars at any size; no layout shift; flavour changes do not stutter.
````
