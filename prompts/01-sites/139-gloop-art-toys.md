# Gloop — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Gloop |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | Stores & Fashion / E-commerce |
| **URL Original** | https://motionsites.ai/design/art-toys |
| **Slug** | `/design/art-toys` |
| **Longitud del Prompt** | 19,500 caracteres |

## Descripción

Free AI website template. A cheerful pink shop for collectible art toys, with a yellow spotted monster and a purple friend between big "Art Toys" letters.

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# Gloop Studio · Art Toys: exact recreation prompt

Build a single-file, full-screen e-commerce hero for a fictional collectible art-toy shop called "Gloop Studio". The page is one viewport tall and never scrolls. A giant two-word headline, ART and TOYS, frames a glossy vinyl monster figure that drops in from the top of the screen and stands on a round base, while a smaller sidekick monster slides out from behind it. Every few seconds the figure falls out through the bottom of the screen, the flat background colour cross-fades to the next variant's colour, and the next figure drops in. A bottom commerce bar always shows the price, a quantity stepper and a Buy Now button. Clicking Buy Now makes the figure shrink and fly on an arc into the cart icon in the top-right corner. Small arrow buttons under the figure, the keyboard arrow keys and a horizontal drag or swipe all switch variants. Everything below must be reproduced exactly.

## 1. Assets

| What | Exact URL | How it is used |
|---|---|---|
| Toy sprite sheet (transparent WebP, 3504 × 2336 px, six figures) | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261127_014449_c6946b1d-3184-471e-b032-68e7d79b0e18.png&w=3504&q=85 | One image, used as a CSS background on six absolutely positioned divs. Each div shows one figure by setting background-size to the scaled sheet size and a negative background-position. Never crop or re-host it. |
| Archivo variable font (latin, weight 100–900, width 62–125) | https://fonts.gstatic.com/s/archivo/v25/k3kQo8UDI-1M0wlSfdnoLg.woff2 (CSS: https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&display=swap) | Headline words ART and TOYS. |
| Inter Tight variable font (latin, weight 300–600) | https://fonts.gstatic.com/s/intertight/v9/NGSwv5HMAFg6IuGlBNMjxLsH8ag.woff2 (CSS: https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300..600&display=swap) | All UI text. |

### Sprite boxes inside the sheet (pixels: x, y, width, height)

The sheet holds three main figures in the top row, each standing on a round base, and three sidekicks without bases in the bottom row. Measure nothing yourself; use these boxes.

| Key | Figure | x | y | w | h |
|---|---|---|---|---|---|
| m1 | Sunny Gloop: butter-yellow pear-shaped monster with raspberry spots, tiny cream horns, one-tooth smile, yellow base | 180 | 121 | 920 | 1214 |
| s1 | Lilac sidekick with purple spots and cream horns | 373 | 1453 | 531 | 789 |
| m2 | Peachy Fuzz: round tangerine-cream blob, round ears, one big eye plus a small one, peach belly, cream base | 1218 | 197 | 1046 | 1138 |
| s2 | Small yellow chick-like sidekick with orange spots | 1451 | 1532 | 579 | 695 |
| m3 | Cloud Puff: tall cream-white marshmallow body with lilac spots, cloud tufts, arms raised, cream base | 2409 | 96 | 901 | 1239 |
| s3 | Raspberry-pink teardrop sidekick with white spots | 2550 | 1473 | 581 | 766 |

All three main boxes end at the same sheet row (y + h = 1335), so the bases line up.

## 2. Variants (in cycle order)

| # | Background (flat page colour) | Name | Spec line | Main | Sidekick |
|---|---|---|---|---|---|
| 1 | #CC6E8F raspberry | Sunny Gloop | Soft vinyl + Hand painted + 1 of 500 | m1 | s1 |
| 2 | #8C78C9 violet | Peachy Fuzz | Soft vinyl + Pearl gloss + 1 of 300 | m2 | s2 |
| 3 | #E0915E tangerine | Cloud Puff | Soft vinyl + Cream glaze + 1 of 250 | m3 | s3 |

The price stays $89.00 for every variant. The description paragraph never changes.

## 3. Head, colours and global styles

