# Honey Lab — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Honey Lab |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | Food & Drink, Food & Drink / Restaurant |
| **URL Original** | https://motionsites.ai/design/honey-lab |
| **Slug** | `/design/honey-lab` |
| **Longitud del Prompt** | 16,940 caracteres |

## Descripción

Free AI website template. A warm website for a honey studio, with a slowly churning amber honey specimen on a chrome pedestal. Includes the full code.

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# Hiveform — Nectar: full recreation prompt

Give me the superdetailed exact prompt to recreate this page exactly as it is, including the correct asset URL, all elements, animations, and fonts.

Build one full-screen landing-page hero (a single viewport, no scrolling) for a fictional honey-science studio called HIVEFORM. A floating mass of living amber honey churns slowly on a short chrome pedestal. It is held up by eight to ten black wire tendrils that writhe around it, and two small honey droplets drift on either side. A giant two-part word, NEC upper left and TAR lower right, sits behind the honey. A frosted-glass "05" tag overlaps the honey's lower-right edge and blurs the moving honey behind it. Tiny HUD-style UI frames the scene: a logo, a centred title, social icons in corner brackets, a left section menu, two thin rails, a bio card, a scroll cue and a dark WATCH video card that bleeds off the bottom-right corner. The mood is warm, calm and scientific: peach fog, deep brown ink, glossy amber.

Everything is one HTML file with inline CSS and plain JavaScript (no framework, no libraries). The honey is a real video with a green screen, keyed out in WebGL. All UI is static except a one-time staggered fade-in on load.

## 1. Assets (use these exact URLs)

| Role | URL | How it is used |
|---|---|---|
| Background plate: empty peach fog | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261214_071058_bff08030-bb05-48a4-b1c6-f8637c692098.png&w=1920&q=85 | CSS background of the hero: `center / cover`, no-repeat, over the colour #F4DDD0. The source is 2048×1360. |
| Honey loop video (green screen, 1920×1080, 25 fps, 130 frames, 5.2 s, H.264, no audio) | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261214_083931_dda51ab7-bf1d-43a1-ab10-b3498eeedf90.mp4 | Loaded twice in two hidden `<video>` elements (crossorigin="anonymous", muted, playsinline, preload="auto", display none). Both are drawn into a WebGL canvas and keyed. The CDN sends Access-Control-Allow-Origin: *. |
| Green-screen still: the clip's first frame (2048×1360, 3:2) | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261214_071105_ca35793e-2235-4160-b314-ba6d157f1c8f.png | Loaded as an Image (crossOrigin anonymous). Drawn through the same keyer until the video has a frame, and on its own under reduced motion. The clip framing is rows 208–1360 of this still. |
| Mockup sheet (2048×1360), used only for two crops | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261214_034109_fdbdfd5a-a17c-4849-acd5-d2600dcc81f8.png&w=2048&q=85 | The bio portrait and the WATCH thumbnail are CSS background-position crops of this one image (see section 6). Never re-host or slice it. |

## 2. Fonts

All three are Google Fonts (SIL Open Font License), weight 400, latin subset, `font-display: swap`. Load them from Google Fonts, or self-host the latin woff2 files:

| Family | Used for | Woff2 (latin) |
|---|---|---|
| Russo One | giant words NEC / TAR, the title GOLDEN HOUR, the "05" tag | https://fonts.gstatic.com/s/russoone/v18/Z9XUDmZRWg6M1LvRYsHOz8mJ.woff2 |
| Michroma | logo mark and wordmark, active menu item, name tag, EN | https://fonts.gstatic.com/s/michroma/v21/PN_zRfy9qWD8fEagAPg9pTk.woff2 |
| Share Tech Mono | body default: menu, rails, date, role, bio lines, scroll cue, WATCH | https://fonts.gstatic.com/s/sharetechmono/v16/J7aHnp1uDWRBEqV98dVQztYldFcLowEF.woff2 |

Michroma has no bold weight. Wherever it looks bold (wordmark, active menu item, name tag, EN), thicken it with `-webkit-text-stroke` in the text colour: 0.5u on the wordmark, 0.4u on the menu item and name tag, 0.3u on EN.

## 3. Head and colour tokens

- Title: "Hiveform — Nectar". Meta description: "Hiveform: a floating mass of living amber honey on a chrome pedestal, held by black wire tendrils over a warm peach fog." Viewport: width=device-width, initial-scale=1. html lang="en".
- Tokens:
  - --stage #F4DDD0 (peach)
  - --fog #E8CEBD
  - --ink #3E1A0E (deep brown, every text and line)
  - --ink-soft rgba(62,26,14,.5) (faint menu items)
  - --rust #992511, --orange #D66123, --amber #DF7C4B, --blush #E0AD9D (palette, partly used)
