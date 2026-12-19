# Ostara — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Ostara |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | Food & Drink / Restaurant |
| **URL Original** | https://motionsites.ai/design/aged-cheese |
| **Slug** | `/design/aged-cheese` |
| **Longitud del Prompt** | 16,775 caracteres |

## Descripción

Free AI website template. A dark, rich site for an aged cheese maker, with a round cheese and flying flakes above a black stone under "Aged in Dark & Quiet.".

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# Cave Ostara: aged-cheese 3-section scroll page

Build a single-file, full-screen, 3-section luxury landing page for a fictional cheese affineur called **Cave Ostara**. The page never scrolls natively. Each wheel gesture, swipe or arrow key slides the whole page up or down exactly one full-screen section, and every section plays its own food video when it arrives:

1. **The Ageing** (near-black cave): an aged cheese wheel with one wedge cut out floats and bobs above a rough black stone slab. Honey-gold leaf flakes drift around it on a seamless loop, and a giant muted headline sits behind it.
2. **The Separation** (warm ivory): the whole wheel rides in with the page, then cracks into five fanned wedges as the section settles. Amber honey ribbons swirl around the wedges, and a giant black headline reveals letter by letter behind them.
3. **The Board** (dark): two wedges and a block of honeycomb drop onto a round black stone board with a honey pool, and gold flakes burst up. There is a copy block on the left and a giant gold tagline along the bottom.

Mood: a dark–light–dark rhythm, a "gallery of food" feel where one product is treated like jewellery, huge condensed serif words behind the object, and small tracked sans-serif caps for the UI.

---

## 1. Fonts (Google Fonts)

```
https://fonts.googleapis.com/css2?family=Noto+Serif+Display:wdth,wght@62.5..100,100..900&family=Montserrat:wght@400..700&family=Inter:wght@400..600&display=block
```

- **Noto Serif Display** (variable width and weight) for all display serif text.
  - Headlines use `font-stretch:72%; font-weight:620; line-height:1; letter-spacing:-.005em; white-space:nowrap; text-transform:uppercase`.
  - The S3 title uses `font-stretch:76%; font-weight:560`.
  - The logo and monogram use `font-stretch:80%; font-weight:500; letter-spacing:-.04em`.
- **Montserrat** for every label, nav link, button and CTA, always uppercase with wide tracking.
- **Inter** only for the S3 body copy.
- Wait for `document.fonts.ready` (2.5 s timeout) before the first layout, so the letter-split headlines measure correctly.

## 2. Colours

