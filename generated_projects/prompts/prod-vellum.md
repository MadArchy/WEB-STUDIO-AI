# Vellum — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Vellum |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | Stores & Fashion / E-commerce |
| **URL Original** | https://motionsites.ai/design/turntable-shop |
| **Slug** | `/design/turntable-shop` |
| **Longitud del Prompt** | 9,893 caracteres |

## Descripción

Free AI website template. A purple 3D fashion shop where a model in a black satin dress turns on a glowing stand, with color choices, sizes and the price…

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# Turntable Shop — drag a light ring to turn the model 360° and recolour the dress live (exact recreation prompt)

Build a one-screen product hero for an invented fashion label called **VELLUM**. One HTML file, vanilla JavaScript, one WebGL canvas, no framework and no libraries. No real brands and no real people: the model is generated.

The idea: a "spatial" shop. A model stands on a glowing light ring in a dark plum gallery. Frosted glass panels float around her at different depths. The visitor drags anywhere to turn her through a full 360°, she also turns gently toward the cursor on her own, six swatches recolour the dress on her body at every angle, and every glass panel can be picked up and thrown.

## Assets (use these exact URLs)

1. Turn film (1920×1080, 25 fps, 10 s, no audio; locked camera; the model on the light ring makes exactly one full turn: front, profile, back, other profile, front. She wears a vivid green satin slip dress, which is there only so the page can recolour it): https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261204_070611_4f04603a-f452-4fb8-a3f3-4691ebfa8d61.mp4
2. Room still with the model in the green dress (16:9, 2688 px; the film's first and last frame, sharper; this is what the canvas draws): https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261204_070533_a69445a3-6cf8-44a9-a633-2e9e717e4a05.png&w=2688&q=92
3. Same room with the model in a pale ivory dress (16:9, 2688 px; plain-image fallback under the canvas, shown only without WebGL): https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261204_065300_cb932189-e1a5-4fdf-8f5c-d6a4a7a76edb.png&w=2688&q=90
4. The same room, small (480 px; blurred copy used behind every glass panel and as the soft backdrop): https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261204_065300_cb932189-e1a5-4fdf-8f5c-d6a4a7a76edb.png&w=480&q=70
5. The dress on its own (3:4, pale ivory satin slip dress as a floating garment on a flat very dark plum background): https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261204_065735_beafbf72-606f-4962-bc1f-bd87bf28d260.png&w=700&q=88
6. Google Font: Outfit 300, 400, 500, 600. Stylesheet: https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600&display=swap

Total media: 1 video, 4 images, 1 font family. Icons are inline SVG.

## Colours, type, sizing

- Page background #1A1140. All text white. Deep plum #2A1B55 for text on white pills.
- Font: Outfit throughout.
- The page never scrolls. Design at 1400 px wide with 1 rem = 10 px; the root font-size is the smaller of viewport-width / 140 and viewport-height / 78.5, capped at 14 px.

## The room and the model

The room picture is 2688 × 1520. On wide windows it is scaled so its width matches the 140 rem design frame (or the window height, whichever is larger) and centred; a blurred, enlarged copy of the small room image fills any space around it. If the model's head would come within 1.6 rem of the navbar, the whole room shifts down until it clears.

In the picture the model stands in the middle (about 50 % across, head at 12 % from the top, feet at 70 %), on an elliptical light ring on the glossy floor centred at 49.9 % across and 69.8 % down, 29 % of the picture wide and 4 % tall. Her reflection runs below it.

## Glass panels

Every panel is frosted glass without live backdrop blur: inside each panel sits the small room image, sized and offset so it lines up exactly with the room behind, then blurred (1.4 rem), brightened 1.5× and slightly desaturated, with a diagonal white sheen on top, a 1 px white-42 % inner edge, a brighter top edge and a soft dark drop shadow. Corner radius 2.4 rem. Panels fade in on load.

Positions inside the centred 140 × 78.5 rem frame:

- **Navbar**, a glass pill from 25.5 rem to 26 rem from the right edge, 3 rem from the top, 5.3 rem tall: "VELLUM" (2 rem, weight 300, letter-spacing .3 em); links SHOP (underlined, active), NEW, ABOUT at 1.05 rem, weight 500, letter-spacing .1 em, 6.4 rem apart, starting 36.7 % across; right side three line icons: search, account, bag. The bag carries a small white counter that pops in.
- **Copy card**, left: 19.8 rem from the left, 18 rem from the top, 31.7 × 30 rem, turned 13° around its vertical axis and 1.2° clockwise. Headline "Seen from every side." (4.3 rem, weight 500, two lines). Paragraph "The black satin slip dress. Timeless shape, modern feel. Designed for how you move, from day to night." (1.65 rem, 22 rem wide; the colour word follows the chosen swatch). A 9.6 rem hairline below.
- **Garment card**, upper right: 87.8 rem from the left, 13.3 rem from the top, 29.2 × 22.5 rem, turned −6°. Left: the dress on its own, cut out from its dark background and shown in the chosen colour. Right: six round 3.2 rem swatches in two columns: Black #0C0C10, Plum #5A1650, Navy #1C2A6E, Mauve #A5587F, Ivory #EDE6D6, Sage #8A9A82. The selected one has a white ring with a gap; swatches grow 14 % on hover.
- **Buy card**, lower right: 91.4 rem from the left, 38.5 rem from the top, 31 × 22.6 rem, turned −11° and 2.2° clockwise. "$563" (3.4 rem, weight 500) with the colour name small beside it; "Size:" and pills XS, S, M, L, XL (S selected: white fill, plum text); a wide outlined pill button with a bag icon, "Add to bag".
- **Hint**, centred 1.2 rem under the ring: a curved arrow, "Drag to turn 360°", a mirrored curved arrow. It hides while dragging. While the film is being cached it reads "Preparing 360° · 42%".
- **Angle strip**, a glass tray centred 5.2 rem under the ring, 31.2 × 10.4 rem, holding four thumbnails (front, side, back, side). Each shows the full figure, centred, in the current dress colour, with no text on it. The one matching the current quarter-turn has a 2 px white ring; thumbnails lift slightly on hover.

## The 360° turn (the core effect)

1. **Cache the film.** The video element is hidden. Once it can play, play it once at 2× speed and, for every decoded frame, copy only the vertical strip the model lives in (from 40 % to 60 % across, from 9.4 % down to the bottom) into a 320 × 816 texture. About 200–250 frames are kept. Four of them (0, 25, 50, 75 % through) are also kept for the thumbnails.
2. **Draw.** The canvas covers the room picture. It draws the room still, and over the model's strip it draws the cached frame for the current angle (angle ÷ 360 × number of frames), feathered 10 % at the left and right edges and 5 % at the top so the strip melts into the still.
3. **Intro.** When caching finishes she makes one eased full turn (1.5 s).
4. **Drag.** Pressing anywhere outside a panel and dragging turns her: 0.42° per pixel, dragging right moves the side facing the viewer to the right. Releasing keeps the momentum (velocity multiplied by 0.945 per frame). Mouse wheel and the left/right arrow keys turn her too.
5. **Follow.** When nothing is being dragged she turns up to ±26° toward the cursor's horizontal position, eased at 6 % per frame, so the page feels alive before any click.
6. **Thumbnails.** Hovering a thumbnail swings her to that view by the shortest way (0.7 s); clicking does the same faster.
7. **Ring.** A bright white arc about 57° long and a white dot ride the floor ring at her current angle.

## Live dress colour

The dress is filmed green so it can be separated from skin, hair and the purple room. In the shader, for pixels inside the model's strip:
- key = (green − max(red, blue)) ÷ green. The dress mask rises smoothly from key 0.03 to 0.16.
- Where the mask is on, the pixel is rebuilt from the fabric's own shading v (its green value): colour × (0.46 + 1.06 v) + v³ × 0.36 for the satin highlight, plus a faint violet in the shadows from the room.
- Any green left over on edges, in hair strands and in the floor reflection is removed by limiting green to 0.54 × (red + blue).

Fabric colours (linear multipliers): Black .04 .04 .05, Plum .37 .085 .32, Navy .11 .165 .44, Mauve .66 .35 .51, Ivory .96 .90 .80, Sage .54 .61 .51. Changing swatch eases the colour over about a third of a second and also repaints the garment card and the four thumbnails with the same rule. Black is the default. The reflection on the floor changes colour with the dress.

## Other interactions

- **Floating panels.** The three cards and the angle strip drift against the cursor at different depths (up to about 1.3–2.2 rem) and tilt a few degrees with it, eased at 7 % per frame.
- **Throwable panels.** The copy, garment and buy cards can be grabbed and thrown; they spring back to their place (stiffness 0.09, damping 0.82).
- **Sizes** toggle. **Add to bag** turns white and reads "Added ✓" for 1.9 s, the bag counter in the navbar pops in and counts up, and a white toast drops from the navbar: "Mauve · S added to your bag".
- Placeholder links do nothing when clicked.

## Performance rules

- Redraw the canvas only when the angle or the colour changes.
- No live backdrop blur anywhere; the glass is the pre-blurred room image.
- With reduced motion: no intro turn, no cursor follow, no panel drift; the film is not cached and the still is shown.

## Responsive

- Squarer windows (narrower than 1.35 : 1): root scale viewport-width / 104; the navbar spans the width without links; the copy card shrinks to just the headline at the top left; the garment and buy cards stack on the right.
- Phones (narrower than 8 : 10): root scale viewport-width / 44; the room is scaled so the model fills the upper part; the copy card and angle strip hide; the garment card (dress above a 3 × 2 swatch grid) and the buy card sit side by side at the bottom.
````
