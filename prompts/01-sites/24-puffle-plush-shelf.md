# Puffle — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Puffle |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | E-commerce, Stores & Fashion / E-commerce |
| **URL Original** | https://motionsites.ai/design/plush-shelf |
| **Slug** | `/design/plush-shelf` |
| **Longitud del Prompt** | 20,729 caracteres |

## Descripción

Free AI website template. A dark, dreamy plush toy shop with five soft animals like a bunny and a teddy bear glowing in lit wall nooks, called "The night…

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# PUFFLE · Plush Atelier: recreation prompt

Build a single full-screen, non-scrolling hero for a fictional plush-toy shop called PUFFLE. The scene is a dark stone wall with five lit, wood-framed niches in a row, each holding one plush animal, above a glossy black floor that reflects them. A visitor hovers a niche to see its name. Clicking a niche makes the camera dolly into it: the other niches blur and fall dark, the chosen niche fills the right side of the screen, and a product panel staggers in on the left. Arrows move the camera to the neighbouring niche, "Back to shelf" dollies back out, and "Add to bag" flies the plushie into the bag counter in the top pill. On phones the five niches stack as two over three on one stone wall. Everything below is required. Rebuild it exactly, one HTML file with inline CSS and plain JavaScript, no frameworks.

## 1. Media

| Asset | Exact URL | Use |
|---|---|---|
| Shelf plate (3504×2336, 3:2) | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261212_185510_d09bc7e5-d285-4112-83dc-a3fbd05602c3.png&w=3504&q=85 | The whole scene, desktop and phone. Load it with crossOrigin "anonymous" (the host sends Access-Control-Allow-Origin: *). |
| Original Higgsfield result | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261212_185510_d09bc7e5-d285-4112-83dc-a3fbd05602c3.png | The source the proxy URL above wraps (URL-encoded in its url= parameter). |
| Eye patch | A 48×48 PNG embedded as a base64 data URI (about 5.7 KB). It is the bunny's right eye, cropped from plate pixels x 444–492, y 1046–1094, flipped horizontally, darkened to 72% in the centre (RGB × 0.72, 0.72, 0.70 inside radius 9 px, ramping linearly to × 1.0 at radius 19 px), with a circular alpha that is fully opaque inside radius 14 px and fades to 0 at radius 22 px. | Painted over the plate at plate pixel (331, 1044), size 48×48, so the bunny gets a matching left eye. |

There are no other images or videos. Never re-host or locally crop the plate; all crops are done with CSS background positioning or canvas at runtime.

### What the plate shows

The plate is 1440×960 in "frame units". Five portrait niches sit on one row. Their exact rects in frame units, as [left, top, right, bottom], are:

| # | Plushie | Rect |
|---|---|---|
| 1 | Cloud Bunny: cream lop-eared bunny | [61, 155, 262, 582] |
| 2 | Mochi Seal: round peach seal pup | [347, 155, 553, 582] |
| 3 | Puff Axolotl: caramel axolotl with blush-pink gills | [625, 155, 818, 582] |
| 4 | Honey Bear: honey bear with a satin bow | [895, 155, 1095, 582] |
| 5 | Wool Sheep: curly cream bouclé sheep | [1182, 155, 1383, 582] |

Each niche has a warm spotlight at the top centre, a textured stone back wall and warm wood side walls. The plate's floor (from about y 660 down) is glossy black and reflects the niches. The plain stone band from y 0 to about 135 is used to build the phone wall.

### Runtime image processing (on load)

1. Load the plate (crossOrigin anonymous) and the eye patch in parallel.
2. Create a canvas at the plate's natural size (k = naturalWidth / 3504). Draw the plate, then draw the eye patch at (331k, 1044k) with size 48k × 48k. Export it with toBlob as image/webp, quality 0.9, and turn it into an object URL. This is the patched plate used everywhere.
3. Build the phone stone texture on a second canvas, bw = round(W / 2) wide and bh × 8 tall, where bh = round(165k). Draw the plate's top band (source rect 0, 0, W, 330k) eight times stacked downwards, scaled to bw × bh. Every odd band is mirrored vertically (translate to (0, (i+1)·bh), scale(1, −1), draw at 0, 0) so the seams match. Export it as webp 0.9 and use it as an object URL.
4. Apply: set both desktop plate imgs' src, re-apply every CSS background crop with the new URL, set the phone wall's background-image to the stone URL, then add class "ready" to body.
5. If anything fails, fall back to the raw proxy URL for the plate, leave no stone image (dark colour only) and still add "ready".

