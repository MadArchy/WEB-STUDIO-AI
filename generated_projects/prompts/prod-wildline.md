# Wildline — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Wildline |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | Entertainment |
| **URL Original** | https://motionsites.ai/design/wildlife-series |
| **Slug** | `/design/wildlife-series` |
| **Longitud del Prompt** | 13,015 caracteres |

## Descripción

Free AI website template. A dark, moving site for a wildlife show, with a polar bear on ice by a big pink sun and the words "Last of the ice.".

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# Wildline — a three-episode wildlife series site with portal transitions through the sun (exact recreation prompt)

Build a full-screen, one-page site for an invented wildlife documentary series called **WILDLINE**. One HTML file, vanilla JavaScript, one WebGL canvas per episode, no framework and no libraries. No real brands, people or channels.

The idea: three episodes, one per screen, never scrolled as a page. Each episode is a dark, flat, graphic night landscape: a near-black sky, one huge coloured disc (sun or moon) sitting on a flat horizon, a dark water plane that ripples and reflects, and a real animal standing in front of the disc. The animal is a green-screen video keyed out live in WebGL, so it takes a few real steps (or breaches) every time its episode opens, then holds its final pose. A scroll, swipe, arrow key or a click on the mouse icon jumps to the next episode through a **portal**: the cursor ring stretches into a capsule, flies up into the centre of the disc and fills with the next episode's colour, then a perfect circle opens from the disc centre and the next world grows inside it while the current world flies past the camera.

## Assets (use these exact URLs)

All three plates are 16:9 (2688 px wide) and contain only the landscape: sky, disc, glow, horizon, water, ice / rock. No animal, no text, no UI.

