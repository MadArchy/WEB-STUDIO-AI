# Sonu Studio — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Sonu Studio |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | Agency |
| **URL Original** | https://motionsites.ai/design/bento-morph-studio |
| **Slug** | `/design/bento-morph-studio` |
| **Longitud del Prompt** | 25,643 caracteres |

## Descripción

Free AI website template. A dark studio hero where rounded photo tiles morph through ten bento layouts as you scroll, with typed copy. Includes the full code.

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# SONU. Studio: Morphing Bento Hero (full build brief)

Build a single-screen, pinned hero for a fictional sound-object design studio called **SONU.** The whole site sits inside one near-black rounded card on a warm cream page. Between a fixed nav and a fixed footer, a bento grid of rounded photo tiles and apricot text cards **morphs through 10 layouts**. The opening plays on load. After that, each scroll push, swipe or arrow key plays the next layout change, and scrolling up plays it backwards. Text in the cards types on letter by letter with a solid block caret. In one layout, a statement line sits *behind* the head of a silhouetted person. There is no page scroll: the page is exactly one viewport tall.

Recreate it exactly as described: every element, colour, size, position, asset URL, font, timing, easing and the math behind each animation. Plain HTML, CSS and vanilla JS in one file; no libraries.

---

## 1. Page, units and colours

- `html, body`: height 100%, `overflow:hidden`, `overscroll-behavior:none`, background `--page`. `body` has `touch-action:none` (we handle swipes ourselves) and `-webkit-font-smoothing:antialiased`.
- **Design unit:** `--u: min(100vw / 1440, 100svh / 900)`. Every size below written as "N u" means `calc(N * var(--u))`. The design frame is 1440×900. Many sizes have a pixel floor written as `max(Npx, M u)`.
- **Colour tokens**

| Token | Hex | Use |
|---|---|---|
| `--page` | `#F1E9E1` | page behind the card, "Studio" title |
| `--card` | `#141210` | the big rounded card, wave tile background |
| `--tile` | `#D9D1C8` | photo tile background (shows only while images load) |
| `--accent` | `#F4D4B4` | apricot text cards, arrow glyph |
| `--accent-ink` | `#4C1A04` | text on apricot, arrow button circle |
| `--ink` | `#F6F1EC` | light text on the dark card |
| `--pill` | `#FFFFFF` | nav/footer pills |
| `--pill-ink` | `#141210` | text and circles inside pills |

## 2. Font

- **Red Hat Mono** (variable, weights 300–700), self-hosted. Latin woff2: `https://fonts.gstatic.com/s/redhatmono/v16/jVyN7nDnA2uf2zVvFAhhzEsUWOxS.woff2`. In the standalone file it is embedded as a base64 `data:font/woff2` URL in one `@font-face { font-family:"Red Hat Mono"; font-weight:300 700; font-display:swap }`.
- Fallback stack: `"Red Hat Mono", ui-monospace, monospace`.
- Weights used: 400 for UI, card 1 and card 2 copy; 300 for the statement, the paragraph and the "+12k" number.

## 3. Assets (direct Higgsfield results, served through images.higgs.ai)

| Key | Content | Size | URL |
|---|---|---|---|
| grid | 2×2 sheet: headphones on plinth (TL), walnut speaker (TR), studio microphone (BL), portable radio (BR), greige backdrop | 2048×2048 | `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261220_163431_3a4c3728-e111-4935-9aa6-99d89e023465.png&w=2048&q=85` |
| synth | grey analog synthesizer, centred on a wide backdrop | 2688×1152 | `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261220_163437_1b76c638-5067-4e58-bdf7-e08ac66a73aa.png&w=2688&q=85` |
| sil | black silhouette of a curly-haired young person, head bowed, at ~70% across; left side empty | 2688×1152 | `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261220_163442_f7a90499-0795-4fde-8b58-2ae8ab5382b1.png&w=2688&q=85` |
| cut | the same person cut out (transparent background), pixel-aligned with `sil` | 2688×1152 | `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261220_163606_31125296-2b7f-4a15-a016-361a5e6e9943.png&w=2688&q=85` |
| turn | walnut and grey turntable, raised three-quarter view, right of centre | 2688×1152 | `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261220_163447_f86f6658-8be4-4926-859b-3bae62beb2d0.png&w=2688&q=85` |
| wave | apricot particle sound wave across a near-black frame | 2688×1152 | `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261220_163453_20aee94c-6a72-4b6b-b6bf-3b2c4d8a3e48.png&w=2688&q=85` |
| portrait | black-and-white studio portrait of a fictional man in a dark sweater | 1024×1024 | `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261220_163506_823a74fe-8553-4db3-a986-099cb1a144ad.png&w=1024&q=85` |

