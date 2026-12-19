# Protein Snap Shop — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Protein Snap Shop |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | Stores & Fashion / E-commerce |
| **URL Original** | https://motionsites.ai/design/protein-snap-shop |
| **Slug** | `/design/protein-snap-shop` |
| **Longitud del Prompt** | 24,127 caracteres |

## Descripción

Free AI website template. A playful protein bar shop where a snapped bar bursts in front of a giant flavour name and you build a box of bars.

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# Nibbo! Protein Snap Shop: full build brief

Build a one-screen protein-bar shop called **Nibbo!**. The hero is a flavour slider: a giant two-line flavour name sits behind a snapped protein bar that bursts apart mid-air, with a row of five foil packs to pick from. Behind the hero sits a full shop drawer with a box builder, box sizes, swaps, delivery, a folding gift note, a review step and a "preview complete" screen. It is a local preview: nothing is charged or sent.

Deliver a single `index.html` (inline CSS and JS, no frameworks), language `en-GB`, money in pence formatted as `£0.00`.

---

## 1. Assets (use these exact URLs)

All images are transparent WebP, served through `images.higgs.ai`.

**Product bursts.** Each is square, shown at 1400 px. One per flavour, in flavour order:

0. Strawberry Cocoa: `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261213_152057_d873c6c0-3b67-489b-841c-9c889f0cfb91.png&w=1400&q=85`
1. Toasted Almond: `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261213_152218_b38d3ab7-7a66-49e6-a39b-1b8f3e3576ac.png&w=1400&q=85`
2. Blueberry Oat: `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261213_152220_3a7d4a0b-943e-48dc-8494-1dcbef33688e.png&w=1400&q=85`
3. Honey Vanilla: `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261213_152222_9193f8ad-c6e4-4ba0-9edd-40396148bdfd.png&w=1400&q=85`
4. Cookie Dough: `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261213_152224_b85ee631-9a6f-447e-b93a-42fee6e8cd77.png&w=1400&q=85`

Each burst shows the same composition: a coated bar snapped into two pieces on a diagonal (top-right piece and bottom-left piece), a sauce splash stretching between the broken ends, two garnish items (top-left and bottom-right), and small pieces flying.

**Pack sheet.** One 16:9 transparent image (source 3840×2160, shown at 1600 px) with the five foil flow-wrap packs standing straight in a row, in flavour order. Each is labelled NIBBO / flavour name / 20G PROTEIN.
`https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261213_152100_5e900094-34c0-4c7e-9c0e-f1f97da7fdde.png&w=1600&q=85`

Every pack on the page is a `<span class="foil fN">` that crops this one sheet with CSS:

- `aspect-ratio: 720/1790; background: url(sheet) no-repeat; background-size: 533.33% auto` (3840 / 720).
- `background-position-y: 50.27%`.
- `background-position-x` per pack: f0 `2.388%`, f1 `26.346%`, f2 `50.112%`, f3 `73.814%`, f4 `97.708%`.
- These come from 720 px crop windows centred on each pack: x = 74.5, 822, 1563.5, 2303, 3048.5; y = 186.

**Fonts**

- **Anton 400** (flavour names, drawer titles, code-drawn lettering): https://fonts.googleapis.com/css2?family=Anton
- **Titan One 400** (the "Nibbo!" wordmark): https://fonts.googleapis.com/css2?family=Titan+One
- **Caveat 500** (handwritten gift message and signature): https://fonts.googleapis.com/css2?family=Caveat:wght@500
- **UI text** uses the system stack `-apple-system, BlinkMacSystemFont, "Helvetica Neue", Helvetica, Arial, sans-serif`.
- Use `font-display: block` for Anton and Titan One, so a fallback name never flashes.

**Drawn in code (no image files)**

- **Logo:** the text "Nibbo!" in Titan One, rotated −8° and skewed −10°.
- **"Best seller" seal:** an SVG 18-point star (outer radius 68, inner 56, in a 140×140 viewBox), filled `#d55575`. It holds "BEST" and "SELLER" in Anton 31 px `#3a1e1e`, centred at y 66 and 96, with a smile stroke under them (`M44 106q26-8 52 0`, width 3.4).
- **Favicon:** the same seal as a data URI.
- **Icons:** SVG `<symbol>`s with a 24×24 viewBox and stroke `currentColor` 2 px, round caps:
  - box: an isometric cube
  - menu: two lines
  - arrow
  - close: an X
  - plus and minus
  - burst: an 8-arm asterisk at stroke 4
  - check
  - undo: a hooked arrow
  - note: a folded card with a heart
  - wave: a 72×9 squiggle drawn under the active nav item