1. **Episode 1 plate, "Last of the ice"**: near-black blue sky; a large flat rose-coral sun (#F8806E) centred and cut by the horizon at 55.4% down, with a soft warm halo; flat black arctic sea with scattered low white ice floes and a long rose reflection column.
   https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261207_085806_4cc260f9-7682-4b72-9290-d930279bda1d.png&w=2688&q=92
2. **Episode 2 plate, "Ghost of the mountain"**: black-navy sky; a large pale blue full moon (#A9C8EE) on the horizon at 54.9% down with a cold glow and thin mist along the waterline; dark still mountain lake reflecting the moon; a low dark rock ledge in the right half where the snow leopard stands.
   https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261207_085908_1d84a715-98b8-4d5b-846e-e151d44ba245.png&w=2688&q=92
3. **Episode 3 plate, "The long song"**: black sky; a large glowing turquoise sun (#33D2CF) on the horizon at 57.1% down; dark ocean with a wide shimmering turquoise reflection.
   https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261207_085951_2819795b-59c3-42f5-b411-5c63dcb16db1.png&w=2688&q=92
4. **Polar bear video** (1920 × 1080, 5.04 s, 24 fps, HEVC, no sound, flat chroma green): a white polar bear with a warm pink rim light walks to the left, slows, turns its head and stops facing the camera. **Play it from 2.0 s** (the first two seconds are never shown), to the end, then hold the last frame.
   https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261207_090924_8b976ac9-755f-4beb-829d-c4e379db11e4.mp4
5. **Snow leopard video** (1920 × 1080, 5.04 s, 24 fps, HEVC, chroma green): a snow leopard with a cold blue rim light and a long thick tail walks left, then turns its head to look at the camera and stops. **Play from 2.0 s**, hold the last frame.
   https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261207_090854_2e2917bb-9e6f-4d23-b3f6-5a27bd1f13a4.mp4
6. **Humpback whale video** (1920 × 1080, 5.04 s, 24 fps, HEVC, chroma green): a humpback whale's head and pectoral fin rise out of the water at an angle, water streaming off it. Play from 0 s, hold the last frame.
   https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261207_090504_b2565a3d-9cf5-4cd5-97e5-7a1bcea42e39.mp4

Fonts (Google Fonts): **Libre Caslon Text** 400 (episode titles), **Manrope** 400 / 500 / 600 (everything else).

## Episode data

| # | Title (3 lines) | Body | Caption (right, 2 lines) | Colour | Horizon | Disc radius | Animal feet line | Video placement in the 16:9 frame (x, y, w, h) |
|---|---|---|---|---|---|---|---|---|
| 1 | Last / of the / ice | In a warming world, the Arctic is changing faster than ever. Follow the last generation of polar bears as they fight for a future on vanishing ice. | An Arctic story / at the edge of tomorrow | #F8806E | 0.554 | 0.119 | 0.581 | 0.496, 0.276, 0.347, 0.347 |
| 2 | Ghost / of the / mountain | High above the clouds, a solitary predator roams. In the silence of the peaks, survival is a story written in shadows. | In the shadow of the peaks, / the snow leopard endures. | #A9C8EE | 0.549 | 0.150 | 0.565 | 0.435, 0.232, 0.363, 0.363 |
| 3 | The / long / song | Beneath the surface, a different world moves in rhythm. Follow the whales as they sing across oceans, and discover what connects us all. | The humpback's journey / at the edge of the deep. | #33D2CF | 0.571 | 0.155 | 0.578 | 0.301, 0.188, 0.522, 0.522 |

Horizon, feet line and placement are fractions of the 16:9 plate (y down from the top); the disc radius is a fraction of the plate width. Placement maps the whole video frame onto that rectangle of the plate.

## Page structure

- Body and every slide background **#121213**; `overflow: hidden`; the native cursor is hidden everywhere.
- `#app` fixed full screen. Each episode is a `section.slide` (absolute, inset 0, background #121213, `will-change: clip-path`) holding a `.in` wrapper (absolute, inset 0, `will-change: transform`) that contains: the WebGL canvas (full size), the title block, the caption block and the play button. Only the active slide is visible; others are `visibility: hidden`.
- **Plate fit**: the 16:9 plate is cover-fitted to the viewport and centred: scale = max(W / 16, H / 9).
- **Disc centre** (used for the play button and the portal): x = 50% of the fitted plate; y = plate top + (horizon − radius × 16/9 × 0.38) × plate height.

### Type and UI (sizes at 1600 × 900, all in vw with vh caps)

- **Title** `.tx`: left 10.3%, top 24%. Libre Caslon Text 400, min(4.45vw, 8vh), line-height 0.98, letter-spacing −0.015em, white, three lines. Body under it: margin-top 2.4vh, Manrope min(0.74vw, 1.35vh), line-height 1.75, 62% white, width min(15vw, 27vh).
- **Caption** `.cap`: right 5.4%, top 41%, flex row, gap 1.6vw. Two right-aligned lines, Manrope min(0.72vw, 1.3vh), line-height 1.75, 82% white; then a vertical counter: the episode number, a 1.4vw × 1px rule at 40% white, and the total "3" at 50% white.
- **Play button** on the disc centre: a circle min(6.6vw, 11.6vh) with a 0.16vw white border and a small white triangle (32% of the button, nudged 8% right). Hover scales to 1.08 with a springy cubic-bezier(.3, 1.5, .5, 1) over 0.35 s.
- **Fixed chrome** (z-index 20, same on all episodes):
  - Hamburger: top-left (7.2%, 7.2%), three 1.5px white lines at 100%, 80% and 60% width, 4px apart.
  - Logo: a hollow white rounded square at the top centre, 6.6% down, min(2.1vw, 3.8vh), border min(0.3vw, 0.55vh), radius 0.2vw.
  - Top right (7.2% from the right, 6% down), Manrope 600, min(0.7vw, 1.25vh), letter-spacing 0.06em: an outlined "ALL EPISODES" box (1px 35% white border, padding 0.9vh 1.1vw; it inverts to white with dark text on hover), "EN", and a small four-bar sound icon.
  - Bottom left (7.2%, 6.2%): Facebook, Instagram and YouTube glyphs at 90% white, gap 1.3vw.
  - Bottom centre (5.8% up): a mouse outline (1.5px white, rounded) with a small wheel line that slides down and fades on a 1.8 s loop. Clicking it goes to the next episode.
  - Bottom right: "TERMS & CONDITIONS | PRIVACY | COOKIES", Manrope min(0.62vw, 1.1vh), letter-spacing 0.05em, 45% white, white on hover.
- **Cursor**: a 22 × 22 px white ring (1.5px border, radius 11px) that follows the pointer with 25% easing per frame. Inside it sits a fill disc (inset 2px) that is transparent at rest.

## WebGL scene (one fragment shader per slide)

Inputs: plate texture P, video texture A, viewport size, time T, the fitted plate rectangle, horizon HZ, feet line FOOT, the video placement V, and a small animal parallax offset O. For each pixel, f is its position inside the fitted 16:9 plate (0–1).

- **Water ripple** below the horizon only, fading in over the first 5% below it: fp.x += sin(f.y × 900 + T × 1.7) × 0.0011; fp.y += sin(f.x × 40 + f.y × 300 − T × 1.1) × 0.0006. The plate is sampled at fp, so the sun's reflection column and the floes shimmer; the sky stays perfectly still. Outside the plate the colour is rgb(11, 11, 13).
- **Green key** on the video (sampled at (f − O − V.xy) / V.zw, transparent outside 0–1): k = (g − max(r, b)) / g; alpha = 1 − smoothstep(0.16, 0.40, k). The ground contact shadow is kept: shadow = (1 − alpha) × smoothstep(0.2, 0.85, (0.69 − g) / 0.69) × 0.7. Spill: g = min(g, max(r, b) + 0.02). Premultiplied alpha.
- **Reflection**: below FOOT the keyed animal is mirrored about FOOT, wobbled sideways by sin(f.y × 700 + T × 2) × 0.0018, darkened to 62% and mixed in at 42% opacity, fading out over 0.22 of the frame height below the feet.
- Then the animal is composited over the plate.
- Each new video frame is uploaded as a texture while the clip plays. Canvas resolution is capped at 1.5× device pixel ratio.

## Clip playback

- Each video starts at its start time (2.0 s for the bear and leopard, 0 s for the whale), plays once at normal speed and holds its last frame. Muted, `playsinline`, `crossOrigin = "anonymous"`.
- The first episode's clip starts as soon as it can play.
- When a portal to an episode begins, that episode's clip is rewound to its start time and starts playing **immediately**, so the animal is already moving inside the opening circle. The outgoing episode's clip is paused once the portal finishes.
- No still image of the animal is ever shown, only the video (so there is never a jump from a still to the video).
- Hidden episodes are drawn once in the background as soon as their plate and first video frame have loaded, so the first portal never stalls on texture upload.

## Portal transition (1.41 s, driven by requestAnimationFrame)

Triggered by wheel (accumulated |deltaY| > 40, reset after 400 ms idle), ArrowDown / ArrowRight / Space (next), ArrowUp / ArrowLeft (previous), a vertical swipe over 40px, or the mouse icon. It wraps around from 3 to 1. Ignored while a portal is running. P is the current episode's disc centre.

1. **Capsule, 0 to 0.36 s**: the cursor ring travels from where it is to P with easeInOutCubic. Meanwhile its height grows from 22 to 42 px and back, following sin(π × progress), with the top margin adjusted so it stays centred. The fill disc fades in from 0.12 s over 0.15 s in the next episode's colour. The cursor hides at 0.38 s.
2. **Circle, 0.36 to 1.41 s** (u from 0 to 1 over 1.05 s): the incoming slide is placed on top and clipped with `clip-path: circle(r at P)`. r runs from 0.16 × the disc radius to the distance from P to the farthest corner (× 1.02), eased with cubic-bezier(0.6, 0, 0.18, 1): a slow start and a long, soft landing. The edge is crisp. Because the incoming slide's background is #121213, its own black surround shows as a dark ring inside the outgoing sun.
3. **Outgoing world**: its `.in` scales from 1 to 2.6 around P, eased with cubic-bezier(0.5, 0, 0.25, 1) over 0.30 to 1.41 s, so it flies past the camera. Its title also slides left by 9% of the width and its caption slides right by 7%: the type travels faster than the scene (parallax). Its play button fades out between 0.2 and 0.32 s.
4. **Incoming world**: its `.in` scales from 0.42 to 1 around P with easeOutCubic over the first 60% of u, so it settles early while the circle is still opening. Its title glides in from +6% of the width and its caption from −4%, with easeOutCubic over 85% of u. Its play button fades in between u 0.55 and 0.85.
5. **End (1.41 s)**: the outgoing slide is hidden and reset, the clip-path is removed and the cursor returns to the pointer as a plain ring.

## Idle motion

- **Type drift**: the title block drifts sin(t × 0.32) × 12 px horizontally; the caption drifts the opposite way at half that amount.
- **Pointer parallax** (pointer eased toward its target with factor 1 − 0.04^dt): the title shifts −26 px × (pointer x − 0.5) and −12 px × (pointer y − 0.5); the caption −16 px and −8 px; the animal shifts −0.6% × (pointer x − 0.5) and −0.3% × (pointer y − 0.5) of the plate inside the shader. The plate, disc and play button stay put, so type, animal and landscape read as three depth layers.
- Water ripple and reflection run continuously.

## Responsive

- **Portrait** (aspect ratio ≤ 1/1): title at left 7%, top 12%, 9vw; body 2.6vw, 60vw wide; caption moves to the bottom right (7%, 16% up) at 2.4vw with a 3vw counter; top-right items 2.4vw with a 4vw gap; legal links and socials hidden; play button 14vw. The plate is still cover-fitted around its centre, so the disc and animal stay in the middle.
````
