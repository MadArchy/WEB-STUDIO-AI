# Solvane — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Solvane |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | Healthcare, Health & Wellness |
| **URL Original** | https://motionsites.ai/design/dna-helix |
| **Slug** | `/design/dna-helix` |
| **Longitud del Prompt** | 17,116 caracteres |

## Descripción

Free AI website template. A glowing biotech site in deep orange and black, with a close-up DNA strand, the words "Cell Science That Renews Every Body" and…

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# solvane: cell-science hero with a cracking DNA helix (exact rebuild brief)

Build a single `index.html` (no framework, no build step) for **solvane**, a fictional longevity / cell-science biotech company. It is one full-screen, non-scrolling hero in dark mode.

**Background:** a macro close-up of a DNA double helix fills the whole frame. Its smoky black honeycomb-textured shell has a warm amber rim light, on a near-black ember-brown stage. A 10 s background video plays behind everything:
- The helix spins like a turning screw while the camera drifts and pushes in.
- At about 4.5 s, glowing cracks run along the black shell. The crust breaks into flakes that fly off, revealing a glossy pearl-cream helix underneath.
- The video loops forever with a 1.2 s crossfade.

**Foreground:**
- A huge three-line headline in a difference blend, so the letters invert where they cross the bright pearl core.
- A small inline photo card.
- A hairline divider.
- A bottom row: photo card, two stats, a body line, and a cream call-to-action button.

**Intro:** a loader panel collapses downward, then the headline words rise through masks one by one and the UI fades up in a stagger.

Everything below must match exactly.

---

## 1. Assets (use these exact URLs; do not re-host)

| Asset | URL | Use |
|---|---|---|
| Background video (MP4, 1920×1080, 25 fps, 10.0 s, H.264, no audio) | `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261201_153246_e82ad014-d624-4cfb-8c32-fa968f07f47f.mp4` | Two stacked `<video>` copies of this one file, crossfaded for the loop (§8). Serves `Access-Control-Allow-Origin: *`. Set `crossOrigin="anonymous"`. |
| Poster plate (PNG 2048×1152, 16:9; exactly frame 0 of the video) | `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fadf7bc8c-e291-4faa-93f6-582944da24ee.png&w=1920&q=85` | CSS `background-image` of `.bg`. It sits under the videos, so there is no jump when the video takes over. |
| Photo sheet (2×2 grid PNG) | `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261201_094757_95ba2255-48b2-4933-9e86-8adfe7a072ca.png&w=1000&q=85` | Two photos are shown, each by CSS `background-position` cropping (`background-size:200% 200%`). `.ph.lab` = top-left cell, scientist in a lab at a microscope, `background-position:0 18%`. `.ph.duo` = top-right cell, smiling middle-aged couple, `background-position:100% 0`. |

### Fonts
- **Inter**, variable 100–900. Used for body text, the headline and the CTA. Google Fonts: `https://fonts.googleapis.com/css2?family=Inter:wght@100..900&display=swap`. Self-host the Latin woff2 as `font-family:"Inter"; font-weight:100 900; font-display:swap`. The standalone file embeds it as base64.
- **Inter Tight**, variable 100–900. Used for the logo wordmark, the stat numerals and the loader word. Google Fonts: `https://fonts.googleapis.com/css2?family=Inter+Tight:wght@100..900&display=swap`. Self-host and embed in the same way.
- Body rule: `font-family:"Inter",system-ui,sans-serif; -webkit-font-smoothing:antialiased`.

---

## 2. Palette, units, easing

```
--stage:     #150a05   page/hero background (near-black ember brown)
--glow:      #3a1a0c   (stage glow tone, lives in the video/plate)
--ink:       #fbeee3   all light text, icon strokes, burger lines
--apricot:   #f1b98a   first headline word, logo dot
--muted:     rgba(251,238,227,.55)   stat small labels
--line:      rgba(251,238,227,.22)   hairlines, card/pill borders
--cream:     #f6ece2   CTA fill
--cream-ink: #1d110a   CTA text and arrow
--ease:      cubic-bezier(.16,1,.3,1)    (expo-out: word rises, UI fades, CTA hover)
--ease-io:   cubic-bezier(.65,0,.35,1)   (loader collapse, divider draw)
loader panel: #0d0704
video subject colours: smoky black shell #14100b, amber rim #c14f09, pearl core #f4ece4
```