The images are used as they are: no local crops, no re-hosting. Every tile image is shown as one region of its image (a whole plate, or one cell of a sheet), cover-fitted by the GPU fit renderer (see §7).

## 4. Layout (1440×900 frame; all values are N u unless a px floor is given)

### Card
`.card`: `position:fixed; inset:max(6px, 8u)`, background `--card`, `border-radius:max(20px, 46u)`, `overflow:hidden; isolation:isolate`. Everything below is positioned inside the card, so "left 52u" inside the card is x = 60 on the 1440 frame.

### Nav (z-index 5)
- Row: `left 52u; right 52u; top 22u; height max(40px, 56u)`; flex, space-between, items centred.
- **Brand pill** "SONU.": full row height, padding `0 max(18px,30u)`, white, text `--pill-ink`, `font-size max(17px,27u)`, `letter-spacing .09em`, weight 400, radius 999px.
- **Right cluster** (flex, centred):
  - **Socials:** three circles, `max(24px,27u)` square, `1px solid rgba(246,241,236,.75)`, gap `max(5px,8u)`. Each holds a stroke-only SVG icon at 52% size (stroke `--ink`, width 1.6, round caps/joins), viewBox 0 0 24 24:
    - icon 1, an "f": `M14 8h3V4h-3a4 4 0 0 0-4 4v3H7v4h3v6h4v-6h3l1-4h-4V8z`
    - icon 2, a camera: `rect 4,4,16,16 rx5` + `circle 12,12 r3.6` + `circle 17,7 r.6`
    - icon 3, a play button: `rect 3,6,18,12 rx4` + `M10.5 9.5v5l4-2.5z`
    - Labels: "Social link one/two/three".
  - **Email** "hello@sonustudio.design": `margin-left max(14px,36u)`, `font-size max(11px,15u)`, `letter-spacing -.04em`, colour `--ink`. Hidden below 900px width.
  - **Menu pill:** `margin-left max(14px,36u)`, full row height, `width max(110px,150u)`, white, radius 999px, `padding-left max(6px,12u)`, gap `max(12px,22u)`, `font-size max(13px,16u)`, text "Menu". On its left, a black circle `max(30px,45u)` holding a 2×2 grid of white dots (each `max(4px,6u)`, gap `max(3px,5u)`).

### Title
"Studio" `<h1>`: `left 58u; top max(62px,96u)`, `font-size max(34px,62u)`, weight 400, `line-height 1`, `letter-spacing -.01em`, colour `--page`, z-index 5.

### Grid rectangle and clip window
- `.grid` (invisible, measured by JS): `left 52u; right 52u; top max(112px,184u); bottom max(80px,105u)`. On the 1440×900 frame that is **x 60, y 192, w 1320, h 595**. All tile layouts are fractions of this rectangle.
- `.clip`: `left 0; right 0; top max(104px,168u); bottom max(72px,92u)`, `overflow:hidden`, z-index 2. Tiles live inside it, so they slide in and out under the title band and above the footer band, and run to the card's side edges.

### Footer (z-index 5)
- **Copy** (two lines): "We build expressive sound objects." / "From concept to form, we design for listening.": `right: calc(82u + max(130px,180u))`, `bottom max(16px,37u)`, `font-size max(11px,15u)`, `line-height 1.36`, `letter-spacing -.06em`, colour `--ink`.
- **Get more pill:** `right 52u; bottom max(16px,34u); height max(40px,53u); width max(130px,180u)`, white, radius 999px, padding `0 max(5px,7u) 0 max(16px,29u)`, `font-size max(13px,16u)`, text "Get more". On its right, a black circle `max(30px,40u)` with a white arrow SVG (`M5 12h14M13 6l6 6-6 6`, stroke 2, 50% size).

