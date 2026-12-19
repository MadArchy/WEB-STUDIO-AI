# Sapheira — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Sapheira |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | Stores & Fashion / E-commerce |
| **URL Original** | https://motionsites.ai/design/ring-journey |
| **Slug** | `/design/ring-journey` |
| **Longitud del Prompt** | 20,538 caracteres |

## Descripción

Free AI website template. A dark, luxurious jewelry shop with a blue oval sapphire ring circled by diamonds under big blue "Sapphires" letters and an…

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# Sapheira — Sapphire Ring Journey (4-section scroll page)

Give me the superdetailed exact prompt to recreate this page exactly as it is, including the correct asset URL, all elements, animations, and fonts.

Build a single self-contained HTML page (one file, inline CSS and JS, no frameworks, no build step) for a fictional fine-jewellery brand called **Sapheira**. The page is a full-screen, non-scrolling "stage" of four stacked sections. The user never scrolls the document: every wheel gesture, swipe or key press plays one scripted transition to the next or previous section. One sapphire ring travels through the whole page: it rises in on a black hero, drops into an open navy velvet ring box on a pale blue-grey section, re-appears as a product card that opens to full screen, and finally shrinks onto the ring finger of a hand that rises from below. Every transition is fully reversible: scrolling back plays the same motion backwards.

---

## 1. Assets (exact URLs)

All images are Higgsfield generations with transparent or dark backgrounds. Never re-host them. Always load them through the Higgsfield image proxy as WebP at a chosen width:

`https://images.higgs.ai/?default=1&output=webp&url=<encodeURIComponent(raw URL)>&w=<width>&q=85`

| Key | Raw URL | Loaded width | What it is | Native size and measured geometry |
|---|---|---|---|---|
| ring | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261203_071306_db0908c5-9821-4167-acdf-c83d10a63c3b.png | 1600 | Hero ring cut-out: white-gold band with pavé diamond shoulders, large oval royal-blue sapphire in 4 prongs, seen straight on, transparent background | 2048 × 2048; stone centre at (1013, 800); visible ring width 1772 |
| box | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261203_071309_48ab428b-3416-4c44-b14b-0cf58fcfcc3c.png | 1200 | Open round navy velvet ring box with the same ring seated in its slot, transparent background | 2048 × 2048; seated ring's stone at (1020, 1059); seated ring width 721; the slot's lower lip begins at 57.6 % of the image height |
| oval | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261203_071344_adcfb36a-362a-4055-8277-1497721376cd.png | 1600 | The same ring as a clean cut-out, used for the ring that flies from the opened card down to the hand | 2048 × 2048; stone centre at (1016, 997); ring width 1732; stone width 700 |
| hand | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261203_071347_bbfb938c-c447-4a02-9eb5-1a5c3faf6864.png | 1360 | Raised female hand, back of hand towards viewer, soft pink almond nails, WEARING the sapphire ring on the ring finger, transparent background | 1360 × 2048; ring stone at (856, 782); stone width 80; the arm's bottom centre is at x 602 |
| handBare | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261203_072005_b65b9504-1e43-4aca-8734-403785619939.png | 1360 | The identical hand WITHOUT the ring (pixel-aligned with "hand") | 1360 × 2048 |
| cards | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261203_071159_67ccb5a0-ad81-4e9b-a597-00b76afd2120.png | 2048 | One square sheet with 2 × 2 moody product photos on near-black reflective glass. Top-left cell = halo ring (sapphire surrounded by a diamond halo); top-right cell = the oval solitaire. Both rings cast a blue mirror reflection | 2048 × 2048 (each cell 1024); in the halo cell the stone is at (516, 644); in the oval cell the stone is at (490, 618) and the ring is 676 wide |

The hero ring also uses its own image a second time as a mirrored reflection (see section 5).

## 2. Font

One family only: **Playfair Display** (variable, weights 400–900), from Google Fonts:
`https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400..900&display=block`
(or self-host the latin woff2 with `font-weight:400 900; font-display:block`). Fallback `Georgia, serif`. Use `-webkit-font-smoothing: antialiased`.

Weights: 900 for the giant words (ghost word and headline), 700 for the logo, card titles and the section-4 title, 400 for everything else.

## 3. Colour tokens