**Design unit:** `--u: min(calc(100vw / 1440), calc(100vh / 900))`. Every desktop size and position is `calc(N*var(--u))`, measured on a 1440×900 frame. Elements are `position:absolute` inside `.hero`, positioned from the hero's own edges (left/right/bottom).

`.hero`: `position:relative; width:100%; height:100vh; height:100svh; min-height:560px; overflow:hidden; background:var(--stage)`. `body{overflow:hidden}`.

---

## 3. Layer stack (inside `.hero`)

| z | Element | Notes |
|---|---|---|
| 0 | `.bg` | `position:absolute; inset:0; background:var(--stage) center/cover no-repeat` plus the poster plate. Holds `#vid` and `#vid2`: `position:absolute; inset:0; width:100%; height:100%; object-fit:cover; opacity:0; transition:opacity .25s linear`. `.on` sets opacity 1. Both have `muted playsinline preload="auto"`, and `#vid2` has `aria-hidden="true"`. |
| 1 | `.shade` | `pointer-events:none`. Desktop: `linear-gradient(180deg, rgba(21,10,5,0) 55%, rgba(21,10,5,.42) 100%)`, which only darkens the bottom row. |
| 3 | `.head`, `.rule` | headline (difference blend) and divider |
| 4 | card, duo card, stats, separator, copy, CTA | |
| 5 | `.logo`, `.nav` | |
| 20 | `.loader` | `position:fixed`, outside `.hero` |

---

## 4. Every element and its exact text (desktop, 1440×900 frame)

### Logo `a.logo` (top-left)
- Position and box: `left:55u; top:7u`, `display:flex; align-items:center; gap:13u`.
- Type: `font:500 25u/1 "Inter Tight"`, `letter-spacing:-.01em`, colour `--ink`.
- **`mix-blend-mode:difference`**, so the logo goes dark when the pearl helix passes behind it.
- Mark: an inline SVG 34×34u, viewBox `0 0 34 34`, fill none, made of:
  - a circle `cx17 cy17 r15.5`, stroke `#fbeee3` 2.2;
  - a wave path `M3 17c4.7-6 9.3-6 14 0s9.3 6 14 0`, stroke `#fbeee3` 2.2, round caps;
  - a dot `cx17 cy9 r2.6`, fill `#f1b98a`.
- Text: **"solvane"** (lowercase). `aria-label="solvane home"`.

### Nav pill `nav.nav` (top-right)
- Position and size: `right:44u; top:1u; height:46u`.
- Layout: `display:flex; align-items:center; gap:33u; padding:0 18u`.
- Look: `border:1px solid var(--line); border-radius:16u; background:rgba(21,10,5,.35); backdrop-filter:blur(10px)`.
- Type: `font-size:15u`.
- Links: **Research**, **Science**, **About** (opacity .92, 1 on hover).
- Burger: `.burger`, 28u wide, `margin-left:-6u`, two 1.5px `--ink` lines with a 5u gap.

### Headline `h1.head`
`aria-label="Advancing Cell Science That Renews Every Body."`
- Box: `left:44u; right:44u; bottom:345u`.
- Type: `font:500 101u/1 "Inter"`, `letter-spacing:-.035em`, colour `--ink`.
- **`mix-blend-mode:difference`**: over the dark stage the letters read cream; over the pearl core they flip to a dark blue-grey.
- Each line is `.ln` with `display:block; height:101u; white-space:nowrap`:
  1. `.ln1`: **"Advancing"**, flush left, coloured `--apricot`.
  2. `.ln2`: **"Cell Science That Renews"**, `padding-left:173u`. Its right edge lands at about x=1385 at 1440 wide.
  3. `.ln3`: **"Every Body."**, flush left.