### Tiles
- `.tile`: absolute at left/top 0, positioned only by `transform: translate3d(x,y,0)` plus explicit `width`/`height` in px (set every frame). `border-radius max(12px,24u)` (constant while resizing), `overflow:hidden`, background `--tile`, `contain: layout paint`, starts `visibility:hidden`.
- Every image sits in its own `.fit` window (see §7, GPU fit renderer). The `wave` tile background is `--card`. The cutout's window has `z-index 1` so it sits above the statement.
- **Tile roster**

| Id | Content |
|---|---|
| A | headphones (grid sheet, TL) |
| B | speaker (grid sheet, TR) |
| C | silhouette plate `sil`, the statement text, then the cutout `cut` (z-index 1) on top |
| D | synth (cropped region) |
| card1 | apricot: "We shape / the sound / of things" + round arrow button |
| E | turntable |
| card2 | apricot: "We tune each / part by ear" + body "Tested in our own listening room." |
| F | microphone (grid sheet, BL) |
| card3 | apricot: "+12k" + "Listening is at the heart of every object we shape" |
| G | portable radio (grid sheet, BR) |
| wave | particle wave |
| portrait | founder portrait |

- Paragraph (not a tile, inside the clip, z-index 1): "At our studio, we design sound objects that feel as good as they sound. Every piece starts with listening.", weight 300, `font-size max(15px,32u)`, `line-height 1.2`, `letter-spacing -.01em`, colour `--ink`. Positioned at grid x, grid y + 6.8% of grid height, width 60% of grid width.

### Card typography (apricot cards; text colour `--accent-ink`)
- **card1 text:** `left 44u; top 34u; right 96u`, `font-size max(15px,41u)`, `line-height 1.04`, weight 400, `white-space:pre-wrap`.
- **card1 arrow:** circle `max(32px,48u)` at `right 24u; bottom 24u`, background `--accent-ink`. Inside, the SVG `M7 17 17 7M9 7h8v8` at 44%, stroke `--accent`, width 2.2.
- **card2 heading:** `left 40u; top 32u; right 40u`, `font-size max(15px,36u)`, `line-height 1.1`.
- **card2 body:** `left 40u; right 40u; bottom 28u`, `font-size max(11px,15u)`, `line-height 1.35`; starts at opacity 0.
- **card3 number:** `left 40u; top 28u`, `font-size max(36px,104u)`, weight 300, `letter-spacing -.03em`, `line-height 1`.
- **card3 body:** `left 40u; right 40u; bottom 36u`, `font-size max(12px,19u)`, `line-height 1.3`.
- **Caret:** an inline-block span `width .55em; height .95em; margin-left .06em; vertical-align -.12em; background currentColor`, shown only while that text is mid-typing.

## 5. The 10 layouts (desktop px on the 1440×900 frame; grid = x 60, y 192, w 1320, h 595)

Convert each rectangle to fractions of the grid: `fx = (x−60)/1320`, `fy = (y−192)/595`, `fw = w/1320`, `fh = h/595`. At runtime, multiply by the measured grid rectangle (relative to the clip box).

| State | Tiles [x, y, w, h] |
|---|---|
| S0 | empty (nav, title and footer only) |
| S1 | A [60,192,386,595] · B [467,192,477,595] · C [966,192,414,595] |
| S2 (= the mockup) | A [60,192,386,343] · card1 [60,558,386,229] · B [467,192,477,595] · D [966,192,414,277] · C [966,488,414,299] |
| S3 | D [60,192,1320,277] · C [60,488,1320,299] |
| S4 | C [60,192,1320,595] (statement typed, behind the head) |
| S5 | E [60,192,1320,595] |
| S6 | card2 [60,192,722,205] · E [60,418,722,369] · F [803,192,577,595] |
| S7 | F [60,192,392,595] · card3 [473,192,494,595] · G [988,192,392,595] |
| S8 | wave [60,192,1320,235] · F [60,448,392,339] · card3 [473,448,494,339] · G [988,448,392,339] |
| S9 | wave [60,552,1320,235] · portrait [1046,192,334,331] · paragraph visible |
| S10 | wave [60,800,1320,0] (collapsed below) · portrait [984,559,396,228] · paragraph visible |