| Token | Hex | Use |
|---|---|---|
| --dark | #020610 | Dark section background (sections 1 and 3), html/body background |
| --light | #e9edf5 | Light section background (sections 2 and 4) |
| --ink | #070d1c | Text on light sections |
| --accent | #1e3a8a | Accent headline lines ("IN B", "LUE") |
| grey | #b9c0cf | Headline lines before they fill with colour |
| --gold | #b89b5e | "Buy now" pill |
| card bg | #00030e | Card fill |
| body copy | #4d5568 | Section-4 paragraph |
| glow | rgba(46,104,255,.9) → rgba(37,99,235,.45) at 45% → rgba(30,64,175,.12) at 72% → transparent | Radial glow behind the hero ring |
| ghost word gradient | linear 180°: #3a74ff 0%, #2350d8 45%, #17307e 100% | Text fill of "Sapphires" |

Favicon: an inline SVG four-point sparkle, fill #2f5bd6.

## 4. Scaling system

- Desktop design frame: **1440 × 900**. Mobile design frame: **390 × 844**. Mobile mode is used when `innerWidth < 820` OR `innerWidth < innerHeight × 0.9` (so portrait tablets use the mobile frame); add class `mob` to body.
- Scale `s = min(vw / W, vh / H)`. Offsets `ox = (vw − W·s)/2`, `oy = (vh − H·s)/2`.
- Every section contains one `.frame` (absolute, W×H, `transform-origin: 0 0`, `transform: translate(ox,oy) scale(s)`). All positions below are in frame pixels.
- Set a CSS variable `--s` = s on the root; the fixed nav sizes itself with `calc(Npx * var(--s))`.
- html and body: `height:100%; overflow:hidden; overscroll-behavior:none`.
- Recompute everything on resize.

## 5. DOM and layout (in order)

### Stage
A fixed full-viewport `.stage` holds four absolutely positioned full-viewport `section.sec` elements (each `overflow:hidden; will-change:transform`), sections 1 and 3 with the dark background and sections 2 and 4 with the light background and ink text. Sections are moved only with `translate3d(0, Ypx, 0)`; a section is set to `visibility:hidden` when it is fully off screen (|Y| ≥ vh).

Above the stage, a fixed full-viewport `.top` layer (z-index 5, pointer-events none) with its own `.frame` holds the travelling elements: ring 1, the box front lip, ring 2. Above that the fixed nav (z-index 9).

