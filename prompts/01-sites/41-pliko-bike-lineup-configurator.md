# Pliko — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Pliko |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | E-commerce, Stores & Fashion / E-commerce |
| **URL Original** | https://motionsites.ai/design/bike-lineup-configurator |
| **Slug** | `/design/bike-lineup-configurator` |
| **Longitud del Prompt** | 14,962 caracteres |

## Descripción

Free AI website template. A clean bike shop with a row of folding e-bikes in different colors, one picked out on a blue card with its price, under "Fold one.".

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# Fold Bike Line-up Configurator — full rebuild prompt

Give me the superdetailed exact prompt to recreate this page exactly as it is, including the correct asset URL, all elements, animations, and fonts.

Build a single self-contained `index.html` (vanilla HTML/CSS/JS, no frameworks, no build step) for **Pliko**, a fictional folding e-bike shop. The page is one full-screen hero with no page scroll. Five folding e-bikes stand in one straight horizontal row. The centre bike is the largest and stands in front of a tall rounded **pill panel** whose colour changes per bike. A huge two-word title ("Fold" in a grotesk + the model name in an italic serif) sits at the lower left, with a counter and two round arrows at the lower right. Clicking the pill morphs it into a full-height side panel that opens a **"Configure the bike"** view with option tabs and option tiles. A "+" button flies the bike into the bag counter.

---

## 1. Fonts

Two self-hosted variable fonts (latin subsets). In the standalone file they are embedded as base64 `data:` URLs. Original sources:

- **Inter Tight** variable, weights 100–900: Google Fonts (`https://fonts.google.com/specimen/Inter+Tight`), file `InterTight-var.woff2`
- **Newsreader Italic** variable, weights 200–800: Google Fonts (`https://fonts.google.com/specimen/Newsreader`), file `Newsreader-italic.woff2`

```css
@font-face{font-family:"Inter Tight";src:url(InterTight-var.woff2) format("woff2");font-weight:100 900;font-display:block}
@font-face{font-family:"Newsreader";src:url(Newsreader-italic.woff2) format("woff2");font-style:italic;font-weight:200 800;font-display:block}
```

- The body, nav, labels, prices, counter and the first title word use Inter Tight.
- The second title word ("one", "air"…) and "the bike" use Newsreader italic 400.
- `-webkit-font-smoothing:antialiased`.

## 2. Assets (direct Higgsfield result links, served through the images.higgs.ai resizer)

1. **Bike sheet** (transparent PNG, 3504×2336, five bikes on a 3×2 grid):
   `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261206_062221_7d37b102-0f45-4179-a736-5d902c916368.png`
   Load it as `https://images.higgs.ai/?default=1&output=webp&url=<encodeURIComponent(url)>&w=3504&q=85` (keeps alpha).
   Each bike is a crop cell of **986×666 px** at these top-left corners in sheet pixels:
   - cell 0 `[70,338]`: white frame, cobalt saddle/handle grips/wheels, tan tyres, black basket ("One")
   - cell 1 `[1236,338]`: pale periwinkle frame and wheels ("Air")
   - cell 2 `[2406,338]`: cobalt frame and wheels ("Blue")
   - cell 3 `[70,1366]`: graphite frame and wheels ("Dusk")
   - cell 4 `[1236,1366]`: sand/beige frame and wheels ("Sand")
   Every bike has a low-step curved frame, a front basket and tan-wall tyres, side view, facing right.
   Crop by CSS only (never cut files): `background-size: (3504/986*100)% (2336/666*100)%; background-position: (x/(3504-986)*100)% (y/(2336-666)*100)%`. The element's aspect ratio is 986/666.

2. **Wheel thumbnails sheet** (transparent PNG, 2048×2048, four wheels in a 2×2 grid):
   `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261206_062228_687cd5ed-73e0-4107-88c1-b82871b44d29.png`
   Load it with `&w=1024&q=85`. Wheel boxes `[x,y,w,h]` in sheet px:
   - Five-spoke `[130,106,766,758]`
   - Classic `[1140,102,772,762]`
   - Aero `[130,1102,766,766]`
   - Mag `[1140,1102,774,766]`
   Crop with the same background-size/position maths.

There are no videos. All motion is code.

## 3. Colours

- Stage background `#EFF1F4`, ink `#0E1426`.
- The page uses CSS variables that are rewritten per bike on every switch: `--cobalt` (panel), `--cobalt-hi` (big "F" watermark on the pill), `--plus` ("+" button), `--tint` (selected option tile), `--on` (text on the panel), `--accent` (Back button, selected tab).

