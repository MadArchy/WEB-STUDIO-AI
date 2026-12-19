# Berrywell — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Berrywell |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | Food & Drink / Restaurant |
| **URL Original** | https://motionsites.ai/design/smoothie-bowls |
| **Slug** | `/design/smoothie-bowls` |
| **Longitud del Prompt** | 18,442 caracteres |

## Descripción

Free AI website template. A bright pink food site with a bowl of acai, berries and banana between giant "Berry Bowl" letters, plus a price and a buy button.

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# Berrywell — split-word smoothie bowl slider (full recreation brief)

Recreate this page exactly as described: a single full-screen product hero for a fictional smoothie-bowl brand called "Berrywell". One giant condensed word is split into two halves ("BERRY" and "BOWL"); a pair of smoothie bowls (one big, one small) sits between the halves — in front of "BERRY" and behind "BOWL". The page is a three-slide product slider: every few seconds the bowls fly out of the top, a new pair of bowls rises in from the bottom, and the whole background crossfades to a new pastel colour. Build it as one HTML file with inline CSS and plain JavaScript (Web Animations API), no frameworks and no libraries.

## 1. Assets

| What | URL | How it is used |
|---|---|---|
| Product sheet (6 transparent bowls, 3 columns × 2 rows, 3504 × 2336 source) | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261127_020356_0c1f1f62-b6fd-48a1-9a0b-ac9d3fa08718.png&w=2600&q=85 | One image for all bowls. Every bowl is a div that shows a crop of this sheet with CSS background-position (never slice the image into files). Top row = big bowls, bottom row = small bowls; column 1 = Ruby (raspberry-acai, deep purple-pink), column 2 = Peach (peach-mango, orange), column 3 = Ube (lavender ube taro). All six are matte off-white ceramic bowls seen from a slight top-down angle, with transparent backgrounds. |

Crop maths: each bowl div shows a 900 × 880 box of the 3504 × 2336 sheet. Use background-size: 389.33% auto (3504 / 900). Background positions (x% = boxLeft / 2604, y% = boxTop / 1456):

| Bowl | Box (left, top) in sheet px | background-position |
|---|---|---|
| big Ruby (s0) | 164, 192 | 6.30% 13.19% |
| big Peach (s1) | 1292, 194 | 49.62% 13.32% |
| big Ube (s2) | 2424, 194 | 93.09% 13.32% |
| small Ruby (s0) | 174, 1274 | 6.68% 87.50% |
| small Peach (s1) | 1288, 1274 | 49.46% 87.50% |
| small Ube (s2) | 2422, 1278 | 93.01% 87.77% |

## 2. Fonts

| Role | Family | Weights | Source |
|---|---|---|---|
| Giant split word | League Gothic | 400 | Google Fonts: https://fonts.googleapis.com/css2?family=League+Gothic&display=swap (self-host the latin woff2, font-display: block) |
| All UI text | Manrope | variable 200–800 (uses 500, 600, 700) | Google Fonts: https://fonts.googleapis.com/css2?family=Manrope:wght@200..800&display=swap (latin woff2, font-display: swap) |
| Logo wordmark | Kaushan Script | 400 | Google Fonts: https://fonts.googleapis.com/css2?family=Kaushan+Script&display=swap (latin woff2, font-display: block) |

Preload League Gothic and Manrope. Body font stack: "Manrope", system-ui, sans-serif. Fallback for the split word: "Arial Narrow", sans-serif.

## 3. Head, tokens and colours

