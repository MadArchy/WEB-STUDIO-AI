# Berrybell — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Berrybell |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | Food & Drink / Restaurant |
| **URL Original** | https://motionsites.ai/design/parfait-builder |
| **Slug** | `/design/parfait-builder` |
| **Longitud del Prompt** | 15,097 caracteres |

## Descripción

Free AI website template. A soft pink dessert site where you build a parfait in a glass jar, with labeled layers of berries, honey, yogurt and granola.

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# Parfait Builder — Berrybell Creamery

Give me the superdetailed exact prompt to recreate this page exactly as it is, including the correct asset URL, all elements, animations, and fonts.

---

## 1. What it is

One full-screen, non-scrolling page for a fictional dessert shop, **Berrybell Creamery**. A tall glass mason jar stands on a pink terrazzo tile in front of a soft pink wall and floor, with blossom-branch shadows at top right. The visitor builds a strawberry parfait in seven clicks. Each click hides the UI, shows a huge faded italic word behind the jar, plays a real photographic pour clip (granola tumbling in, yogurt spooned in, compote swirling, honey drizzling…), then brings the UI back with the new layer named on an anatomy list, the stepper turned to the next ingredient and the price counted up. After the seventh step a receipt card slides in; **Place order** turns it into a "Serving…" card, a widely spaced "enjoy" appears behind the jar and the camera pushes in on the finished parfait.

The recipe is fixed (always the same order): granola → Greek yogurt → berry compote → honey → yogurt cloud → fresh berries → the crunch (optional last step).

---

## 2. Assets (direct links, nothing else is loaded)

Seven MAGI-2 clips, 1920×1080, 25 fps, 4.24 s, H.264, no audio. Each clip starts on the exact frame the previous one ends on, so they chain into one continuous build. All are `<video muted playsinline preload="auto">`, stacked in the same box, `object-fit: cover`.

| # | Clip (starts → ends) | URL |
|---|---|---|
| 1 | empty jar → granola layer | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261208_115749_1f847817-1bde-439e-9b01-0dbe5eeb4c58.mp4 |
| 2 | + thick Greek yogurt | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261208_115758_93bc3c63-90b2-48a9-bf10-7b8ad3052065.mp4 |
| 3 | + berry compote swirl | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261208_115802_48abe274-3e87-4fa1-b0d7-8092545c8125.mp4 |
| 4 | + honey drizzle | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261208_115806_2939e195-9e24-4ebe-a4ff-70753ed07e07.mp4 |
| 5 | + yogurt cloud above the rim | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261208_115810_244334b2-acea-4313-acb1-236a47fb11b5.mp4 |
| 6 | + raspberries and strawberries | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261208_115814_4623161b-42d6-4902-acc4-abb4d4511d96.mp4 |
| 7 | + granola crumble, pistachio, mint | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261208_120046_2b0e20af-d1af-47a2-afa7-8a8ad6c3dd66.mp4 |

In every frame the jar's centre sits at 49.45 % of the clip width; jar body from x 39.6 % to 59.4 %, rim at y 26.1 %, base at y 83.3 %. The clip's edges are #e4c3c8.

**Fonts** (Google Fonts; embedded as base64 woff2 in the standalone):
- Instrument Serif 400 normal + italic — https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1
- DM Mono 400 and 500 — https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500
- Buttons use the system UI sans (`system-ui, -apple-system, 'Segoe UI', sans-serif`).

Icons are inline 24×24 SVG line icons (stroke 1.4, no fill): granola clusters, yogurt bowl, compote spiral, honey drop, cloud, berry, star-over-line.

---

## 3. Colours

| Token | Value | Use |
|---|---|---|
| page | #e4c3c8 | html/body background (matches clip edges) |
| wall | #f8e6ec | — |
| accent | #d8738c | active stepper icon, done step bars, ml-scale tint, receipt progress |
| ink | #3b2530 | all text |
| dark | #2a1820 | pill buttons |
| muted | rgba(59,37,48,.55) | specs, labels |
| price | #7a1d3a | header price, receipt total |
| current step bar | #8b2a46 | |
| add-on tag | #e2557c | "+ $1.20" chip inside the button |
| title dot | #b0244a | dot before the card title |
| ml fill | #a83a5a | |

