# Arbor — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Arbor |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | 3D, 3D & Interactive |
| **URL Original** | https://motionsites.ai/design/fernhollow |
| **Slug** | `/design/fernhollow` |
| **Longitud del Prompt** | 15,228 caracteres |

## Descripción

Free AI website template. A dreamy 3D website for a hillside winery, with glowing hanging wisteria flowers, pink blossoms and grapes you fly through as petals…

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# Lilac Arbor: Hanging Wisteria Canopy Hero (full rebuild brief)

Build a single full-screen hero for **Lilac Arbor**, a fictional hillside winery and wisteria garden. It is a dark, glowing **WebGL point-cloud canopy** of hanging wisteria, pink blossoms and peach grape clusters. The canopy arches over the top and sides of the screen around an open dark centre. Pink, rose, lilac and peach petals drift down in front of it.

The camera breathes and drifts forward on its own, and flies through the arbor when you scroll. Flowers near the cursor are pushed aside and brighten. Hovering the round arrow button bursts the whole scene into floating glowing particles. Releasing the hover reassembles it.

Everything ships in one self-contained HTML file, `hero-standalone.html` (about 8 MB). Both fonts, the sprite atlases, the terrain map, the god-ray and dust textures, and the ambient sound loop are inlined as base64 `data:` URIs. There are no external requests and no asset URLs to fetch. The file runs from `file://`.

---

## 1. Page structure (DOM, top to bottom)

```html
<div id="valley" aria-hidden="true"><div class="js-canvas-container"></div></div>   <!-- three.js canvas -->
<canvas id="petals" aria-hidden="true"></canvas>                                      <!-- falling petals, 2D -->
<div class="ui" id="ui">
  <header>
    <a class="logo" href="#" aria-label="Lilac Arbor">Lilac Arbor</a>
    <nav aria-label="Main"><a href="#">Wines</a><a href="#">Garden</a><a href="#">Events</a><a class="pill" href="#">Book a visit</a></nav>
  </header>
  <section class="hero">
    <h1>Hung with light.</h1>
    <p class="cap">Wine and wisteria on the hill.<br>Open for long summer nights.</p>
    <a class="go" href="#" id="go" aria-label="Plan your visit"><svg viewBox="0 0 24 24"><path d="M4 12h16M14 6l6 6-6 6"/></svg></a>
  </section>
  <div class="corner"><span>Scroll to wander</span><i></i>
    <button class="sound" id="sound" aria-pressed="false" aria-label="Ambient sound">
      <svg viewBox="0 0 24 24"><path d="M4 9.5v5h3.5L12 18V6L7.5 9.5Z"/><path class="w" d="M15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11"/><path class="x" d="m16 10 4 4m0-4-4 4"/></svg>
    </button>
  </div>
</div>
<div class="loader" id="loader"><span></span></div>
```

Stacking order:
- `#valley` is fixed and fills the screen at z 0.
- `#petals` is fixed and fills the screen at z 1, with `pointer-events:none`.
- `.ui` is fixed and fills the screen at z 2, with `pointer-events:none`. Only its links and buttons take pointer events.
- `.loader` is fixed and fills the screen at z 3.
- `html` and `body` are `height:100%`, `overflow:hidden` and `background:#000`. Scrolling is virtual and is never native page scroll.

## 2. Type, colour, sizes

**Fonts** (both embedded as base64 woff2):
- **Antonio** 400 is the condensed display face for the headline.
- **Manrope** 400–500 is used for everything else.
- `-webkit-font-smoothing: antialiased`.

**Colours:**
- Cream text and UI: `--cream: #f5efe2`.
- Dark text on cream: `#151510`.
- Loader background: `#000`.
- 3D stage: the engine's soft grey-black, about `#0E0E0E`, built from fog and vignette over black.

**Sprite palette** (the colours the eye reads):
- Lilac wisteria: `#9C7BE0` to `#DCC8FF`.
- Violet wisteria: `#6E4FC8`.
- Rose and pink blossoms: `#D8466E`, `#FF7FB0` and `#FFC2DE`.
- Peach grapes: `#F0A060` to `#FFD8A8`.
- Foliage (no green): wine `#762648`, bronze `#703E28` and plum `#4E2860`.
- Sparkles: warm white `#FFC48C`.

**Fluid unit.** `--u: min(calc(100vw/1600), calc(100vh/900))`, so every size below is "N × --u" on desktop.