- Base styles:
  - Every element: box-sizing border-box, margin and padding 0.
  - html and body: height 100%, background --stage, colour --ink, overflow hidden.
  - body: font-family Share Tech Mono, with antialiased font smoothing.
  - Links inherit their colour and have no underline.

## 4. Scaling system

There are two independent scales.

**UI unit `--u`.** At 1440 px wide, 1u is one design pixel. Every UI position and size is written as `calc(N * var(--u))`.
- Desktop: `--u = 100vw / 1440`
- Up to 1024 px wide: `--u = 100vw / 1100`
- Up to 640 px wide: `--u = 100vw / 560`

Small text is floored so it never drops below 11 px:
- `max(11px, calc(N*var(--u)))` for the menu, rails, date, role, bio lines, scroll cue and WATCH
- `max(12px, …)` for the logo mark, wordmark and name tag

Social icon hit areas are floored at 24 px.

**Stage scale `--s`.** The stage is a fixed 1440×900 artboard: absolutely positioned at left 50% and bottom 0, with `transform: translateX(-50%) scale(var(--s))` and transform-origin 50% 100%. It always sits on the bottom edge, centred. JavaScript sets `--s` on load and on resize:
- Landscape (width/height ≥ 1): `s = min(W/1440, H/900)`.
- Portrait (width/height < 1): `s = min(W/800, H·0.62/900)`, and the body gets the class `portrait`. Portrait keeps the visible band between artboard x 320 and 1120.

## 5. The stage (inside the 1440×900 artboard, all values in artboard px)

Stacking order, back to front: NEC, TAR, the honey canvas, then the 05 tag. The words sit behind the honey and the tag in front of it.

1. **NEC**
   - Russo One 182px, line-height 1, letter-spacing -0.01em, colour #3E1A0E, nowrap.
   - Absolute at left 180, top 191.
   - The honey covers the end of the C.
2. **TAR**
   - Same style, at left 884, top 407.
   - The honey's right edge covers the left of the T.
3. **Honey canvas** `#spec`
   - Absolute at left 0, top 90, width 1440, height 810 (16:9). It fills the artboard below the top 90 px, so the pedestal is cut by the bottom edge.
   - Its drawing buffer is `min(1920, round(1440·s·dpr))` wide, where dpr is capped at 2, and 9/16 of that tall.
   - aria-label: "A floating mass of liquid amber honey on a chrome pedestal".
4. **05 tag**
   - Absolute at left 768, top 500, 174×110, border-radius 14px.
   - Background rgba(244,221,208,.34) with `backdrop-filter: blur(9px) saturate(1.15)`, plus the -webkit- prefix. The live honey shows through it blurred.
   - Inset 1px highlight rgba(255,240,230,.35) and a soft shadow, 0 10px 30px rgba(153,37,17,.08).
   - Content "05", centred with flex: Russo One 76px, letter-spacing .02em, colour rgba(255,236,224,.62).

**Portrait overrides:**
- Words at 132px.
- NEC at left 338, top 150.
- TAR at left 806, top 505.
- Tag at left 668, top 468.

## 6. UI layer (absolute, inset 0, over everything; desktop values in u)

The UI wrapper has pointer-events none, and its children have pointer-events auto.

### Logo (link to "/", aria-label "Hiveform home")
- Position: left 40, top 43; a flex row, gap 10, items centred.
- Mark: a 34×31 box with a 1.3u solid --ink border, holding a centred "H" in Michroma 17u, line-height 1.
- Wordmark: "HIVEFORM", Michroma 15.5u, letter-spacing .02em, text-stroke 0.5u.

### Title
- Position: centred (left 50%, translateX(-50%)), top 29, text-align centre.
- h1: "GOLDEN" and "HOUR" on two lines with a `<br>`, Russo One 28u, line-height .9, letter-spacing .015em.
- Date: "FEB 27", 11.5u, letter-spacing .32em, padding-left .32em (keeps it optically centred), margin-top 14.
- Star: a filled five-point star SVG (viewBox 0 0 24 24) in #3E1A0E, 21×21, centred, margin-top 12.

### Social
- Position: right 40, top 39, size 155×39, a flex row with space-around and side padding 12.
- Corner brackets: drawn by `::before` with eight linear-gradient strips in --ink, one horizontal and one vertical per corner, each 7u long and 1.3u thick, no-repeat.
- Three 22u icons, filled --ink: X/Twitter bird, YouTube play badge, Instagram camera. Each is a link to "#" with an aria-label.

### Section menu (a `<ul>`)
- Position: left 40, top 130.
- Items, top to bottom:
  1. THE HIVE
  2. STORY
  3. NECTAR (active)
  4. BOTANICS
  5. PROCESS
  6. SHOP
  7. CONTACT
