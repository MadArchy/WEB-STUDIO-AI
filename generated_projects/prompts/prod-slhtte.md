# Slhtte — production prompt

Build a local, single-screen agency hero for **slhtte**. The page is only black, white and the greys inside three portraits. It must not share the beige sticky layout used by later catalog pages.

## Local assets
- `assets/slhtte-cape.jpg`
- `assets/slhtte-flower.jpg`
- `assets/slhtte-braids.jpg`
- `assets/hero-poster.jpg`

No remote images, no Google Fonts, no CDN. Use Segoe UI for the sans letters, Palatino Linotype or Georgia for the serif letters, and Bahnschrift or Arial Narrow for “Get in touch”.

## Look
Three greyscale portraits sit on pure black. A lowercase wordmark `slhtte` crosses them with mixed italic, upright and serif letters and `mix-blend-mode: difference`. Dashed drafting circles and lines sit over the frame. Corner copy stays small and uppercase.

## Motion
A WebGL 2 canvas melts the photos under the pointer. Ripples curl, fade in under three seconds, and stop when the page is still. If WebGL 2 is missing, show the plain photos. Honor `prefers-reduced-motion`.

## Copy
HOMEPAGE, ABOUT US, SERVICES, CASE / STUDIES, CONTACT. IDENTITY CUT TO SHAPE / FOR MOVING BRANDS. ENGLISH, ICELANDIC, FRENCH. Showreel, Journals, Studio, Contacts, Archive. Get in touch. WE ARE READY TO TALK. SLHTTE AGENCY © 2026.