| Element | Spec |
|---|---|
| header | absolute top; flex space-between; padding `24u 44u 0` |
| `.logo` | Manrope 500, `26u`, letter-spacing −0.02em |
| `nav` | gap `44u`; Manrope 500, `14.5u`, letter-spacing .16em, uppercase. Links fade to opacity .6 on hover (.2s) |
| `.pill` "Book a visit" | height `46u`, padding `0 26u`, radius 99px, cream background, `#151510` text; lifts `translateY(-1px)` on hover (.25s) |
| `.hero` | absolute, `top:50%`, `translateY(-46%)`, centred column |
| `h1` | Antonio 400, `158u`, line-height .92, letter-spacing −0.012em, `white-space:nowrap` |
| `.cap` | margin-top `48u`, `20u`, line-height 1.3 |
| `.go` arrow button | margin-top `34u`; `58u` circle; 1.5px cream border; arrow SVG `22u` (stroke 1.6, round caps); on hover it fills cream with `#151510` arrow (.3s) |
| `.corner` | absolute, right `44u`, bottom `44u`; flex gap `18u`; Manrope 500 `12.5u`, .16em, uppercase; a 1×`26u` divider in `rgba(245,239,226,.45)`; the sound icon `28u` |
| sound icon | waves `.w` hidden while `aria-pressed=false`; cross `.x` hidden while `true` |
| `.loader` | black, centred `9u` cream dot (min 6px) pulsing `scale(.4)` / opacity .4 every 1.2s; fades out with `.gone` (opacity 0, 1s) |
| `.ui` | opacity 0 and then `.on` → 1 over **1.6s ease**. `.on` is added when the engine reports the intro is shown |

**Mobile (≤ 820px).**
- `--u: 1px`.
- Header padding is `18px 18px 0`, and only the pill stays in the nav (height 40, padding `0 18px`, 12px).
- The hero is inset 20px each side.
- `h1` is `clamp(64px, 19vw, 96px)` and wraps.
- `.cap` is 17px.
- The corner row is centred: left and right 20px, bottom 30px, 11px.

**Reduced motion.** The loader dot stops pulsing.

## 3. The 3D canopy (WebGL engine)

The engine is three.js r154 running a **particle valley** that is rendered upside down, so it reads as a hanging canopy.

### 3.1 Scene

- **Camera:** `PerspectiveCamera(27°, aspect, 1, 77)` with `fovMultiplier 1.2`. It flies along a baked camera path (a spline embedded in the code), inside a "breath" container that slowly rotates on X. The intro starts the container at an intro angle and eases it in.
- **Terrain:** a 100×129 RGB map decides where each pool of flowers grows:
  - pool 0 colour `rgb(216,176,88)`;
  - pool 1 colour `rgb(210,190,201)`, the largest zone;
  - pool 2 colour `rgb(152,190,190)`;
  - anywhere else is a leaf or floor point.
- **Points:** one `THREE.Points` cloud of sprite billboards; every point is a flower, a leaf or a floor sprite. Main uniforms:
  - `uFlowerBaseScale 3853`, `uLeavesBaseScale 2500`;
  - `uFlowerBloomDistance 24`, `uLeafGrowDistance 55`: points grow and bloom as the camera approaches;
  - `uNegativeSpaceDeepness .184`;
  - `uTerrainOffset (1, .33)`;
  - fog from `uCamNear 10` to `uCamFar 77`: points fade to black with distance.
- **Sprite atlases:** two textures of **1500×1312**, a grid of **8 columns × 7 rows** with each cell 187.5×187.4. Sheet B is sheet A with every sprite mirrored, and the sheets are mixed by `uSpriteSheetMix .5` through a sigmoid (`uSigmoidSteepness 15`), so each point picks A or B from its random seed. Which rows each pool uses:
  - pool 0 = rows 0–1;
  - pool 1 = row 2;
  - pool 2 = rows 3–4;
  - leaves = row 5;
  - floor = row 6.

  Sprite column = `ceil(noise × 8)` for flowers and `ceil(seed × 8)` for leaves.

  **What is in each row** (all are hanging clusters stored upside down in the atlas, because the canvas is mirrored):
  - **Row 0:** peach grape bunches alternating with pink blossom sprays (grapes are accents).
  - **Row 1:** pink and rose blossom sprays.
  - **Row 2:** lilac wisteria racemes (the dominant colour).
  - **Row 3:** pink blossoms alternating with violet wisteria.
  - **Row 4:** mixed sprays (wisteria + white blossoms + grapes).
  - **Row 5 (leaves, the most numerous points):** seven vine leaf clusters recoloured to dim wine, bronze and plum. Colour = tint × (0.35 + 1.1 × luminance), so there is no green. One cell is a procedural warm sparkle: a gaussian core of radius 0.1 cell plus a 0.35 halo at 3.2× radius.
  - **Row 6 (floor, now the ceiling):** alternating pink blossom sprays and lilac wisteria.

  Sprites fill about 90% of a cell, alpha-keyed from a flat black background with `alpha = (max(rgb) − 14) / 46`, and dark edges are un-premultiplied.