## 6. Transitions (timed in reel frames at 30 fps; frame numbers are relative to each transition's start)

A transition from S(k−1) to S(k) is a list of **segments**. Each segment says: element, frame range f0–f1, easing, `from`, `to`.

- **from/to values:**
  - omitted: the element's rect in the neighbouring state.
  - 'top' / 'bottom' / 'left' / 'right': the state rect moved just outside the clip on that side, 4 px clear (top: `y = −h−4`; bottom: `y = clipH+4`; left: `x = −w−4`; right: `x = clipW+4`).
  - `{dx}`: the state rect shifted by that many desktop px, scaled by `gridW/1320`.
  - an explicit desktop rect.
- **Interpolation:** each of x, y, w, h is lerped by `p = ease((f−f0)/(f1−f0))`, clamped 0..1. Before f0 the element holds `from`; after f1 it holds `to`.
- **Unchanged tiles:** a tile present in both states with no segment simply holds its rect.
- **Ties** run after the segments, every frame, so neighbours move as one strip. The gap is 21 desktop px scaled to the grid.
  - A normal tie sets the element's position from its neighbour's edge: side top `y = nb.y − gap − h`; bottom `y = nb.y + nb.h + gap`; left `x = nb.x − gap − w`; right `x = nb.x + nb.w + gap`.
  - A **push** tie applies that only if the element would otherwise overlap (`min`/`max`).
  - A **grow** tie (side right; bottom on phone) keeps the element's far edge where its own segment puts it and moves only its near edge: `far = x + w; x = max(target.x, nb.x + nb.w + gap); w = far − x`, where `target` is the element's rect in the state being reached. The column grows toward the neighbour stuck to it, and stops at its final edge.
- **Duration:** a transition lasts `max(f1 over segments and texts)` frames; it plays at 30 fps real time (frames / 30 s).

**Easing functions**

| Name | Definition |
|---|---|
| io | `cubic-bezier(.65,0,.35,1)`: tile moves, slow start, peak speed mid-move, soft settle |
| out | `cubic-bezier(.22,1,.36,1)`: entrances |
| in | `cubic-bezier(.55,0,.9,.5)`: exits that accelerate away |
| lin | linear |
| t0 | `cubic-bezier(.2,0,.05,1)`: least-squares fit to the reel's measured bottom edge of tile A per frame (f20–42). One smooth curve, so the drop never flattens mid-move |
| t4 | `cubic-bezier(.75,0,.15,1)`: least-squares fit to the measured leading edge of the incoming tile per frame (f201–240): slow start, fast middle, long soft settle |

Implement cubic-bezier with Newton iterations plus a bisection fallback.

