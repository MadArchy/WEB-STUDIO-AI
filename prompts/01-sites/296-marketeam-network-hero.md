# Marketeam — Copy Prompt (MotionSites.ai)

| Campo | Detalle |
| :--- | :--- |
| **Nombre** | Marketeam |
| **Colección** | Sites — Hero Sections & Landing Pages (/templates/free) |
| **Categoría / Tema** | Website / Hero & Landing |
| **URL Original** | https://motionsites.ai/design/network-hero |
| **Slug** | `/design/network-hero` |
| **Longitud del Prompt** | 10,140 caracteres |

## Descripción

Free AI website template. A modern website for a place to hire marketing experts, with circles of expert photos orbiting a center, partner logos and a…

---

## Copy Prompt (Texto Íntegro Original)

````markdown
Create a single-page React + Vite landing page for "Marketeam" -- a marketing talent platform. Use Inter (400, 500, 600, 700) and Urbanist (600, 700) from Google Fonts. The page is a full-viewport hero with a header, left content area, right animated circles visualization, and a bottom logo ticker strip.

---

### Background

Full-page background image covering the entire viewport:
```
https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20260624_111401_56af5012-2263-45d3-849a-8688084d7c2a.png&w=1280&q=85
```
Applied as `background: url(...) center center / cover no-repeat` on the root `.app` container.

---

### Header

- Flexbox row, `justify-content: space-between`, padding `24px 64px`, max-width `1920px`, centered.
- **Left side**: Logo image + nav links
  - Logo: `<img>` with height 32px from: `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261218_060625_719e5509-a77b-455e-b79f-ee8093cfa3c1.47e9b4bdc197da3953261009088659e9ef7e50db6e248227c3fbeb93b9758421.png&w=2560&q=85`
  - Nav links: "Your Team", "Solutions", "Blog", "Pricing" -- color `#000000`, 15px, font-weight 400, with underline animation on hover (scaleX from 0 to 1, transform-origin left, 0.3s ease).
- **Right side**: "Log In" link + "Join Now" button
  - Log In: color `#ffffff`, 15px, weight 500, same underline hover as nav but white.
  - Join Now: pill button (border-radius 50px), black bg (`#000000`), white text, padding `12px 26px`, 15px, weight 500. On hover a `#A068FF` fill slides in from left using `::after` with `translateX(-100%)` to `translateX(0)`, cubic-bezier(0.22, 1, 0.36, 1), 0.4s. Button uses `overflow: hidden`.
  - The button is wrapped in a `.btn-border-wrap` div that has a rotating conic-gradient border using `::before` with `inset: -3px`, `padding: 3px`, mask technique for border-only effect. The gradient is: `conic-gradient(from var(--border-angle), #A068FF, #070319, #A068FF, #070319, #A068FF)`. It rotates via CSS `@property --border-angle` from `0deg` to `360deg` in 3s linear infinite.

---

### Hero Left

- `flex: 0 1 600px`, `padding-top: 40px`
- **Heading**: Typewriter effect, font Urbanist, 64px, weight 600, line-height 64px, letter-spacing -1.5px. Text: "Unlock Top Marketing Talent You Thought Was Out of Reach -- Now Just One Click Away!". The first 67 characters are colored `#000000`, the rest `#ffffff`. A blinking purple cursor (`#A068FF`) appears during typing. Typing speed: 35ms per character, starts after 400ms delay.
- **"Start Project" button**: Same pill style as Join Now but slightly larger (padding `14px 28px`, 16px), bg `#060218`. Has a right-arrow chevron SVG icon (18x18). Hover fill slides from right (`translateX(100%)` to `translateX(0)`). Also wrapped in `.btn-border-wrap` with the same rotating gradient border. Appears after typing finishes (animation-delay 3.2s).
- **Cursor element**: A purple cursor icon (SVG: pointer arrow filled `#A068FF`) + "David" label (pill badge, bg `#A068FF`, white text, 16px, weight 500, padding `8px 16px`, border-radius 20px). Positioned `margin-left: 290px`, `margin-top: 40px`. Appears with animation-delay 3.6s.

---

### Hero Right -- Circles Visualization

- Container: `720x720px`, centered.
- 4 concentric circles (orbits), each rotating slowly:
  - Orbit 1 (innermost): 353px diameter, spins left (counterclockwise) 30s
  - Orbit 2: 501px diameter, spins right 40s
  - Orbit 3: 649px diameter, spins right 50s
  - Orbit 4 (outermost): 797px diameter, spins left 60s
