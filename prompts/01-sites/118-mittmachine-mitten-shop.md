# Mittmachine — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Mittmachine |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | E-commerce, Stores & Fashion / E-commerce |
| **URL Original** | https://motionsites.ai/design/mitten-shop |
| **Slug** | `/design/mitten-shop` |
| **Longitud del Prompt** | 23,866 caracteres |

## Descripción

Free AI website template. A playful, warm shop with an orange vending machine holding five pairs of knitted mittens and a gift box, where you pick your mitten…

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# Mitten Vending Machine Hero — exact recreation brief

Build a single full-screen web page: a glossy tangerine retro vending machine for a fictional mitten shop called "Mitt Machine", standing alone on a flat oat-coloured stage. The visitor turns a chrome knob to slide five hanging pairs of knit mittens along a rail, pulls one of five levers to drop a folded pair into a three-compartment tray, packs the trio under a gift lid with a ribbon bow, and opens a shipping form. Everything below must be matched exactly: assets, positions, fonts, colours, timings and easing. The page has no navbar, no footer, no scroll and no load intro. It opens on the finished machine.

## 1. Assets (all images are generated PNGs, served through the images.higgs.ai WebP proxy)

Use each asset as a CSS background, and crop single items out of a sheet with background-size and background-position. Never slice the sheets into separate files.

| Token | What it is | Source PNG (size) | URL used on the page |
|---|---|---|---|
| plate | The empty machine on the oat stage, straight front view. It has a rounded tangerine enamel body; an empty dark rust-brown display panel top right; a wide glass window with a brushed-steel back wall and one empty horizontal chrome rail; an orange ledge band; a dark tray recess with a pulled-out caramel tray of 3 empty compartments on chrome runners; a drawer front with a cream "MITT MACHINE" enamel plate; two chrome feet. There are no mittens, levers, knob or display text in it. | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261210_103633_9687a8d6-0ab3-4ff5-8989-c58ec3873260.png (3504×2336, opaque) | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261210_103633_9687a8d6-0ab3-4ff5-8989-c58ec3873260.png&w=2800&q=85 |
| hang | Sprite sheet, 4 columns × 2 rows: 8 pairs of chunky knit mittens, each pair hanging from one chrome spring clip | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261210_103645_fb7f9431-e11b-4395-ae32-43058576cf4a.png (3840×2160, transparent) | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261210_103645_fb7f9431-e11b-4395-ae32-43058576cf4a.png&w=2400&q=85 |
| roll | Sprite sheet, 4 × 2: the same 8 designs, each pair folded in half into a short, square bundle (fingertips folded down over the front, cuff at the bottom) | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261210_171719_27494e3c-aec5-41ff-997e-b029eb2fbc07.png (3840×2160, transparent) | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261210_171719_27494e3c-aec5-41ff-997e-b029eb2fbc07.png&w=2000&q=85 |
| parts | Sprite sheet with 3 parts: a vending lever (chrome stem, chrome ball joint at the bottom, glossy cream ball on top), a round ridged chrome knob dial, and a caramel gift box with a tangerine satin ribbon, a big bow on the right and a cream "MITT MACHINE" label on the left | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261210_103707_d1362d91-7ad1-42bf-a45d-d081474ce617.png (3840×2160, transparent) | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261210_103707_d1362d91-7ad1-42bf-a45d-d081474ce617.png&w=2000&q=85 |

Every sprite box below is given in the 3840-wide sheet coordinates as [x0, y0, x1, y1].

| # | Mitten name | Hanging box (hang sheet) | Folded box (roll sheet) | Look |
|---|---|---|---|---|
| 1 | Oat Cable | [80,136,840,1008] | [108,279,863,970] | oat-beige cable knit, brown cuff stripe |
| 2 | Rust Rib | [1040,136,1792,1016] | [1082,278,1802,967] | rust-orange ribbed |
| 3 | Snow Isle | [2008,144,2776,1016] | [2016,274,2753,967] | cream fair-isle, tangerine snowflakes |
| 4 | Tangerine | [2976,144,3744,1016] | [2958,275,3710,966] | tangerine with cream stripes |
| 5 | Cocoa Dot | [80,1128,848,1992] | [123,1175,874,1888] | cocoa brown with cream dots |
| 6 | Cream Heart | [1024,1128,1840,1992] | [1086,1178,1834,1885] | cream with tangerine hearts |
| 7 | Pumpkin Fleck | [2000,1128,2784,1992] | [2012,1180,2758,1889] | pumpkin orange, cream flecks |
| 8 | Fawn Zigzag | [2976,1128,3744,1992] | [2961,1181,3702,1887] | fawn tan with a rust zigzag band |

