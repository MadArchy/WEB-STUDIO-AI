# Meli — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Meli |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | Food & Drink / Restaurant |
| **URL Original** | https://motionsites.ai/design/honey-pour |
| **Slug** | `/design/honey-pour` |
| **Longitud del Prompt** | 5,879 caracteres |
| **Variantes (Appearances)** | Meli, Perfume Pour, Paint Pour |

## Descripción

Free AI website template. A soft, warm honey shop with honey pouring into a glass jar with a cork lid, a bee label and the word "Honey" in elegant type.

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# Honey Pour — honey pours over a glass cube and the cube becomes the jar (exact recreation prompt)

Build a one-screen product hero for an invented raw-honey brand called **Meli**. One HTML file, vanilla JavaScript, one WebGL canvas, no framework and no libraries. No real brands.

The idea: on a warm cream studio background, a thick stream of honey pours down from the top of the page onto a clear glass cube at the left. The honey coats the cube, and the cube transforms in one continuous motion into a hexagonal honey jar with a wooden lid and a bee label, then holds on the jar. The text sits on the right. Three dashes at the bottom switch the honey variety, which recolours the honey in the video live and swaps the text.

## Asset (use this exact URL)

1. **Pour video** (16:9, 1920 × 1080, 8.08 s, 25 fps, no sound). First frame: a clear glass cube centred in the frame with a short honey stream above it. Last frame: the finished jar centred in the frame with a fine thread of honey touching the lid. Background: flat warm cream with a glossy floor reflection.
   https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261207_063151_ca6033b8-8ca9-453f-af87-b8cfc22aab3a.mp4

Fonts (Google Fonts): **Cormorant Garamond** 500 (logo and the big title), **Poppins** 400/500/600 (everything else).

## Video layer

- The video element itself is hidden; each new video frame is drawn into a full-viewport WebGL canvas. Nothing is transparent: the clip is drawn at 100% opacity.
- **Placement**: the video's horizontal centre (where the object is) is placed at 27.5% of the viewport width. Scale = min(viewport width / video width, 1.12 × viewport height / video height), vertically centred.
- **Edge extension**: wherever the canvas is not covered by the video (to the right, and above or below on tall windows) the nearest edge pixel of the video is repeated, so the cream background and the honey stream simply continue to the edge. Below the video the extended floor blends into the page background colour over the next 22% of the video height.
- **Page background colour** is sampled from the video itself (a point at 93% across, 30% down), about rgb(242, 232, 216), and used for the page behind the canvas.
- **Playback**: muted, inline, plays once automatically when it can play through, then stays on its last frame (the jar). It does not loop and never plays backwards.

## Honey varieties (live recolour)

A honey mask is computed per pixel: saturation between 0.2 and 0.52 (smoothstep), multiplied by a warmth test (red minus blue between 0 and 0.12). Only masked pixels are changed, so the cream background, the glass highlights and the paper label stay as they are. The masked colour is raised to a gamma and multiplied per channel, and all values ease to the new variety at about 3.2 per second:

| Variety | Gamma | Multiply (R, G, B) | Accent |
|---|---|---|---|
| Wildflower (default) | 1.0 | 1, 1, 1 | #E89A1C |
| Acacia | 0.62 | 1.10, 1.16, 1.32 (plus 12% desaturation) | #F0CD64 |
| Buckwheat | 1.5 | 0.62, 0.40, 0.30 | #703610 |

Text per variety (the title "Honey" never changes):

- **Wildflower**: eyebrow "RAW WILDFLOWER", subtitle "SLOW BY NATURE", paragraph "Pure, raw honey, harvested from wildflowers in untouched landscapes. Rich in flavor, full of nature's goodness, and crafted the slow, natural way."
- **Acacia**: "RAW ACACIA", "LIGHT AS MORNING", "Pale, delicate and slow to crystallise. Gathered from acacia blossom in early spring, with a clean floral sweetness that melts into tea and fruit."
- **Buckwheat**: "RAW BUCKWHEAT", "DEEP AND MALTY", "Dark, bold and almost savoury. Late-summer buckwheat honey with notes of molasses and toasted grain, made for warm bread, cheese and dark rye."

Switching: click a dash, or press the left/right arrow keys. Each of the three text lines slides up and out inside its own clipping box (0.5 s, staggered by 70 ms), then the new text slides in from below. The small dot on the chat button takes the accent colour.

## Page layout

Sizes are in rem, where 1 rem = 16 px at 1600 × 900 and scales with min(1vw, 1.778vh). Text colour #3B2412.

- **Nav** (8 rem tall, 5.2 rem side padding): logo "Meli" in Cormorant Garamond 500 at 4.1 rem on the left. On the right, links Home (underlined), Our Hives, Shop, Recipes, About at 1.22 rem with 3.5 rem gaps; hovering draws a thin underline from the left. Then a search icon and a bag icon (1.9 rem, 1.5 px strokes).
- **Copy block**: left edge at 57.8% of the width, vertically centred (shifted up 4%), 30 rem wide:
  - eyebrow, 1.36 rem, weight 500, letter-spacing 0.17em, uppercase
  - title "Honey", Cormorant Garamond 500, 9.4 rem, line-height 0.9, letter-spacing −0.025em; slides up out of a clipping mask over 1.1 s on load
  - subtitle, 1.5 rem, weight 600, letter-spacing 0.2em, uppercase
  - paragraph, 1.24 rem, line-height 1.52, colour #6B5646
  - pill button "Shop now": background #5A3214, text #FBF2E2, 1.36 rem, padding 1.05 rem × 2.7 rem; lifts 0.15 rem with a soft brown shadow on hover
- **Pagination**: three dashes centred 3.4 rem from the bottom, each 4.2 rem wide and 0.22 rem thick; the active one is solid dark brown, the others 22% opacity. Hovering a dash thickens it and shows its variety name above it.
- **Chat button**: 5.2 rem dark brown circle at the bottom right with a cream speech-bubble icon and a small accent-coloured dot; scales up slightly with a springy ease on hover.

## Responsive

- **Landscape and near-square** windows use the placement above, so the jar never grows past about a third of the window width and stays clear of the text.
- **Portrait** (narrower than 11:10): the video is centred horizontally and anchored to the top, scaled to at least 60% of the height; the nav links are hidden; the copy block moves to the bottom with 2.6 rem side margins and the title drops to 7.6 rem.
````
