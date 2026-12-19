# Casebook — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Casebook |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | Gaming |
| **URL Original** | https://motionsites.ai/design/casebook |
| **Slug** | `/design/casebook` |
| **Longitud del Prompt** | 32,007 caracteres |

## Descripción

Free AI website template. An interactive detective casebook where a magnifying glass reveals hidden clues and the pages turn between three cases.

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# Casebook — recreation prompt

Give me the superdetailed exact prompt to recreate this page exactly as it is, including the correct asset URL, all elements, animations, and fonts.

Build a single-file HTML page called **Casebook**: a full-screen, game-menu style hero for a fictional detective's case journal. A warm terracotta study room plays as a slow looping video behind everything. Left: a big cream serif title CASEBOOK and an illustrated portrait of a young woman detective in a camel trench coat. Centre-right: a hand-drawn, open sketchbook lying in 3D perspective, tilted away from the viewer, covered with clipped evidence (a torn note, binder clips, a ribbon banner, a suspect card, two polaroids, red pins joined by red string, a brass magnifying glass). The book is fully interactive: the magnifying glass follows the cursor over the pages and reveals hidden cyan ink clues inside its lens, the whole book tilts toward the pointer in real 3D, every clipped item floats at its own depth, and the reader flips through three cases (07, 08, 09) with a real page-turn. Bottom right: two short paragraphs of case copy. Bottom left: gamepad-style controls. No navbar, no extra sections: the page is exactly one screen.

Everything below is measured from the final build. Follow it literally.

---

## 1. Assets (use these exact URLs)

All images are Higgsfield generations served through the images.higgs.ai resizer. Never re-host or crop them: the cut-out objects are drawn as CSS sprites from their transparent sheets.

| Key | What it is | Native size | URL |
|---|---|---|---|
| room | Background still / poster of the study room (warm terracotta wall, window blinds left with light beams, desk lamp and stacked books bottom-left, bookshelf right, hanging plant top-right) | 1344×752 | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261214_034003_29e8ed68-a208-4a3c-8915-9aaf912a08c1.png&w=1344&q=85 |
| roomloop | MAGI-2 video of the same room: light beams sweep, dust drifts. 5.2 s, 25 fps, 130 frames, 1920×1080, no audio. Frames ~121–129 match frame 0 | 1920×1080 | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261214_034208_f6f4ee52-2ecb-451d-a587-61097b6994c8.mp4 |
| portrait | Detective portrait, transparent PNG (shoulders up, short wavy dark-brown bob, camel trench coat with raised collar, calm look, facing slightly right) | 660×876 shown | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261214_034005_ac46948f-615e-4d89-b55f-28328895fd24.png&w=660&q=85 |
| base07 | Open-book spread for Case 07 (both pages as one image): hand-drawn sepia town map of Old Wexmoor with a river and bridge on the left page; on the right page a hand-lettered "CASEBOOK" header, a tree, footprints | 1024×688 | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261214_034007_b4b15e7e-e1ed-48a2-85a0-dc5e5155e508.png&w=1024&q=85 |
| base08 | Spread for Case 08: harbour town map, boats, pier on the left; lighthouse, coiled rope, footprints on the right | 1024×688 | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261214_034013_beb9b956-06b3-4e2a-8ede-ee2f07f7683f.png&w=1024&q=85 |
| base09 | Spread for Case 09: railway station, tracks and steam train on the left; a blank timetable grid and tracks on the right | 1024×688 | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261214_034016_39e9e409-1173-4e6e-bfa3-85a47ad936d7.png&w=1024&q=85 |
| ink07 / ink08 / ink09 | The same three spreads with hidden glowing cyan ink marks added (circles, crosses, arrows, a dotted path) — shown only inside the magnifier lens | 1024×688 | ink07: https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261214_034156_cea30f73-b579-446b-a409-0f2b56f21287.png&w=1024&q=85 — ink08: https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261214_034158_7717ba5f-0d0a-459b-8f22-b887d68c4832.png&w=1024&q=85 — ink09: https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261214_034200_3920ab23-51b1-4bff-852b-fddc1e3f78e4.png&w=1024&q=85 |
| sheetA | Transparent 1024×1024 sprite sheet: magnifier, suspect card 07, photo 07a, photo 07b | 1024×1024 | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261214_034009_57542f19-154a-4c62-84f3-b8fc1f4aa3da.png&w=1024&q=85 |
| sheetB | Transparent sheet: torn note, black binder clip, parchment ribbon banner, two red map pins | 1024×1024 | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261214_034011_8cbe4471-2567-4bf0-9f69-75d50e509a94.png&w=1024&q=85 |
| sheet08 | Transparent sheet: brass pocket watch, suspect card 08 (woman in a wide hat), photo 08a (pier at dusk), photo 08b (lighthouse) | 1024×1024 | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261214_034015_cacc2e5b-668d-4355-ad8b-deeda9d453c8.png&w=1024&q=85 |
| sheet09 | Transparent sheet: brass key with a red tag, suspect card 09 (older station master in a cap), photo 09a (station platform), photo 09b (ticket office) | 1024×1024 | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261214_034054_9e20b0d9-1ac3-4993-94e5-2eb067d44fb9.png&w=1024&q=85 |

