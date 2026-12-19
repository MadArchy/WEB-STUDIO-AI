# Flowmead — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Flowmead |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | SaaS & Tech |
| **URL Original** | https://motionsites.ai/design/grass-automation |
| **Slug** | `/design/grass-automation` |
| **Longitud del Prompt** | 11,230 caracteres |

## Descripción

Free AI website template. A fresh software site for team automation, with an app window over a bright blue sky and green grass, and feature cards for each team.

---

## Copy Prompt (Texto Íntegro Original)

````markdown
# Grass Automation — cursor-driven grass hills, draggable workflow hero and interactive use-case cards (exact recreation prompt)

Build a landing page for an invented workflow-automation product called **Flowmead**. One HTML file, vanilla JavaScript, one small WebGL shader, no framework and no libraries. No real brands: every customer logo is invented.

The page has two stacked sections. First, a royal-blue hero with a centred serif headline; a product dashboard rises from behind rolling green grass hills with pink flowering tips, and customer logos sit on the grass. Second, a white "Use cases" section with three deep-navy cards that each hold a small interactive scene above more grass. Everything is square-cornered except pills and circles.

The page is meant to be played with: the grass follows the cursor, the dashboard tilts and its workflow steps can be dragged, and every card reacts to the pointer.

## Assets (use these exact URLs)