- Every word is its own mask: `span.w` (`display:inline-block; overflow:hidden; vertical-align:top; padding-bottom:.14em; margin-bottom:-.14em`) wrapping an inner `span` (`display:inline-block`) that animates.
- Words are separated by `span.sp` (`display:inline-block; width:.24em`), not by spaces.

### Inline card `a.card` (right of line 3)
- Position and size: `left:645u; top:473u; width:316u; height:76u`.
- Layout: `display:flex; align-items:center; overflow:hidden`.
- Look: `border:1px solid var(--line); border-radius:10u; background:rgba(21,10,5,.28); backdrop-filter:blur(8px)`.
- Contents, left to right:
  1. `.ph.lab`: the lab photo, 108u wide, full height. `role="img" aria-label="Scientist at a microscope"`.
  2. `<p>`: **"From cells to<br>longer lives."**, `padding-left:14u; font-size:15u; line-height:1.47`.
  3. `.sq` arrow button, 50×50u, `margin-right:13u`.
- Arrow buttons (`.sq`, used throughout):
  - Box: `display:grid; place-items:center; border:1px solid var(--line); border-radius:7u; background:rgba(21,10,5,.55)`.
  - Icon: an SVG at 42% size, viewBox `0 0 20 20`, path `M6 14 14 6M7 6h7v7`, stroke `#fbeee3` 1.6, no fill. It's a diagonal up-right arrow.

### Divider `.rule`
`left:44u; right:44u; bottom:290u; height:1px; background:var(--line); transform-origin:left center`.

### Bottom row
- **Duo photo card** `.duo-card`:
  - Position and size: `left:44u; bottom:68u`, 160×160u, `border-radius:12u; overflow:hidden`.
  - Inner `.ph.duo` fills it. `role="img" aria-label="Smiling couple"`.
- **Stat block 1** `.stat.s1` at `left:247u; bottom:49u; width:170u`:
  - `<b>` **"82%"**: `font:300 42u/1 "Inter Tight"`, letter-spacing -.02em.
  - `<small>` **"RESEARCH PROGRESS"**: 13u, letter-spacing .02em, `--muted`, margin-top 10u.
  - `<p>` **"More durable cells,<br>healthier lives."**: 15u, line-height 1.5, margin-top 14u.
  - `a.sq`: 34×34u, margin-top 14u, `aria-label="Research progress"`.
- **Vertical separator** `.vsep`: `left:427u; bottom:100u`, 1px × 90u, `--line`.
- **Stat block 2** `.stat.s2` at `left:459u`, same styles as stat 1:
  - **"4–6"** (en dash);
  - **"YEARS"**;
  - **"Earlier insights,<br>faster therapies."**;
  - arrow `aria-label="Years"`.
- **Body copy** `p.copy`:
  - Position and size: `left:690u; bottom:128u; width:340u`.
  - Type: `font-size:17u; line-height:1.65`.
  - Text: `<u>`**Unlocking the biology of renewal**`</u>` **to help people live healthier, longer lives.**
  - Underline: `text-underline-offset:.2em; text-decoration-thickness:1px`.
- **CTA** `a.cta`:
  - Position and size: `right:44u; bottom:116u; height:52u`.
  - Layout: `display:flex; align-items:center; gap:26u; padding-left:26u; padding-right:5u`.
  - Look: `border-radius:14u; background:#f6ece2; color:#1d110a; font:500 16u/1 "Inter"`.
  - Text: **"Explore Our Science"**.
  - End square: `.sq` 48×42u, no border, radius 10u, background `#fff`, arrow stroke `#1d110a`.
  - Hover: `translateY(-2px)` with `transition:transform .5s var(--ease)`.

Every UI element except the headline and divider has the class `.fade`. Those are logo, nav, card, duo card, both stats, separator, copy and CTA.