### Sprite table (sheet, x, y, w, h in sheet pixels)

Every cut-out is an element whose background is its sheet. With a 1024×1024 sheet and a crop rectangle (x, y, w, h): background-size = (1024 / w × 100)% (1024 / h × 100)%, background-position = (x / (1024 − w) × 100)% (y / (1024 − h) × 100)%, background-repeat no-repeat, aspect-ratio w / h, width 100% of its holder.

| Sprite | Sheet | x | y | w | h |
|---|---|---|---|---|---|
| magnifier | sheetA | 116 | 22 | 275 | 484 |
| suspect07 | sheetA | 530 | 92 | 469 | 329 |
| photo07a | sheetA | 66 | 555 | 382 | 419 |
| photo07b | sheetA | 577 | 556 | 377 | 423 |
| note | sheetB | 24 | 66 | 466 | 392 |
| binder | sheetB | 550 | 175 | 448 | 228 |
| banner | sheetB | 13 | 675 | 487 | 174 |
| pin | sheetB | 639 | 654 | 130 | 202 |
| watch | sheet08 | 28 | 22 | 462 | 462 |
| suspect08 | sheet08 | 524 | 73 | 474 | 383 |
| photo08a | sheet08 | 60 | 532 | 388 | 459 |
| photo08b | sheet08 | 567 | 534 | 388 | 457 |
| key | sheet09 | 12 | 32 | 465 | 438 |
| suspect09 | sheet09 | 516 | 72 | 494 | 371 |
| photo09a | sheet09 | 58 | 512 | 393 | 467 |
| photo09b | sheet09 | 572 | 515 | 386 | 467 |

Preload the base07 image. Preload every base and ink image on start (new Image() for each) so page turns never flash.

---

## 2. Fonts

| Use | Family | Weight | Source |
|---|---|---|---|
| Title CASEBOOK, the leather cover word, the "B" in the back button | Source Serif 4 | 900 (Black) | Google Fonts: https://fonts.google.com/specimen/Source+Serif+4 — https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,900&display=block (latin subset) |
| Body copy and control labels | Open Sans (variable) | 300–800; copy 400, small labels 600, big labels 800 | https://fonts.google.com/specimen/Open+Sans — https://fonts.googleapis.com/css2?family=Open+Sans:wght@300..800&display=swap |
| Banner handwriting "— Case 07 —" | Caveat | 700 | https://fonts.google.com/specimen/Caveat — https://fonts.googleapis.com/css2?family=Caveat:wght@700&display=block |

In the single-file version the three latin WOFF2 files are embedded as base64 data URIs in @font-face rules (Source Serif 4 900 font-display block; Open Sans weight range 300 800 font-display swap; Caveat 700 font-display block). Body font stack: "Open Sans", system-ui, sans-serif. Antialiased font smoothing.

---

## 3. Page setup and colours

- html and body: height 100%, background #7a4526, overflow hidden, margin 0, box-sizing border-box everywhere. Text colour cream #f6ece0.
- Tokens: cream #f6ece0, ink #3a2618, terracotta #a6663b. Title #f7efe4; copy #f8ede2; control icon grey #d6cfc8 with stroke #8b8580 and arrows #77706a; back button red #c9302c; red string #b02a20; cover leather #55392a → #2c1d14 → #3e2a1d; cover gold word #c9a46a; page-block lines #f3e8d5 / #d6c3a6; book board edge #3b2a1f; page-block edges #d9c8b0 and #e6d7c1; lens paper #efe4d4.
- Favicon: an empty data URI so there is no 404.