### Fixed nav (shown on the hero and on the opened card)
- Logo, left 46·s, vertical centre 46·s, 31·s px, weight 700, letter-spacing −0.01em, white: an inline SVG four-diamond sparkle (0.85em square, fill #fff, path `M12 1l3 5-3 5-3-5zM12 13l3 5-3 5-3-5zM1 12l5-3 5 3-5 3zM13 12l5-3 5 3-5 3z` in a 24 viewBox) then the word "Sapheira", gap 0.4em.
- Five links centred horizontally at vertical centre 46·s: Home, Gemstones, Journal, About, Care. 20·s px, letter-spacing 0.02em, gap 58·s. Opacity 0.82; the first link and hovered links at 1 (0.25 s transition).
- Right, 46·s from the right edge: two 40·s round icon buttons (1 px border rgba(255,255,255,.85), gap 12·s) with stroke-2 white SVG icons at 46 % size: a magnifier (circle r7 at 11,11 + line to 20,20) and a user (circle r4 at 12,8 + shoulders arc).
- Mobile: logo left 20·s, top 32·s, 21·s px; icons 30·s, right 20·s, gap 8·s; links move to a second row centred at 70·s, 12·s px, gap 16·s.

### Section 1 — Hero (dark)
- **Ghost word** "Sapphires": full frame width, centred, top 128, 168 px, weight 900, line-height 1, letter-spacing −0.02em, gradient text fill (see tokens). Mobile: top 258, 64 px.
- **Vertical tagline** at left 1371, top 212, 12 px wide column, centred, gap 24: a 1 px × 76 px white (80 %) line on top, then "Rare blue sapphires, yours" in `writing-mode: vertical-rl`, 13 px, uppercase, letter-spacing 0.34em, rgba(255,255,255,.85). Mobile: left 366, top 300, gap 14, line 46 px, text 10 px / 0.28em.
- **Round scroll button** at left 57, top 551, 64 × 64, 1 px border rgba(255,255,255,.85), a thin down arrow (stroke 1.4, 22 px). Clicking it plays step 1. Mobile: left 20, top 560, 46 × 46, arrow 17 px.
- **"Add to Cart" pill** at left 622, top 750, 196 × 53, 1 px border rgba(255,255,255,.8), radius 27, 19 px. Hover: white fill, dark text (0.3 s). Mobile: left 117, top 700, 156 × 46, 16 px.
- **Hero ring** (in the top layer): a 1000 × 1000 box, scaled so the ring image is 809 px wide with the stone centre at (718, 470). Mobile: width 347 with the stone at (192, 420). Inside it, in this order:
  1. the **glow**: an ellipse 78 % × 78 %, centred at 49.5 % / 39 %, radial gradient (see tokens), blur 6 px;
  2. the **reflection**: the same ring image, `translateY(30%) scaleY(-.55)`, opacity 0.32, blur 1.5 px, masked with `linear-gradient(0deg, #000 0%, transparent 34%)` so only the part nearest the ring shows;
  3. the ring image itself.

  The ring overlaps the ghost word, so the word reads as sitting behind the ring.

### Section 2 — Ring box + headline (light)
- **Category list** at left 57, top 196, 17 px ink. Nine rows, each 58 px tall: the text in a 200 px nowrap span, then a 73 px × 1 px rule rgba(7,13,28,.55), gap 16. Items: Sapphire Pendants. / Oval Solitaires. / Engagement Settings. / Tennis Bracelet. / Halo Diamond Studs. / Halo Pendant. / Bridal Bands. / Private Viewing Rooms. / Gift Collections. Mobile: left 22, top 404, 12 px, rows 32 px tall, no rules.
- **Ring box** (box image) at left 108, top 24, 888 × 888. Mobile: left 121, top 377, 340 × 340.
- **Giant headline** at left 858, top 168, 110 px, weight 900, line-height 0.86, letter-spacing −0.018em, `transform: scaleY(1.18)` from the top-left (a tall condensed look), nowrap. Five lines: **BRILLI** (ink) / **ANCE** (ink) / **IN B** (accent) / **LUE** (accent) + " FOR" (ink) / **YOU.** (ink). The words are deliberately broken across lines. Mobile: left 22, top 74, 60 px.
- **Box front lip** (top layer): a second copy of the box image at the same place and size, clipped with `clip-path: inset(57.6% 0 0 0)`. It sits in front of the travelling ring so the ring sinks INTO the slot.

### Section 3 — Two product cards (dark)
- **Left card "Royal"** at (58, 40), 649 × 820. **Right card "Oval Cut"** at (734, 40), 647 × 820. Both: fill #00030e, 1 px border rgba(255,255,255,.2), radius 24, overflow hidden. Mobile: stacked, (16, 24) 358 × 392 and (16, 428) 358 × 392.
- Title block centred, top 62 (mobile 40): h3 56 px weight 700, letter-spacing −0.01em (mobile 36 px); under it, 22 px gap (mobile 12), a subtitle 11 px uppercase, letter-spacing 0.5em, rgba(255,255,255,.85) (mobile 10 px / 0.36em). Texts: "Royal" / "Halo Setting"; "Oval Cut" / "Oval Setting".
- **Card photos**: a square div with the cards sheet as background (`background-size: 200% 200%`; halo card uses position `0 0`, oval card `100% 0`), masked with `radial-gradient(closest-side, #000 70%, transparent 100%)` so the edges melt into the card. The square is as wide as the card and placed so the photo's stone sits at the card's horizontal centre and 60 % of the card's height (use the stone coordinates from the asset table, divided by 1024).
- The right card is a button (role=button, tabindex 0, cursor pointer, aria-label "Open the Oval Cut ring").

### Section 4 — Ring on the hand (light)
- **Hand**: 1010 px tall (width = 1360 × 1010/2048 ≈ 671), positioned at (−20, −40) on desktop so it fills the left side and runs off the bottom. Mobile: 560 tall at (−10, 360). Two stacked images: the bare hand, then the ringed hand on top at opacity 0.
- **Copy block** at left 820, top 288, width 420, ink: h2 "Sapheira" 72 px weight 700, letter-spacing −0.015em, line-height 1; paragraph 26 px below, 17 px, line-height 1.62, #4d5568: "A rare blue. A timeless design. Sapheira brings together exceptional gemstones and masterly craftsmanship, creating fine jewellery for life's most meaningful moments, hand-set in platinum and made to last forever."; then 34 px below, a "Buy now" pill 161 × 50, radius 25, gold fill, white 17 px text, hover brightness 1.08. Mobile: left 22, top 58, width 346; h2 46 px; paragraph 14 px / 1.55 with 14 px gap; pill 130 × 42, 15 px, 18 px gap.
- **Hairline rule** at left 820, top 760, 438 × 1 px, ink. Mobile: left 22, top 356, width 160.

## 6. The journey: one position value

Keep one number `pos` from 0 to 4 (0 = hero, 1 = box, 2 = cards, 3 = card opened, 4 = hand). A step animates `pos` LINEARLY from its integer to the next at a fixed speed per segment; all easing is applied inside `render(pos)`, so running `pos` backwards replays everything exactly in reverse.

Segment durations: **A 0→1: 1.9 s, B 1→2: 0.75 s, C 2→3: 0.5 s, D 3→4: 3.45 s.** Per-segment progress: uA = clamp(pos), uB = clamp(pos−1), uC = clamp(pos−2), uD = clamp(pos−3). Helpers: sub(u,a,b) = clamp((u−a)/(b−a)); cubic(t) = 1−(1−t)³; quad(t) = 1−(1−t)²; expo(t) = 1−2^(−10t); inout(t) = cubic ease-in-out.

**Section positions** (a = cubic(sub(uA,0,.63)), b = cubic(uB), d = quad(sub(uD,0,.52)), c = expo(uC)):
Y0 = −vh·a; Y1 = vh(1−a) − vh·b; Y2 = vh(1−b) − vh·d; Y3 = vh(1−d). (Section 3 does not move during C; the card expands in place.)

### Segment A — hero → box (1.9 s)
- The light section rises from the bottom while the hero slides up (eased cubic over the first 63 %).
- **Ring 1** flies from the hero pose to the ring seated in the box: r = cubic(sub(uA,.03,.66)). Its stone position lerps from (718, 470) to the box's seated-stone position (box x + 1020/2048·box w, box y + 1059/2048·box w, plus section 2's current offset), and its width lerps from 809 to the width that makes it match the seated ring exactly (721/2048·box w ÷ (1772/2048)). It lands pixel-on-pixel on the ring printed in the box image, so the hand-off is invisible.
- The glow fades from 1 to 0.5 with r; the reflection fades out over the first third of r.
- The **box front lip** follows section 2 and fades in with sub(r, .8, .97), so the ring disappears into the slot as it lands.
- **Headline**: every line becomes visible at uA ≈ 0.6 (a quick 0.03 fade), still grey #b9c0cf, then each line fills from grey to its final colour over sub(uA, .6+.06i, .76+.06i), so the colour runs line by line top to bottom (on line 4, "LUE" fills to accent and " FOR" to ink).
- **List**: each item fades in and rises 14 px over cubic(sub(uA, .66+.02i, .84+.02i)).
- The nav fades out over the first 25 % of A.
- Ring 1 is only shown while pos < 2.