- Title "Gloop Studio · Art Toys". Viewport meta: width=device-width, initial-scale=1, viewport-fit=cover. Preload both woff2 files (as font, type font/woff2, crossorigin).
- @font-face "Archivo": the woff2 above, font-weight 100 900, font-stretch 62% 125%, font-display block. @font-face "Inter Tight": weight 300 600, font-display swap.
- Global reset: box-sizing border-box, margin 0, padding 0. html and body height 100%.
- Body background is a CSS variable --bg, starting at #CC6E8F, with transition background-color 0.9 s cubic-bezier(.25,.1,.25,1). That transition is the whole background cross-fade. Text colour #fff, font "Inter Tight", overflow hidden, antialiased.
- Links inherit colour with no underline. Buttons have no border or background and inherit the font.
- The hero is a fixed full-viewport main element, overflow hidden. Its ::after pseudo-element is a non-interactive vignette over everything: radial-gradient(120% 90% at 50% 45%, rgba(255,255,255,.07), transparent 55%, rgba(40,0,30,.16) 100%).
- The hero has touch-action pan-y and user-select none. While dragging it gets the class "dragging" (cursor grabbing).

## 4. Scaling system

- Desktop design frame is 1440 × 900 units. Portrait phones and tablets (orientation portrait and width at most 1100 px) use a 390 × 844 frame.
- U = min(viewport width / frame width, viewport height / frame height), written to the CSS variable --u in px. Every size and position below is a multiple of --u (written as "u").
- Desktop frame: absolutely centred both ways (left 50%, top 50%, translate −50% −50%), 1440u × 900u. Portrait frame: centred horizontally and anchored to the top (top 0, translateX −50%), 390u × 844u.
- Nav and bottom bar are fixed to the viewport edges, not inside the frame. On portrait they are 390u wide and start at left calc(50% − 195u), so they line up with the frame. Do not centre them with transform, because the intro animates their transform.
- Recompute U and every sprite position on resize.

## 5. Desktop layout (1440 × 900 units), DOM in order

### 5.1 Hidden SVG filters
A zero-size inline SVG with two filters, vb0 and vb1 (x −20%, y −40%, width 140%, height 180%). Each holds one feGaussianBlur with stdDeviation "0 0". These give vertical-only motion blur: JavaScript sets stdDeviation to "0 N" while a figure moves.