- **Gift-note covers:** three SVGs at 360×462.
  - "For you!": a `#f4b6c2` ground with 22 `#ea9cb0` rays from (180, 250). A `#d55575` disc of radius 96 holds a rounded pale bar shape. "FOR YOU!" in Anton 84 sits at the top with a wavy underline, and "A LITTLE SNACK, A LOT OF LOVE" in Anton 22 at the bottom.
  - "Happy birthday": a `#d9b8e8` ground with eight small rounded confetti dashes. "HAPPY / BIRTHDAY" in Anton 74. A candle with a flame stands on a raspberry bar shape, with "MAKE A WISH, TAKE A BITE" at the bottom.
  - "Thank you!": a `#f6d38a` ground with seven wavy `#e8b45c` stripes. A dark `#3a1e1e` 18-point star holds "THANK / YOU!" in Anton 44 `#f6d38a`, under "A BIG FAT" (letter-spacing 6) and "CRUNCHY" in Anton 50, with "BAKED WITH THANKS" at the bottom.
- **Paper grain:** an SVG `feTurbulence` noise (baseFrequency .85, 3 octaves) over the whole body, at opacity .045 with multiply blend.

---

## 2. Data

Five flavours: name, two title lines, price, coat, background, description, ingredients, allergens.

| # | Name | Title lines | Price | Coat | Stage colour |
|---|------|-------------|-------|------|--------------|
| 0 | Strawberry Cocoa | Strawberry / Cocoa | £2.95 | Pink yoghurt coat | `#f7bdcb` |
| 1 | Toasted Almond | Toasted / Almond | £2.95 | Milk chocolate coat | `#e8c2a6` |
| 2 | Blueberry Oat | Blueberry / Oat | £2.75 | Blueberry yoghurt coat | `#d9b8e8` |
| 3 | Honey Vanilla | Honey / Vanilla | £2.95 | White chocolate coat | `#f6d38a` |
| 4 | Cookie Dough | Cookie / Dough | £3.25 | Dark cocoa coat | `#b8ccf0`; **sold out**, alternative = Toasted Almond |

Descriptions:

0. "Freeze-dried strawberries folded into a cocoa-nib bar with a pink yoghurt coat. 20g plant protein."
1. "Slow-roasted almonds and a ribbon of almond butter in a crisp cocoa bar, dipped in milk chocolate. 20g protein."
2. "Toasted oats and whole blueberries pressed into a soft-baked bar under a lilac yoghurt coat. 18g protein."
3. "A soft vanilla nougat centre with wildflower honey, dipped in a golden white-chocolate coat. 20g protein."
4. "Chunky cookie dough and dark chocolate chips in a dark cocoa coat, with a swirl of vanilla cream. 20g protein."

Allergens (has / may contain):

0. milk, soya / peanuts, tree nuts
1. almonds, milk, soya / peanuts
2. oats, milk / soya, tree nuts
3. milk, soya, egg / tree nuts, peanuts
4. gluten, milk, soya / tree nuts, peanuts

Each flavour also has a realistic ingredients sentence, an alt text describing its burst, and a bar size of 45 g.

**Box sizes:** 6, 12 or 18.

**Sample recipients** (fictional):

- Tali Pip · The Pantry Loft, 6 Crumble Lane, Larkfield
- Nico Ash · Studio Nine, 21 Oatmeal Yard, Larkfield
- Uma Bloom · Bramble Cottage, 9 Hazel Grove, Larkfield

**Delivery windows:**

- Morning van, 10 am – 1 pm, £3.50
- Evening courier, 5 – 8 pm, £5.50

**Delivery days:** Tomorrow, then the next two days, each at local noon. The cut-off is 14:00 local: after it, tomorrow's morning van shows "Closed" and the evening courier is chosen automatically.

**Box model.** The box is an array of slots (`null` = empty) with an undo stack of 32 steps.

