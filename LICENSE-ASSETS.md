# Asset licenses

Every font, icon, image and tool used by this website, and the license it's under.

## Fonts (self-hosted in `assets/fonts/`)

| Font | Used for | Source | License |
|---|---|---|---|
| **Archivo** (variable, width + weight, Latin subset) | Headings | Omnibus-Type, https://github.com/Omnibus-Type/Archivo, via the `@fontsource-variable/archivo` 5.3.0 package | SIL Open Font License 1.1. Full text: `assets/fonts/OFL-Archivo.txt` |
| **Inter** (variable weight, Latin subset) | Body text | Rasmus Andersson, https://github.com/rsms/inter, via the `@fontsource-variable/inter` 5.3.0 package | SIL Open Font License 1.1. Full text: `assets/fonts/OFL-Inter.txt` |

The OFL allows free use, including commercial use, and embedding in websites. The fonts may not be sold on their own.

## Icons

All icons (phone, text, panel, bulb, outlet and the rest) are simple line drawings made by Old Vine Studio for this site, written as inline SVG in the HTML. No third-party icon set is used. They belong to TruWork Electric with the site.

## Logo and brand files (`brand/`, `favicon*`, `apple-touch-icon.png`, `images/og-image.png`)

Logo "01 Engraved Bolt-W" by Old Vine Studio for TruWork Electric, navy version (white letters, yellow bolt and rules, on navy #14213D). The lettering is Cinzel and Gillius ADF (both SIL OFL 1.1), converted to outlines. `brand/logo.svg` and `brand/logo-dark.svg` are the navy logo with a transparent background (used on the navy header and footer), `brand/logo-navy.svg` includes the navy background, and `brand/icon.svg` and the favicons use the logo's own bolt-cut "W" on navy. The files belong to TruWork Electric once delivered.

## Illustrations and images

- The hero circuit drawing is an original inline SVG made for this site.
- `images/placeholder-photo.webp` and `images/about/marcos-placeholder.webp` are generated placeholders. Replace them with real photos.
- Gallery photos (`images/gallery/`) are Marcos's own photos of his own work.

## Tools used by the photo uploader (`.github/`)

These run only inside GitHub Actions and aren't part of the website:

| Tool | License |
|---|---|
| Pillow 13.0.0 | MIT-CMU (HPND) |
| pillow-heif 1.9.0 (includes libheif for iPhone HEIC photos) | BSD-3-Clause (libheif: LGPL-3.0) |
| actions/checkout, actions/setup-python | MIT |

## Code

The HTML, CSS and JavaScript were written for TruWork Electric by Old Vine Studio and belong to TruWork Electric.

## Share card QR code generator (`card/card.js`)

The QR code on the share card (`card/`) is drawn in the browser by **QR Code Generator for JavaScript** 2.0.4 by Kazuhiko Arase (https://github.com/kazuhikoarase/qrcode-generator), bundled at the top of `card/card.js` (no outside service). "QR Code" is a registered trademark of DENSO WAVE INCORPORATED. It is under the MIT License:

> Copyright (c) 2009 Kazuhiko Arase
>
> Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:
>
> The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.
>
> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

The share card's app icons (`card/icons/`) and contact photo are made from `brand/icon.svg`.