- Title: "Berrywell — Berry Bowl". Viewport meta: width=device-width, initial-scale=1, viewport-fit=cover. html starts with class "pre" (entrance guard, see §8).
- Slide colours (stage background, in order): Ruby #C8577A, Peach #E8A07A, Ube #9C84C8.
- Paragraph accent colour per slide: #FFD3DF, #FFF4EA, #F3ECFF.
- All text and the giant word are white #FFFFFF.
- CSS variables on :root: --c (current slide colour, starts #C8577A), --accent (starts #FFD3DF), --ink #fff, --sheet (url of the product sheet), --u and --f (scale units, §4).
- Derived colours use color-mix in srgb:
  - stage glow centre: slide colour + 16% white, mid ring: + 7% white;
  - user icon circle: --c mixed with #3a0a1c at 42%;
  - cart icon glyph: --c mixed with #000 at 12%; Buy Now text: --c mixed with #000 at 14%;
  - cart badge: #E8333F with white digit.
- Bowl drop shadow: filter drop-shadow(0, 22 units, blur 26 units, rgba(40,10,30,.26)).
- body: margin 0, background var(--c), color white, -webkit-font-smoothing antialiased, overflow hidden on desktop. Links have no underline and inherit colour; buttons are reset (no border, transparent background, inherit font and colour, pointer cursor). box-sizing border-box everywhere.

## 4. Scaling system

The design is drawn on a 1440 × 900 frame.
- --u = min(100vw / 1440, 100svh / 900). Every edge-pinned UI size is N × --u.
- --f = --u on desktop. The central stage (word halves, bowls, glow) is an absolutely positioned 1440 × 900-unit box (".frame") centred in the viewport: left = 50% − 720f, top = 50% − 450f, width 1440f, height 900f, pointer-events none. Everything inside it is positioned in frame units.
- UI blocks (logo, nav, icons, paragraph, product info, price row) are pinned to the viewport edges, not to the frame, so wide or tall screens never crop them.
- Font sizes are floored with max(Npx, …) so nothing goes under 11 px; tap targets are at least 24 px.

## 5. DOM in order (desktop, measured on the 1440 × 900 frame)

main.hero (position relative, 100vw × 100svh, overflow hidden, touch-action pan-y, user-select none) contains, in this order:

1. **Background layer A** div.bg#bgA and **layer B** div.bg#bgB (B starts at opacity 0). Each is position absolute, inset 0, background var(--bc) (its own slide colour, set inline). Each has an ::after radial glow: ellipse 760f × 620f centred at (50% − 40f, 50% − 10f), colour stops: --bc + 16% white at 0%, --bc + 7% white at 38%, transparent at 72%.
2. **Logo** a.logo (aria-label "Berrywell home"): left 58u, top 26u, 170u × 82u, holds an inline SVG (viewBox 0 0 170 82, overflow visible). The SVG has seven white sun-ray strokes (stroke-width 3.2, round caps): M18 22 L11 15, M33 13 L31 4, M52 12 L56 3, M70 17 L78 10 above the word, M108 72 L101 79, M128 70 L131 79, M147 64 L155 70 below it. The wordmark is an SVG text "Berrywell" in Kaushan Script, font-size 40, x 4, y 58, rotated −5° around (80, 50), fill white.
3. **Nav** nav.links (aria-label "Main"): centred at left 50% − 3u, top 63u, translate(−50%, −50%); flex row, gap 46u, Manrope 500, size max(12px, 17.5u), letter-spacing −0.01em, nowrap. Links: Home, Bowls, Story, Visit, Build (each display block, padding 4px 0, min 24 × 24 px, centred text).
4. **Icons** div.icons: right 65u, top 43u, flex, gap 15u. Two round buttons, each max(28px, 42u) square, border-radius 50%, centred glyph at 44% size:
   - button.ic.user (aria-label "Account"): dark tinted circle (see §3), white outline person icon (24-unit viewBox: circle cx 12 cy 8 r 4; path M4.5 20c1.2-3.6 4-5.5 7.5-5.5s6.3 1.9 7.5 5.5; stroke 1.8, round caps).
   - button.ic.cart (aria-label "Basket, 2 items"): white circle, outline basket glyph in the darkened slide colour (paths: M3.5 9h17l-1.6 10.2a1.5 1.5 0 0 1-1.5 1.3H6.6a1.5 1.5 0 0 1-1.5-1.3z and M8 9l2.5-5M16 9l-2.5-5M9 13v4M12 13v4M15 13v4, stroke 1.8, round caps and joins). Badge span "2": absolute, right −2%, top −2%, min max(15px, 15u) square pill, #E8333F, white Manrope 700 at max(11px, 10u).
5. **Stage wrapper** div.stage (display: contents on desktop) containing:
   - **Bloom** div.bloom#bloom: an 840f circle centred at (50% − 43f, 50% − 5f), radial gradient from --c + 32% white (0%) through --c + 22% white (45%) to transparent (70%), filter blur(30f), opacity 0 at rest (used only for the load, §8).
   - **Frame** div.frame#frame (§4) containing:
     - **Word half 1** div.w.w1#w1 with an inner `<i>` "Berry": League Gothic 400, uppercase, white, line-height 0.78, nowrap, letter-spacing −3f, font-size 276f, left 301f, top 150f, z-index 1. The inner i is inline-block, font-style normal, transform-origin 0 50%, transform scaleX(0.835) (condenses it to match the mockup). On screen the letters span about x 303–697, y 160–362.
     - **Bowls** div.prods (absolute, inset 0, z-index 2) holding six div.bowl elements in pairs, each pair = small then big: `bowl small s0 on`, `bowl big s0 on`, `bowl small s1`, `bowl big s1`, `bowl small s2`, `bowl big s2` (role img, aria-labels "Raspberry acai bowl", "Peach mango bowl", "Ube taro bowl"). Shared bowl style: absolute, background-image var(--sheet), no-repeat, background-size 389.33% auto, visibility hidden (".on" makes it visible), will-change transform, drop shadow (§3).
       - big bowl: left 318f, top 282f, 455f × 445f, z-index 2, resting transform rotate(−12deg).
       - small bowl: left 641f, top 185f, 358f × 350f, z-index 1 (behind the big one), resting transform rotate(−8deg).
       - Big bowl sits front-left overlapping the lower part of "BERRY"; small bowl sits back-right, upper part partly behind "BOWL".
     - **Word half 2** div.w.w2#w2 with inner `<i>` "Bowl": same type style, font-size 303f, left 733f, top 392f, z-index 3 (in front of the bowls). On screen about x 745–1188, y 405–632.
6. **Lower wrapper** div.lower (display: contents on desktop) containing:
   - **Paragraph** p.para: left 58u, top 156u, width 226u, Manrope 500, max(11px, 14u), line-height 1.33, colour var(--accent). Text: "We craft nutrient-packed bowls with real fruit, superfoods and bold flavor — because better energy tastes amazing."
   - **Product info** div.info: left calc(100vw − 320u), bottom 68u, width 290u.
     - a.back "Back": inline-flex, centred, min 24px tall, min 32px wide, Manrope 500 max(11px, 11u), opacity 0.92, margin-top −6px, margin-bottom 12u − 6px.
     - h1.name, two block spans "Berry Bowl /" and "Ruby": Manrope 500, max(20px, 38u), line-height 1.13, letter-spacing −0.02em.
     - p.spec "Raspberry + Acai + Banana + Granola": Manrope 500, max(11px, 15.3u), margin-top 12u, nowrap.
     - div.pills (flex, gap 11u, margin-top 14u) with two span.pill: "Vegan", "Fresh fruit". 1px solid rgba(255,255,255,.75) border, radius 99px, Manrope 500 max(11px, 14u), padding 6u 16u, min-height 24px.
   - **Price row** div.buy: left 64u, bottom 73u, flex, items centred.
     - span.price "$14.99": Manrope 600, max(22px, 45u), letter-spacing −0.02em, fixed width 188u.
     - div.step (flex, gap 27u): button.sb#minus (aria-label "Fewer", minus glyph M4 8h8), span.qty#qty "2" (Manrope 500, max(14px, 24u), aria-live polite), button.sb#plus (aria-label "More", plus glyph M4 8h8M8 4v8). Each .sb is max(24px, 27u) square, 1.5px solid rgba(255,255,255,.8), radius 6u, glyph 58% size, stroke 1.6.
     - button.cta "Buy Now": margin-left 51u, white pill (radius 99px), height max(36px, 47u), padding 0 41u, Manrope 600 max(13px, 17u), text colour = slide colour darkened 14%; hover scale(1.04) with a 0.35 s cubic-bezier(.2,.8,.2,1) transition.

The text content stays the same on every slide (as in the original reference); only the bowls, background and accent colour change.

## 6. Phones, portrait tablets and short landscape (stacked layout)

Media query: (max-width: 820px), (orientation: portrait) and (max-aspect-ratio: 100/115), (orientation: landscape) and (max-height: 500px).
- body scrolls vertically (overflow-y auto, overflow-x hidden). --m = min(100vw / 430, 100svh / 760); --u becomes --m; --f = min(100vw × 0.92 / 885, 100svh × 0.5 / 540) (frame unit chosen so the word + bowls group, which is 885 units wide, fills 92% of the width).
- .hero becomes a flex column, height auto, min-height 100svh, padding 0 22m 28m.
- Logo: left 18m, top 12m, 118m × 58m. Icons: right 18m, top 22m, gap 10m, each max(32px, 38m).
- Nav: static in the flow, centred, margin-top 80m, gap 20m, max(12px, 14m).
- .stage becomes a block, position relative, height 595f, margin 8m −22m 0 (full bleed). Inside it the frame sits at left 50% − 745f, top −150f (so the word + bowls group is centred). Bloom centred at (50% − 68f, 295f).
- .lower becomes a flex column: info first, then the price row (margin-top 20m, wraps with 12px row gap, price max(22px, 34m) with margin-right 26m, Buy Now pushed to the right), then the paragraph (margin-top 16m, max(12px, 13.5m), max-width 34em). The name shows on one line ("Berry Bowl / Ruby", max(22px, 32m)) and the spec may wrap.
- Short landscape (orientation landscape and max-height 500px) overrides: --m = min(100vw / 900, 100svh / 400), --f = min(100vw × 0.62 / 885, 100svh × 0.78 / 540), nav margin-top 22m, stage height 590f, and .lower becomes a two-column grid (info left, price row right on row 1; paragraph across both columns on row 2).
- In stacked layouts the mouse wheel scrolls the page instead of changing slides.

## 7. Motion engine

All motion uses element.animate (WAAPI) with fill "both". Every non-trivial move is a sampled curve: keyframes are generated every 20 ms (offset = t / T) from a formula, with linear easing between them, so each move is one continuous curve.
- decay(k, T)(t) = (e^(−k t) − e^(−k T)) / (1 − e^(−k T)), which goes from 1 at t = 0 to exactly 0 at t = T (an exponential ease-out that lands precisely).
- fade(el, delay, duration, y) = opacity 0 → 1 together with translateY(y px) → none, easing cubic-bezier(.2,.75,.25,1).
- --f px per frame unit is measured at runtime as the frame's computed width / 1440.

## 8. Load sequence (starts when fonts and the product sheet are decoded; 2.5 s failsafe)

The html.pre class hides logo, nav links, icons, paragraph, word halves, bowls, info children and price-row children (opacity 0) until the timeline starts; a 5 s failsafe removes it anyway. All times in ms from start:

| Element | Delay | Duration | Motion |
|---|---|---|---|
| Bloom disc | 0 | 260 | opacity 1 → 0, scale 1.06 → 0.86, cubic-bezier(.3,.6,.3,1): a soft lighter disc that melts into the stage glow |
| Logo | 167 | 300 | opacity 0 → 1, ease-out |
| Nav links (×5) | 233 + 67 × i | 350 | fade, y 6 px |
| "BERRY" | 233 | 1000 | starts just off the LEFT edge of the viewport (translateX = −(its right edge) − 4 px) and glides in on decay(5.5/s, 1.0 s): ~90% there after 0.4 s, long soft settle |
| "BOWL" | 300 | 1000 | starts just off the RIGHT edge (translateX = viewport width − its left edge + 4 px), same decay(5.5, 1.0) curve |
| Small bowl | 400 | 900 | rises from below the viewport: y(t) = (y0 − L) × e^(−14 t) + L × slow(t), where y0 = distance to just below the screen + 10 px, L = 160 units, slow = decay(4.6, 0.9); x drifts from +53 units to 0 on slow(t); rotation = −8° + 6° × slow(t) |
| Big bowl | 430 | 900 | same formula with L = 60 units, x from −25 units to 0, rotation = −12° − 8° × slow(t) |
| Paragraph | 567 | 420 | fade, y 8 px |
| Icons (×2) | 700 + 67 × i | 320 | fade, y 6 px |
| Back + name | 733 | 420 | fade, y 14 px |
| Spec | 867 | 420 | fade, y 14 px |
| Price | 933 | 420 | fade, y 14 px |
| Pills | 967 | 420 | fade, y 14 px |
| Stepper | 1033 | 420 | fade, y 14 px |
| Buy Now | 1100 | 420 | fade, y 14 px |

Everything is settled by about 1.6 s.

## 9. Slide change (go(dir), dir = +1 next, −1 previous)

Slides cycle Ruby → Peach → Ube → Ruby. If a change is still running when a new one starts, finish it instantly and clean up first. Times in ms from the start of the change:

1. **Old pair leaves** (both bowls of the current slide):
   - Duration 280 ms (the big bowl starts 15 ms later than the small one).
   - Progress p = t / 0.28 s, and q = p^1.5 (starts at once, then accelerates).
   - translateY = out × q, where out = −(bowl's bottom edge + 40 px) for "next", so the bowl leaves through the TOP. For "previous" it leaves through the bottom.
   - translateX = side × q: the small bowl drifts −50 px (up-left), the big bowl +15 px.
   - Rotation = rest tilt + tilt × p, with tilt −8° (small) and +10° (big). That is only a small tilt change, never a spin.
2. **New pair arrives:**
   - The new bowls get class "on" and rise from just below the viewport for "next" (from above for "previous").
   - Each follows one smooth decelerating glide, e = decay(7.5/s, 0.75 s), over 750 ms, with delays of 120 ms (small) and 150 ms (big).
   - translateY = start offset × e(t). They peek in at the bottom at ~0.15 s, are still clearly low at ~0.33 s, nearly home at ~0.52 s, and settled by ~0.9 s.
   - translateX = (+53 units small / −25 units big) × e(t).
   - Rotation = rest tilt + (+6° small / −8° big) × e(t).
   - The bowls then stay perfectly still.
3. **Background crossfade:**
   - Layer B takes the next slide colour and fades opacity 0 → 1 at delay 470 ms over 230 ms, ease-in-out, as the new bowls land.
   - At 470 ms --c and --accent switch to the new slide's values: the icon tints, Buy Now text colour and paragraph colour follow.
   - When everything has finished: layer A takes the new colour, layer B's animation is cancelled (back to opacity 0), the old bowls lose "on", and their exit animations are cancelled so they rest at their CSS position for the next cycle.

## 10. Interactions

- **Autoplay:** after the load, and after every change, wait for the transition (~1.03 s) plus a 2 s hold, then go to the next slide. It pauses while the tab is hidden, restarts when visible, and is off with reduced motion.
- **Drag or swipe** anywhere on the hero except links and buttons: on release, if the pointer travelled more than 40 px, change slide. The direction comes from the dominant axis: dragging up or left = next, down or right = previous. Pressing pauses autoplay; a tap with no drag reschedules it.
- **Mouse wheel** on desktop: preventDefault, ignore tiny deltas (< 6). Step one slide per gesture: step if the wheel was quiet for 380 ms before this event, or if more than 520 ms have passed since the last step while scrolling continues. deltaY > 0 (or deltaX when larger) = next.
- **Quantity stepper:** − and + change the number between 1 and 9 (starts at 2).
- **Buy Now** hover scale (§5).

## 11. Reduced motion

With prefers-reduced-motion: reduce:
- No timeline runs. The pre class is removed at once and CSS forces full opacity.
- No autoplay.
- The first slide shows statically. Drag, wheel and the stepper still work.

## 12. Acceptance checklist

- At 1440 × 900 the layout matches §5: logo top-left, nav centred, icons top-right, paragraph under the logo, "BERRY" upper-left behind the bowls, "BOWL" lower-right in front of them, product info bottom-right, price row bottom-left.
- The bowls are two separate layers (small behind big) and move independently; there is no spinning, only the small tilt changes listed.
- The load plays in the order of §8 and both word halves glide in from opposite screen edges with a long soft settle.
- Slides change every ~3 s: the old bowls leave through the top in ~0.28 s, the new ones rise from the bottom and settle by ~0.9 s, and the background crossfades raspberry → peach → lilac.
- Nothing overflows, overlaps or drops under 11 px text at any size from 320 × 568 phones to 2560 × 1440 desktops, including portrait tablets and short landscape phones.
````
