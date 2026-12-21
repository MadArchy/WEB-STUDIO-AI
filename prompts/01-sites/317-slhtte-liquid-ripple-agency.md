# Slhtte — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Slhtte |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | Agency |
| **URL Original** | https://motionsites.ai/design/liquid-ripple-agency |
| **Slug** | `/design/liquid-ripple-agency` |
| **Longitud del Prompt** | 11,363 caracteres |

## Descripción

Free AI website template. A black and white agency hero: three photos melt like liquid under the cursor while a large mixed-type wordmark inverts over them.

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# Slhtte: liquid ripple agency hero

Build a single-screen hero for a fictional creative agency called **slhtte**. It is strictly black, white and neutral grey. Three black and white portrait photos stand in a row on pure black. They are perfectly still and rectangular until the pointer moves; then they melt like liquid, their edges pull into the black gaps and break into drops, and they calm down again in under two seconds. A large lowercase wordmark lies across all three photos and inverts live against whatever is behind it. Thin, dull dashed circles and lines sit over everything like a drafting guide.

Deliver one HTML file with inline CSS and JavaScript, no libraries. The effect needs WebGL 2. Everything below is exact.

## 1. Assets

Three portrait photos, each 1050 x 1406 px, loaded with `crossorigin="anonymous"` so WebGL may read them:

1. **Left, cape.** A tiny woman in black at lower left, wearing an enormous pale pleated cape on a cracked salt flat under a cloudy sky. Alt: "A small figure on a cracked salt flat wearing an enormous pleated cape".
   `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261221_074548_50dfb81b-caf3-4f79-824c-cf516f42071f.png&w=1050&q=85`
2. **Middle, flower.** A near-black flower folded from pleated fabric on flat #EBEBEB. Alt: "A black flower folded from pleated fabric".
   `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261221_074547_eeab1fd2-eaf5-4a92-ae5f-03829f1a32b6.png&w=1050&q=85`
3. **Right, braids.** A woman in left-facing profile with sculptural braids and a black turtleneck on mid-grey. Alt: "Profile portrait of a woman with sculptural braided hair".
   `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261221_074546_75f93862-a7f3-41e4-9c46-5a70ae0194f9.png&w=1050&q=85`

Show every photo in pure greyscale (luminance weights .2126, .7152, .0722), both as an image and inside the canvas.

## 2. Fonts (Google Fonts, latin)

- **Inter Tight** 400, upright and italic: all small text and the sans letters of the wordmark. `https://fonts.googleapis.com/css2?family=Inter+Tight:ital,wght@0,400..700;1,400..700&display=block`
- **Playfair Display** 400: the serif letters of the wordmark. `https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400..600&display=block`
- **Archivo** 400 at width 113%: "Get in touch" only. `https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,300..700&display=block`

Fallbacks: Helvetica, Arial, sans-serif; Georgia for the serif. Antialiased font smoothing.

## 3. Colours

Background #000000. Text, lines and the active link bar #FFFFFF. The only greys come from the photos and from line opacity.

## 4. Frame and units

The hero is 100svh tall and the full width, overflow hidden, its own stacking context. All desktop sizes use one unit **u = the smaller of (100vw / 1440) and (100svh / 900)**. Numbers below are in u unless marked px. Corner text is anchored to the viewport edges; the photo row, wordmark and guides are centred.

Layer order from back to front: photo images, canvas (covers the hero, ignores the pointer, hides the images once it is ready), wordmark, guides, text.

**Photos.** Each 396 wide and 504 high, gaps of 102, the row centred horizontally, its top edge 294 above the vertical centre. At 1440 x 900 they span x 24-420, 522-918 and 1020-1416, y 156-660. Object-fit cover.

**Wordmark.** The text "slhtte" as six separate letters in this order of styles: s italic sans, l upright sans, h serif, t upright sans, t italic sans, e serif. Font size 228, serif letters at 1.06 times that, line height 1, baseline aligned, gap .066em between letters. Centred at x 50%, y 41 above the vertical centre. White with **mix-blend-mode: difference**. No pointer events, not selectable. At 1440 x 900 it is about 636 px wide, so its first and last letters just touch the outer photos.

**Guides.** An SVG with a 1440 x 900 viewBox, scaled by u, centred, overflow visible. White 1 px non-scaling strokes, dash 6 and gap 4.5, no fill. Keep them dull:
- Inner circle, centre 720,450, radius 507: opacity .48
- Outer circle, same centre, radius 680: opacity .24
- One vertical line at x 720 and two 45 degree diagonals through the centre, running far past the frame: opacity .18
- Two horizontal lines across the full width: opacity .15. Place them by measuring the wordmark: one exactly on the baseline of its upright sans letters, one on their x-height. Recalculate on resize.

**Small text.** Uppercase, 16.6 size, 19.4 line height, never under 11 px and 14 px. All small text also uses difference blending, so it turns dark if a melted photo passes behind it.
- Top left (24 from the left, 17 from the top), stacked links: HOMEPAGE, ABOUT US, SERVICES, CASE / STUDIES (one link over two lines), CONTACT
- Top centre, two centred lines: IDENTITY CUT TO SHAPE / FOR MOVING BRANDS
- Top right (24 from the right), right aligned links: ENGLISH, ICELANDIC, FRENCH
- Bottom left, 65 from the bottom, size 14.6: ALL RIGHTS RESERVED
- Bottom right, 65 from the bottom, size 16: SLHTTE AGENCY © 2026