Parts sheet boxes: lever [224,408,648,1656], knob dial [976,760,1672,1456], gift lid [1920,696,3696,1552].

Sprite rule: to show box [x0,y0,x1,y1] at width w, let s = w / (x1 − x0). Set background-size to (3840·s)px auto and background-position to (−x0·s)px (−y0·s)px, with element width w and height (y1 − y0)·s. The gift lid is the one exception. It is drawn at exactly 592×176, so scale x and y separately: background-size (3840·592/1776)px (2160·176/856)px, position (−1920·592/1776)px (−696·176/856)px. This deliberately flattens the box into a lid seen from the tray's angle.

Preload all four images when the page starts (new Image() for each, keep references, call decode()) so nothing pops in late.

## 2. Fonts

Two Google Fonts families, self-hosted as latin woff2 with font-display: swap:

| Family | Weights | woff2 URL |
|---|---|---|
| Barlow | 500 | https://fonts.gstatic.com/s/barlow/v13/7cHqv4kjgoGqM7E3_-gs51os.woff2 |
| Barlow | 600 | https://fonts.gstatic.com/s/barlow/v13/7cHqv4kjgoGqM7E30-8s51os.woff2 |
| Barlow | 700 | https://fonts.gstatic.com/s/barlow/v13/7cHqv4kjgoGqM7E3t-4s51os.woff2 |
| Barlow Condensed | 600 | https://fonts.gstatic.com/s/barlowcondensed/v13/HTxwL3I-JCGChYJ8VI-L6OO_au7B4873z3bWuQ.woff2 |
| Barlow Condensed | 700 | https://fonts.gstatic.com/s/barlowcondensed/v13/HTxwL3I-JCGChYJ8VI-L6OO_au7B46r2z3bWuQ.woff2 |
| Barlow Condensed | 800 | https://fonts.gstatic.com/s/barlowcondensed/v13/HTxwL3I-JCGChYJ8VI-L6OO_au7B47b1z3bWuQ.woff2 |

(Same as Google Fonts css2 "Barlow:wght@500;600;700" and "Barlow Condensed:wght@600;700;800".) The body font is Barlow; display text and labels are Barlow Condensed.

## 3. Head and colour tokens

- Title "Mitt Machine — Your Mitten Trio". Meta description "Turn the knob, pull a lever and pick three pairs of hand-knit mittens from a glossy tangerine vending machine." Viewport width=device-width, initial-scale 1.
- Tokens: stage #EDE3D1 (page background, matches the plate's edges), machine #E8742A, cream #FFF4E6, tray #E4C4A3, ink #5A2410, panel #4A1D0E (phone control card).
- html and body: full height, stage background, overflow hidden (no scroll at any size). Box-sizing border-box, no margins. Body text colour ink, antialiased.

## 4. Scaling system: one rig in plate pixels

The whole machine lives in one absolutely positioned "rig" div of 1400×933 px, where 1 px = 1 px of the plate image drawn at 1400×933. Every machine part below is positioned in these plate pixels. The rig gets transform-origin 0 0 and transform translate(X,Y) scale(k), recomputed on load and resize. The CSS variable --k holds k, so text can keep a minimum on-screen size with max(Npx, calc(11.5px / var(--k))).

The machine itself spans plate x 220–1182 (962 wide) and y 15–890 (875 tall). Its centre is (701, 452).

- Desktop and tablet (everything except portrait phones): k = min(innerHeight·0.88/875, innerWidth·0.90/962). X = innerWidth/2 − 701k, Y = innerHeight/2 − 452k. At 1440×900, k ≈ 0.905.
- Portrait phone (width ≤ 640 and height > width): the control card sits above the machine (section 9). Let ch be the card's height and gap = 28. k = min((innerWidth − 16)/962, (innerHeight − ch − 28 − 48)/875). The total stack height is ch + 28 + 875k, and it is centred vertically: y0 = max(16, (innerHeight − total)/2). The card's top is y0, and the rig's Y = y0 + ch + 28 − 15k, so the machine's top edge sits 28 px under the card. X is centred as on desktop.