- `add(id, n)` grows the box to the smallest size that fits.
- `replace(slot, id)`, `remove(id)` and `resize(size, trim)` behave as their names say.
- `mix()` fills empty slots, least-represented flavour first. On a full box it remixes and changes one recipe.
- `empty()` clears the box.
- Undo labels read "Added 2 Strawberry Cocoa", "Packed in a 12-bar box", "Swapped in …", "Removed …", "Switched to 12 bars", "Remixed the box", "Filled with a mix" and "Emptied the box".
- A note of up to 120 characters, a cover (0–2), a stop (0–2), a day and a route complete the state.

---

## 3. Layout: desktop (a 1440×900 design frame)

**The frame.** `--u = min(100vw/1440, 100svh/900)`. The frame is `1440u × 900u`, centred horizontally, and every hero position below is in `u`. The page never scrolls on desktop. Text is `#3a1e1e`. The body background is the current stage colour, plus:

- a soft white radial highlight at 52% 47% (`#ffffff1f` → transparent at 58%)
- a faint diagonal sheen
- the grain layer

**Header** (106u tall, side padding 112u, a three-column grid)

- **Left:** the "Nibbo!" logo, about 62u (Titan One 40–70 px), rotated −8° and skewed −10°. On hover it turns to −12° and scales to 1.04 (.24 s spring).
- **Centre:** the nav "Flavours · Our story · Delivery", 17.5u (14–19 px) bold, 50u gaps. "Flavours" carries the wave squiggle under it. The other two underline on hover.
- **Right:** the "My box" pill: dark `#3a1e1e`, cream `#fff8f3` text, 57u tall, with the box icon and a count bubble. The bubble is the stage colour with ink digits and also fades over .48 s.

**Eyebrow** (top 114u, centred): the burst icon, "PROTEIN BAR", a 2.86 em rule, then "01 / 05". It is 13.5u, weight 800, tracking .16 em, uppercase.

**Flavour name** (an Anton `<h1>`, uppercase, 200u, line-height 1, letter-spacing −.022 em, `#3a1e1e`)

- **Line one:** left 102u, top 231u.
- **Line two:** right-aligned 122u from the right edge, top 420u.
- The two lines are staggered diagonally, and the bar sits in front of both.

**"Best seller" seal:** left 1204u, top 138u, width 130u, rotated 9°. It shows only on flavour 0.

**Product burst:** a square 572u wide, centred at x = `--centre` and y = 404u.

- Its `left` transitions over .54 s `cubic-bezier(.2,.75,.24,1)`.
- `--centre` per flavour: 753, 769, 741, 769, 761 (u).
- A soft pink multiply shadow ellipse sits under it (bottom −11%, 70% wide).
- Only the current burst is visible. The others are preloaded with `visibility:hidden`.

**Buy block** (left 117u, top 614u, 420u wide)

- **Description:** 16.5u, weight 450, line-height 1.5, max-width 385u.
- **"Ingredients & allergens +" link:** underlined. The plus rotates 90° on hover.
- **Order tools** (30u below, 56u tall, 420u wide, 19u type, 18u gap):
  - A pill stepper (−, count, +; 33% wide, 2 px ink border). The icon scales to 1.27 on hover, and − is disabled at 1.
  - A dark pill reading "Add to box | £2.95", with a 1.5 px translucent divider before the price.
- **Sold-out flavour:** the tools become "✱ Sold out" plus a dark pill "Try Toasted Almond →".
- **Box can't take more:** they become a dark pill "Full box · Swap a bar →".
- **The add would grow the box:** a small note under the tools reads "This moves your mix to a 12-bar box."

**Pack lineup** (right 86u, top 630u, `--packet` = 150u, height 225u)

- From left to right: a round previous arrow (3.03 em circle, 2 px ink border), the five packs, a round next arrow.
- Each pick is `.6 × packet` wide, and the gap is `.12 × packet`.
- Each pack image is `.9 × packet` tall with a resting lean of −11°, −6°, 3°, 7°, 12°.
- **Active pack:** `translateY(-9.5%) scale(1.2)`, with a 3 px ink curved underline below it (`border-top` on a 53%-wide ellipse rotated −4°).
- **Hover** (fine pointers only): the lean goes to 0 and the pack moves to `translateY(-12%) scale(1.15)` over .34 s `cubic-bezier(.2,.86,.31,1.09)`.
- **Tooltip:** a dark pill with the flavour name (plus " · Sold out" where it applies), 13 px bold, 13 px above the pack. It fades in after a .18 s delay. It is offset 70% on the first pack and 20% on the last.
- A small dark count badge appears on any pack that is in the box.
- Arrows invert to dark fill with cream icons on hover. Every pill and round button presses to scale .956.