### Segment B — box → cards (0.75 s, cubic)
The light section slides up and the dark card section rises in. Ring 1 and the lip ride up with the box section (they are positioned with section 2's offset), so the ring stays in its box.

### Segment C — open the Oval card (0.5 s, expo)
Triggered by clicking/pressing Enter on the right card, or by the next scroll step.
- The left card slides left by its own right edge + 40 px (translateX −(x+w+40)·c) and fades out.
- The right card's rectangle lerps to the full viewport (left/top = −ox/s, −oy/s; size = vw/s × vh/s), its radius goes 24 → 0 and its border fades out.
- The photo grows from card width to 1000 px (mobile 430) and its stone moves to the viewport centre (720, 470) (mobile 195, 440), so the ring stays centred and grows.
- The card titles fade out (1 − clamp(1.6c)).
- The nav fades back in with c.

### Segment D — ring lands on the hand (3.45 s)
- The light section rises with d = quad(sub(uD,0,.52)); the nav fades out over the first 20 %.
- The card photo disappears at once (opacity 1 − sub(uD,0,.03)) and is replaced by **ring 2** (the oval cut-out), drawn in the top layer at exactly the same stone position and size, so the swap is invisible. Its start point rides up with the card section.
- **The hand rises**: it starts 360 px lower (mobile 260) and moves up with cubic(sub(uD, .06, .5)); during this phase it is pre-scaled to 0.8 around its bottom centre and shifted so its bottom centre is at the frame's horizontal centre.
- **Ring 2 descends** along t = cubic(sub(uD,0,.52)) from the screen centre to the hand's ring finger (hand stone point = hand x + 856·scale, hand y + 782·scale), shrinking until its stone width equals the hand's stone width (80 px source × hand scale). Its opacity is min(sub(uD,0,.025), 1 − land).
- **Landing**: land = sub(uD, .5, .56). The ringed hand image crossfades in over the bare hand while ring 2 fades out: from then on the ring IS part of the hand photo.
- **Settle**: e = inout(sub(uD, .64, .86)): the hand scales 0.8 → 1 and slides from the centre to its final place on the left (desktop x −20, y −40).
- **Copy** fades in and rises 24 px, staggered: title [.80–.92], paragraph [.83–.95], button [.86–.98], rule [.88–1.00] of uD, cubic.

## 7. Input

- **Wheel**: preventDefault on every event (passive false). One step per gesture: the first event above 4 px delta triggers a step and disarms. Re-arm after 300 ms with no wheel events, OR when a new swipe spikes through trackpad inertia (|delta| ≥ 20 and more than 1.8 × the previous event's delta, at least 600 ms after the step started).
- **Minimum 1.1 s between step starts.** If a gesture arrives while a step is still playing or inside the 1.1 s window, remember its direction (one step deep) and play it as soon as the current step ends and the window has passed. Never drop it and never chain more than one.
- **Touch**: preventDefault on touchmove; on touchend a vertical swipe over 40 px steps forward (up-swipe) or back.
- **Keys**: ArrowDown / PageDown / Space = next; ArrowUp / PageUp = previous.
- The hero's round button = step to 1. The Oval card click or Enter only works when pos is exactly 2 and steps to 3.
- No input is accepted before the intro finishes. pos is clamped 0–4.
- Links with href "#" do nothing (preventDefault).

## 8. Load intro (Web Animations API)

Wait for the fonts and image decodes (max 4 s), then:

| Element | Animation | Duration | Delay | Easing |
|---|---|---|---|---|
| nav | opacity 0 → 1 | 320 ms | 60 ms | ease-out |
| tagline | opacity 0 → 1 | 320 ms | 100 ms | ease-out |
| scroll button | opacity 0 → 1 | 320 ms | 140 ms | ease-out |
| Add to Cart | opacity 0 → 1 | 320 ms | 180 ms | ease-out |
| hero ring (inner wrapper), fade | opacity 0 → 1 | 170 ms | 450 ms | linear |
| hero ring (inner wrapper), rise | translateY(8.5%) + brightness(.6) → translateY(0) + brightness(1) (a separate animation on the same element; about 80 frame px of travel) | 620 ms | 600 ms | cubic-bezier(.33,1,.68,1) |
| glow | opacity 0, scale .85 → opacity 1, scale 1 (keep translate(−50%,−50%)) | 780 ms | 450 ms | cubic-bezier(.33,1,.68,1) |
| ghost word "Sapphires" | opacity 0 → 1 | 600 ms | 550 ms | ease-out |

These timings copy the reference reel measured at 1/30 s: the ring first fades in from black almost without moving (0.17 s), then rises and settles with a strong ease-out (half the rise is done 0.13 s in; settled about 0.6 s later) while the blue glow keeps blooming behind it (about 40 % at 0.17 s, 75 % at 0.3 s, full at about 0.65 s), and the ghost word fades in behind. After that the ring is completely still: no idle float, pulse or hover motion. When all finish (failsafe 2.5 s), commit the final styles, cancel the animations and enable input.

## 9. Reduced motion

If `prefers-reduced-motion: reduce`: skip the intro, disable CSS transitions, and every step jumps straight to its end state (no tweening). Input still works.

## 10. Acceptance checklist

- Hero on load: black stage; the ring fades in from black, rises a short way and settles while its blue glow blooms, then stays still. Final state: sparkle logo + "Sapheira" top-left, five centred links, two round icons, the gradient "Sapphires" word behind a large glowing sapphire ring with a faint mirror reflection, vertical tagline on the right, round arrow button on the left, "Add to Cart" pill bottom-centre.
- One scroll: the ring shrinks and drops exactly into the slot of the navy velvet box while the pale section rises; the broken-word headline lines fill from grey to ink/blue top to bottom and the list fades in.
- Next scroll: two tall dark cards rise in. Clicking "Oval Cut" (or scrolling) slides "Royal" away and opens "Oval Cut" to full screen with the ring centred and the nav back.
- Next scroll: the pale section rises, a hand rises from below, the ring shrinks onto its ring finger and becomes part of the hand, then the hand grows and settles left while "Sapheira", the paragraph, "Buy now" and the rule fade in on the right.
- Scrolling back plays every step in reverse. Fast or continuous scrolling never gets stuck and never skips more than one step.
- Mobile (390 × 844) and portrait tablet use the stacked mobile layout; nothing leaves the viewport.
````