| Token | Hex | Use |
|---|---|---|
| S1 stage | `#0b0803` | section 1 background |
| S1 floor | `#16120a` → `#15110a` | floor band from y 770 (design px), 36 px soft top edge |
| S2 stage | `#f2ebd9` | section 2 background |
| S3 stage | `#100d02` | section 3 background (matches the S3 video's own stage) |
| Ink | `#1b170a` / `#14110a` | S2 logo, label / S2 headline |
| S1 headline | `#40301d` | muted bronze, sits back behind the cheese |
| Cream | `#f3ede0` | nav text, labels, buttons on dark |
| S3 title / body | `#f1ebdc` / `#efe8d8` | |
| Gold | `#c2a670` | logo "CO", monogram, CTA underline, link hover |
| Chat button | `#b49766` fill, icon stroke `#2a2114` | |
| Tagline gradient | `#b39c6c` → `#8b7448` (top to bottom) | `background-clip:text` |
| S2 floor shadow | `rgba(70,55,30,.30)` → `.12` at 55% → 0 | radial ellipse, `blur(6px)` |

## 3. Assets (direct Higgsfield result links: do not re-encode or re-host)

Videos are 1920×1080, 25 fps, 5.2 s (130 frames), with no audio. Load each with `crossOrigin='anonymous'`, `muted`, `playsInline`, `preload='auto'`.

- **v1** (S1 loop: wheel bobbing over the slab, flakes drifting; flat chroma-green background #00B140):
  `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261207_101100_be181c71-43a7-49fb-9163-74f738ce90b0.mp4`
- **v2** (S2 split: whole wheel cracks into five fanned wedges, honey ribbons, flakes; chroma-green):
  `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261207_101106_06ae99a9-ec0e-4c96-a16c-732b1b7be740.mp4`
- **v3** (S3 plating: wedges + honeycomb fall onto the stone board, flake burst; on the dark stage, no key):
  `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261207_101115_c5e37ed3-30ee-4cbb-aa8e-8ce0c85928b7.mp4`

Stills (posters and reduced motion) all go through the image proxy `https://images.higgs.ai/?default=1&output=webp&url=<encodeURIComponent(result url)>&w=1920&q=85`. The base is `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/`:

- `p1`: `hf_20261207_100602_f6aa3c5b-8b20-43d7-bb29-bcbc21d50734.png`. S1 wheel + slab + flakes on green (v1 first frame).
- `p2`: `hf_20261207_101008_887ccbed-ae6e-4b1d-b420-4ecac16f72d8.png`. Whole wheel on green (v2 first frame).
- `p2e`: `hf_20261207_100827_d2632668-9a7d-406c-b337-b6bf1a029ac4.png`. Fanned wedges on green (v2 last frame).
- `p3`: `hf_20261207_100834_3b223815-0126-4e4c-b443-b35393ccab6b.png`. Empty board (v3 first frame, the video poster).
- `p3e`: `hf_20261207_100612_9b2499f5-9b04-4921-978c-6268d672717f.png`. Plated board (v3 last frame).

## 4. Page structure and scaling

- `html, body { height:100%; overflow:hidden; overscroll-behavior:none }`.
- `#pages` is `position:fixed; inset:0`, holding three `.sec` sections stacked at top 0, 100vh and 200vh (use a `--vh` variable set from `innerHeight`).
- Each section has `overflow:hidden` and its own background colour.
- Each section contains a **design frame**: `.frame`, 1440 px wide, `transform-origin:0 0`, with every element absolutely positioned in design px.
  - Frame heights: **S1 885, S2 848, S3 813**.
- **Desktop scaling** (width > 820 and aspect ≥ 0.8):
  - `k = min(VW/1440, VH/H)`, `x = (VW−1440k)/2`, `y = (VH−H·k)/2`, `transform: translate(x,y) scale(k)`. The frame is "contained", and the stage colour fills any spare band.
  - The section background, the S1 floor (1600 px tall, extending 200 px past both sides), the keyed canvases (wider than 1440) and the S3 video stage all blend seamlessly into the band.
  - Set `--ox = x/k` and `--oy = y/k` on the frame, and pin the UI to the real window edges with the CSS `translate` property:
    - nav logo, divider, brand and S2 logo: `translate: -ox -oy`
    - nav links, pill and burger: `translate: ox -oy`
    - S3 monogram: `0 -oy`
    - S2 label and headline, S3 label, title, body and button: `-ox 0`
    - CTA and chat button: `ox oy`
    - S3 tagline: `0 oy`
- **Headline fit**: after layout, measure each headline's ink width with a Range. If a line is wider than its slot, shrink its font size proportionally:
  - S1 pair: 1330 px
  - S2 pair: 1360 px
  - S3 tagline: 1330 px
  - A pair of lines always shares one size, and line 2's top is recomputed as `top1 + size × 0.8` (S1) or `× 0.84` (S2).

## 5. Section 1: "The Ageing" (frame 1440 × 885)

Layer order (back to front): floor → headline → keyed video canvas → label, CTA, chat, nav.

- **Floor**: from x −200 to 1640, top 770, height 1600, `linear-gradient(#0b0803, #16120a 36px, #15110a)`.
- **Headline**: two lines centred on the full 1440 width, Noto Serif Display condensed, **157 px**, colour `#40301d`, uppercase.
  - Line 1 "AGED IN DARK", top 150.
  - Line 2 "& QUIET.", top 276.
  - The cheese covers most of line 2, as intended.
- **Keyed canvas** (`#k1`): left −66.3, top 0, 1572.6 × 885. It shows v1 through the chroma keyer (§8).
  - The wheel sits centred around x ≈ 720, y ≈ 400–650, and the slab spans x ≈ 330–1070, y ≈ 670–860.
- **Label**: "SECTION 01 — THE AGEING", centred, top 121, Montserrat 19.5 px / 500, tracking .11em, cream.
- **CTA**: "ENTER THE CELLAR" + chevron SVG (9×15, stroke 1.6, path `M1.5 1.5l6 6-6 6`, gap 14).
  - Left 1032, top 802, Montserrat 18.5 px / 500, tracking .12em, 9 px bottom padding and a 1.5 px gold underline.
  - Clicking it goes to section 2.
- **Chat button**: a 62 px gold circle `#b49766` at (1345, 785), with a speech-bubble outline icon (27×24) in `#2a2114` and three dots. On hover it scales to 1.07 with a springy `cubic-bezier(.3,1.5,.5,1)` over .35 s.
- **Nav** (1440 × 96, all items absolute):
  - Logo "CO" in gold, Noto Serif Display 48 px at (58, 24).
  - A 1 px × 22 px divider `rgba(243,237,224,.55)` at (127, 37).
  - Brand "CAVE OSTARA | AFFINEUR", Montserrat 12.5 px, tracking .2em, cream, at (145, 41).
  - Links "CAVES" (919), "AGEING" (1021) and "ABOUT" (1136) at top 41, 12.5 px, tracking .17em. Hover turns them gold over .3 s. They go to sections 0, 1 and 2.
  - Pill "RESERVE": 119 × 38 at (1206, 29), 1 px border `rgba(243,237,224,.85)`, radius 19. On hover it fills cream with dark text. It goes to section 3.
  - Burger: three 30 × 2 cream bars at y 0 / 8 / 16, positioned at (1357, 39).

## 6. Section 2: "The Separation" (frame 1440 × 848)

Layer order: headline → floor shadow → keyed canvas → logo, label, dots.

- **Headline**: left 38, Noto Serif Display condensed, **172 px**, weight 600, colour `#14110a`.
  - Line 1 "CRACKED OPEN", top 98.
  - Line 2 "AT ITS PEAK", top 242.
  - The wedges overlap the right part of line 2.
- **Floor shadow**: an ellipse at (330, 735), 780 × 60, using the radial gradient from §2, `blur(6px)`.
- **Keyed canvas** (`#k2`): left −34, top 0, 1508 × 848. It shows v2 (first the whole wheel `p2`, then the split).
- **Logo** "CO" in ink `#1b170a`, 48 px, at (58, 27). This section has no other nav.
- **Label**: "SECTION 02 — THE SEPARATION" at (62, 94), Montserrat 21 px / 400, tracking .15em, ink.
- **Pagination dots**: four 12 px rings (1.4 px border, gap 15) at left 673, top 800. The first is filled.

## 7. Section 3: "The Board" (frame 1440 × 813)

- **Video v3**: `object-fit:fill` at left −4, top 0, 1448 × 814, poster `p3`, no keying.
  - The board sits right of centre (x ≈ 450–1380).
- **Nav**: same as S1, plus a centred monogram "CO" in gold, 52 px, at (689, 30).
- **Copy block on the left**:
  - Label "SECTION 03 — THE BOARD" at (50, 308), Montserrat 20 px / 500, tracking .05em.
  - Title "THE BOARD." at (48, 334), Noto Serif Display 79 px, stretch 76%, weight 560, `#f1ebdc`.
  - Body "Three ages, wild honeycomb / and a slow pour of honey." (two lines, with a `<br>` after "honeycomb") at (50, 428), Inter 20.5 px / 29 px, `#efe8d8`.
  - "READ MORE" pill: 187 × 47 at (50, 517), 1.5 px border `rgba(243,237,224,.9)`, radius 24, Montserrat 15.5 px / 500, tracking .14em. On hover it fills cream.
- **Dots**: same as S2 but cream, at top 651.
- **Tagline**: "TASTE WHAT TIME CREATES", centred, top 683, Noto Serif Display 86 px / 600, with the gold gradient text fill.

## 8. Chroma keyer (S1 and S2): one WebGL canvas per section

Draw a full-screen quad, upload the current video (or still) as an RGB texture every frame, and use `premultipliedAlpha:true`. Size the canvas backing store to its on-screen size × DPR (DPR capped at 2).

```glsl
const vec3 K = vec3(.012,.675,.26);              // the green screen colour
vec4 key(vec3 c){
  float d = c.g - max(c.r, c.b);
  float a = 1. - smoothstep(.07, .25, d);         // alpha from green dominance
  vec3 f = a > .004 ? clamp((c - (1.-a)*K)/a, 0., 1.) : vec3(0.);   // un-mix green from edge pixels
  f.g = min(f.g, max(f.r, f.b));                  // clamp leftover spill
  return vec4(f*a, a);
}
void main(){
  vec4 a = key(texture2D(A,uv).rgb), b = key(texture2D(B,uv).rgb);
  float e = step(.004,uv.x)*step(uv.x,.996)*step(.004,uv.y)*step(uv.y,.996);  // drop the clip's 1px border
  gl_FragColor = mix(a, b, m) * e;
}
```

Two texture slots (A, B) plus a mix uniform `m` allow a crossfade. Until a video has a decoded frame (`readyState >= 2`), show its green still (p1 / p2) through the same keyer.

## 9. Motion and interaction (exact timings)

**Section stepping**
- Moving between sections translates `#pages` by `−idx × VH` over **900 ms**, `cubic-bezier(.65,0,.35,1)`.
- Links with `data-go` jump straight to a section.
- Keys:
  - ArrowDown, PageDown or Space: next section.
  - ArrowUp or PageUp: previous section.
  - Home and End: first and last section.

**Wheel stepping**
One gesture equals one section. Never re-arm on wheel silence.
- Normalise the delta: `deltaMode` 1 → ×33, `deltaMode` 2 → ×innerHeight.
- Ignore events with |d| < 1.
- A gap of more than 180 ms between events resets the history and re-arms.
- Keep the last 8 magnitudes. `prev` is the last 4 and `avg` is their mean.
- Re-arm when a magnitude drops below 97% of the previous one (the decay of a flick).
- **Impulse**: armed and (no history, or a > avg × 1.35 + 2). This disarms.
- **Sustained**: history ≥ 2, a ≥ avg × 0.98, a ≥ 8, and ≥ 1100 ms since the last step.
- Steps are at least **1100 ms** apart. A request that comes too early is queued, one deep (the latest direction wins), and fires once the gap has passed.
- Touch: a 40 px vertical swipe is one step (`touchmove` is not passive and calls preventDefault).

**Load (S1)**
- Once fonts are ready: layout, then add `body.ready`.
  - Label, CTA, chat and nav have `.fade`: they go from opacity 0 / translateY 14 px to visible over .9 s, ease-out / `cubic-bezier(.2,.7,.2,1)`.
- Headlines are split into one inline-block `<span>` per character (spaces become `&nbsp;`). Each starts at opacity 0, blur 8 px, translateY .06em, then transitions to clear over .55 s.
  - S1 line 1 starts at 0.15 s with a 35 ms per-letter stagger.
  - Line 2 starts at 0.45 s with a 35 ms stagger.
- v1 plays immediately.
- Failsafe: after 3.5 s, everything is forced visible.

**S1 seamless loop**
- Use two `<video>` players on v1.
- When the current player reaches **122/25 s − 0.2 s**, start the other one from 0 and crossfade the keyer from A to B over **0.2 s**. Then pause the old one and swap. Frame 122 matches frame 0, so the loop shows no seam.
- S1 videos pause while another section is on screen and resume on return.

**Entering S2** (all timers cleared on every step)
- Reset both headline lines (hidden, delays 0), pause v2 at 0, and show the whole wheel.
- At **450 ms** (half the slide) v2 starts playing, so the wheel rides in whole and cracks into five wedges as the section settles (the split peaks about 0.4 s into the clip). It then drifts and holds the last frame.
- At **495 ms** line 1 "CRACKED OPEN" reveals left to right, 30 ms per letter.
- At **780 ms** line 2 "AT ITS PEAK" reveals with the split, 30 ms per letter.

**Entering S3**
- v3 restarts at 0 at the start of the slide with `playbackRate = 1.35`. The wedges fall while the page is still sliding and land about 0.4 s after it arrives, then the honeycomb drops and the flakes burst. It holds the last frame.

**Going back up**
- The slide reverses, and each section's entrance replays every time it is entered.

**Render loop**
- A single requestAnimationFrame loop ticks the S1 loop logic.
- It redraws keyer 1 only while S1 is on screen and keyer 2 only while S2 is on screen (read the live translateY of `#pages`).

## 10. Mobile and tablet (width ≤ 820 or aspect < 0.8)

- The frames scale by `k = VW / DW`, where DW = **780** design px on phones (< 600 wide) and **1050** on tablets. Each frame is centred on design x 720, top 0, and its height becomes VH / k.
- Nav: only the logo (62 px at the left edge + 40, top 34) and the burger (scaled 1.35 at the right edge − 40, top 52). Links, pill, brand, divider and monogram are hidden.
- Content blocks are centred vertically by `top = max(min, (Hd − blockHeight)/2 + 20)`, where Hd = VH/k.
- **S1**:
  - Label 27 px.
  - Headline fitted to DW − 110, with line 2 at size × 0.8 below line 1.
  - The keyed canvas sits so that its y 150 aligns with the headline top, and the floor follows the slab.
  - The CTA moves to the bottom-left (25 px, 118 from the bottom), and the chat button (74 px) to the bottom-right.
- **S2**:
  - Label 26 px at the left edge.
  - Headline fitted to DW − 100.
  - The canvas is scaled `min(1, (W+180)/1150)` from its top centre, with its top at `headlineTop + 1.7 × size − 210`.
  - The shadow and dots follow the canvas scale.
- **S3**:
  - The copy block sits at the left, top of the block: label 26 px, title 104 px, body 30/42 px, button 250 × 64 at 21 px.
  - The video is scaled `min(1.05, (W+160)/980)` and shifted so the board's centre (design x 915) sits on the screen centre.
  - Dots go 650 × scale below the video top, then the tagline (fitted to DW − 50).

## 11. Reduced motion

With `prefers-reduced-motion: reduce`:
- No videos play.
- S1 shows the keyed still p1.
- S2 shows the keyed final wedges p2e, with both headline lines visible at once.
- S3 shows the plated still p3e as the poster.
- Section changes are instant (0 ms), all letter and fade transitions are off, and everything is visible.
- A change to the media query reloads the page.

## 12. Accessibility and details

- Sections carry aria-labels ("The ageing", "The separation", "The board"). The nav is `<nav aria-label="Main">`, the chat link has `aria-label="Chat"`, and the burger has `role="button"` and `aria-label="Menu"`.
- Links with `href="#"` that have no `data-go` call preventDefault.
- The native cursor is never hidden.
- Window resize re-runs layout (debounced 60 ms) and keeps the current section in place.
````