---

## 4. Hero interactions (exact timings)

The shared easing is `ease = cubic-bezier(.19,.75,.22,1)`. Use WAAPI `element.animate` everywhere.

**Switching flavour**

- **Triggers:** the arrows (with wrap-around), clicking a pack, the ← and → keys (when no field is focused and the drawer is closed), and a swipe on the stage. A swipe counts when |dx| > max(45, 1.65·|dy|), measured between pointerdown and pointerup.
- **On switch to a new flavour, with dir = +1 (forward) or −1 (back):**
  1. The body `--bg` changes to the new stage colour. `background-color` transitions over .48 s ease, and `meta[name=theme-color]` updates.
  2. `body[data-flavour]` updates. That moves the burst's `--centre` (.54 s) and shows or hides the seal.
  3. The burst animates from `translateX(dir·9%) rotate(dir·10deg) scale(.88)` to `none` over 495 ms with `ease`. Cancel the previous burst animation first.
  3b. **Floating pieces fly out from behind the bar.** Each burst image is split in the browser into the bar (with its splash) and its loose pieces: read the image into a canvas (`crossorigin="anonymous"`), label the connected opaque regions (alpha ≥ 40, 4-neighbour), keep the largest as the bar and every other region over 0.0015% of the image as a piece, and give the soft edge pixels to the piece they touch (3 passes). Draw the bar on one canvas and each piece on its own small canvas, positioned in % of the image, in a layer **under** the bar canvas. Hide the original `<img>` (keep it for its alt text). Split the shown flavour at load and the others one by one from 1.3 s, so the opening never stutters; a flavour switched to before its turn is split on the spot.
     - On every switch to a new flavour (and once at load), each piece animates from `translate(towards the bar centre ×.92) scale(.3) rotate(±24–54°)`, opacity 0 (1 by 16%), to `none` over 820 ms with `cubic-bezier(.17,.89,.32,1.2)` (a soft overshoot), delayed 70 ms + up to 190 ms by its distance from the bar + (k mod 5)·12 ms, `fill: backwards`. So the pieces pop out from behind the bar while it slides in.
     - At rest, each piece floats on its own: individual `translate` (±2.7% x, 4–8% up of its own size) and `rotate` (±3.3°), 2.4–4.1 s, alternate, ease-in-out, with a negative start delay so they never move together. Only the shown flavour's pieces float.
  4. The name holder animates from `opacity 0, translateY(10%) rotate(2deg)` to `none` over 353 ms.
  5. The description animates from `opacity .18, translateY(7px)` to `none` over 382 ms.
  6. The eyebrow burst icon's CSS `rotate` grows by dir·90° on every switch, transitioning over .56 s with the spring curve.
  7. The index changes to "0N / 05". The packs' `aria-pressed` updates and the order tools re-render.
- **Scroll stepping** (mouse wheel or trackpad, on the whole page while the drawer is closed): wheel down = next flavour, wheel up = previous, wrapping like the arrows. The arrows, packs and keys keep working alongside it.
  - Normalise `deltaMode` (lines ×33, pages ×innerHeight) and use the larger of deltaY and deltaX.
  - **Never wait for wheel silence.** A gap over 180 ms starts a new run and arms. A falling delta (below 97% of the last one, an inertia tail) re-arms.
  - **Impulse:** armed, and either the first event of the run or a delta above 1.35 × the average of the last four + 2. It requests one step, then disarms.
  - **Sustained:** at least two earlier events, a delta ≥ .98 × average and ≥ 8, and 1.1 s since the last step. It requests a step, so continuous scrolling switches once every 1.1 s.
  - Steps stay at least 1.1 s apart. A request inside that window is queued one deep and played when the window ends, never dropped.
  - The wheel is left to the page only when the stacked layout overflows the screen by more than 60 px. Ctrl+wheel (zoom) is ignored.
  - Expected results:

    | Input | Steps |
    |-------|-------|
    | One notch | 1 |
    | Wheel at 100 every 70 ms for 4.5 s | 5 |
    | One decaying flick | 1 |
    | Two overlapping flicks | 2 |
    | Steady 3 s drag | 3 |
- **Picking the current flavour again:** the burst pulses `scale 1 → 1.033 + rotate 1.5deg → 1` over 420 ms.
- Any open toast closes on a switch.

**Add to box**