Both the desktop stage (.box) and the phone stage (.mbox) start at opacity 0 and fade to 1 over 0.6 s ease once body has .ready.

## 2. Fonts

| Family | Use | Weights and styles | Source |
|---|---|---|---|
| Newsreader | Wordmark, hints, eyebrows, headline, niche labels, product name, price | 300–500 variable, roman and italic, optical sizing auto | Google Fonts: https://fonts.google.com/specimen/Newsreader (latin woff2 subsets, font-display swap) |
| DM Sans | Pill, subline, descriptions, panel rows, buttons, small caps labels | 400–500 | Google Fonts: https://fonts.google.com/specimen/DM+Sans |

Fallbacks are Georgia, serif and system-ui, sans-serif. Preload the Newsreader roman woff2. The standalone file embeds all three woff2 files as base64 data URIs.

## 3. Head and colour tokens

The head holds a meta charset of utf-8 and a viewport of width=device-width, initial-scale=1, viewport-fit=cover. The favicon is empty (link rel icon href "data:,"), the title is "PUFFLE · Plush Atelier", and there is a preconnect to https://images.higgs.ai with crossorigin.

| Token | Value | Use |
|---|---|---|
| --ink | #f8efe4 | All text and lines |
| --muted | rgba(248,239,228,.62) | Small labels |
| --line | rgba(248,239,228,.16) | Hairlines, arrow circles |
| --bg | #0f0b08 | Page background |
| --peach | #f5d09f | Italic second word of the product name, Add-to-bag underline, hover colour |
| Camera backdrop | #070504 | Fills around the plate while zoomed |
| Phone wall base | #0d0a08 | Under the stone texture |
| Glow | rgba(245,190,140,.55) inset shadow + radial rgba(255,196,160,.22) | Niche hover glow |

html and body are 100% tall with overflow hidden (the page never scrolls), and fonts are antialiased. Buttons are reset (no background, no border, inherit font and colour, cursor pointer). Never hide the cursor.

## 4. Scaling system

- `--u: max(100vw/1440, 100vh/960)` is the frame unit. The plate frame is 1440u × 960u and covers the viewport.
- `--n: min(100vw/1440, 100vh/900)` is the UI unit for fixed chrome, the headline and the panel, so they always fit.
- `--ft` is the frame top: max((100vh − 960u)/2, 110n − 155u). The niche tops therefore never sit higher than 110n from the top, and any vertical overflow crops the floor first rather than the niches.
- The frame is absolute, with left = (100vw − 1440u)/2 and top = var(--ft).
- `--p: min(100vw/390, 100svh/844)` is the phone unit.

## 5. Desktop DOM, in order

1. **.box** (fixed inset 0, overflow hidden) contains **.frame**, which holds:
   - **.camera** (absolute inset 0, transform-origin 0 0, will-change transform). Its ::before is a #070504 layer at inset −150%. It has opacity 0 and fades to 1 over 0.9 s ease while body has .zoomed, so the dark backdrop covers anything outside the plate when zoomed into an edge niche. Inside the camera:
     - **img.base**: the plate at 100% × 100%, will-change filter.
     - **img.focus**: a second copy of the plate, opacity 0, clipped to the chosen niche with clip-path inset (niche rect plus 6 frame units on every side, written as percentages of 1440 and 960). It stays sharp while the base blurs.
     - **.floorfade**: absolute from top 69% to the bottom, a gradient from rgba(15,11,8,0) through rgba(15,11,8,.35) at 40% to rgba(15,11,8,.72).
     - **Five .glow divs**, one per niche rect, positioned in percentages of 1440/960. Each has opacity 0, mix-blend-mode screen, an inset box-shadow of 0 0 34u 4u rgba(245,190,140,.55), and a background radial-gradient(60% 42% at 50% 62%, rgba(255,196,160,.22), transparent 70%).
   - **.ui** (absolute, pointer-events none) holds:
     - Five **button.hit** elements exactly over the niche rects, with aria-label "Cloud Bunny, €46" and so on, and a focus-visible outline of 1px rgba(248,239,228,.5) offset 4px.
     - Five **.label** elements centred under each niche: left at the niche centre x, top 591u, translateX(−50%), opacity 0. Each holds the name in Newsreader 400 at 19.5u, letter-spacing −.005em. Under it, 9u lower, is a row with a 10×9u heart SVG, then "N°0X · €price" in DM Sans 400 at 9.6u with letter-spacing .2em, gap 7u.