- **Fragment shader:**
  - Picks the pool row range, then the column.
  - Rotates the sprite UV around the cell centre by `angle × growAnim + sin(seed + time × seed) × 0.3` (a gentle sway).
  - **Flowers do not spin:** `angle = (seed·2π·2 − 2π) × max(round(isLeaf), isFloorPool)`, so only leaves and floor sprites take a random angle. Wisteria always hangs straight down and only sways.
  - Brightens flowers near the cursor: `rgb *= 1 + (1 − isLeaf) × uBrightnessOnTouch(.5) × hover × 10`.
  - Fades by fog.
  - Tints leaves by height with a warm lilac sheen, `mix(white, vec4(.92,.78,.98,1) × 1.5, clamp(worldY, 0, 2) × .5)`, instead of the original turquoise.
- **Post:** an EffectComposer pass chain:
  - the render pass;
  - an UnrealBloom-style bloom (`strength .5, threshold .4, radius .2`);
  - a chromatic **split pass** whose intensity is `clamp(1 − (1 − (innerWidth − 768)/672) × .6, .4, 1)`;
  - a vignette that shrinks with scroll speed (`|velocity|` 0→10 maps to shrink 0→.5);
  - floating **dust** sprites (`uDustSize 72`, max alpha .05, fade speed 1.3) and soft **god rays** (three textures);
  - film grain (noise alpha .02).
- **Mirror (the hanging trick):** the canvas is flipped with CSS `.js-canvas-container canvas { transform: scaleY(-1) }`. The valley that grew up from the ground now hangs down from above, while the camera path, fog and lighting stay intact.

### 3.2 Interaction

**Cursor push and glow.** The pointer is normalised as `x = pageX / innerWidth` and `y = 1 − (pageY − scrollY) / innerHeight`. Y is inverted because the canvas is mirrored, so the effect stays under the real cursor. The engine eases `mouse.animX/animY` toward it. Points within reach are pushed outward (`uRepulsionStrength .5`, `uInteractionPositionOffset .32`) and brighten, creating a glowing hole that follows the cursor.

**Virtual scroll.** The engine uses the `virtual-scroll` library (`mouseMultiplier 1`, `touchMultiplier 20`, `keyStep 120`), so wheel, touch and arrow keys all drive the camera.
- Every wheel delta is accumulated: `u += deltaY` (the library inverts the sign, so scrolling down moves forward).
- The range is `a = min(15 × max(innerWidth, innerHeight), 20000)`, and progress = `u / a`, wrapped into the camera path as a loop.
- Each frame adds an **idle forward drift**: `u += −5 × l × min(dt/16.67, 10) / steps`, where `l` eases toward the auto-scroll flag at 0.25 per frame. Even untouched, the camera keeps gliding forward.
- Camera progress goes through `cameraAnim.update(progress, true, cameraEase .15, maxDistanceDiff 0)`: a soft 0.15 lerp, so flicks glide rather than snap.

**Arrow hover = dispersal.**
- `pointerenter` on `#go` calls `startHoverTransition()`: `buttonHover = true` and auto-scroll off, so the drift eases to a stop.
- `buttonHoverProgress` eases to 1 at rate 2.5 per second (`p += (1 − p) × min(1, dt × 2.5)`, about 1 s; on leave it eases back at rate 3). Each point uses `smoothstep(p)` = `p² × (3 − 2p)` for its offset, so the canopy lifts off gently and then flies apart over about 0.3 s, never in a single frame. The FOV widens by `1 + p × 1.2`. Every point flies outward to a random dispersed position within `±100 × ±65` (`dispersalAmountMultiplier 1.334`, `randomnessWeight .53`) and shrinks to a glowing bokeh orb; leaves fade away. The result is a field of floating golden, pink and violet lights.
- The ambient music is muffled while hovering.
- `pointerleave` calls `stopHoverTransition()`, which reverses it: the orbs fly back and re-form the canopy, and the drift resumes.