1. `box.add(id, qty)`. If it fails, open the My box drawer instead.
2. Reset the quantity to 1 and bump the count bubble `scale 1 → 1.36 → 1` over 385 ms.
3. **If the box is now full:** open the My box drawer, with the newly filled slots animating in.
4. **Otherwise:**
   - **Flying pack:** a fixed 36 px pack image flies from the add button to the My box pill over 635 ms with `cubic-bezier(.35,.26,.28,1)`.
     - `fromX = tools.left + .72·tools.width − 18` and `fromY = tools.top − 28`.
     - `toX = box.right − 45` and `toY = box.top − 11`.
     - Keyframes:
       - start: `translate(fromX, fromY)`, rotate −14°, scale .6, opacity 0
       - at .21: `(fromX+30, fromY−41)`, −8°, scale 1.17, opacity 1
       - at .65: `(.44·fromX+.56·toX, toY+.18·(fromY−toY))`, 18°, opacity .95
       - end: `(toX, toY)`, −18°, scale .36, opacity 0
     - Remove the element when it finishes. It has a drop shadow.
   - **Toast:**
     - It is fixed top-right (top clamp(78 px, 11.5svh, 112 px), right 5%), a cream card with radius 20 px.
     - It holds the pack, then "Added 2 Strawberry Cocoa" over "2 of 6 packed", then an "Undo" text button and a dark "View box" pill.
     - It enters with opacity 0 → 1 and `translate 0 -12px → 0` over 280 ms.
     - It auto-hides after 4.8 s unless hovered or focused. On pointer-leave it hides after 2.1 s. Escape closes it.
   - **Undo from the toast:** it reverts the box and bumps the counter `scale 1.32 → 1` over 280 ms.

---

## 5. The drawer (a modal `<dialog>` on the right)

**Opening and sizing**

- The drawer is `clamp(478px, 42vw, 566px)` wide and full height, with a cream `#fff8f3` background.
- It slides in from `translateX(100%)` over .34 s `cubic-bezier(.2,.75,.24,1)`.
- The backdrop is `rgba(58,18,28,.36)` with a 3 px blur, fading in over .25 s.
- On screens ≤540 px it is full width and lifts in (`translateY(30px)`, opacity .4 → 1).

**Structure**

- **Header:** a back circle (shown when sheets are stacked), the title in Anton (35–45 px), a "0N / 04" checkout progress label, and a close circle.
- **Scrolling pane:** each sheet remembers its scroll position and the control that opened it.
- **Footer:** the main action plus "Local preview · Nothing will be charged or sent".

**Navigation**

- Sheets stack. Moving to a new sheet slides the pane in from `opacity .35, translate 16px` over 213 ms. Going back slides it in from −16 px.
- Escape goes back. A click on the backdrop closes the drawer.

**Sheets**

- **Menu** (phone only): Flavours, Our story, Delivery, My box, as large rows.
- **Flavours:** lead "Real fruit. A crunchy middle. One big snap.", then a row per flavour (pack, name, coat, price, a check on the current one), then "Each bar is 45 g. Mix 6, 12 or 18 in one box." Choosing a row closes the drawer and switches to that flavour.
- **Our story:**
  - A pink `#d55575` card with conic rays. It holds the cream "Nibbo!" wordmark and three fanned packs.
  - "Two flatmates. One oven." with three short paragraphs about Ada and Remy pressing bars by hand on Crumble Lane.
  - A Caveat signature, "Ada & Remy".
  - The CTA is "Meet the flavours".
- **Ingredients** (single flavour): the pack, name, coat and "45 g", the ingredients, and "Contains … May contain …". A sold-out flavour adds a highlight card that links to its alternative.
- **Box ingredients:** an allergen summary across the box, then each recipe with its "n × 45 g".
- **My box:**
  - "How hungry?" with an Undo link.
  - Three size choices (6, 12, 18 bars; "1 each", "2 each", "3 each").
  - **The carton:** a pink box with a tray grid of 6 columns and 1–3 rows. Slots in upper rows overlap, and each pack is tipped by a small angle. Empty slots are dashed with a "+". It has a dark lip reading "✱ KEEP COOL · Nibbo! · PROTEIN BAR ✱".
  - **New packs:** they drop in with the `pack-in` keyframes (.45 s spring, 38 ms stagger):
    - 0%: opacity 0, translateY(−25%), rotate −8°, scale 1.16
    - 86%: opacity 1, translateY(1%), rotate .5°, scale .99
    - 100%: none
  - **Below the carton:** "n of 6 packed" (with Remix when full), then an Ingredients & allergens row, then a stepper per flavour, then "Add a gift note", then "Keep browsing" and "Empty box".
  - The footer shows the subtotal and "Fill with a mix", "Mix in n bars" or "Delivery →".
  - Clicking a slot opens **Pick a bar** or **Swap a bar**.