1. Wind clip for the hills (2206×946, 24 fps, 5.04 s, no audio; grass hills on a flat pure-blue background, a gust sweeps from left to right so the grass goes from leaning left to leaning right): https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261204_012027_448324b2-f1f7-48a8-8981-0699adc017d7.mp4
2. Hills still on flat blue (the clip's first frame; shown through the same shader until the clip is cached): https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261204_011841_525d6bab-30c3-4351-8bc6-64494d1c6e19.png&w=1600&q=88
3. Card hill (21:9, soft grass hill with pink ridge on flat navy; used in cards 1 and 2): https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261204_011352_4b303e86-b02b-4b54-b032-b156a30b93df.png&w=1600&q=88
4. Card grass close-up (21:9, tall feathery pink-tipped grass sweeping diagonally on navy; used in card 3): https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261204_011418_dc4d707b-fbde-44d3-8e67-c8d60191cc44.png&w=1800&q=88
5. Avatar sheet (one 3:2 image holding six headshots, 3 × 2; every avatar is a CSS crop of it): https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261202_130651_c9bdb65d-3c1a-46b7-8fca-9306bb4f480f.png&w=600&q=88
6. Google Fonts: Newsreader (optical size 6–72, weights 300 and 400) and Geist 400, 500, 600. Stylesheet: https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&family=Newsreader:opsz,wght@6..72,300;6..72,400&display=swap

Total media: 1 video, 4 images, 2 font families. The logo, icons, customer logos, dashboard and all card scenes are drawn in HTML/CSS/inline SVG.

## Colours, type, sizing

- Hero blue #1B48E8, easing to #2A5BF0 at the very bottom. Card navy #12319E. Ink #0B0B0F. White.
- Headings (h1, h2): Newsreader weight 300, letter-spacing −.05 em. Everything else: Geist.
- Design at 1440 px wide with 1 rem = 10 px, and scale the root font-size with the viewport (100vw / 144, capped at 11.5 px) so the layout scales as one piece.

## Hero (96.8 rem tall, overflow hidden)

**Navbar** (6.6 rem tall, 1.4 rem side padding): a 3.2 rem white disc logo containing a blue upward arrow-leaf shape, then "Flowmead" (1.9 rem, weight 500). 8.6 rem to the right, uppercase links at 1.12 rem, 2.7 rem apart: Product, Use cases, Solutions, Pricing, Resources. Far right: "Login" (4.2 rem tall, 1 px white-28 % outline) and "Get Started" (white, ink text).

**Copy**, centred, starting 5 rem below the nav:
- A pill badge (3.1 rem tall, 1 px white-30 % outline): a 2.3 rem white disc with a blue stacked-layers icon, then "99.9% WORKFLOW RELIABILITY" at 1.08 rem.
- h1 on two lines, "Automation that / adapts to every team", white, 6.5 rem, line-height .99.
- "Every team runs processes that involve multiple tools, approvals, and manual steps." at 1.42 rem, white 86 %.
- A black button "Explore Use Cases" (4 rem tall) and a text link "▷ Take a product tour".
- Entrance: the four blocks rise 2 rem and fade in, 0.07 s apart (0.8 s, cubic-bezier(.2,.7,.2,1)).

**Dashboard**, a white 98 × 46 rem panel centred horizontally with its top 49.2 rem from the hero top, behind the hills. It slides up 8 rem and fades in on load. It has a soft deep-blue shadow and sits in a 160 rem perspective.
- Left sidebar (17.5 rem, off-white, hairline right border): "Flowmead" with a collapse icon; a pill search field "Search… ⌘ F"; a small "OVERVIEW" label; links Home, Workflow (active, grey fill), Credentials, Templates, each with a line icon.
- Top bar (4.9 rem, white): grey breadcrumbs "Projects / HR Management / **All Workflows**"; on the right two round outlined icon buttons (chat, bell), a pill "Get AI Insight ✧" in violet #8B5CF6, and a round avatar.
- Work area: light grey #EFEFF1 with a 1.9 rem dot grid. Floating white rounded bars on top of it:
  - Title bar: "← Employee Onboarding", a grey "DRAFT" tag, then on the right a green "⟳ Saved just now", three overlapping avatars, a divider, "Save Draft" (outlined pill), "Publish" (black pill), "⋮".
  - A small undo/redo pill at the left and a zoom pill "− 80% +" towards the right.
  - A hint "✥ Drag the steps" that fades away after the first drag.
  - A right-hand panel (18 rem): an orange disc icon, "Validate", "×"; a field "Validate employee data ✎"; "Next Step"; a field "Notify people team ⌄".
- Three workflow steps on the canvas, joined by dashed orange (#E8853A) curved connectors whose dashes march continuously: a card "Trigger ⋮ / New employee record created" (lilac header strip, purple text), a pill "Stop and notify HR" with a red disc icon, and a card "Validate ⋮ / Validate employee data". Connectors run from the Trigger's right edge to the left edge of each of the other two as smooth S-curves.

**Dashboard interaction:**
- Tilt: the panel rotates toward the cursor, up to about ±4.5° around the vertical axis and ±4° around the horizontal, eased at 8 % per frame, and lifts slightly as the cursor rises.
- Drag: each step can be picked up and moved anywhere on the canvas (pointer capture, clamped to the canvas); it gets a blue ring and a deeper shadow while held, and both connectors redraw live. Dropping shows "Saving…" then "Saved just now".
- Zoom −/+ scales the canvas between 60 % and 110 % in 10 % steps; the undo arrow resets positions and zoom; "Publish" toggles to a green "Published ✓".

**Grass hills, the core effect.** A full-width 21:9 canvas pinned 10.5 rem below the hero's bottom edge, above the dashboard and below the logos, ignoring pointer events.
- Play the wind clip once, hidden, and store a frame about every 0.12 s (around 40 frames) as 1440×617 textures.
- A fragment shader removes the flat blue: with d = blue − max(red, green), alpha = 1 − smoothstep(.05, .26, d), and blue is clamped to max(red, green) + .02 so no blue fringe remains; output is premultiplied.
- The frame shown is chosen by the cursor's horizontal position (0 at the left edge, 1 at the right), smoothed, and blended between the two nearest stored frames so motion is continuous. Moving the cursor across the page therefore drags the gust across the hills; a slow two-sine idle sway (about ±9 %) keeps the grass alive when the cursor rests.
- The canvas also shifts up to 1.2 rem horizontally and 0.5 rem vertically against the cursor for parallax.
- Until the clip is cached, the still is drawn through the same shader. No opacity fades. With reduced motion only the still is shown; without WebGL a plain green gradient band replaces it.

**Customer logos:** a marquee 4.4 rem above the hero's bottom edge, on top of the grass, scrolling left (36 s loop), fading out toward both sides. White 2.2 rem weight-600 wordmarks with simple glyphs, 7.6 rem apart: zentiq, Pagewell, Clovr, Unibit, Cronda, Orbyn.

## Use cases section (white, padding 9.3 rem top, 4.4 rem sides, 9 rem bottom)

- A grey pill tag: a 3 rem black disc with a white layers icon, "USE CASES".
- Header row, bottom-aligned: h2 "Automation for / every department" (5.4 rem, line-height .98) on the left; on the right a 46.8 rem paragraph at 2.15 rem, "Flowmead helps coordinate processes across departments while maintaining clarity and control."
- Grid with 2.1 rem gaps: row one is two cards in a 49.8 : 84.2 width ratio, row two is one full-width card. Every card is 44.6 rem tall, navy with a faint 4 rem dot grid, thin white-28 % arcs and rounded outlines as decoration, a navy fade at the bottom, and a grass image whose top edge dissolves into the navy. Cards rise 4 rem and fade in on scroll. Moving the pointer over a card shifts its grass up to 1.6 rem against the pointer.

1. **Business Operations** — "Automatically routing actions and keeping operational processes moving." (centred title 2.5 rem, text 1.65 rem). Scene: two white discs joined by a thick white rod, a 9.6 rem disc with a black briefcase icon up-left and a 7.4 rem disc with two overlapping black "$" coins down-right. They are a small physics toy: each disc is sprung to its home position, is attracted to the cursor when it is within about 20 rem, and can be grabbed and flung; the rod keeps them a fixed 12.3 rem apart, so pulling one swings the other.
2. **Finance & Accounting** — "Capture invoice data, validate purchase orders, and streamline financial approvals with automated processing." Scene: a row of three translucent step cards joined by short white lines, starting off the left edge so the first is cropped: "Trigger ⋮ / New employee record created", "Extract Data ⋮ / Capture Invoice Information", "Validate ⋮ / Validate employee data" with four tiny black tags (name, email, type, date). Hovering a step lifts it 0.4 rem and brightens it, and a white pulse runs along the lines leading to it; when idle, a pulse runs along one line every 1.4 s. A small arrow with a black pill label (round avatar + text) follows the pointer inside the card with a soft lag; its text changes per step: "good flow", "ship it", "approved". It rests beside the second step when the pointer leaves.
3. **Sales & CRM** — "Qualify, score and route every lead the moment it arrives." (title and text bottom-left). Scene on the right 60 %: "Lead Qualification Trend", a green percentage plus "Conversion Increase", and a thin white rising curve with a faint fill beneath. A cream dot with a halo rides the curve under the pointer's horizontal position, with a white pill beside it showing the lead count and a dashed drop-line to the bottom. Sliding across changes the count from about 38 to 260 and the percentage from +4 % to +27 %; it rests at "124 leads" and "+18%".

## Responsive

- Up to 900 px: root scale 100vw / 80 (max 10 px); nav links hide; the dashboard narrows to 74 rem and loses its right-hand panel; the section header stacks; cards become one column.
- Up to 560 px: root scale 100vw / 46; "Login" hides; h1 4.6 rem; hero buttons stack; dashboard 60 rem wide, offset so its left part shows; h2 4.2 rem.
- Placeholder links do nothing when clicked. No horizontal scrolling at any width.
````