- Inactive items: Share Tech Mono 11.5u, letter-spacing .2em, line-height 27.8u, colour --ink-soft.
- NECTAR:
  - Michroma 11u, colour --ink, letter-spacing .08em, text-stroke 0.4u.
  - It ends in a right-pointing triangle 14u after the text, drawn with `::after` borders: 6u left, 4.5u top and bottom.

### Left rail
- Position: left 40, vertically centred at `max(50% + 8u, 425u)` (translateY(-50%)). The max keeps it below the menu on short screens.
- Column, gap 14, 11u text, letter-spacing .1em, top to bottom:
  1. "001"
  2. an 11×1.3 dash in --ink, indented 5
  3. a 20×18 square in #A98470 at 0.85 opacity
  4. another dash
  5. "006"

### Right rail
- Position: right 40, at the same vertical centre.
- Column, top to bottom: a dash, "EN" (Michroma 11u, letter-spacing .06em, stroke 0.3u), a dash.

### Bio card
- Position: left 1071, top 142; a flex row, gap 27.
- **Portrait**
  - A 99×134 div: role="img", aria-label "Portrait of M. Orlov in a beekeeper's hood".
  - Background: the mockup sheet URL, no-repeat, as a crop of the sheet's region x 1523–1664, y 215–417.
  - background-size: `calc(99u·2048/141) calc(134u·1360/202)`
  - background-position: `calc(-1523·99/141 u) calc(-215·134/202 u)`
- **Text column**
  - Name tag "M. ORLOV": inline-block, background #4A1D0F, colour #F6E2D6, Michroma 14u, letter-spacing .06em, padding 4u by 8u, stroke 0.4u in #F6E2D6.
  - Role "BEEKEEPER-SCIENTIST": 11u, letter-spacing .2em, colour rgba(62,26,14,.45), margin 12u top and 17u bottom.
  - Ten body lines, each its own block span: 11px minimum (10.4u), line-height 17px minimum (16.9u), letter-spacing .14em:
    1. TENDS FORTY WILD HIVES
    2. ON THE SUNLIT HILLSIDE.
    3. STUDIES HOW BLOSSOMS
    4. BECOME LIQUID SUNLIGHT.
    5. LEAVES THE HIVE ITS OWN
    6. HONEY FOR THE COLD.
    7. GRADES EVERY JAR BY HAND,
    8. FOR CLARITY AND AROMA.
    9. KEEPS THE NECTAR ARCHIVE.
    10. LISTENS FOR BEES.

### Scroll cue (link "#", aria-label "Scroll down")
- Position: left 45, bottom 58; a flex row, gap 17.
- A 14×16 down-arrow SVG: a vertical line plus a chevron, stroke #3E1A0E, width 1.6, no fill.
- Text "SCROLL DOWN": 12.5u, letter-spacing .24em.

### WATCH card (link "#", aria-label "Watch the film")
- Position: right 0, bottom 0, size 330×153, a flex row, top-left radius 22u, overflow hidden. It bleeds off the corner.
- **Strip**
  - 60u wide, background #3E1A0E, colour #F4DDD0, contents centred.
  - Text "WATCH": writing-mode vertical-rl rotated 180° (reads bottom to top), 12u, letter-spacing .22em.
  - A small play triangle before the text, gap 8u.
- **Thumbnail**
  - Fills the rest of the card.
  - Background: the mockup sheet, crop x 1664–2048, y 1129–1360 (a honey pour).
  - background-size `calc(270u·2048/384) calc(153u·1360/231)`, positioned 100% 100%.

## 7. The honey: green key, loop and speed

### Keying (WebGL 1)
- Context options: premultipliedAlpha true, alpha true, antialias false.
- Geometry: one full-screen triangle strip, with uv = (x·.5+.5, .5−y·.5).
- Two textures (A and B), CLAMP_TO_EDGE wrap and LINEAR filtering.
- Uniforms:
  - w: the crossfade weight
  - cr: the vertical crop (offset, scale). It is (0, 1) for video and (208/1360, 1152/1360) for the 3:2 still.

The fragment shader works like this:
1. **Sample:** at t = (uv.x, cr.x + uv.y·cr.y), mix A and B by w to get colour c.
2. **Green key:** mx = max(c.r, c.b), then G = 1 − smoothstep(.07, .24, c.g − mx). Chrome decodes the MAGI green as roughly (0,154,73), which is why the thresholds are this low.
3. **Fog guard:** the green carries drifting grey-teal fog, so outside the honey core and the pedestal only two kinds of pixel survive:
   - red-dominant (honey drops): R = smoothstep(.03, .10, c.r − max(c.g, c.b))
   - dark (the wires): D = 1 − smoothstep(.18, .30, luma), where luma = dot(c, (.3, .59, .11))