Ingredient dot colours (layer list + cursor fill): granola #c9935a, yogurt #ffffff, compote #b0244a, honey #d6a24a, cloud #ffffff, berries #e2557c, crunch #9aae5a.
Behind-jar word colours: the base #b07a4a, greek yogurt #c79aa8, berry swirl #b8405f, honey #c99545, cloud #c79aa8, fresh berries #c2405e, the crunch #b9894f, enjoy #c47a90.

Easing: `--ease: cubic-bezier(.22,.8,.24,1)`. Push-in: `cubic-bezier(.65,0,.25,1)`.
Unit: `--u = min(1vw, 1.6vh)`; `--sw` = the stage width in px (set from JS).

---

## 4. Layout

### Stage (the clip box)
- A fixed, overflow-hidden scene fills the viewport. Inside it, an absolutely positioned 16:9 **stage** (transform-origin 0 0) holds the seven videos, the big word, the preview pill, the ml scale, the layer list and an invisible jar hit-area.
- Landscape: `SW = max(W, H·16/9)`, then `SW = max(SW, W / (2·0.4945))` so centring the jar never exposes an edge; `SH = SW·9/16`. If `SH > 1.12·H` (short wide windows) then `SH = 1.12·H`, `SW = SH·16/9`, and the videos get a left/right edge fade (mask: transparent → black 7 % … 93 % → transparent).
- `SX = W/2 − SW·0.4945` (jar centred). `SY = max((H − SH)/2, max(60, 0.075·H) − 0.085·SH)` so the pill always clears the header.
- Portrait (W/H < 1): `SH = min(0.66·H, 1.2·W)`, `SW = SH·16/9`, `SY = 0.47·H − 0.57·SH`; videos fade top and bottom (transparent → black 10 % … 88 % → transparent) into the #e4c3c8 page.
- Stage transform = `translate(SX, SY)` (+ the push-in, below).