**Sound.** A looping ambient night-garden track (an inline base64 mp3) starts muted. The corner button toggles `audioStore().toggleMute()` and sets `aria-pressed`.

**Load sequence.**
1. The black loader shows its pulsing dot while textures decode.
2. The engine's ready callback adds `.loader.gone`, a 1s fade.
3. The camera intro eases the breath container from its intro angle while the points grow in.
4. The intro-shown callback adds `.ui.on`, and the text fades in over 1.6s.

## 4. Falling petals (2D canvas over the 3D scene, under the type)

A `#petals` canvas, with DPR capped at 2, resized on window resize.

- **Petal count:** `clamp(innerWidth × innerHeight / 18000, 30, 80)`.
- **Petal shape:** a teardrop drawn with two bezier curves on a 64px sprite with 20px padding. Its tip has a small notch, made with `lineTo(0,−.38s)` between `±.04s, −.44s`. The fill is a vertical gradient from the light colour at the tip to the deep colour at the base.
- **Colours (deep → light):** `#c93a7c → #ffc2de`, `#d8466e → #ffd0d9`, `#7c4ad0 → #e0cbff`, `#e2804a → #ffdcb4`, `#b0378f → #ffb3e0`.
- **Blur:** every colour is pre-rendered at blur 0, 1.5, 4 and 8 px.

Each petal has these properties:
- depth `z` = rand 0..1; size `9 + z² × 44` px;
- fall speed `18 + z × 46 + rand × 10` px/s; sway amplitude `14–44` px at `0.5–1.4` rad/s;
- spin `±0.8` rad/s; 3D flip speed `1.2–3.4` rad/s, drawn as `scaleX(0.25 + 0.75 × |cos(flip)|)`;
- opacity `(0.6 + z × .4) × (0.55 + .45 × |cos(flip)|)`;
- blur level: `z > .88` uses 8px, `> .72` uses 4px, `< .12` uses 1.5px, and the rest are sharp.

Motion and behaviour:
- **Cursor repel parallax:** a smoothed pointer offset (lerp `dt × 3`) shifts each petal by `−(mx − .5) × 60 × (.2 + z)` in x and `−(my − .5) × 34 × (.2 + z)` in y. Near petals move most, away from the cursor.
- **Gust:** while `#go` is hovered, a gust value eases to 1 (rate `dt × 2.5`). Petals are pushed outward from the screen centre (up to 260 px/s horizontally, scaled by depth, and 160 px/s vertically, with damping), and they fall 60% faster. This matches the 3D dispersal.
- **Recycling:** a petal is respawned 60–330 px above the top when it leaves the bottom or the sides.
- **Fade-in:** the layer's alpha eases to 1 (rate `dt × 1.2`) once `.ui` has `.on`, so petals appear with the text.

## 5. Recording reference (what the motion should feel like)

This is the 7 s / 60 fps take at 1440×810:
- **0–0.4 s:** the canopy has formed and the text is fading in; the cursor rests at the lower right with flowers glowing around it.
- **0.4–1.25 s:** the cursor glides up-left to the headline's "H".
- **1.6–2.4 s:** it sweeps right across the headline, and the glow travels with it.
- **2.5–3.1 s:** it drops below the caption.
- **3.1–5.45 s:** the user scrolls (about 2000 wheel units, eased in and out) and the camera flies forward through the arbor while petals keep falling.
- **5.5–5.75 s:** the cursor slides onto the arrow; the button fills cream and the canopy bursts into floating lights with the petals gusting outward.
- **to 7 s:** hold on the light field.

## 6. Acceptance checks

- Wisteria racemes hang **downward** (wide at the top and tapering down), and grape bunches hang with their stems up.
- The arch covers the top and sides; the centre behind the headline stays dark and open; there is no green anywhere.
- The glow and push sit exactly under the cursor on desktop, and touch drives scroll on mobile.
- The arrow hover always disperses the scene and reassembles it on leave; the drift stops while hovering and resumes after.
- Desktop 1440×900, tablet 768×1024 and phone 390×844 have no horizontal scroll, the headline wraps on phone, and the corner row and pill stay visible.
- The file makes zero network requests.
````