4. **Core zone:** an ellipse in uv space, centred at (.4979, .4907) with radii (.1563, .2222): core = 1 − smoothstep(.96, 1.04, distance).
5. **Pedestal zone:** a box from uv.x .355–.648 and uv.y ≥ .79, with soft edges: smoothstep(.355,.362,x) · (1 − smoothstep(.641,.648,x)) · smoothstep(.79,.80,y).
6. **Alpha:** z = max(core, ped), then alpha = mix(G·max(R, D), G, z).
7. **Edge fade:** multiply alpha by smoothstep(0, .012) at the left, right and top frame edges. There's no fade at the bottom, because the pedestal is cut there on purpose.
8. **Despill:** c.g = min(c.g, mx + .02).
9. **Output:** premultiplied, gl_FragColor = vec4(c·a, a).

### Seamless loop (two `<video>` elements on the same URL)
The clip starts and ends on the same still. Measured against frame 0, frame 122 is the closest match (mean grey difference 1.82 on 480×270). The clip moves at full speed until frame 122 and holds after it.

- Loop end E = 4.88 s of media time, crossfade X = 0.2 s.
- The active video plays from 0.
- At currentTime ≥ E, or when it ends, the idle twin seeks to 0 and starts playing.
- The weight is w = clamp(twin.currentTime / X, 0, 1). The shader uploads the active video to A and the twin to B.
- When the twin passes X, the old video pauses and rewinds to 0, and the two swap roles.
- Every animation frame: tick the loop, upload the frames and draw. Only upload B when w > 0 and the twin has readyState ≥ 2; otherwise upload A to both.

### Speed
- Both videos play at **playbackRate 0.5**. Re-apply it on loadedmetadata and before every play().
- One pass is 4.88 s of media, which is 9.76 s on screen, for a slow, heavy honey churn.
- What moves (all of it is in the video):
  - the honey surface folds and bulges
  - the wires writhe in wide arcs
  - the two droplets bob
  - the pedestal and the camera stay fixed

### Fallbacks
- Until the first video frame draws, the still is drawn through the same keyer.
- With `prefers-reduced-motion: reduce`, the videos never start and only the keyed still is shown.
- A `#rec` URL hash leaves the loop stopped. A frame recorder then drives it through `seekPhase(p)`, where p is media seconds, and calls draw.

## 8. Load reveal (once, no other UI motion)

When `document.fonts.ready` resolves (or after 1.2 s, whichever comes first), add the class `ready` to body on the next animation frame.

**UI elements (.rv):**
- Start state: opacity 0 and translateY(10px). The title keeps its translateX(-50%), and the rails keep their translateY(-50%).
- Transitions: opacity 0.9 s and transform 1 s, both cubic-bezier(.22,.61,.36,1), each with its own delay.

**Stage elements (.wd):** opacity only, 1.1 s, same easing.

| Element | Delay |
|---|---|
| Logo | 0.10 s |
| NEC | 0.15 s |
| Title | 0.20 s |
| Social | 0.25 s |
| TAR | 0.30 s |
| Menu items | 0.30, 0.36, 0.42, 0.48, 0.54, 0.60, 0.66 s |
| Portrait | 0.35 s |
| Name tag | 0.40 s |
| Role | 0.46 s |
| Bio lines | 0.50 s to 0.86 s, +0.04 s each |
| Both rails | 0.50 s |
| 05 tag | 0.55 s |
| WATCH card | 0.60 s |
| Scroll cue | 0.70 s |

Under reduced motion, the transitions are removed.

## 9. Tablet and phone

**≤1024 px wide:**
- `--u = 100vw/1100`.
- The bio card anchors to right 40 instead of left 1071.
- The ten bio lines are hidden; the role line loses its bottom margin.

**≤640 px wide:**
- `--u = 100vw/560`.
- Menu, rails and portrait are hidden.
- Logo at left 24, top 26.
- Social at right 24, top 22, 130 wide.
- Bio (name tag and role only) at left 24, top 96.
- Title shown at top 250.
- Scroll cue reduced to its arrow (text size 0, arrow 18×20) at left 24, bottom 40.
- WATCH card 190×96, with its strip 44 wide.

**Portrait (any width):** see the stage overrides in section 5. Checked at 1440×900, 768×1024 and 390×844:
- every text is at least 11 px
- touch targets are at least 24 px
- no UI blocks overlap
- the giant words stay fully on screen
- there is no horizontal scroll

## 10. Acceptance checklist

- The honey churns slowly and continuously, the wires writhe and the droplets bob. There's no visible seam at the 9.76 s loop.
- No green fringe and no grey fog anywhere on the peach. The pedestal is cut cleanly by the bottom edge.
- NEC and TAR read clearly behind the honey. The 05 tag blurs the moving honey behind it.
- All UI is static after the one-time staggered fade-in. No hover, scroll or click effects. The native cursor is always visible.
- The fonts match: Russo One for the display text, Michroma for the logo, active item, name tag and EN, Share Tech Mono for everything else.
````