### Room layer (fixed, full viewport, behind everything)

- A fixed div covering the viewport, overflow hidden, background #8a4f2c with the room image centred, cover, no-repeat (the poster shows until the video has a frame).
- Two muted, playsinline, preload auto video elements with the same roomloop URL, absolutely filling the room, object-fit cover, opacity 0 at start.
- A vignette pseudo-element on top: radial-gradient(120% 90% at 50% 45%, transparent 55%, rgba(40,16,6,.35)).

### Design frame

One 1440×900 frame holds everything except the room. It is fixed at the viewport centre: left 50%, top 50%, translate(−50%, −50%) scale(var(--u)), with --u = min(viewportWidth / 1440, viewportHeight / 900), recomputed on resize. All measurements below are in frame pixels.

---

## 4. Elements (desktop frame, in order)

### Title
H1 "CASEBOOK", absolute, left 86, top 22. Source Serif 4 900, 79px, line-height 1, letter-spacing .022em, colour #f7efe4, text-shadow 0 2px 14px rgba(60,20,4,.35).

### Portrait
Absolute, left 30, top 118, width 404, aspect-ratio 660/876, background the portrait image centred, contain. Mask: linear-gradient(#000 74%, transparent 98%) so the coat fades out at the bottom. Filter drop-shadow(0 18px 30px rgba(50,18,4,.25)). role img, aria-label "Portrait of the detective".

### Copy
Absolute, left 830, top 715, width 568, 16.6px, line-height 23px, colour #f8ede2, text-shadow 0 1px 8px rgba(60,20,4,.35). Two paragraphs, 19px between them. aria-live polite. The text changes per case (section 6).

### Controls
A nav (aria-label "Casebook controls"), absolute, left 88, top 808, flex row, centred vertically.
1. Button "NEXT / PREVIOUS / SKETCH": a 42×42 d-pad icon (a plus shape, path M15 3h12v12h12v12H27v12H15V27H3V15h12z, fill #d6cfc8, stroke #8b8580 1.5) with four small triangles in #77706a, 20px gap, then a two-line label: small "NEXT / PREVIOUS" (Open Sans 600, 14px, line-height 1.05, letter-spacing .02em) over big "SKETCH" (Open Sans 800, 26.5px, line-height 1, letter-spacing −.01em).
2. A separator: 1×42 line, rgba(246,236,224,.28), 42px margin each side.
3. Button "GO / BACK": a 42×42 icon, a circle r 18.5 with a 3px #c9302c stroke and a centred Source Serif 4 900 "B" at 21px in #c9302c, then "GO" small over "BACK" big, same type as above.
Buttons have no background or border, cursor pointer, padding 4px 0. On hover/focus the icon scales 1.12 over .35s cubic-bezier(.2,.9,.3,1.3). Focus-visible: 2px #f3d9b8 outline, offset 6px, radius 6px.

### Book stage
A stage box, absolute, left 400, top 60, 1020×700, perspective 1428.4px, perspective-origin 528.7px 295.8px.

Inside it, the book: absolute, left 78.7, top −6.7, 900×605, transform-style preserve-3d (and every descendant preserve-3d), transform-origin centre. Its pose was fitted to the design so the book's four corners land exactly where the reference draws them:
transform = rotateZ(−11.131deg) rotateX(19.846deg + tiltX) rotateY(22.04deg + tiltY) scale(0.984).

Book layers, back to front:
- Shadow: inset 18px −6px −22px 26px, translateZ(−40px), rgba(40,14,4,.55), radius 18, blur(26px), transform-style flat.
- Three edge slabs to give the page block thickness (all radius 10): board #3b2a1f at translateZ(−9px) with inset 6 −3 −7 3; pages #d9c8b0 at translateZ(−6px), inset 4 −2 −5 2; pages #e6d7c1 at translateZ(−3px), inset 2 −1 −3 1.
- The spread: two half pages, each 450×605 with the case's base image at background-size 900px 605px; the left half shows position 0 0, the right half −450px 0. backface-visibility hidden.
- The turning leaf: left 450, 450×605, transform-origin left centre, translateZ(1px) rotateY(0), hidden unless turning. Front face shows the right half of an image (−450px 0), back face is rotateY(180deg) and shows the left half (0 0); both faces backface hidden.
- The case layers (one per case, only the current one visible).
- The persistent items: note, left binder clip, banner, the two page tabs, the magnifier.
- The closed book (only during the intro) is a real 3D object, not a flat board. **Page block**: four planes from the back board (translateZ(−9px)) up to the cover, 37px deep: right side (left 900, 37×605, origin left centre, rotateY(−90deg)) and bottom (450 wide, origin top centre, rotateX(90deg)) and top (origin bottom centre, rotateX(−90deg)), each filled with fine page lines: repeating-linear-gradient of #f3e8d5 1.6px / #d6c3a6 0.9px, a 4px #2a1a10 board strip on the outer edge and a soft rgba(40,18,6,.06–.34) shading gradient; the spine side (left 413, 37×613, origin right centre, rotateY(90deg)) is linear-gradient(90deg, #24170f, #3d2a1d 45%, #2b1c13). The right page rides on top at translateZ(28px). **Cover**: left 450, top −4, 456×613, origin left centre, translateZ(29px), with its own 4px leather edges (right, bottom, top) in #3a281c → #160e09. Front face: a warm highlight radial-gradient(90% 70% at 30% 18%, rgba(255,220,170,.16), transparent 60%) over linear-gradient(115deg, #55392a, #2c1d14 58%, #3e2a1d), radius 0 10 10 0, box-shadow inset 0 0 0 2px #1d130d, inset 0 0 0 16px #33231a, inset 0 0 0 17.5px #8a6640, inset 0 0 0 19px #2c1e15, inset 0 0 40px rgba(0,0,0,.35) (a gold frame line); a 30px spine hinge band on its left edge (linear-gradient(90deg, #1c120c, #3b2819 55%, #24180f) with raised bands every 120px in rgba(201,160,102,.35)); a stamped word "CASEBOOK" centred at 44% from the top (offset 30px for the spine), Source Serif 4 900, 40px, letter-spacing .08em, #c9a46a, text-shadow 0 −1px 0 rgba(0,0,0,.55), 0 1px 0 rgba(255,225,170,.28), with a 120×2px gold rule fading at both ends 16px below. Back face: rotateY(180deg), radius 10 0 0 10, showing the left half of base07 (900px 605px, position 0 0).

### Placing items on the book
Each item is placed by its centre (x, y) in book pixels (0..900, 0..605), a width w, a rotation r and a depth z (px above the page). Height = w × (sprite h / sprite w). Because each item floats at depth z, its centre is corrected so it still appears over the same page spot: project the flat spot (x, y, 0) to the stage, then unproject that stage point at depth z (section 7 gives the math); the result is the item's centre. Transform: translateZ(z) rotate(r). Items with the "sh" class get filter drop-shadow(0 5px 5px rgba(40,16,4,.33)) drop-shadow(0 14px 16px rgba(40,16,4,.18)) on the sprite.

Persistent items:

| Item | Sprite | Centre x, y | Width | Rotation | Depth z | Notes |
|---|---|---|---|---|---|---|
| Torn note | note | 128, 104 | 262 | −3° | 16 | shadow, hover sway; aria-label "Torn note: meet me at the south gate after the briefing" |
| Left binder clip | binder | 8, 423 | 150 | 90° | 22 | shadow, on the left page edge |
| Ribbon banner | banner | 238, 512 | 392 | 4° | 7 | shadow; text over it (below) |
| LB tab | svg | −36, 318 | 64 × 110 | 0 | 10 | button "Previous case" |
| RB tab | svg | 930, 318 | 64 × 110 | 0 | 10 | button "Next case" |
| Magnifier | magnifier | follows pointer | 182 | rests −23° | 44 | see section 8 |

Banner text: a bold Caveat 700, 50px, #3a2618, letter-spacing .01em, centred over the banner in its top 86% (inset 0 0 14% 0), no wrap: "— Case 07 —" (em dashes with spaces).

Tabs: 64×110 buttons, no background/border, white. A 44×68 diamond SVG (path M22 2 42 34 22 66 2 34Z, fill #111, stroke #f2f2f2 2.4) with a white chevron (4px stroke, round caps: left "M26 22 15 34l11 12", right "M18 22l11 12-11 12"), drop-shadow(0 4px 6px rgba(30,10,2,.45)); under it a 40px chip "LB"/"RB": Open Sans 800 13px, white on #111 with a 1.5px #ddd border, radius 5, 2px vertical padding, 6px gap. Hover/focus scales the diamond 1.14 (.35s cubic-bezier(.2,.9,.3,1.3)). Disabled (first/last case): opacity .55, default cursor.

---

## 5. Per-case evidence

Each case layer holds (bottom to top): a red-string SVG (viewBox 0 0 900 605, translateZ(3px), no pointer events; one path through the pins, fill none, stroke #b02a20, width 2.6, round caps and joins, drop-shadow(0 2px 1.5px rgba(40,10,4,.35))); one red pin per string point (sprite pin, width 22, centre at the point moved 9px down, z 5, shadow); the cut-out object if any (z 26, hover lift); two photos (z 11 and 14, hover lift); the suspect card (z 13, hover lift); a binder clip on top of the suspect card (centre x = card x + card w × 0.47, y = card y − 48, width 128, rotate 84°, z 24).

| | Case 07 | Case 08 | Case 09 |
|---|---|---|---|
| Banner | — Case 07 — | — Case 08 — | — Case 09 — |
| Suspect card | suspect07 at 722,168, w 352, −5° | suspect08 at 722,168, w 352, −4° | suspect09 at 722,168, w 352, −5° |
| Photo A | photo07a at 572,352, w 182, −3° | photo08a at 690,388, w 168, −4° | photo09a at 690,388, w 168, −3° |
| Photo B | photo07b at 697,434, w 178, 8° | photo08b at 800,472, w 160, 6° | photo09b at 800,472, w 160, 7° |
| Cut-out | none | watch at 566,520, w 128, −10° ("Brass pocket watch") | key at 566,522, w 128, 8° ("Brass key") |
| String points | 163,231 → 96,394 → 261,363 → back to 163,231 (closed triangle) | 379,283 → 341,440 → 501,408 (open) | 251,322 → 386,290 → 51,540 (open) |

Exact copy (each paragraph is 231 and 102 characters):

- Case 07, paragraph 1: "Case 07 opens at the south gate of Old Wexmoor, where the old bell tower clock stopped at nine on a still night. A town map, two photographs and a torn note are all Mara Quill has before the town wakes and the trail starts to cool."
- Case 07, paragraph 2: "Move the lens slowly across both pages to reveal the hidden notes which the ink alone will never show."
- Case 08, paragraph 1: "Case 08 moves down to the harbour, where a brass pocket watch washed up beneath the old lighthouse at low tide. A woman in a wide hat was seen on the pier at dusk, and the night ferry left eleven minutes before it was due to leave."
- Case 08, paragraph 2: "Move the lens slowly across both pages to reveal what the rising tide tried so very hard to wash away."
- Case 09, paragraph 1: "Case 09 ends at the old railway station, where a tiny brass key was found taped beneath platform three. The station master swears the 9:15 never left, yet the timetable, the ticket office and the water tower all tell another story."
- Case 09, paragraph 2: "Move the lens slowly across both pages to reveal the single clue that no one was ever meant to locate."

Hover reactions (sprite transform, .45s cubic-bezier(.2,.8,.3,1.2)): photo → translateZ(26px) rotate(−3deg) scale(1.05); suspect card → translateZ(20px) rotateX(−10deg) scale(1.03); note → a 1.6 s ease-in-out sway keyframe (0/100% 0°, 22% 3.2°, 50% −2.2°, 75% 1.1°) about its top (origin 50% 6%); cut-out (origin 50% 100%) → rotateX(−8deg) scale(1.04). The cut-out's holder rests standing up off the page at rotateX(−38deg) once it has landed.

---

## 6. Projection math (needed for item placement and the lens)

Constants: book W 900, H 605; pose cx 528.741, cy 295.829 (stage px), s 0.984, rx 19.846°, ry 22.04°, rz −11.131°, perspective P 1428.395.

project(u, v, z) → stage point: x = (u − 450)·s, y = (v − 302.5)·s, zz = z·s. Rotate about Y by ry + tiltY: x' = x·cos a + zz·sin a, zz' = −x·sin a + zz·cos a. Rotate about X by rx + tiltX: y' = y·cos b − zz'·sin b, zz'' = y·sin b + zz'·cos b. Rotate about Z by rz: X = x'·cos c − y'·sin c, Y = x'·sin c + y'·cos c. Perspective k = P / (P − zz''); result (cx + X·k, cy + Y·k).

unproject(X, Y, z) → (u, v): Newton iteration, 12 steps, starting at the book centre (450, 302.5), using a finite-difference Jacobian with 1px steps in u and v.

---

## 7. Interactions

### Pointer tilt (desktop only)
The pointer sets targets tiltX = −(pointerY / viewportHeight − .5) × 9° and tiltY = (pointerX / viewportWidth − .5) × 11°; without a pointer, or in the stacked layout, both targets are 0. Each axis follows its target with a spring every animation frame: force = (target − value)·40 − velocity·11, velocity += force·dt, value += velocity·dt, with dt capped at 0.05 s. The book transform is rewritten every frame. Because every item sits at its own translateZ, tilting gives real parallax between note, cards, pins, string and lens.

### Magnifier lens
- The magnifier sprite is 182px wide (scale 182/275). Its lens ring centre in the sprite is (137, 138) sprite px and the glass radius is 101 sprite px, so in page px the ring centre is (137·0.662, 138·0.662) and the radius is 101·0.662. The holder's transform-origin is that ring centre, so it rotates about the lens.
- Inside the sprite holder, before the sprite, a circular lens div (radius as above, overflow hidden, background #efe4d4) holds an inner element 900×1.65 by 605×1.65 px showing the current case's ink image at 100% 100%. The lens gets a highlight overlay: radial-gradient(60% 55% at 34% 28%, rgba(255,255,255,.38), transparent 60%), radial-gradient(circle, transparent 62%, rgba(60,30,10,.28)), inset shadow 0 0 14px rgba(40,18,6,.35).
- Every frame: the magnifier holder is placed so the ring centre sits at the lens point (u, v): left = u − ringX, top = v − ringY, transform translateZ(44px) rotate(r). The lens counter-rotates by −r so the map stays upright, and the ink image is translated by (lensRadius − u·1.65, lensRadius − v·1.65). The lens therefore shows the page under the glass magnified 1.65×, with the cyan clue ink that the plain page doesn't show.
- Aiming: on every pointer move and every frame while inside, unproject the pointer (converted to stage px by the stage's on-screen scale) at depth 44. If the point lies inside the book (8px margin), it becomes the target, with target rotation r = −23° + (u − 450)/450 × 10°. When the pointer leaves the book, the lens waits 700 ms, then returns to its rest point. Rest point: unproject the frame point (835, 335) at depth 44, rotation −23° (exactly where the design draws it).
- The lens point follows its target with springs (u and v: stiffness 120, damping 20; rotation: 80, 16), so it trails the cursor softly but lands exactly under it.
- The lens is pointer-events none and only becomes active once the intro has finished.

### Turning cases
Inputs: RB tab or ArrowRight / E / PageDown → next; LB tab or ArrowLeft / Q / B / PageUp → previous; the SKETCH button goes next (or previous on the last case); the BACK button goes previous; mouse wheel (below); horizontal touch swipe over 50px (and 1.4× steeper than vertical) that didn't start on the pages.

Step queue: steps fire at least 1.1 s apart; a request that arrives too early (or while a turn runs) is remembered (only the latest one) and fires as soon as allowed (retry no sooner than 120 ms). Nothing is ever dropped, and it never waits for input silence.

Wheel (desktop only, preventDefault): use the dominant axis delta, scaled ×33 for line mode and × viewport height for page mode. Keep the last 8 magnitudes. A gap over 180 ms resets the history and re-arms. A falling magnitude (< 97% of the previous one) re-arms. An impulse is an armed event that is stronger than 1.35 × the average of the previous 4 plus 2 (or the first event); it fires one step and disarms. A sustained stream (at least 2 previous events, magnitude ≥ 98% of the average and ≥ 8, and 1.1 s since the last step) also fires a step. So: one notch = 1 step, a steady scroll = one step every 1.1 s, one flick = 1 step, two flicks = 2 steps.

The turn (go): ignore if a turn is running or the case is out of range. Update the tabs' disabled state, swap the copy and the banner at once, then:
1. Items out: every item of the old case (top-most first) animates to translateZ(90px) translateY(−30px) rotate(−4deg) with opacity 0 over 300 ms, staggered 22 ms, cubic-bezier(.5,0,.8,.4); the string fades out over 240 ms. Wait for that or 260 ms, whichever is first. Hide the old layer 420 ms later.
2. Page turn: going forward, the leaf's front shows the old spread and its back the new one, and the half pages under it already show old-left / new-right (going back is mirrored). The leaf rotates rotateY 0 → −180° (or −180 → 0) over 950 ms, cubic-bezier(.55,.05,.35,1), lifting to translateZ(30px) halfway. During the turn the uncovered half page dims to brightness .62 and back, and both leaf faces dip to brightness .8 and back. The lens ink swaps to the new case 470 ms into the turn. Afterwards both halves show the new spread and the leaf hides.
3. Items in: the new layer shows. Each item (not the pins) drops from translateZ(150px) translateY(−24px) rotate(5deg) scale(1.06), opacity 0, through translateZ(−4px) scale(.99) at 72%, to rest, over 640 ms, staggered 110 ms, cubic-bezier(.2,.7,.25,1). The cut-out instead lands from translateZ(120px) scale(1.1) through rotateX(−46deg) at 60% and settles standing at rotateX(−38deg), over 900 ms. The pins pop from translateZ(60px) scale(1.6), opacity 0, over 380 ms with an overshoot (cubic-bezier(.3,1.5,.5,1)), starting 380 ms in and staggered 120 ms. Then the string draws pin to pin with stroke-dashoffset from its full length to 0 over 900 ms (cubic-bezier(.45,0,.2,1)), starting 420 ms + 120 ms per pin. Input unlocks 500 ms after the turn ends.
- Copy swap: the old copy fades to opacity 0 with translateY(−8px) and blur(4px) over 260 ms ease-in; then the new paragraphs rise from translateY(14px) and blur(6px) to rest over 700 ms, staggered 120 ms, cubic-bezier(.2,.7,.2,1).
- Banner swap: the text fades to opacity 0 with blur(6px) (.35 s transitions), swaps at 380 ms, then fades back in.

### Room loop (seamless)
The two video players take turns. When the active one passes 4.84 s, the other restarts at 0, goes on top and fades in over its first 0.2 s (opacity = its time / 0.2). Then the old one pauses, rewinds and hides, and the roles swap. The first player fades in over .6 s when its first frame is ready. The poster image shows until then. There is no visible seam because frames ~121–129 match frame 0.

---

## 8. Intro (one timeline, runs once after fonts are ready or 1.5 s)

The body starts with a class that hides the title, portrait, copy, controls and book, so nothing flashes before the timeline. A failsafe ends the intro after 6 s no matter what.

| Time (ms) | Element | Animation |
|---|---|---|
| 150 | Title | from opacity 0, translateY(22px), blur(8px) to rest, 1000 ms, cubic-bezier(.2,.7,.2,1) |
| 320 | Portrait | same reveal from 30px, 1200 ms |
| 250 | Book | flies in from translate(160px, 120px), scale(.86) to rest, 1100 ms, cubic-bezier(.16,.8,.24,1), fill backwards, cancelled when finished. The fade (opacity 0 → 1 by 55%) runs on the flat stage, never on the book itself: opacity on a preserve-3d element flattens it and the closed book would lose its thickness |
| 0 → cover end | Left half | left page, note, left binder, banner and LB tab hidden (the cover’s back face carries the left page while it swings); shown the moment the cover lands |
| 1050 | Edges and shadow | clipped to the right half (inset −60 −60 −60 450px) and uncovered every frame from the cover angle: with c = cos(cover angle) from its computed matrix, the left inset is 450 while c > −0.9, then sweeps 450 → 0 as c goes −0.9 → −1 (the last ~25°, when the cover lies almost flat over the board), so no corner pops in or vanishes; cleared when the cover is removed |
| 1050 | Page block | settles from 37px to the open book’s 9px together with the cover (scaleX/scaleY 1 → 9/37 on the four block planes; the spine plane stays visible and only slims), and the right page sinks translateZ(28px) → 0, 1050 ms, cubic-bezier(.6,.05,.3,1); the block is removed when the cover lands |
| 1050 | Cover | swings open: rotateY 0 (translateZ(29px)) → −95° (translateZ(36px)) at 50% → −180° (translateZ(2px)), 1050 ms, cubic-bezier(.6,.05,.3,1); its back face shows the left page as it lands; removed at the end |
| 1500 + 140·i | Copy paragraphs | reveal from 16px, 900 ms |
| 1800 + 120·i | Control buttons | reveal from 12px, 800 ms |
| cover end (2100) + 90·i | Note, left binder, banner, RB, LB, magnifier | drop in like the case items (640 ms, cubic-bezier(.2,.7,.2,1)) |
| cover end + 260 | Case 07 items, pins, string | the "items in" sequence from section 7 |
| cover end + 900 | Lens | becomes active; cut-outs rest standing |

---

## 9. Stacked layout (tablet and phone)

When the aspect ratio is 11/10 or narrower, or the width is 820px or less: the page scrolls normally (body overflow auto, height auto). The frame becomes a normal flex column (no transform), full width, at least 100svh, content centred vertically, padding clamp(18px,4vh,40px) clamp(18px,5vw,44px) clamp(18px,3vh,34px).
Order:
1. Title, static, clamp(40px,11vw,76px).
2. The stage, in a wrapper of full width with margin-top clamp(10px,3vw,24px). The 1020×700 stage scales from its top-left corner by k = wrapper width / 1020, and the wrapper's height is 700·k. touch-action none on the stage, so dragging a finger over the pages moves the lens.
3. A row (gap clamp(14px,4vw,28px), top margin clamp(4px,2vw,16px)) with the portrait (relative, width clamp(104px, min(30vw,21vh), 230px)) and the copy (static, clamp(13px,3.4vw,17px), line-height 1.42, top padding clamp(8px,3vw,30px), paragraphs .8em apart).
4. Controls, static, margin-top clamp(16px,4vw,30px); big label clamp(18px,5vw,26px), small label clamp(11px,3vw,14px), 12px icon gap, separator margins clamp(18px,5vw,40px), icons clamp(30px,8vw,42px).
- Tabs are scaled 1.7× so they stay easy to tap; under 600px the LB/RB chips hide and only the diamonds show.
- No tilt and no wheel stepping in this layout; turns use the tabs, buttons, keys and swipes.
- No horizontal overflow at 768×1024 or 390×844.

## 10. Reduced motion

With prefers-reduced-motion: reduce, the videos don't play (the poster stays), there's no intro (everything shows at once, the lens is active), there's no tilt or lens spring (the lens rests), and turning a case swaps the layers, pages, ink, copy and banner instantly. Hover transitions and the note sway are off.

## 11. Accessibility

The title is the H1. Tabs and controls are real buttons with labels ("Previous case", "Next case"). Evidence sprites are role img with labels (note, suspect card, case photograph, brass pocket watch, brass key); decorative clips and pins are aria-hidden. The copy is a polite live region. The native cursor is never hidden.

## 12. Acceptance checklist

- At 1440×900 the book's corners, the note, clips, polaroids, banner, suspect card and lens rest position line up with the design; the title is 79px Source Serif 4 Black.
- The intro plays in order: a thick 3D closed book slides in → cover swings open while the page block settles → items drop, pins pop, string draws → copy and controls rise.
- Moving the mouse tilts the book with visible depth between layers; the lens lands exactly under the cursor and shows cyan clues 1.65× larger; it returns to rest 0.7 s after leaving the book.
- RB / arrow / wheel / swipe turn through cases 07 → 08 → 09 with the page-turn, the banner and copy swap, the watch / key stand up, and the tabs disable at the ends.
- The room video loops with no visible jump.
- Tablet and phone stack cleanly with no sideways scroll, and reduced motion is respected.
````