### 5.2 Nav (fixed, top 0, left 0, right 0, height 96u, flex row, centred vertically, horizontal padding 50u, z 20)
- Brand link "Gloop Studio": font-size max(15px, 30u), weight 300, letter-spacing −0.02em, nowrap, min-height 26 px.
- Links group, 48u to the right of the brand, gap 46u, font-size max(12px, 17u), weight 300: Home, Collection, About Us, Contact. Each link has padding 8u 12u, opacity 0.88 (1 on hover, transition 0.25 s) and min-height 26 px. Home is active: opacity 1, weight 400, with a 1.5 px white underline spanning the link, placed 6u below it.
- Icons group pushed to the right (margin-left auto), gap 15u. Two circles max(36px, 53u) wide: search (transparent, 1.3 px border rgba(255,255,255,.85), magnifier icon: circle r 6.5 at 11,11 plus a line to 20,20, stroke 1.8) and cart (solid white, icon colour #4a1d33, shopping-bag icon). Icons are 42% of the circle. Hover: scale 1.07 with transition 0.45 s cubic-bezier(.34,1.56,.64,1), a springy overshoot.

### 5.3 Headline words (inside the frame)
- Shared style: Archivo weight 900 with font-variation-settings "wdth" 62 (the most condensed width), line-height 0.74 (so the box top equals the cap top), letter-spacing −0.01em, nowrap.
- Fill: text clipped to a vertical linear gradient, rgba(255,255,255,.97) at 0%, rgba(255,255,255,.86) at 55%, rgba(255,236,244,.72) at 100%, with colour transparent.
- ART: left 117u, top 186u, font-size 277u, z-index 1, so it sits BEHIND both figures.
- TOYS: left 744u, top 432u, font-size 300u, letter-spacing 0.004em, opacity 0.93, z-index 6, so it sits IN FRONT of the figure and overlaps its lower body and base. This layering is the signature of the design.

### 5.4 Contact shadow
An ellipse centred at x 737u, top 662u, 380u × 40u, radial-gradient(closest-side, rgba(60,10,40,.28), transparent), z-index 2, opacity 0 at load. Its opacity and scaleX (0.55 + 0.45 × opacity) follow the figure's landing.

### 5.5 Figures (six divs created by script, appended to the frame)
- Each div is absolutely positioned with no-repeat background, the sheet URL, and transform-origin 50% 100%. Visibility hidden until used.
- Mains have z-index 4 and filter drop-shadow(0 18u 22u rgba(60,10,40,.22)). Sidekicks have z-index 3.
- Sizing for a box (x, y, w, h) at scale sc = figureScale × U: width w·sc, height h·sc, background-size 3504·sc by 2336·sc, background-position −x·sc and −y·sc.
- Placement: horizontally centred on a centre line, with the bottom edge on a baseline.
  - Desktop mains: centre x 737u, baseline 680u, figure scale 0.453 (Sunny Gloop is about 550u tall including its base).
  - Desktop sidekicks: centre x 478u, baseline 578u, scale 0.42, resting rotation −12°.
- Each figure's state is translate(x·U, y·U) rotate(r deg) scale(s), plus opacity and vertical blur, driven every frame by the tween engine.

### 5.6 Variant block (left 1050u, top 122u, z 8)
- "Premium" pill: font-size max(11px, 14u), padding 7u 18u, fully rounded, background rgba(255,255,255,.17), weight 400.
- Below it, a wrapper that animates on swap. Inside: the name at 38u, weight 400, letter-spacing −0.02em, margin-top 8u, nowrap. Then the spec line at max(11px, 19u), weight 300, opacity 0.86, margin-top 4u, nowrap.

### 5.7 Description (left 53u, top 597u, width 335u, z 8)
"Cheerful little monsters with big hearts and even bigger imaginations. Each one and its sidekick bring joy, colour and a little bit of chaos to every shelf." Font-size max(11px, 19u), line-height 1.22, weight 300, opacity 0.86. It wraps to about five lines.

### 5.8 Arrows (left 690u, top 728u, flex, gap 14u, z 8), centred under the figure
Two round buttons, max(32px, 40u), background rgba(255,255,255,.16), chevron icons at 46% (stroke 2, round caps): "Previous toy" with path M14.5 6 l−6 6 6 6, and "Next toy" with path M9.5 6 l6 6 −6 6. Hover: scale 1.1 and background .26, springy. Active: scale 0.94.

### 5.9 Bottom bar (fixed, left 0, right 0, bottom 40u, height 56u, horizontal padding 50u, flex, centred, z 20)
- Left: Log In and Sign Up, gap 18u. Ghost pills with height max(34px, 50u), padding 0 27u, font max(12px, 17u), background rgba(255,255,255,.16) (.24 on hover). Hover scale 1.05, springy.
- Centre: price "$89.00", absolutely centred (left 50%, translateX −50%), font max(20px, 46u), weight 500, letter-spacing −0.02em.
- Right group: the stepper (margin-left auto, margin-right 150u, gap 20u): a round minus button, the quantity "2" (max(18px, 34u), weight 400, aria-live polite), and a round plus button. Buttons are max(30px, 50u), background .16, glyph max(14px, 22u); hover scale 1.1, background .26.
- Then "Buy Now": white pill, text #3A1830, height max(36px, 55u), padding 0 31u, weight 500.
- The quantity is clamped from 1 to 9.

### 5.10 Pre-entrance guard
The body starts with class "pre", which hides the words, the description and every element with class "rise" (the links group, variant block, arrows and bottom bar) at opacity 0. The script removes it when the intro starts.

## 6. Portrait phones and tablets (orientation portrait, width ≤ 1100 px): 390 × 844 frame

- Nav: 390u wide, padding 22u 20u 0, wraps. Brand max(15px, 24u). Icons gap 10u, circles max(28px, 42u). The links move to a second, full-width row: margin 12u 0 0 −10u, gap 4u, font max(11px, 14u), padding 6u 10u, active underline 2u below.
- Variant block: left 20u, top max(112u, 94px). Pill font max(11px, 12u), padding 5u 14u. Name 30u, spec max(11px, 14u).
- ART: left 18u, top max(224u, 170px), size 150u. TOYS: anchored right 18u, top 478u, size 156u.
- Mains: centre x 240u, baseline 600u, scale 0.25. Sidekicks: centre x 112u, baseline 550u, scale 0.225, rotation −12°.
- Shadow: centre x 240u, top 590u, 220u × 24u.
- Arrows: left 198u, top 610u, gap 12u, buttons max(30px, 36u).
- Description: left 20u, top 662u, width 350u, font max(11px, 14.5u).
- Bottom bar: 390u wide, not bottom-anchored but at top 744u, padding 0 20u, wraps with row gap 12u.
  - Row 1: price (static position, 32u) on the left and the stepper on the right (gap 12u, buttons max(28px, 40u), quantity 26u).
  - Row 2: Log In and Sign Up (gap 10u) on the left, Buy Now pushed right. Buttons max(30px, 44u) tall, padding 0 20u, font max(12px, 15u).

## 7. Short landscape phones (orientation landscape, height ≤ 500 px)

These keep the desktop frame with these changes: nav height max(52px, 96u); variant block anchored right 40u, top 150u; description top 500u, width 380u; arrows anchored right 40u, top 330u (under the variant block).

## 8. Motion system

A tiny tween engine runs on one requestAnimationFrame loop. tween(duration, callback(easedProgress, rawProgress), easing) returns a promise. wait(ms) is a setTimeout promise.

| Easing | Formula |
|---|---|
| out3 | 1 − (1 − t)³ |
| out4 | 1 − (1 − t)⁴ |
| in2 | t² |
| io3 | 4t³ below 0.5, else 1 − (−2t + 2)³ / 2 |
| land (soft landing, no overshoot) | 0.55 · sin(t·π/2) + 0.45 · (1 − (1 − t)³) |
| io2 | 2t² below 0.5, else 1 − (−2t + 2)² / 2 |
| in3s (soft ease-in for the fall) | 1.6t³ − 0.6t⁴ |

### Figure moves
- **Drop in** (one variant's main figure):
  - Start: visible, y = −(baseline + frameTop + 40) units, where frameTop is the gap above the frame in units (0 on portrait). This places the figure just above the top of the viewport.
  - Tween y to 0 with "land". Duration 950 ms on switches and after Buy Now, 1000 ms in the intro.
  - Each frame, vertical blur = min(12, |Δy per frame| × 0.45) units, applied as stdDeviation "0 (blur × U)". Blur is switched off after 60% progress, and whenever it is below 0.4 the filter returns to the plain drop-shadow.
  - The shadow fades in (opacity 0 → 1, out3) over 90% of the duration.
- **Fall out**: y tweens from 0 to (frame height + frameTop − baseline + 760) units with in3s over 700 ms. Blur = min(12, |Δy| × 0.45). Then the figure is hidden and reset. The shadow fades out over 70% of the duration.
- **Sidekick out**: start at x = (main centre − sidekick centre), y = (main baseline − sidekick baseline) × 0.4, rotation 0, scale 0.86, which puts it hidden behind the main figure. Tween to x 0, y 0, rotation −12°, scale 1 with out3 over 850 ms.
- **Sidekick in**: the exact reverse with io2 over 480 ms, then hidden.
- **Text swap**: the name and spec wrapper fades to 0 while moving up 10u (in2, 320 ms). Then the text changes and it fades back in from 12u below (out3, 650 ms).

### Opening sequence (starts when document.fonts.ready and the sheet's decode() both resolve, with a 4 s failsafe)

| Start (ms) | What | Duration / easing |
|---|---|---|
| 0 | Links group, variant block, arrows and bottom bar fade 0 → 1 while rising from 16u below | 800, out3 |
| 300 | ART slides in from fully off-screen left (offset −(its left + its width + 40) units). Opacity = min(1, out3(raw progress) × 1.15) | 950, out4 |
| 1000 | TOYS slides in from fully off-screen right (offset = viewport right − its left + 40 units). Opacity = min(0.93, out3(raw) × 1.07) | 950, out4 |
| 1000 | At the same moment Sunny Gloop drops in with light motion blur and glides to rest | 1000, land |
| 1500 | Description fades in (0 → 0.86) while rising 10u | 900, out3 |
| 2450 | Lilac sidekick slides out from behind | 850, out3 |
| ≈3300 | Hold 2300 ms, then autoplay switch | |

### Variant switch (autoplay forward, or any direction from the controls)

| Start (ms) | What |
|---|---|
| 0 | Current sidekick tucks back behind (480 ms, io2) |
| 260 | Current main eases out through the bottom (700 ms, in3s, light blur) |
| 620 | --bg changes to the new colour (0.9 s CSS cross-fade) and the text swap starts |
| 820 | New main glides down from above the top while the old one is still leaving (950 ms, land) |
| 1770 | Hold 350 ms |
| 2120 | New sidekick slides out (850 ms) |
| 2970 | Hold 2300 ms, then the next autoplay switch (about 5.3 s from one switch start to the next). A ?hold=<ms> URL parameter overrides the 2300 ms hold. |

A switch is never interrupted. Arrow, keyboard or drag input that arrives during a switch is queued (the latest direction wins) and runs as soon as the current one ends.

### Buy Now
1. If a switch or the intro is running, the click is queued. Otherwise autoplay pauses and the button is disabled.
2. A fixed "flyer" div is created over the current main figure's exact screen rectangle, copying its background image, size and position. The real figure is hidden, the sidekick tucks in (480 ms) and the shadow fades out (300 ms).
3. The flyer travels 1200 ms (io3) along a quadratic Bézier:
   - Start: the figure's centre.
   - Control point: x = start + 35% of the way to the cart, y = the higher of the two centres − 35% of the figure height.
   - End: the cart circle's centre.
4. During the flight, scale goes from 1 to max(0.05, cart width × 0.55 / figure width) with out3 on raw progress, rotation from 0 to −16°, and opacity drops to 0 over the last 10%.
5. The flyer is removed, and the cart plays a "bump" keyframe: scale 1 → 1.22 at 35% → 1 over 0.7 s cubic-bezier(.34,1.4,.64,1).
6. After 250 ms, the same figure glides back in (950 ms, land). After a further 300 ms its sidekick slides out (850 ms). The button re-enables and autoplay resumes with the 2300 ms hold.

### Arrows, keyboard and drag
- Previous / next buttons and the ArrowLeft / ArrowRight keys switch backward or forward, wrapping around the three variants.
- Drag or swipe:
  - It starts on a pointerdown anywhere on the hero that is not a link or button. It becomes a drag once horizontal movement exceeds 8 px and exceeds the vertical movement; autoplay is then cancelled.
  - While dragging, the current main figure follows: x = dx × 0.35 (in units) and rotation = dx(units) × 0.012°.
  - On release, |dx| over 60 px switches: dragging left goes to the next variant, dragging right to the previous. Otherwise the figure springs back to 0 (520 ms, out3) and autoplay re-arms.

### Hover and press
Every button and circle uses the springy transition (transform 0.45 s cubic-bezier(.34,1.56,.64,1), background 0.25 s).

## 9. Reduced motion
With prefers-reduced-motion: reduce, no intro plays: the first variant shows immediately with its sidekick at rest, the shadow on, ART at opacity 1 and TOYS at 0.93. There is no autoplay. Arrows, keys and drag swap the variant instantly (no tweens, and the background still changes). Buy Now does nothing. The CSS transitions on the body, buttons and circles are removed.

## 10. Acceptance checklist
- At 1440 × 900, ART starts at x 117 with its cap top at y 186 and is about 410 px wide. TOYS starts at x 744 with its cap top at y 432 and is about 555 px wide. Sunny Gloop is centred at x 737 with its base bottom at y 680. The sidekick is centred at x 478, leaning −12°, with its whole face visible beside the main figure.
- ART is behind both figures and TOYS is in front of the main figure's lower body.
- The intro order is: UI rise, ART from the left, TOYS from the right, the figure drops with vertical blur and settles, the description, then the sidekick.
- Autoplay cycles raspberry → violet → tangerine about every 5.3 s, with the soft fall-out, slow cross-fade and gliding drop-in described above. Nothing snaps: every move is a long eased glide.
- The arrows, arrow keys and drag all switch. Input during a switch is queued, never dropped.
- Buy Now shrinks the figure along an arc into the cart, the cart bumps, and the figure drops back in.
- Nothing overlaps or leaves the viewport from 320 × 568 phones through landscape phones, 768–1366 tablets and 2560 × 1440 desktops. No text is smaller than 11 px and every tap target is at least 24 px.
````