**Link list.** 21 from the left, top edge 219 below the vertical centre, 210 wide (at least 150 px), sentence case, size 14.4 (at least 11 px). Five rows of 23.4 (at least 16 px): Showreel, Journals, Studio, Contacts, Archive. Each has a thin north-east arrow, 11 square with a 1.3 stroke, at the right end. One white bar, a row high minus 2 at top and bottom, marks the active row. The bar uses difference blending inside an isolated group, so text under it turns black, even halfway through a move.

**Contact.** Bottom centre, 65 from the bottom: "Get in touch" in Archivo, size 46.5 (at least 24 px), line height 1.12, letter spacing -.005em. Below it, WE ARE READY TO TALK, size 15.4, line height 20.

## 5. The liquid effect

Two passes per frame on one WebGL 2 canvas. Canvas pixel ratio is at most 2, and at most 3000 px wide.

**Pass 1, ripple field.** Draw into a half-float texture at half the CSS size, cleared to zero, with additive blending. Each live ripple is one soft disc, drawn as an instanced quad. The brush value depends on the distance r from its centre (0 to 1). First distort r by multiplying it with 1 + .07 sin(3a) + .05 sin(5a + 1.7), where a is the angle. The value is a smooth fall from 1 at r = .5 to 0 at r = 1, multiplied by a mix that goes from .45 at the centre to 1 at r = .55. Overlapping ripples add up and may exceed 1; that is what creates the marbled shards.

**Ripple life,** with t in seconds since it was dropped:
- Diameter = 600 - 410 e^(-t/.9) px, times the scale
- Strength = .5 e^(-t/.33), eased smoothly to zero between 2.0 and 2.6 s, then removed
- It turns .5 radians per second; each new ripple starts 2.4 radians further round than the last
- Scale = the photo height in px / 500, limited to .45-1.8

**Pass 2, scene.** For each pixel read the field value v. Shift the sampling point by (sin(2πv), cos(2πv)) times v times 150 px times the scale. The value is both the angle and the distance, which gives curling liquid instead of a simple bulge. At the shifted point, draw whichever photo rectangle it falls in, with cover fitting, or black outside all of them. Use the real page rectangles of the three photos. Fade the photo edges over one screen pixel using the derivatives of the shifted position, so melted edges stay crisp and never jagged, and sample mipmapped textures with explicit gradients.

**Dropping ripples.** Listen on the whole window. Drop one ripple at the pointer for each move of more than 1 px, at most one every 15 ms on any display, and at most 160 at once. Mouse and pen use pointer moves; touch uses touchstart and touchmove with passive listeners, so the page still scrolls.

**Resting.** When no ripples are left, stop the animation loop. At rest nothing moves. Schedule only one animation frame at a time.

**Timing to match.** After a 0.7 s sweep across the row, the melting peaks around 1 s, is down to about two thirds at 1.6 s, a third at 2 s and gone by 3 s.

## 6. Load sequence (once)

1. Wait for the fonts and the three decoded photos. Clean photos and guides are visible at once.
2. Wordmark letters fade in and rise by .12em, 900 ms each, first after 100 ms, 45 ms apart, easing cubic-bezier(.2, .7, .2, 1).
3. All small text, the link list and the contact lines fade in and rise by 10 px, same duration and easing, first after 200 ms, 22 ms apart.
4. 900 ms after start, one automatic ripple sweep crosses the photos in 1.3 s. It follows a smooth quadratic curve through the three photo centres, starting and ending a little outside them. In a row it also waves up and down by 22% of the photo height (sine of 6.8 times progress).
5. If loading takes over 4 s, show the text anyway.

## 7. Interactions

- **Pointer over the page:** ripples as above. The wordmark never moves; only its inversion changes.
- **Link list:** the white bar slides to the hovered or focused row in 450 ms with cubic-bezier(.22, 1, .36, 1), and returns to Studio on leave.
- **Main and language links:** the others fade to 45% in 250 ms while one is hovered.
- **Keyboard focus:** a 1 px dashed white outline, 3 px away.

## 8. Other screens

**Upright phones (aspect ratio 1:1 or taller, under 600 px wide).** Height is 100svh or 720 px, whichever is larger. Let p = the smaller of 100vw / 390 and height / 844; text t = 12.5p (at least 11 px); rows 23p (at least 24 px); margin 18p (at least 16 px).
- Links top left with CASE STUDIES on one line, languages top right, tagline right-aligned under the languages, ending level with CONTACT
- Photos in a zigzag, all whole: cape top left, flower on the right at mid height, portrait bottom left, 18 px between the two left photos. Photo height is 47.5% of the free area between the top text and the link list, ratio 1 : 1.27
- Wordmark centred on the zigzag across all three, size 29.5vw or 72% of the photo height, whichever is smaller
- Link list 58vw wide, then the centred contact lines ("Get in touch" at 30p), then both footer texts on one line
- Guides centred on the wordmark, 1440 units = 100vw x 1440 / 880
- The opening ripple travels from photo centre to photo centre along the zigzag

**Upright tablets (same shape, 600 px and wider).** The three photos stand side by side: gaps 3.4vw, equal widths filling the margins, height 1.42 times the width, wordmark 21.5vw. The rest is as on phones.

**Sideways phones (landscape, 540 px high or less).** Menus become single rows at the top, the tagline is hidden, photo height is 100svh - 142 px at y 44, the wordmark is 42% of that height, the link list becomes two columns of 24 px rows (the bar moves in both directions), and the footer texts stack at the bottom right.

**Touch screens in landscape, taller than 540 px.** Menu and link rows are at least 24 px high.

No sideways scrolling at any width from 320 to 2560 px.

## 9. Reduced motion and fallback

With `prefers-reduced-motion: reduce`: no entrance, no opening sweep, no ripples, no bar or fade transitions, only the clean still page. If WebGL 2 is missing or its context is lost, hide the canvas and show the plain photos.
````