### Header (fixed, top, padding 1.8u 2.2u, gap 2.2u)
1. Logo "Berrybell Creamery" — Instrument Serif, max(20px, 1.75u), letter-spacing −.01em.
2. Tagline "• REAL FRUIT / GREEK YOGURT / GOODNESS" — DM Mono, max(9px, .62u), uppercase, tracking .12em.
3. Centre: seven step bars, each 4.9u wide, gap 1.1u: a 2px bar (rgba(59,37,48,.16)) with a label below, "01 GRANOLA", "02 YOGURT", "03 COMPOTE", "04 HONEY", "05 CLOUD", "06 BERRIES", "07 FINISH" (DM Mono, max(8.5px,.58u), tracking .08em, muted). Done bars fill with the accent left→right (background-size 0 → 100 %, .8 s); the current bar is solid #8b2a46 and its label turns ink.
4. Right group (gap 1.6u): counter "01/07" (DM Mono max(11px,.8u)); price "$3.50" (Instrument Serif max(24px,2.2u), #7a1d3a, the $ as a small superscript); two round frosted buttons (max(34px,3u), rgba(255,255,255,.62), soft shadow, hover scale 1.07 → white): **play** (triangle; becomes pause while autoplaying) and **reset** (circular arrow).

### Preview pill (in the stage)
Centred above the jar at x 49.45 %, y 10.2 %: "PREVIEW · EMPTY JAR", later "PREVIEW · AFTER GRANOLA" etc. DM Mono max(10px, .73 % of SW), tracking .16em, uppercase, frosted white pill (rgba(255,255,255,.55), blur 6px, padding .6em 1.4em).

### ml scale (in the stage)
A 1px vertical line (rgba(59,37,48,.18)) at x 61.2 %, from y 16 % down 67.3 %, just right of the jar. Ticks and labels at 100, 200, 300 and "350 ml" at the top (DM Mono, max(9px, .62 % SW), muted; top label ink 500). A 1.5px #a83a5a fill grows from the bottom to the current fill level (fill tops per state, % of stage height: 83.3, 72, 61, 47.5, 42, 34, 24, 19), height transition .9 s.

### Layer anatomy list (in the stage, right of the jar)
One row per added layer, vertically centred on its band in the jar (y %: granola 77.1, yogurt 66.7, compote 53.5, honey 45, cloud 35.6, berries 28.5, crunch 19.4). Each row starts at x 52 % (inside the jar) with a 1px leader line (rgba(59,37,48,.35), width 14.6 % of SW) and, at 15.8 % of SW, the text: a coloured dot + the name in Instrument Serif max(15px, 1.58 % SW) (the newest row is max(17px, 1.8 % SW)), then the spec in DM Mono max(9.5px, .68 % SW), muted, e.g. "House-made granola · 60 g". Rows enter with the line scaling from 0 → 1 (.7 s) and the text fading in while sliding 10px left (.6 s / .7 s).

### Arc stepper (left of the jar)
A thin circle outline (1px rgba(59,37,48,.22), only the left half shown via `clip-path: inset(0 50% 0 0)`), centred on the jar centre (x 49.45 %, y 57 % of the stage) with radius `R = min(SW·(0.4945 − 0.396)·3.3, cx − max(130px, 9u))` (cx = jar centre in px).
The seven ingredient buttons sit on the arc. The **active** one is at 155° (upper left); each step is 18°: past items rise toward the top (and fade to .5), next items wait below. Items more than 2 behind or 3 ahead, or pushed under the header, are hidden (opacity 0). Inactive icons are max(36px, 3.1u) circles (#f6dfe6, white halo ring .45u) with a serif label to their right (max(15px,1.35u), rgba(59,37,48,.62)); past icons turn white. The active icon grows to max(48px, 4.4u), turns accent pink with a soft pink glow (`0 0 0 .7u rgba(216,115,140,.18), 0 0 3u rgba(216,115,140,.45)`) and its icon turns white; its label hides. Moving between states: transform .9 s and size .9 s on the ease, opacity .6 s.

### Active card (next to the active icon)
Placed right of the active icon (left = icon right edge + 1.6u, vertically aligned to it):
- Title: dot (#b0244a) + name in Instrument Serif max(24px, 2.1u), e.g. "Granola". On the last step an outlined "OPTIONAL" chip follows.
- Spec in DM Mono max(10px,.72u), muted, e.g. "House-made granola · 60 g".
- Dark pill button (#2a1820, white system sans max(12px,.95u)): "Add granola" + a pink chip "+ $1.20" (DM Mono .78em, #e2557c). Hover lifts 2px with a deeper shadow.
- Last step only: underlined link "Finish without crunch →".

Step data (button text / add-on price / word):
1. Granola — "House-made granola · 60 g" — "Add granola" +$1.20 — "the base"
2. Greek yogurt — "Greek yogurt · 100 g" — "Spoon in yogurt" +$1.40 — "greek yogurt"
3. Berry compote — "Strawberry-raspberry compote · 80 g" — "Swirl in compote" +$1.10 — "berry swirl"
4. Honey — "Raw wildflower honey · 15 g" — "Drizzle honey" +$0.60 — "honey"
5. Yogurt cloud — "Whipped Greek yogurt · 100 g" — "Top with yogurt" +$1.20 — "cloud"
6. Fresh berries — "Raspberries + strawberries · 30 g" — "Top with berries" +$0.80 — "fresh berries"
7. The crunch (optional) — "Granola crumble + pistachio · 8 g" — "Scatter crunch" +$0.70 — "the crunch"
Base price $3.50; full total $10.50.

### Big word behind the jar
Inside the stage, full-size flex centre, Instrument Serif italic at 15.5 % of SW, letter-spacing −.02em, shifted up 14 %, opacity 0 → .36 (.45 s). It is masked by a jar-shaped hole (a 1280×720 canvas: white everywhere, the jar silhouette — straight sides from x 507 to 760, shoulders, a neck from y 188, plus an ellipse over the contents' crown at 633,170 r 118×62 — erased with a 3px blur) used as `mask-image`, so the jar always sits in front of the letters.

### Receipt (after step 7)
A 310px frosted card (rgba(255,250,251,.92), blur 10px, radius 14px, padding 22/22/18, shadow 0 24px 60px rgba(59,37,48,.14)) placed left of the jar (left = max(24, arcLeft − 7u), top = max(90, jarCentre − 210)). Contents: "ORDER SUMMARY" (DM Mono 10px, tracking .14em, muted); "Your parfait, composed." (Instrument Serif 28px); a ruled list (11px DM Mono rows: Mason jar 350 ml, Base $3.50, then each layer "+ $x.xx"); "TOTAL" with "$10.50" (Instrument Serif 30px, #7a1d3a); a full-width dark pill "Place order →".
Serving pane (replaces it, same card): "ORDER #0427", "Serving…", "Your parfait is being layered at the counter, the same way you built it. Ready in about three minutes.", a 2px progress bar that fills in 3.2 s (linear, .4 s delay), and "Build another ↺".

### Cursor ring
A 34px ring (1.5px rgba(59,37,48,.55)) follows the mouse with lerp 0.2 per frame; the native arrow stays visible. Over the jar it grows to 58px and fills with the next ingredient's colour (white layers use #fbf3f5), opacity .9. Mouse only (no ring on touch).

---

## 5. Motion and interaction

**Load sequence.** Clip 1 is parked on its first frame (empty jar). When it has data (or after 1.5 s), elements with the reveal class fade in and rise 14px over 1 s on the ease, staggered: logo 0.05 s, tagline .15 s, step bars .25 s, right group .3 s, pill .45 s, card .5 s, scale .55 s. The arc items are placed without a transition on the first frame.

**One step** (button click, click on the jar, or click on the active arc icon; ignored while busy):
1. Set the word text and colour; add `pour` to body: every UI layer (`.fx`: tagline, step bars, counter, pill, scale, list, arc, card) fades out in .28 s, the arc items to 0; the cursor ring un-fills. The word fades in (.45 s).
2. After 260 ms play the step's clip at `playbackRate 1.6` from 0 to 4.0 s. If it is not the first clip, it fades in over the previous clip's last frame (.32 s linear crossfade, the old one is removed after 360 ms).
3. When the clip reaches 4.0 s (checked per video frame), pause it there: it rests on the new jar state. state++. The word fades out; the UI updates (step bars, counter, card text, pill text, newest list row slides in, ml fill rises, arc rotates 18° to the next ingredient) and the price counts from the old to the new total in 650 ms (ease-out cubic).
4. 180 ms later remove `pour` (UI fades back in .28 s); 650 ms later the step is done.
5. After step 7 (or "Finish without crunch →", which skips the crunch), the arc and card fade out and the receipt slides in from 40px left (opacity .6 s, transform .8 s) 250 ms later.

**Place order.** The card height animates (.6 s) to the serving pane while the two panes crossfade (.45 s); the word becomes "enjoy" (colour #c47a90, 20 % of SW, letter-spacing .42em) and fades in; the list, scale and pill fade out. 350 ms later the stage pushes in: scale 1.55 (1.35 in portrait) about the point (jar centre x, 20 % of the stage height) so the crown stays in view and the jar's base runs off the bottom, 1.6 s `cubic-bezier(.65,0,.25,1)`. The word layer is counter-scaled (1/k about the same point) so the letters keep their size while the jar grows.

**Build another / reset.** Push-in reverses (1.1 s), receipt and word hide, state 0, price back to $3.50, clip 1 parked on the empty jar.

**Play.** Toggles autoplay: runs the steps one after another with a 700 ms pause between them; it stops at the receipt. Pressing play on the receipt resets and starts again after 1.2 s.

**Hover.** Pill buttons lift 2px; round header buttons scale 1.07.

---

## 6. Responsive

- Landscape: as above. Arc items whose y would sit under the header band (< max(84px, 7u)) are hidden.
- Portrait (`max-aspect-ratio: 1/1`): header keeps the logo, price and the two round buttons (tagline and counter hidden). Step bars move to a full-width row of 7 bars at the bottom (16px sides, 14px from the bottom, labels hidden). The stage is the smaller portrait box described above. The arc becomes a horizontal row of icons centred under the jar (46px or 9u apart) at 93 % of the stage height, active one in the middle; labels and the arc line are hidden; the layer list is hidden (the pill still names the last layer). The card is centred under the icon row (5vw sides, centred text). The receipt is centred at the bottom (16px) and slides up 40px.

## 7. Reduced motion

`prefers-reduced-motion: reduce`: clips don't play, each step jumps straight to the clip's end frame (the finished layer); all CSS transitions are cut to 0.01 s.
````