| # | Reel frames | Segments | Ties | Typing |
|---|---|---|---|---|
| T0 S0→S1 (on load) | 20–47 | A 0–22 t0 from top · B 4–26 t0 from top · C 6–28 t0 from top (each tile drops in at its final size) | | |
| T1 S1→S2 | 58–97 | A 0–32 io · C 0–32 io · D 0–32 io from top · card1 0–32 io from bottom | D to C side top; card1 to A side bottom (they ride in on the shrinking neighbours) | card1 f14–32 |
| T2 S2→S3 | 102–143 | B 0–29 io to left (the speaker leads: one continuous move, fastest mid-way, passing the left slot near f17 without stopping, out of the clip by f29) · A, card1 0–17 in to left (overridden by their ties) · D 0–41 io · C 0–41 io | A to B side left; card1 to B side left (the left column rides on the speaker); D and C **grow** to B side right (the right column grows leftward stuck to the speaker's right edge, then reaches full width). Gaps never open | |
| T3 S3→S4 | 154–185 | D 0–20 io to top · C 0–31 io | | statement f4–26 |
| T4 S4→S5 (push) | 201–240 | E 0–39 t4 from {dx:+1434} · C 0–39 t4 to {dx:−1434} (C leaves left while E enters from the right with a ~114 px gap) | | |
| T5 S5→S6 | 251–285 | E 0–34 io (anchored bottom-left) · card2 0–34 io from top · F 0–34 io from right | card2 to E side top | card2 heading f13–31; body opacity 0→1 f31–34 |
| T6 S6→S7 | 299–336 | card2 0–37 io to {dx:−800} · E 0–37 io to {dx:−800} · F 0–37 io · card3 0–37 io from {dx:+965} · G 0–37 io from {dx:+965} | E to F side left; card2 to F side left (the left column rides on the microphone's left edge) | "+12k" f13–21; card3 body f17–29 |
| T7 S7→S8 | 341–375 | wave 0–34 io from top · F, card3, G 0–34 io (move down, shorten; bottoms fixed) | wave to F side top | |
| T8 S8→S9 | 392–446 | F, card3, G 0–18 in to bottom · wave 0–39 io · portrait 10–39 out from top | portrait to wave side top (a normal tie: the portrait rides down on the wave from its first frame); F, card3, G push to wave side bottom (the descending wave pushes the row out) | paragraph f25–55 |
| T9 S9→S10 | 449–467 | portrait 0–18 io · wave 0–18 io (collapses downward to h 0) | | |

**Typing:** visible characters = `round(p × length)`, where `p = clamp((f − f0)/(f1 − f0))` inside the transition that types it. Before the state that first shows a text it is empty; after that state it is full. Line breaks are real `\n` with `white-space:pre-wrap`. While `0 < p < 1`, append the caret span. Only re-render when the character count or caret state changes. Text states:

| Text | First full in |
|---|---|
| card1 | S2 |
| statement | S4 |
| card2 heading and body fade | S6 |
| number and card3 body | S7 |
| paragraph | S9 |

**Rendering per frame:** a tile is hidden (`visibility:hidden`) when its rect is null, narrower than 1 px, shorter than 0.5 px, or fully outside the clip. Otherwise it is visible and gets `translate3d(x,y,0)`, width and height.

## 7. Special maths

**GPU fit renderer (every tile image).** Resizing big images every frame makes the browser re-raster them and drops frames, so each image is laid out once per resize and then only moved and scaled by the GPU.

- Markup: `<div class="fit"><img data-crop="x,y,w,h,W,H" data-pos="px,py"></div>` inside the tile (region in source px, then the full image size; `pos` is the cover alignment, like object-position).
- CSS: `.fit{position:absolute; left:0; top:0; overflow:hidden; transform-origin:0 0; will-change:transform}`; `.tile img{position:absolute; left:0; top:0; max-width:none; display:block}`.

| Tile | data-crop | data-pos |
|---|---|---|
| A | 0,0,1024,1024,2048,2048 | .5,.5 |
| B | 1024,0,1024,1024,2048,2048 | .46,.5 |
| D | 560,175,1320,885,2688,1152 | .48,.5 |
| C sil, C cut | 0,0,2688,1152,2688,1152 | .75,.5 |
| E | 0,0,2688,1152,2688,1152 | .62,.5 |
| F | 0,1024,1024,1024,2048,2048 | .5,.52 |
| G | 1024,1024,1024,1024,2048,2048 | .6,.55 |
| wave | 0,0,2688,1152,2688,1152 | .5,.5 |
| portrait | 0,0,1024,1024,1024,1024 | .55,.36 |

- **On every measure (load and resize):** `base` = the largest cover scale the tile needs over every state it appears in: `max over states of max(r.w/w, r.h/h)` (on phone the wave uses the swapped region, h×w). Set the window to `w·base × h·base`, the img to `W·base × H·base` at `left −x·base, top −y·base`.
- **Every frame**, for tile rect r: `s = max(r.w/w, r.h/h)`; window `transform: translate3d((r.w − w·s)·px, (r.h − h·s)·py, 0) scale(s/base)`. Only that transform changes, so each image stays one GPU texture that is never re-rastered mid-move.
This is a cover-fit of the region, so products zoom in as their tile widens, exactly like the reference.

**Statement behind the head (tile C).**
- Element: `<p class="stmt">` placed between the `sil` img and the `cut` img, `white-space:pre; text-align:right`, weight 300, colour `--ink`, `letter-spacing -.01em`.
- Text: desktop "Every sound is our identity"; phone portrait "Every sound is \nour identity" (note the trailing space, so line 1 ends one character earlier).
- `ADV` = advance width per em, measured once after fonts load: canvas `measureText` of the string at `300 100px "Red Hat Mono"` ÷ length ÷ 100.
- Each frame, for C's rect r:
  - `s = max(r.w/2688, r.h/1152)`
  - `ox = (r.w − 2688·s)·0.75`
  - `edge = ox + 1915·s` (the back of the head at the text line)
  - `longest` = the longest line's length; `last` = the last line's length
  - font size `fs = max(12, min(gridH × (phone ? .06 : .095), (edge − gridW·.04) / ((longest − (longest===last ? 1 : 0)) × ADV)))`
  - line height `lh = fs × 1.05`
  - the element is set once at `font-size 100px; line-height 1.05; transform-origin 0 0; will-change:transform`, and each frame gets `translate3d(edge + ADV·fs·0.5 − longest·ADV·fs,  r.h·0.45 − lh·(lines − 0.5), 0) scale(fs/100)` (scaled on the GPU, never re-laid out)
- Result: the final "y" of "identity" slides behind the person's hair, and the text rides inside C during T3 and T4.

## 8. Input: stepping through the states

- **State index:** 0 at load. After T0 it is 1. Valid targets are 1..10. A step forward to k plays T(k) forward; a step back from k plays T(k) backward (frame runs from end to 0, so text un-types). There is no stepping before S1 and none past S10.
- **Player:** requestAnimationFrame. `p = (now − t0)/duration`, `f = (dir > 0 ? p : 1 − p) × frames`. `draw(k, f)` every frame.
- **Spacing:** steps start at least **1100 ms** apart. A request made while a step plays, or within 1100 ms of the last step start, is **queued one deep** (the latest request overwrites the queue). When a step finishes, it waits until 1100 ms have passed since its start, then plays the queued request.
- **Wheel** (`passive:false`, `preventDefault`):
  - Normalise `deltaY` (deltaMode 1 → ×16, deltaMode 2 → ×innerHeight); `a = |d|`.
  - `newRun = now − lastEvent > 180 ms`. On a new run: `armed = true`, `avg = a`. Otherwise, if `a < prev`, set `armed = true` (an inertia tail re-arms).
  - **Impulse:** `armed && (newRun || (a > avg·1.35 && a > prev·1.1))` → request a step, `armed = false`, `lastReq = now`. One step per push, however many events it has.
  - **Sustained:** else if `!newRun && a ≥ 8 && a ≥ avg·.95 && a ≥ prev·.95 && now − lastReq ≥ 1050 ms` → request a step, `lastReq = now`. A wheel spun continuously or a steady drag keeps switching about every 1.1 s.
  - Then `avg = avg·.8 + a·.2`, `prev = a`, `lastEvent = now`.
  - Expected results: one notch = 1 step; wheel at 100 every 70 ms for 4.5 s = 5; one decaying flick = 1; two overlapping flicks = 2; steady drag 3 s = 3; a trackpad flick with a ramp-up = 1.
- **Touch:** on `touchmove`, once the finger has moved more than 40 px vertically from `touchstart`, step (up-swipe = forward) and reset.
- **Keys:** ArrowDown, PageDown or Space = forward; ArrowUp or PageUp = back (`preventDefault`).
- **Resize:** re-measure the grid and clip and redraw the current state at its last frame.

## 9. Load sequence

1. Add class `js` to `<html>`. Elements with class `reveal` (brand, socials, email, menu, title, footer copy, Get more) start at opacity 0.
2. Measure, then draw T1 at frame 0 (empty grid).
3. Wait for `document.fonts.ready` and `decode()` of every tile image (so none stalls on first show), then measure ADV and start. A **2.5 s failsafe** starts anyway.
4. **Start:**
   - add class `ready`;
   - each `.reveal` animates with WAAPI `[{opacity:0, transform:'translateY(14px)'}, {opacity:1, transform:'none'}]`, 900 ms, delay 60 ms × index, `cubic-bezier(.22,1,.36,1)`, `fill:'backwards'`;
   - after **660 ms** (the reel's empty-card hold, frames 0–19), play T0 forward. 200 ms after it ends, state = 1 and input unlocks (queued input plays then).

## 10. Responsive

**≤ 900px width:** hide the email.

**Phone portrait (`max-width:700px` and portrait)**
- Design frame 390×844: `--u = min(100vw/390, 100svh/844)`.
- **Layout:**

| Element | Phone value |
|---|---|
| card | inset `max(6px,6u)`, radius 28u |
| nav | `left/right 16u; top 16u; height 44u`; brand `max(11px,19u)`, padding `0 18u`; socials hidden; menu width 112u, gap 12u, `max(11px,14u)`, padding-left 6u, circle 32u |
| title | `left 20u; top 80u`; size 40u |
| grid | `left/right 16u; top 140u; bottom 150u` |
| clip | `top 130u; bottom 140u` |
| tiles | radius 16u |
| card1 text | `left 16u; top 14u; right 12u`; `max(11px,17u)`; arrow 32u at 12u/12u |
| card2 | heading `14u/14u/12u`, `max(11px,17u)`; body `left 14u; right 12u; bottom 14u`, `max(11px,12u)` |
| card3 | number `left 18u; top 16u`, 64u; body `18u/18u/18u`, `max(11px,15u)` |
| paragraph | `max(11px,19u)`, width 56% of grid, at grid x + 2% and y + 2% |
| footer copy | `left/right 22u; bottom 84u`; `max(11px,12u)` |
| Get more | `left 22u; bottom 22u`; height 48u, width 160u, `max(11px,15u)`, padding `0 6u 0 22u`; circle 36u |

- **The grid is transposed:** every fraction rect swaps (x↔y, w↔h), so columns become rows. Clip sides map top↔left and bottom↔right. `{dx}` shifts become vertical (scaled `dx/1320 × gridH`); tie gaps use `21 × gridW/595` horizontally and `21 × gridH/1320` vertically, and tie sides map the same way as clip sides.
- **The wave image rotates 90°:** its window gets `s = max(r.w/h, r.h/w)`, `ox = (r.w − h·s)·0.5`, `oy = (r.h − w·s)·0.5`, `transform: translate3d(ox + h·s, oy, 0) rotate(90deg) scale(s/base)`. The wave then runs vertically along the transposed band.

**Short landscape (`max-height:500px` and landscape)**
- socials hidden
- nav: top 10px, height 36px; brand 16px; menu width 104px, 13px, circle 28px
- title: top 52px, 28px
- grid: top 90px, bottom 62px; clip: top 84px, bottom 56px
- tiles: radius 12px
- card text at 13px with 14px/10px insets; arrow 26px at 10px; card bodies 11px; number 34px; paragraph 13px
- footer copy 11px at bottom 12px; Get more 36px × 120px at bottom 12px, circle 28px

Checked with no sideways scroll, nothing outside the viewport, no overlaps, text ≥ 11 px and targets ≥ 24 px at 320×568, 360×740, 375×667, 390×844, 430×932, 844×390, 768×1024, 1024×768, 1024×1366, 1280×720, 1440×900, 1536×864, 1707×960, 1920×1080 and 2560×1440.

## 11. Reduced motion

`prefers-reduced-motion: reduce`:
- `.reveal` elements are visible immediately; no WAAPI reveal.
- T0 starts at once with duration 0.
- Every step jumps straight to its end state with the text fully typed.

## 12. Accessibility and content

- `<main class="card" aria-label="SONU. sound object studio">`; the brand link is labelled "SONU. home".
- Every tile image has alt text: "Open-back headphones on a plinth", "Walnut studio speaker", "Analog synthesizer", "Silhouette of a listener" (the cutout has an empty alt), "Walnut turntable", "Studio microphone", "Portable radio", "Particle sound wave", "Studio founder portrait".
- The grid measuring div is `aria-hidden`.
- All brand names, people and copy are fictional.
````