The plate div fills the rig (background plate, size 100% 100%). It has a horizontal mask, linear-gradient(90deg, transparent 0, black 4%, black 96%, transparent 100%), so its left and right edges melt into the stage colour.

## 5. The machine, layer by layer (all in plate px, in stacking order)

1. **Plate** (above).
2. **Window clip**: left 290, top 188, 836×254, border-radius 14, overflow hidden. It holds the rail items.
   - Each item is 158×230 at top 20, positioned only with translateX (see the knob logic).
   - Inside an item:
     - the hanging-mitten sprite, drawn 158 wide (about 181 tall) and centred, with transform-origin 50% 6% (the clip) for the pendulum swing;
     - a name label centred at the bottom (bottom 6): Barlow Condensed 700, size max(15px, 11.5px/k), letter-spacing .01em, colour #3D2A20, no wrap.
   - Slot centres in window-local x are 77 + 170·n (plate x 367, 537, 707, 877, 1047 for slots 0–4).
3. **Glass sheen** over the window, same rectangle, no pointer events: linear-gradient(112deg, white .16 at 0, white .05 at 22%, transparent 23% to 64%, white .08 at 65%, transparent 78%).
4. **Knob arrow**: a cream SVG left arrow (stroke 3.4, round caps) at left 300, top 78, 30×30.
5. **Knob** (button, aria-label "Turn for more mittens"): left 350, top 46, 96×96, round. Inside it, one rotating group (will-change transform) holds:
   - the knob dial sprite at 96×96;
   - a raised chrome grip bar across the dial: left 37, top 7, 22×82, radius 11. Background linear-gradient(90deg, #4A4F56 0, #9AA0A7 14%, #F3F5F7 38%, #FFFFFF 48%, #B5BBC2 66%, #5B6168 100%). Shadows: 0 4px 6px rgba(30,15,8,.55), a 1.5 px ring of rgba(50,54,60,.55), and an inset 0 1px 0 white .85. A 12 px centre stud with a radial-gradient(circle at 35% 35%, white, #B9BEC4 60%, #7D838A) sits at left 5, top 35 inside the bar.
   - The group starts rotated 59° (so the bar reads as "/"). The focus ring is 2 px cream with a 4 px offset.
6. **Caption** "TURN FOR MORE": centred at x 398, top 152. Barlow Condensed 700, max(17px, 11.5px/k), letter-spacing .06em, cream.
7. **Display panel contents**: left 672, top 56, 432×90, cream text, laid over the plate's empty dark panel.
   - Title "YOUR MITTEN TRIO": Barlow Condensed 800, 34px, line-height 1, letter-spacing .015em, uppercase.
   - Subline "Pull a lever. Pick your trio.": Barlow 600, 15px, margin-top 6, opacity .95.
   - A row (flex, gap 14, margin-top 10) with:
     - a size select (options Kids S, Kids M (selected), Kids L, Adult S, Adult M). It is 118×28, transparent, with a 1.5 px border of cream at .75 and radius 5, Barlow 600 15px, padding 0 26 0 8, and a cream chevron SVG at right 8 px.
     - a counter "0 / 3 pairs" (Barlow Condensed 600, 15px, letter-spacing .02em) followed by the price "£0" (Barlow Condensed 800, 24px), baseline aligned, gap 8.
   - Reset button (aria-label and title "Reset trio"): absolute at right 124, top 49, 30×30 circle, 1.5 px cream .75 border, transparent background, a cream 16 px circular-arrow icon (an arc with an arrowhead at the top-left). On hover the background is cream at .12; when disabled, opacity .35. It is disabled whenever the tray is empty and nothing is packed.
   - Main button "Pack My Trio": absolute right 0, top 46, height 36, padding 0 16, radius 8, cream background, ink text, Barlow Condensed 700 16px, letter-spacing .01em, box-shadow 0 2px 0 rgba(0,0,0,.25). Hover: brightness 1.05.
8. **Five levers** (buttons, aria-labels "Pull lever 1"–"Pull lever 5"), one under every column: each 74×136 at top 452, with its centre at slot x (plate x 367 + 170n). Inside, the lever sprite is drawn 46×136 at left 14, with transform-origin 50% 83% (the bottom chrome ball). The cursor is a pointer, and aria-disabled is "true" (default cursor) while 3 pairs are reserved or the trio is packed.
9. **Tray layer**: the folded bundles. Each is a button 132 wide (about 121 tall, height from the sprite box) with the bundle sprite and aria-label "Remove <name>", positioned only with transforms. Compartment centres: (508, 694), (695, 694), (880, 694). A bundle at rest sits at translate(cx − 66, cy − h/2 + 16), so its base sinks below the top of the tray front wall.
   - Each bundle has a remove badge: a circle of size max(28px, 20px/k) at top 2, right 4, ink background, a cream × icon, shadow 0 2px 4px rgba(90,36,16,.3).
   - The badge is hidden (opacity 0, scale .8) and shows on hover or focus over .15 s. On touch devices (hover: none) it always shows.
   - A bundle is clickable only while it is "live": nothing packed and no pull in flight.
10. **Tray front wall** (this is what makes the bundles look like they are inside the box, not resting on top): a second copy of the plate image (same background, same 100% × 100% size, no pointer events, aria-hidden) placed over the tray layer, cut with clip-path polygon(406px 739px, 412px 737.5px, 986px 737.5px, 992px 739px, 1000px 933px, 400px 933px). That keeps only the tray's front wall, the chrome rail and the drawer front, so the lower part of every bundle (and a falling bundle as it lands) is hidden behind the wall.
11. **Gift lid**: left 404, top 604, 592×176, opacity 0, no pointer events.
12. **Order pill** "ORDER NOW": centred at x 700, top 790, height 32, padding 0 18, fully rounded, ink background, cream Barlow Condensed 700 at max(15px, 11.5px/k), letter-spacing .04em, uppercase, shadow 0 3px 8px rgba(90,36,16,.25). It is hidden (opacity 0, no pointer events) until the order is ready.

## 6. Interactions and motion (copied frame by frame from the reference reel)

### Knob: "Turn for more"
- The rail is a ring of the 8 designs. The rail position pos counts how many slots have advanced.
  - Item i sits at p = ((i − pos) mod 8). If p > 6.5, subtract 8, so the wrap happens out of view.
  - Its transform is translateX(77 + 170p − 79) in window px.
  - At rest the visible order is Oat Cable, Rust Rib, Snow Isle, Tangerine, Cocoa Dot.
- **On click**, the rail target goes up by 1 (repeat clicks during a slide retarget from the current position to the new target). The knob target angle is 59° + target·90°: each turn is +90°, clockwise.
- **Knob curve**: it starts immediately and lasts 417 ms. The angle follows a table measured per 1/24 s from the reel, linearly interpolated over 10 steps: 0, .22, .48, .71, .86, .91, .93, .97, .98, .99, 1.
- **Rail curve**: it starts 42 ms after the knob and lasts 500 ms, along the measured cumulative table over 12 steps: 0, .185, .41, .61, .76, .85, .91, .945, .965, .98, .99, .997, 1.
- **Motion blur**: while the rail moves fast, a horizontal-only SVG Gaussian blur filter is applied to the rail container. stdDeviation x = min(6, |velocity|·0.9), where velocity = Δpos·170 / Δt(ms)·16.7/4. The filter is only on while |velocity| > 0.4 and is removed at rest.
- Turning is ignored while any lever pull is in flight. Lever pulls are ignored while the rail is moving.

### Lever pull (click a lever)
This only works if fewer than 3 pairs are reserved and nothing is packed. The pair in that column (the item whose rounded slot equals the lever's slot) is reserved, and it goes into the next free compartment (left to right). Timeline from the click:

| Time | What happens |
|---|---|
| 0–250 ms | The lever swings clockwise around its bottom ball. Keyframes (linear timing, ease-in-out between keys): 0° at 0, 8° at .167, 42° at .333, 45° at .5, 50° at .667, 3° at .833, 0° at 1. It is a fast swing to about 45–50°, a short hold, then a snap back. |
| 250–335 ms | The pair's hanging sprite drops out: translateY 0 → 70 px, opacity 1 → 0, 85 ms, cubic-bezier(.5,0,1,1). The window clips it. |
| 520 ms | A folded bundle of the same design appears at the chute under the lever, at (slot x − 66, 540 − h/2), rotated −28°, scale .92, opacity 0. |
| 520–760 ms | 240 ms tumble into its compartment. Overall easing cubic-bezier(.55,0,1,.6). Keyframes: <br>• 12%: opacity 1, y +6, −26°, scale .94 <br>• 67%: in the compartment, 0°, scale 1 (easing cubic-bezier(.2,.6,.4,1)) <br>• 84%: up 9 px, +2° (bounce, cubic-bezier(.4,0,.6,1)) <br>• 100%: rests. |
| about 760 ms | It has landed: the counter goes to "n / 3 pairs" and the price to £(8n). |
| 770–1370 ms | The same design drops back onto its hook and swings to rest. 600 ms, overall cubic-bezier(.55,0,1,1), around the clip (origin 50% 6%). Keyframes: <br>• 0: translateY(−250 px) <br>• 25%: 0 px at 14° (cubic-bezier(.3,0,.5,1)) <br>• 45%: −8° <br>• 63%: 4° <br>• 80%: −1.6° <br>• 100%: 0°. |
| 920 ms | The lever is free again and the bundles become live. |

### Remove one pair (click a bundle in the tray)
This works only when nothing is packed and no pull or removal is in flight. The pair leaves the list, and the counter and price drop at once.
- It lifts and fades: from its rest spot to 34 px higher, scale .86, opacity 0, 220 ms, cubic-bezier(.3,0,.7,1), and is then removed.
- Every pair to its right slides left into the freed compartment: 300 ms, 90 ms delay, cubic-bezier(.2,.8,.2,1).
- The next lever pull fills the first free compartment.

### Reset (circular-arrow button)
- If the trio is packed, three things happen first:
  - the order pill fades out (100 ms);
  - the lid lifts 14 px, scales to .98 and fades out (180 ms ease-in);
  - the hidden bundles become visible again.
- All bundles then lift and fade like a removal, staggered 60 ms apart.
- Afterwards the state is empty: 0 / 3 pairs, £0, the button reads "Pack My Trio" again, the levers are active and the reset button is disabled.

### Pack My Trio
This works only with exactly 3 pairs in the tray.
- Both pack buttons are disabled.
- The lid pops on: 170 ms ease-out, transform-origin 50% 70%. Keyframes: opacity 0, scale .97 → at 28%, opacity .6, −2 px, .99 → at 55%, opacity 1, −9 px, 1.045 → at 100%, 0 px, 1.
- The bundles under it are then set to visibility hidden.
- 750 ms later:
  - both main buttons change to "Order Now" and are re-enabled;
  - the order pill becomes clickable and fades up from 8 px below (90 ms ease-out).
- From then on, the main button and the pill both open the modal.

### Shipping modal
- It is a fixed overlay with a rgba(239,227,210,.5) backdrop, centred, padding 24. It fades in over 120 ms. The body gets a class that blurs the stage (filter blur(9px) saturate(.9), 120 ms transition).
- The card is min(860px, 100%) wide, max-height 100dvh − 48, scrolls inside itself if needed (overscroll contained), each column has min-width 0 and every input is width 100% so nothing can push past the card edge, has radius 22, background #FFF8EF and shadow 0 24px 60px rgba(90,36,16,.22). It is a two-column grid, 38% / 62%.
- **Left column** (background #F4E4D0, padding 30/28, gap 14):
  - a logo chip "MITT / MACHINE" on two lines: #F6E9D6 fill, 2 px #E2CDB0 border, radius 8, padding 6/10, Barlow Condensed 800 22px with line-height .95, colour #D9601E, uppercase, shadow 0 2px 0 rgba(90,36,16,.12);
  - "Your mitten trio." in Barlow Condensed 800 30px, ink;
  - the three picked bundles 76 wide each (height from the sprite box), gap 6;
  - meta text "3 pairs · <size> · £<total>" and "Gift-boxed and tied with a bow" in Barlow 600 14px, #7A4A32.
- **Right column** (padding 30/32/26):
  - a close button: a 32 px tangerine circle with a white ×, top-right 18/18;
  - heading "Where are we sending them?" in Barlow Condensed 800 34px, ink, max-width 80%;
  - the form (2-column grid, gaps 12/14, margin-top 20):
    - Name, Email, Street address (full width), then Postcode and City (half width);
    - labels Barlow 600 13px #7A4A32, gap 5;
    - inputs 40 px tall, 1.5 px #E6D3BC border, radius 8, white, Barlow 500 15px, tangerine border on focus;
  - the "Send My Trio" button: full width, 46 px, radius 10, tangerine, white Barlow Condensed 800 19px, letter-spacing .03em;
  - fine print "Free UK delivery on every trio. Ships in 2–3 days." in Barlow 500 12px #9A7460, centred.
- The first field gets focus 140 ms after opening. The close button, Esc or a click on the backdrop closes it, and the packed machine stays as it was.
- Submit is prevented. The button reads "Your trio is on its way ✓", and 1.3 s later the modal closes, the form resets and the machine resets to empty.

The two size selects (panel and phone card) stay in sync.

## 7. Mobile and tablet

- Tablet (768×1024, and any landscape size): the same rig, scaled by the formula in section 4. All panel controls stay inside the display.
- Portrait phones up to 640 px wide:
  - The display keeps only its title. The title moves to top 80 and is sized max(34px, 13px/k) so it reads at about 13 px or more. The subline, the controls row and the buttons are hidden there.
  - A control card is shown instead: absolute, left and right 16, panel colour #4A1D0E, cream text, radius 16, padding 16/16/14, shadow 0 6px 18px rgba(90,36,16,.18). The JavaScript layout sets its top.
  - The card holds the subline (14px) and a wrapping row (gap 12):
    - the size select and the counter; the counter takes the rest of the first line (flex 1 1 calc(100% − 140px));
    - then the reset button (38×38, pushed right with margin-left auto) and the main button (static, height 38).
  - All labels inside the rig use the max(…, 11.5px/k) floor, so mitten names, the knob caption and the order pill stay at least 11.5 px on screen. Lever hit areas are 74 plate px wide (about 30 px on a 390 px phone).
  - The modal becomes a bottom sheet: overlay padding 12, card aligned to the bottom, one column, max-height 100dvh − 24, radius 20. The close button is a 36 px circle pinned to the card's top-right (12/12). The left column becomes a compact summary row: a grid with the logo chip (15px, padding 4/7, not stretched) and "Your mitten trio." (22px) on the left, the three bundles at 54 px wide on the right spanning both rows, and the meta text (13px) below across the full width; padding 16/60/14/18 so nothing sits under the close button. The right column has padding 18/18/20, a 26px heading with no max-width, form gaps 10 and 44 px tall inputs at 16px (no iOS zoom).
  - At 380 px wide or less the bundles drop to their own row under the title.
- Short landscape screens (height ≤ 520 and width > 640): overlay padding 12, card max-height 100dvh − 24, tighter paddings (left 20/22 with gap 10, right 20/24/18), logo 17px, trio title 24px, heading 26px, form gaps 8/12, inputs 36 px, button 40 px. The card scrolls if it still does not fit.

## 8. Reduced motion

prefers-reduced-motion: reduce turns all CSS transitions and animations off. Every Web Animations call jumps straight to its final keyframe, every wait is 0, and the knob and rail jump to their targets. Everything still works.

## 9. Acceptance checklist

- At 1440×900 the machine is centred and about 88% of the viewport height. The stage is flat #EDE3D1, and there is no scroll at any size.
- Five pairs hang in the window in the order Oat Cable, Rust Rib, Snow Isle, Tangerine, Cocoa Dot, with names on the ledge. Five cream-ball levers sit under them, and the chrome knob with its grip bar sits top-left under a cream "TURN FOR MORE" caption.
- A knob click turns the bar 90° clockwise in about 0.42 s, and the rail slides one slot left in 0.5 s with motion blur. Eight designs cycle.
- A lever click swings the lever clockwise and snaps it back, drops the pair, tumbles a folded bundle into the next compartment, updates the count and price, and swings the refilled pair on its hook.
- Bundles can be removed one by one, with the remaining ones sliding left, and the reset button empties everything, including after packing.
- At 3/3, Pack My Trio pops the gift lid on. Then "Order Now" appears on the pill and the button, and opens the blurred-backdrop shipping modal.
- Desktop 1440×900, tablet 768×1024 and phone 390×844 all fit with nothing cropped or overlapping, and the shipping form fits inside the screen with its close button visible at 360×640, 390×844, 768×1024, 844×390 and 1440×900.
````