2. **.copy** (fixed, centred text, pointer-events none). Its bottom is max(24px, min(75n, 100vh − ft − 640u − 152n − 24px)), so it sits at the bottom yet never overlaps the hover labels. It holds:
   - The eyebrow "Plush Atelier · Collection N°1": Newsreader 400, 13.4n, letter-spacing .2em, uppercase.
   - The h1 "The *night* nursery": Newsreader 400, 70.6n, line-height 1, letter-spacing −.012em, 25n below the eyebrow. "night" is italic.
   - The subline "Five friends, hand-stitched and numbered.": DM Sans 400, 15.6n, 27n below the headline, colour rgba(248,239,228,.92).
   - A phone-only hint "TOUCH A NICHE TO COME CLOSER" (hidden on desktop).
3. **.shade** (fixed inset 0, opacity 0, pointer-events none): a linear-gradient at 90° from rgba(9,6,4,.96) at 0% through .9 at 24% and .25 at 40% to 0 at 52%. It darkens the left side for the panel.
4. **a.brand** (fixed, left 39n, top 31n, z 5, href "./", aria-label "Puffle home"):
   - "PUFFLE": Newsreader 400, 22.2n, letter-spacing .34em.
   - Under it, 6n lower, "PLUSH ATELIER": Newsreader 400, 9.1n, letter-spacing .31em.
5. **p.hint** "SELECT A NICHE TO ENTER": fixed left 39n, top 94n, Newsreader 400 at 8.4n, letter-spacing .3em.
6. **nav.pill** (aria-label "Shop"): fixed, centred (left 50%, translateX(−50%)), top 27n, height 42n, padding 0 10n 0 22n.
   - Box: 1px border rgba(248,239,228,.2), radius 999px, background rgba(20,15,11,.42), backdrop blur 6px, DM Sans 400 at 13n.
   - Contents: "Collection", a "·" with 14n margin each side at 70% opacity, "Bag", then the count bubble.
   - Count bubble: 22n circle, background --ink, text #1b130d, DM Sans 500 at 10.5n, starting at "0", 12n left margin.
7. **section.panel** (aria-live polite): fixed left 56n, top 50%, translateY(−46%), width 330n, z 4, hidden until it has class .on. It has four **.g** groups, each starting at opacity 0:
   1. The eyebrow "N°0X · Hand-stitched plush": DM Sans 400, 9.6n, letter-spacing .22em, uppercase, muted.
   2. The name, then the description:
      - Name: first word roman, second word italic in --peach. Newsreader 400, 48n, letter-spacing −.015em, 18n below the eyebrow.
      - Description: DM Sans 400, 12.5n, line-height 1.55, rgba(248,239,228,.8), 16n below the name, max-width 300n.
   3. Three rows (Fur, Size, Filling), 26n below the description:
      - Rows: hairline top and bottom borders, padding 11n 0, DM Sans 11.5n.
      - Key column: 74n wide, 9n uppercase, letter-spacing .16em, muted.
   4. The price block, add button and footer:
      - Price row, 24n below: the price in Newsreader 26n, then "SIZE · ONE SIZE" in DM Sans 9.5n, letter-spacing .2em, muted, 12n gap.
      - "Add to bag" button, 18n below: DM Sans 500, 10n, letter-spacing .22em, uppercase, 1px --peach underline 5n below the text.
      - Footer, 42n below, space-between, 9.6n uppercase with letter-spacing .2em. On the left, "Back to shelf" with a left-arrow SVG (10n, stroke 1.4). On the right, the prev button, the count "0X / 05" (muted, min-width 46n) and the next button. Prev and next are 26n circles with a hairline border and chevron SVGs. Hover colour is --peach.

### Product data

| # | Name | Price | Size | Fur | Filling | Description |
|---|---|---|---|---|---|---|
| 1 | Cloud *Bunny* | €46 | 32 cm | Oat faux fur | Recycled cloud fibre | Long floppy ears and a sleepy face, stitched for bedtime hugs and slow mornings. |
| 2 | Mochi *Seal* | €42 | 24 cm | Peach faux fur | Recycled cloud fibre | A round little seal pup in peach fur, soft as warm mochi and just as squishy. |
| 3 | Puff *Axolotl* | €44 | 26 cm | Caramel faux fur | Recycled cloud fibre | Frilly blush gills and a forever smile, the calmest friend on the shelf. |
| 4 | Honey *Bear* | €48 | 30 cm | Honey faux fur | Recycled cloud fibre | A classic bear with a satin bow, hand-finished paws and a very good listener. |
| 5 | Wool *Sheep* | €45 | 25 cm | Curly cream bouclé | Recycled cloud fibre | Curly cream bouclé and a tiny button nose, counting stars so you do not have to. |

The price-row text is the size followed by " · one size" (uppercase via CSS).