| index | bike | price | sheet cell | panel | watermark | plus | tint | text on panel | accent |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Fold **air** | $2,290 | 1 | #6573C2 | #7482CD | #9BA6E3 | #DDE1F5 | #F4F5FC | #5563B4 |
| 1 | Fold **one** (start) | $2,480 | 0 | #3A5EB8 | #4C72D0 | #6E97EC | #D2DAEC | #F2F5FD | #3A5EB8 |
| 2 | Fold **blue** | $2,390 | 2 | #C8D5F4 | #B6C7F0 | #2F52B0 | #D6E0F7 | #1D3378 | #2F52B0 |
| 3 | Fold **sand** | $2,180 | 4 | #A6845B | #B29168 | #D0B896 | #EFE6D8 | #FBF7F0 | #8E6E48 |
| 4 | Fold **dusk** | $2,560 | 3 | #D8D9DC | #C9CBCF | #2B2D33 | #E1E2E5 | #24262B | #2B2D33 |

Rule behind it: light bikes (white, periwinkle, sand) sit on a mid-tone of their own hue with near-white text. Dark bikes (cobalt, graphite) sit on a light tint of their own hue with dark text in the same hue.

- Panel background has `transition: background-color .7s cubic-bezier(.45,0,.2,1)`. The "+" and watermark colours also transition over .7s.
- "Price" labels use `color-mix(in srgb, var(--on) 62%, transparent)`. The open-view watermark uses `var(--on)` at 9%.
- "+" button icon: white stroke 1.6 on `var(--plus)`. Its hover is `scale(1.08)` with a spring `cubic-bezier(.3,1.6,.5,1)` .25s.

## 4. Layout — desktop (viewport width ≥ 820 and aspect ≥ 0.9)

- Design frame 1440×956. `u = min(vw/1440, vh/956)`; the frame is centred: `fx=(vw-1440u)/2`, `fy=(vh-956u)/2`, `X(x)=fx+x·u`, `Y(y)=fy+y·u`. Everything below is in frame px × u.
- **Nav** (fixed, z 6):
  - Logo "Pliko" Inter Tight 600, 22u, letter-spacing −.01em, at left X(70), top Y(50)−14u.
  - Links "Bikes", "Parts", "Journal", "Bag (2)" Inter Tight 400, max(11, 14u), letter-spacing −.005em, right-aligned to X(1369), top Y(48)−10u, gap 36u, with an extra 24u before "Bag (n)". Plain text links, ink, no underline.
- **Bike row**:
  - Centre bike width w0 = 394u; side bikes width w1 = 300u (height = width / (986/666)).
  - Equal gaps between every bike, gap = 34u: centre-to-neighbour distance d1 = w0/2 + gap + w1/2; each further step d2 − d1 = w1 + gap.
  - Bottom edge (wheel contact): centre Y(575); others Y(556).
  - Slot maths for a fractional offset k from the centre: `a=|k|`; `x = a≤1 ? d1·a : d1 + (d2−d1)(a−1)`; `w = a<1 ? lerp(w0,w1,a) : w1`; `bottom = a<1 ? lerp(b0,b1,a) : b1`; centre x = vw/2 + sign(k)·x. The row wraps (5 bikes, k folded into −2..2), so the outer two are cut by the screen edges.
  - The current bike is z 3, the rest z 2.
- **Pill panel** (z 2, `role=button`, cursor pointer):
  - x = vw/2 − 126.5u, y = Y(110), 253u × 629u, fully rounded (radius 126.5u).
  - The pill text layer (z 3, pointer-events none) holds:
    - label (e.g. "Fold One"): 18u, weight 400, centred, top 45u inside the pill
    - watermark "F": Inter Tight 700, 120u, line-height .8, letter-spacing −.04em, colour `--cobalt-hi`, at left 79u / top 95u
    - "Price": max(11, 13u), at 50u / 514u
    - price "$2,480": 22u, letter-spacing .005em, at 49u / 534u
  - The "+" button is 45u round, centred at pill x + 180u, pill y + 538u (z 4).
  - The centre bike stands over the pill and overhangs both sides.
- **Title** (z 1): "Fold" Inter Tight 700, letter-spacing −.012em, plus a space, plus the italic serif word at 1.13em, letter-spacing −.02em.
  - Font size 137u, left X(70)−2u, top Y(745)−0.2·137u, white-space nowrap.
  - It is wrapped in an `overflow:hidden` box (padding .08em .1em .18em 0) so the word can slide through a mask.