- Each circle has a 1px gradient border: `linear-gradient(180deg, rgba(217, 161, 255, 0) 0%, rgba(217, 161, 255, 1) 43%, rgba(217, 161, 255, 0) 100%)` applied via the mask technique.
- **Center circle (orbit-1)**: Displays an animated count-up number "20k+" (Urbanist 64px, weight 500) and "Specialists" label (Urbanist 16px, weight 600). Counter-rotates to stay upright.
- **Avatars** placed on orbits using `transform: translate(-50%, -50%) rotate(Xdeg) translate(radius) rotate(-Xdeg)`:
  - Avatar images (58px default, some 78px/88px) from these URLs:
    - `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261218_060621_46e2d49e-e665-4126-a41d-1c1b84809e17.26dd8caeec8efdb327eaa598bde5d7211cc5b5218e02c274a0ef59a496419e9d.png&w=2560&q=85` (orbit 1, at 270deg, 177px radius, square with border-radius 20px, purple glow)
    - `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261218_060621_9482b550-383a-4061-bc1e-146b4924e838.d7b1dceb59f61857f9699792b818333c88d6c25b173f4c7b550419a3c89c5bdb.png&w=2560&q=85` (orbit 2, at 60deg, 251px, round, yellow glow)
    - `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261218_060622_ab9c2114-c8d9-4552-901a-00946b8810c3.65df21f9cb8e29905ad0c99121a5e13bf0d75332fd543e3ac0598e0a163053a1.png&w=2560&q=85` (orbit 2, at 180deg, 251px, 78px, pink glow)
    - `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261218_060621_daceebdc-e16d-40d7-926c-636318ccc9f3.8c798a5072cd43ae81edb12ce49090cd9933015458762a176cddca43e21a6a5e.png&w=2560&q=85` (orbit 2, at 300deg, 251px, square border-radius 20px, blue glow)
    - `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261218_060622_41524bd2-008f-4a08-965b-58a2c6845057.7c82b9f9a39f4bed5af8edaded95b930a7f5bc247bf200929f61fc04e7ac8187.png&w=2560&q=85` (orbit 3, at 130deg, 325px, 88px, pink glow)
    - `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261218_060622_0107c97e-b372-446b-98d3-8ce0e58bafe9.24e470b1a3056a66b53f1e9e0079dc61c0095343d4a40183e2cf48673bad2e99.png&w=2560&q=85` (orbit 4, at 30deg, 399px, purple glow)
    - `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261218_060624_19facb16-ae60-48ed-a9ae-4e87647f0eca.74014eda99379f53efd8f8d57e7dff8a8d9c310142c29e5f6d78a2f02e783a96.png&w=2560&q=85` (orbit 4, at 95deg, 399px, 88px, square border-radius 24px, orange glow)
    - `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261218_060622_11672497-5725-4fe3-b890-dccc95cb869a.9b3ecce49c36f0b538af3308ed51c5ba26a2a9a0e1dc44e6ac3be55658e00f14.png&w=2560&q=85` (orbit 4, at 220deg, 399px, 88px, square border-radius 24px, pink glow)
    - `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261218_060621_29701dae-7df4-44a9-a6bd-4781d555f97f.117afbf802031b044ddafb231d6302cbe2234a9b3c2e511e124a9b55d7e9f09a.png&w=2560&q=85` (orbit 4, at 320deg, 399px, purple glow)
  - Each avatar has a staggered fly-in animation (scale 0.3 + rotate -180deg + blur -> normal), delays from 0.6s to 2.3s.

---

### Logo Ticker (Bottom)

- Horizontal infinitely scrolling strip of partner logos, `gap: 64px`, 20s animation.
- Fade masks on left/right edges (linear-gradient mask).
- 5 unique logos (transparent images) repeated 4x for seamless loop:
  - `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261218_060625_0229d066-af1b-45ee-b595-a3f48db2f655.65af6a6d53fd87b20c3e6c28c21ff58bd0f6378129d19d41f7ae538d31bf2e45.png&w=2560&q=85`
  - `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261218_060625_879498f6-4d96-4c74-9631-cb345b276863.2cdb86ddeb5f0c2d425d05a6657854c888261976bc6286746cbd7f73feea864e.png&w=2560&q=85`
  - `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261218_060625_2f257a39-1a6c-4fd5-9b09-6449f471e826.4b4a6ef4335ebf2c8885da6e4c29b9285575141cb8de144588946d8aea1e8c2c.png&w=2560&q=85`
  - `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261218_060626_c16ae5bc-3f10-4b2e-bfab-4d67c02fecbf.3f9f4136489ae580deb68ac6a503d1ea201bedaa2b885c38ad8ea9a0c15cf5de.png&w=2560&q=85`
  - `https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261218_060624_08b31de6-011c-4d99-9793-9518bd1f7aee.8fa56e41ffe661cbbe9bb2f724c0c2ef3af8dee6cfb036d37c9f2ecffd190b2d.png&w=2560&q=85`
- Each logo: `width: 137px`, `height: 40px`, `object-fit: contain`.

---

### Entrance Animations

- Header: fade-down (translateY -20px to 0, 0.8s)
- Hero left: fade-up (translateY 40px to 0, 1s)
- Hero right circles: scale-in (scale 0.85 to 1 + opacity, 1.2s, delay 0.3s)
- Logos section: fade-up, delay 0.6s
- All using `cubic-bezier(0.22, 1, 0.36, 1)` easing.

---

### Responsive Breakpoints

- **1280px**: circles scale 0.85
- **1024px**: stack layout (flex-direction column), heading 48px, circles scale 0.7, nav gap shrinks
- **768px**: hide nav, heading 36px, circles scale 0.5
- **480px**: heading 28px, circles scale 0.4, smaller buttons/logos

---

### Key Colors

- Primary accent: `#A068FF`
- Background dark: `#060218` / `#070319`
- Text dark: `#000000`
- Text light: `#ffffff`
- Body bg fallback: `#0a0a0a`

---

### Technical Details

- React (useState, useEffect, useRef), Vite build
- Custom `useCountUp` hook: animates 0 to 20 over 2s with easeOutCubic, starts after 1.2s delay
- `TypewriterHeading` component: types char by char at configurable speed
- CSS `@property --border-angle` for the animated border gradient
- No external animation libraries -- pure CSS animations + JS for typewriter/counter
````