## 6. Phone and tablet layout (max-width 820px, or aspect ratio at most 4/5)

The desktop .box is hidden and **.mbox** (fixed inset 0, overflow hidden) is shown instead. It contains **.mcam** (absolute inset 0, transform-origin 0 0), which holds:

- **.mwall**: absolute at inset −30% −40%. Background #0d0a08 plus the runtime stone texture, positioned 50% 0, sized auto 34%, repeating, with filter brightness(.8). Its ::after darkens from 63% down: rgba(9,7,5,.2) fading to #090705 at 55% of that area.
- **Five button.tile** elements. Each shows a CSS background crop of the patched plate around its niche, with the niche rect grown by 22 frame units on every side:
  - background-size: (1440/w × 100%) (960/h × 100%)
  - background-position: (x0/(1440−w) × 100%) (y0/(960−h) × 100%)
  - The tile edges are feathered with two intersected linear-gradient masks: horizontal transparent → black at 9% … 91% → transparent, and vertical transparent → black at 6% … 95% → transparent.
  - Each tile holds a .glow at inset 7% 9% 5% with a box-shadow of inset 0 0 18p 2p rgba(245,190,140,.55).
- **Five .mlabel** elements: the name in Newsreader 14p, then "N°0X · €price" in DM Sans 8.4p with letter-spacing .2em, 4p under each tile, opacity 0.
- **Three .refl** elements under the bottom row: the same crops flipped with scaleY(−1), opacity .22, masked with linear-gradient(0deg, rgba(0,0,0,.9), transparent 55%).

Placement is computed in JS. Here p = min(W/390, H/844) and the tile aspect ratio is (427+44)/(201+44).

- **Top row (bunny, seal):** each tile is 128p wide with a 14p gap, centred, top at 96p.
- **Bottom row (axolotl, bear, sheep):** each tile is 104p wide with a 14p gap, centred, 30p below the top row.
- **Reflections:** directly under the bottom row (2p gap).

Recompute on resize.

Phone chrome:

- **Brand:** left 22p, top 26p. "PUFFLE" at 19p, the tag at 7.8p.
- **Hint:** the desktop hint is hidden.
- **Pill:** right 18p, top 22p, height 36p, padding 0 7p 0 15p, text 11.5p. The bubble is 22p, the dot margin is 8p.
- **Headline block:** pinned 30p above the bottom safe area with side padding 20p.
  - Eyebrow at 10p.
  - Headline at 42p, 12p below the eyebrow.
  - Subline at 13.5p, 14p below the headline.
  - Hint "TOUCH A NICHE TO COME CLOSER" in Newsreader 8.6p, letter-spacing .3em, muted, 20p below the subline.
- **Shade:** a vertical gradient, transparent to 52%, rgba(9,6,4,.92) at 64%, .98 at the bottom.
- **Panel:**
  - Box: left 24p, right 24p, bottom 26p plus the safe area, no transform.
  - Eyebrow 9p. Name 36p, 10p below the eyebrow. Description 12.5p, 10p below the name. The Fur/Size/Filling rows are hidden.
  - Price 24p (14p above). Add button 10.5p with padding 8p 0 5p.
  - Footer 18p below, at 9.6p. Arrow circles 34p, Back button min-height 34px.

## 7. Interactions

### Hover (desktop pointer, or focus)

On mouseenter or focus of a niche, its glow fades to opacity .85 and its label to 1. All others fade to 0. Each fade lasts 250 ms ease-out. Hover only works in the shelf state.

### Open (click a niche)

1. State becomes busy, the panel is filled with that product's data, and body gets .zoomed.
2. Labels fade out (300 ms). The chosen glow goes to 1 and the others to 0 (600 ms). The headline block and the hint fade out (300 ms).
3. Desktop: set the focus image's clip to the chosen niche and fade it to 1 (200 ms).
4. The shade fades in over 1400 ms after a 200 ms delay.
5. Dim the rest: the base plate (desktop) or the wall, other tiles and reflections (phone) animate their filter over 1400 ms ease-in-out. The filter goes from brightness(1) blur(0px), to brightness(.7) blur(5px) at 40%, to brightness(.34) blur(1.6px). This creates the streak of blur at peak speed.
6. The camera animates its transform from translate(0,0) scale(1) to the target over **1400 ms, cubic-bezier(.55,0,.22,1)**. Measured from the reference, the peak speed falls around 40% of the move.
7. Wait 100 ms, then stagger the panel in. The 4 groups start 130 ms apart; each fades opacity 0→1 and moves translateY 10px→0 over 420 ms ease-out.
8. State becomes detail.