- **Controls** (z 6): right-aligned to X(1369), top Y(817)−17u.
  - Counter "02 / 05" (max(11, 14u), tabular numbers; the "/ 05" part at 55% opacity, margin-right 20u).
  - Then two round arrow buttons 34u (1px ink border, arrow icon at 40%, stroke 1.6), gap 14u. Hover: ink fill, stage-coloured icon.

## 5. Layout — mobile/tablet (width < 820 or aspect < 0.9)

- Frame 390 wide: `m = min(vw/390, vh/844)`, `X(x)=(vw−390m)/2 + x·m`, `Y(y)=y·m`.
- **Nav:** logo 21m at 24m/26m. Only "Bikes" and "Bag (n)" are shown, max(13, 14m), right 24m, top 29m, gap 18m.
- **Row:** w0 300m, w1 200m, gap 14m; bottoms Y(392)/Y(372).
- **Pill:** 156×384m at y Y(128), radius 78m.
  - Label 15m at top 28m; "F" 70m at 56m/58m.
  - "Price" 11m at 20m/310m; price 17m at 20m/328m.
  - "+" 36m at the bottom-right inside.
- **Title:** 76m at X(22), Y(560)−0.2·76m.
- **Controls:** span X(22)…X(368) at Y(760); counter left, arrows 44m right, gap 10m.
- **Open state:** the panel becomes a top sheet: full width, height Y(392), bottom radius 40m. The bike sits inside it (width min(330m, 84%vw), bottom Y(372)).
  - Name 30m at X(22)/Y(84); "F" 200m at X(18)/Y(130).
  - Price block right-aligned before a 44m "+" at the top right (Y(78)/Y(96)/Y(82)).
  - Back 86×36m at Y(412). "Configure / the bike" 40m at Y(462).
  - Tabs 79×62m (gap 10m) at Y(582); option label 16m at Y(660); tiles 79×104m (gap 10m) at Y(690).
  - The nav turns `var(--on)` while the panel is open (class `.inv`).

## 6. Open "configure" state — desktop