- **Make room:** shown when adding to a full box. Pick a flavour to replace, or "Grow to 12 & add".
- **Smaller box:** shown when shrinking below the count. It previews the kept bars and lists what comes out.
- **Sold out:** recommends the alternative and can swap it in.
- **Delivery** (step 02/04):
  - "Fresh to the doorstep." with three day choices.
  - A cut-off note, plus an alert when the chosen window has closed.
  - The two windows as radio rows, where a closed window is struck through, and three sample recipients.
  - The footer reads "Delivery £x" with "Gift note →" (checkout), "Save delivery ✓" (from the nav, which closes the drawer and shows a "Delivery preview saved" toast), or "Use tomorrow evening".
- **Gift note** (step 03/04):
  - Three cover pills.
  - **A 3D note:** perspective 1200 px. The paper is 44% wide and rotated 5°. When open it slides to centre and rotates −2°. The front cover is a fold that turns `rotateY(-6deg)` → `rotateY(-173deg)` over .73 s `cubic-bezier(.27,.68,.3,1)`. The inside left page shows two taped packs and the wordmark. The right page shows the message in Caveat with a drawn heart. A closed note opens 15° on hover.
  - Typing opens the note.
  - **Fitting the message:** start at min(24, max(16, width·.147)) px and shrink 1 px at a time until it fits. Below 9 px, switch to compact.
  - "Open note / Fold note".
  - A textarea with a 120-character limit, placeholder "Six bars, six snack breaks. First one to the cupboard gets dibs!", plus a counter, "Clear" and "Undo".
  - Changing the cover folds the note and fades the print in from .25 over 225 ms.
- **Review** (step 04/04): "Checkout preview", then the box with a small carton, the line items, the delivery line, the allergens, delivery details with Edit, and the note recap with Edit. The footer shows the total and "Finish preview ✓".
- **Your preview:**
  - A pink 32-point stamp with a check. It stamps in over .45 s with the spring curve, from scale .45, rotate −30°, opacity 0.
  - "Box preview complete!", the carton, and a white summary card "Packing list for six" with the lines, delivery and "Preview total".
  - Buttons: "Edit preview" and "Done".

**Accessibility**

- Every control is a `<button data-act>`, handled by one delegated click listener.
- There are `aria-live` status regions, `aria-pressed` on choices, and focus is restored when the drawer closes.
- Delivery windows refresh when the tab regains focus or every 30 s.

---

## 6. Tablet and phone (width ≤819 px or a portrait aspect)

**Page flow.** The frame becomes a normal flowing column, `min-height: 100svh`.

**Header:**

- The logo is 34–56 px, with "My box" on the right (40–52 px tall) and a two-line menu button.
- The nav moves into the Menu sheet.

**Name:**

- `--t = min(18.5vw, 9.6svh)`; on 600 px and up in portrait, `min(17vw, 9svh)`.
- Line one sits left at 5%, 28 px below the eyebrow.
- Line two is right-aligned at 5%, one line lower (`.94·t`).

**Stage:**

- The burst is `--pic = min(80vw, 40svh)` wide; on tablets, `min(70vw, 44svh)`.
- It is pulled up by `1.02·t` so it overlaps the second name line.
- The seal moves to the stage's bottom-right, 21vw (max 96 px), rotated 9°, on flavour 0 only.

**Lineup:** `--packet = clamp(62px, 17vw, 104px)`, picks `.56·packet` wide, round arrows 39–52 px.

**Buy block:**

- Centred, `min(90%, 460px)` wide.
- The description is 15–20 px, balanced.
- The stepper and Add pill share the row, 50–59 px tall.

**Checks:** no horizontal scroll at 390×844, and everything fits in one screen.

## 7. Reduced motion

`prefers-reduced-motion: reduce` turns off every WAAPI animation and every CSS transition and keyframe. The floating pieces neither fly in nor float. The flying pack is skipped, and state changes apply instantly.
````