### Loader `.loader` (outside `.hero`, `aria-hidden`)
- Box: `position:fixed; inset:0; z-index:20; background:#0d0704; clip-path:inset(0 0 0 0); display:grid; place-items:center`.
- Spinner: the same logo SVG at 30×30 px, `animation:spin 1.2s linear infinite` (`to{transform:rotate(360deg)}`).
- Wordmark: **"solvane"**, `position:absolute; bottom:26px`, centred, `font:500 13px "Inter Tight"`, letter-spacing .01em.

---

## 5. Background video content (what the clip shows)

**0–4.5 s:**
- Macro DNA double helix seen at a three-quarter angle, running diagonally from the top-left to the bottom-right.
- A second, blurred helix sits behind it on the right; depth of field is shallow.
- The shell is smoky black with a fine honeycomb micro-texture and a strong amber/orange rim light.
- The helix spins continuously around its long axis like a turning screw, so the rungs slide along the strands. The camera drifts and pushes in.
- Measured motion is about 2/255 mean luma change per frame.

**4.5–8 s:**
- While the helix keeps spinning, thin glowing orange cracks run along the shell, starting at the top-left.
- The black crust then breaks into flakes and fragments that fly off into the air.
- A smooth, glossy pearl-cream helix (#f4ece4) is revealed underneath, with the same strand and rung shapes.
- The break spreads to the right and down. Motion here is 4–5/255 per frame.

**8–10 s:** the whole helix is pearl. The last flakes drift away, and the spin and camera drift continue.

---

## 6. Intro timeline (Web Animations API, one timeline, runs once)

Guard: `document.documentElement.classList.add("js-intro")` before building the timeline. While it is set:
- `.js-intro .w>span{transform:translateY(112%)}`
- `.js-intro .fade{opacity:0; transform:translateY(14px)}`
- `.js-intro .rule{transform:scaleX(0)}`

Create every animation with `el.animate(keyframes, {fill:"forwards", ...})`, call `.pause()` immediately, collect them, then `.play()` them all at once at start. All times are ms from start.

| What | Keyframes | Delay | Duration | Easing |
|---|---|---|---|---|
| Loader panel collapses downward (top edge drops) | `clipPath: inset(0 0 0 0)` → `inset(100% 0 0 0)` | 1050 | 600 | `cubic-bezier(.65,0,.35,1)` |
| Headline word masks rise (7 words, in reading order) | inner span `translateY(112%)` → `translateY(0)` | 1450, 1750, 1950, 2100, 2250, 2450, 2600 | 700 each | `cubic-bezier(.16,1,.3,1)` |
| UI stagger: logo, nav, card, duo-card, stat 1, vsep, stat 2, copy, CTA | `opacity:0, translateY(14px)` → `opacity:1, translateY(0)` | `1700 + i*80` (1700 to 2340) | 800 each | `cubic-bezier(.16,1,.3,1)` |
| Divider draws left to right | `scaleX(0)` → `scaleX(1)` | 2050 | 900 | `cubic-bezier(.65,0,.35,1)` |
| Background video starts | `vid.play()` | 1050 (`setTimeout`) | — | — |

- **Start:** start waits for `document.fonts.ready`, raced against a 1200 ms timeout, so the words rise in the final face. A `setTimeout(start, 2500)` failsafe starts it anyway, and `start()` runs only once.
- **When the loader animation finishes,** remove the loader element.
- **When the last animation finishes,** remove `js-intro`.
- **On `loadeddata`,** `#vid` gets class `on` and fades in over .25 s. The poster plate already shows frame 0, so this is invisible.

---

## 7. Hover and interaction
- Nav links: opacity .92 → 1.
- CTA: lifts 2px over .5s expo-out.
- There is no cursor-follow, scroll or click behaviour. The page does not scroll.

---

## 8. Seamless loop (two-video crossfade)

`FADE = 1.2` s. Both `<video>`s load the same URL. After `vid.play()` resolves, start a `requestAnimationFrame` loop with `cur = vid, nxt = vid2, busy = false`. On each frame:

1. **Trigger:** if not busy and `cur.currentTime >= cur.duration - FADE`, then:
   - set `busy = true`;
   - cancel `nxt`'s animations;
   - set `nxt.style.opacity = "0"` and `nxt.currentTime = 0`;
   - set `nxt.style.zIndex = 2` and `cur.style.zIndex = 1`.
2. **Fade in:** call `nxt.play()`. When it resolves, run `nxt.animate([{opacity:0},{opacity:1}], {duration:1200, easing:"ease-in-out", fill:"forwards"})`.
3. **On finish:**
   - set `nxt.style.opacity = "1"`;
   - `cur.pause()` (it holds its last frame underneath);
   - swap `cur`/`nxt`;
   - set `busy = false`.

`#vid2` has `style.transition = "none"`. The pearl end of one pass dissolves into the black-shell start of the next while both are moving. The text intro never replays.

---

## 9. Mobile / tall layout

Media query: `(max-width:820px), (max-aspect-ratio:3/4)`.

**Unit:** `--u:min(calc(100vw/430), 1.25px)`.

**Top bar:**
- Logo: `left:20px; top:18px; font-size:22px; gap:10px`, mark 28px.
- Nav: `right:16px; top:14px; height:40px; padding:0 14px; border-radius:12px`. The text links are hidden; only the 24px burger shows.

**Headline:**
- Box: `left:20px; right:20px; top:24svh; bottom:auto`.
- Type: `font-size:clamp(40px,12.4vw,64px); line-height:1.02`.
- Lines: `.ln{height:auto; white-space:normal}`, and line 2 has no indent. The words wrap naturally.

**Shade:** `linear-gradient(180deg, rgba(21,10,5,.25) 0%, rgba(21,10,5,.55) 22%, rgba(21,10,5,.55) 48%, rgba(21,10,5,.2) 62%, rgba(21,10,5,.6) 100%)`. It darkens behind the headline and the bottom.

**Card:**
- Position and size: `left:20px; bottom:calc(330px + 3svh); width:min(316px, 100vw - 40px); height:66px`.
- Photo 92px wide, text 14px, arrow 42px with `margin-right:12px`.

**Middle stack:**
- Divider: `left/right:20px; bottom:300px`.
- Copy: `left/right:20px; bottom:212px; font-size:15px`.
- CTA: `left:20px; bottom:148px; height:48px; font-size:15px; gap:20px; padding-left:22px; border-radius:12px`, with a 44×38 end square.

**Bottom row:**
- Duo card: `right:20px; bottom:24px`, 100×100, radius 10.
- Stats: `bottom:24px`, stat 1 at `left:20px`, stat 2 at `left:calc(20px + 42vw)`.
  - Numerals 32px, labels 11px (margin-top 6px).
  - Captions (`p`) hidden.
  - Arrows 30px, margin-top 10px.
- The separator is hidden.

**Background crop:** `background-position` and `object-position` are `88% center`. The pearl core stays to the right of and below the headline, so the headline stays legible.

**Tablet-landscape tweak:** `(min-width:821px) and (max-width:1100px) and (min-aspect-ratio:3/4)` sets `.copy{width:300u}`.

---

## 10. Reduced motion
With `prefers-reduced-motion: reduce`:
- the loader is hidden (`display:none`) and removed by the script, and the spinner animation is off;
- no `js-intro` class and no timeline, so everything shows in its final state;
- the videos never get `.on` or play, so the poster plate (frame 0) stays as a still.

---

## 11. Checks
- **Screens:** desktop 1440×900, tablet 768×1024 and phone 390×844 show no horizontal scroll and no overlaps, and text is legible over both the black and the pearl helix.
- **Video swap:** frame 0 of the video matches the poster plate, so there is no jump when the video fades in.
- **Loop seams:** the crossfades start at 8.8 s and 17.6 s after the video starts. Both swap cleanly, with no black frame or freeze.
````