- **Panel target rect:** x 0, y 0, width fx+602u, height 100vh. Radii: top-left 0, top-right 80u, bottom-right 80u, bottom-left 0.
- **Centre bike target:** width 640u, left X(87), bottom Y(718). The other bikes fade out (`opacity × (1 − min(1, openP·2.2))`).
- **On-panel items (colour `--on`):**
  - name "Fold One" Inter Tight 300, 50u at left 70u, top Y(122)
  - watermark "F" 326u at 70u/Y(212), behind the bike (separate layer z 3, below the bike's z)
  - "Price" 20u at 72u/Y(789)
  - price 38u at 70u/Y(818)
  - "+" 66u at X(275)/Y(803)
  - The logo turns `--on`.
- **Right column (on the stage):**
  - "← Back" pill button 100×42u at X(790)/Y(135): 1px `--accent` border and text, max(11, 14u), 16u arrow icon. Hover fills `--accent` with white text.
  - Title "Configure" (Inter Tight 700, −.012em) over "the bike" (Newsreader italic 400 at 1.2em, −.025em), 76u, line-height .98, at X(786)/Y(196).
  - Four tabs 98×85u, radius 14u, gap 20u, at X(790)/Y(402): white with a 1px `#DFE3EC` border and 36u line icons (stroke 1.5, round caps). The tabs are Wheels (wheel with spokes), Saddle, Handlebar and Basket. The selected tab fills `--accent` with a white icon.
  - Option label (e.g. "Wheels") Inter Tight 700, 20u at X(790)/Y(532).
  - Four option tiles 133×147u, radius 14u, gap 17u, at X(789)/Y(577): white, 1px `#E4E7EE`, caption at the bottom (max(11, 14u), padding-bottom 14u). The selected tile fills `--tint`.
    - Wheels show 92u wheel thumbnails from the wheel sheet: Five-spoke, Classic, Aero, Mag.
    - The other tabs show 64u colour swatch circles:
      - Saddle: Cobalt #3A5EB8, Black #1B1D22, Tan #C99A6B, Cream #EFE7D8
      - Handlebar: Flat #2A2D33, Riser #5B6070, Cruiser #9AA0AE, Drop #C9CDD6
      - Basket: Black #1B1D22, Cobalt #3A5EB8, Sand #D8C7A8, None #FFFFFF
  - Clicking a tab selects it and rebuilds the tiles (first tile selected). Clicking a tile selects it.
- The title and counter/arrows fade out with `1 − openP·3`.

## 7. Motion (all JS tweens on requestAnimationFrame, `performance.now()` based)

Easings:
- `inOut3 = t<.5 ? 4t³ : 1−(−2t+2)³/2`
- `out3 = 1−(1−t)³`
- `out4 = 1−(1−t)⁴`
- `in2 = t²(1.25−.25t)` (accelerating)

**Load intro (1.5 s, linear progress p):**
- Each bike slides in from 90u to the right and fades in, staggered by screen order (left first): `t = clamp(p·1.6 − ((k+2.5)/5)·0.6)`, eased out4.
- The pill rises 40u and fades with `out4((p−.2)/.8)`.
- The title fades with `out3((p−.45)/.55)`.
- At 650 ms the nav and controls fade up 8px (700 ms, `cubic-bezier(.2,.7,.2,1)`).
- Boot waits for the bike sheet and fonts (4.5 s fallback; a 4 s failsafe forces the end state).

**Switch bike (next/prev). Measured from the original: card fade → row slide → card fade:**
1. The pill, its text and "+" fade out (300 ms linear).
2. At the hidden moment, write the new bike's colour variables (the panel glides to the new colour over .7s while hidden), texts, counter and aria-label. Swap the title's italic word through its mask: slide up −105% in 260 ms linear, change the word, slide in from +105% in 520 ms out3.
3. The whole row slides one slot (1000 ms inOut3). Bikes grow/shrink and rise/sink between slot sizes.
4. The pill fades back in (300 ms) in the new colour.

If a switch is requested while busy, queue one (the latest direction) and run it right after.

**Inputs:**
- Arrows, ← / → keys.
- Mouse wheel / trackpad: one step per gesture. Re-arm after 220 ms of quiet, or (when idle, or 350 ms after the last step with nothing queued) on a fresh notch (|delta| ≥ 60) or a sudden rise in delta (|d| > 1.6×smoothed + 3). The smoothed delta is `0.6·old + 0.4·|d|`. So continuous mouse-wheel scrolling keeps stepping one bike at a time, and a trackpad's momentum tail never skips extra bikes.
- Pointer drag on the stage: after 8 px the pill fades (200 ms); the row follows the finger (`pos = pos0 − dx/d1`). On release, the target is `round(pos − vel·150/d1)`, clamped to ±1 bike from the start. It eases there in 650 ms out3, then the pill fades in.

**Autoplay:** every 50 ms check; if not busy, not open, not dragging, the intro is done and the tab is visible, and 1000 ms have passed since the last switch ended or the last user input (wheel, pointerdown, keydown), go to the next bike. So: ≈1.6 s switch + 1 s rest. Any manual input restarts the 1 s count. It pauses while the configurator is open.

**Open configurator (click/Enter on the pill). Measured: accelerate 0.6 s, then the right edge settles back:**
- `openP` goes 0→1 linearly over 600 ms.
- The panel rect is `lerp(pill, open, in2(openP))`, plus a right-edge overshoot of `(1−settle)·0.09·openWidth` (on mobile, half of it is added to the height).
- Then `settle` goes 0→1 over 700 ms out3, so the right edge springs back ~9%.
- The current bike flies with `inOut3(openP)` from its row slot to the open slot (width, centre x, bottom).
- At 380 ms all open items (plus the big "F") stagger in every 55 ms, 600 ms out3, opacity 0→1:
  - on-panel items slide up from +16u
  - right-column items slide in from +40u
- Focus moves to Back.

**Close (Back or Esc):** items fade out in 250 ms; `openP` 1→0 over 850 ms out3 (no overshoot); then hide the open UI and refocus the pill.

**Add to bag ("+"):**
- A copy of the current bike sprite flies from its rect to the bag link on an arc: lerp in x/y plus `−sin(πt)·120u` lift, scale `lerp(1, .06, in2(t))`, fading in the last 15%. 850 ms inOut3.
- Then the bag count goes up by 1 and "Bag (n)" squishes with Web Animations: scale 1 → (.8, 1.15) → (1.15, .9) → 1, 420 ms `cubic-bezier(.3,.7,.4,1)`.

**Reduced motion:** all tweens jump to their end, the intro is skipped, and hover transitions are off. The cursor is always the native one; never hide it.

## 8. Accessibility & misc

- `html, body` overflow hidden. The stage has `touch-action: pan-y` and no text selection.
- The pill is a focusable `role=button` with `aria-label="Configure Fold One"` (updated per bike).
- Arrows, tabs (`role=tab`), Back and "+" are real buttons with aria-labels.
- The title is `aria-live=polite`.
- Resize recomputes the layout. `?still` skips the intro and autoplay; `?noauto` disables autoplay.
````