Camera target math, from the untransformed niche rect r in viewport px and the camera origin (ox, oy):

- **Desktop:** S = min(0.278·W / r.w, 0.9·H / r.h). The niche centre lands at (0.51·W, 0.505·H).
- **Phone:** S = min(0.74·W / r.w, 0.5·H / r.h). The niche centre lands at (0.5·W, 0.31·H), so the panel fits below it.
- tx = targetX − ox − (cx − ox)·S and ty = targetY − oy − (cy − oy)·S. The transform is translate(tx px, ty px) scale(S).

### Back (button or Escape)

1. The panel groups fade out over 200 ms, then the panel hides.
2. The shade and glows fade out over 900 ms.
3. The dim layers animate over 1250 ms: from brightness(.34) blur(1.6px), to brightness(.7) blur(4px) at 50%, to clear.
4. The camera returns to identity over **1250 ms, cubic-bezier(.5,0,.3,1)**.
5. Desktop: fade the focus image out (150 ms).
6. Remove .zoomed, then fade the headline block and hint back in (300 ms).

### Prev / next (arrows or the ← → keys)

The index wraps over 5.

1. The panel fades out (200 ms). Desktop: the focus image fades out (200 ms).
2. Glows cross-fade to the next niche (1400 ms). The dim layers pulse from brightness(.34) blur(1.6px), to brightness(.55) blur(5px) at 40%, back to brightness(.34) blur(1.6px), over 1400 ms.
3. The panel is refilled. The camera animates from the current target to the new niche's target over 1400 ms with the same cubic-bezier(.55,0,.22,1).
4. Desktop: re-clip and fade the focus image in (200 ms). The panel then staggers in again.

### Add to bag

The plushie flies into the bag.

1. **Pick the plush area.** Take the plush region inside the niche: x from 6% to 94% of the niche width, y from 50% to 98% of its height. Map it through the current camera transform to screen px, then take the largest centred square of it (side = min(width, height)).
2. **Make the flying ball.** Create a fixed .fly div of that square size, with an inner i element. The i shows a CSS background crop of the patched plate on the square plush region, with a shadow of 0 10px 30px rgba(0,0,0,.45) plus a 1px ring rgba(248,239,228,.18).
3. **Fly it.** The flight lasts 900 ms in total.
   - The outer div moves translateX from the plush x to the bag bubble's centre x over 702 ms (78% of the flight), cubic-bezier(.4,0,.3,1).
   - The inner i animates translateY and scale linearly. It starts at the plush y at scale 1 with an 18% radius. At 40% it is halfway up at scale .5 with a 50% radius. At 72% it reaches a peak just above the bag at scale .22. The peak's centre is max(bag centre y − 18 px, 6 px + 0.11·side), so it never leaves the screen. At 100% it is inside the bag at scale .06 and opacity .85.
4. **Land it.** At 900 ms, remove the ball and add 1 to the counter.
   - The pill squishes (scale 1 → .93 → 1.05 → 1, 420 ms ease-out).
   - The bubble bumps (scale 1 → 1.45 → .92 → 1, 480 ms ease-out).

### Resize

- Crossing the phone breakpoint cancels every animation and resets to the shelf state.
- Within the same layout in detail state, re-measure and snap the camera to the new target.

### Reduced motion

With prefers-reduced-motion: reduce, every duration and delay becomes 0, and CSS transitions and animations are disabled.

## 8. Acceptance checklist

- [ ] At 1440×960 the five niches sit at the rects in the media section. The headline "The night nursery" spans about 534 px, centred, with its baseline near y 818.
- [ ] Hovering a niche fades in its glow and its "Name / ♥ N°0X · €price" label within 0.25 s.
- [ ] A click dollies into the niche in 1.4 s, ease-in heavy. The neighbours blur and fall dark while the chosen niche stays sharp, then the panel staggers in, in four steps.
- [ ] Arrows move the camera niche to niche, and 05 wraps to 01. Esc and Back return to the shelf in 1.25 s and the headline comes back.
- [ ] Add to bag flies a round cut-out of the plushie in an arc into the bag bubble; the count goes up and the pill squishes.
- [ ] The far-right niche zoom shows no plate edge (the dark camera backdrop covers it).
- [ ] At 390×844 and 768×1024 the niches stack 2 over 3 with no horizontal scroll. Tapping zooms in with the panel below, and every control is visible.
- [ ] The bunny has two dark eyes (the runtime eye patch).
- [ ] No local image files; the plate comes only from the images.higgs.ai URL. Fonts are Newsreader and DM Sans.
````
