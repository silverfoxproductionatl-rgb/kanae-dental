# かなえデンタルクリニック Website renewal (proposal)

Renewal proposal for [kanaedental.com](https://kanaedental.com/) (医療法人美戸会 かなえデンタルクリニック, 大阪市住吉区長居西).
Website designed by **Silver Fox Production ATL, Inc.**

## Design direction (Web Design Consultation codes)

D04 Minimal/Clean · B04 Premium · S04 Heavily rounded cards · C02 Photo + Text · K04 Raised ·
G02 Standard spacing · H05 Split-screen hero · L05 Editorial · P05 Natural color · M04 Brand color menu ·
BG6 Gradient · CP3 Pastels · T01 Modern sans (Zen Kaku Gothic New + Manrope) · A02 Elegant motion

Brand pink `#d85294` and gold `#c7a24a` are taken from the clinic logo.

## Structure

```
index.html  dental.html  artmakeup.html  beauty-injections.html
staff.html  testimonials.html  contacts.html  404.html
assets/css/site.css     shared styles
assets/js/site.js       shared card viewer, menu, hero slideshow, reveal
assets/img/             photos and logo carried over from the current site (WebP)
assets/icons/           favicons
build.py + content.py   generator for every HTML page
sitemap.xml robots.txt
```

Page file names match the current site so existing URLs keep working.

## Editing

The HTML files are generated. Edit text in `content.py` (page bodies) or `build.py`
(header, footer, shared parts), then run:

```
python3 build.py
```

`build.py` adds a content hash to the CSS and JS URLs (`site.css?v=xxxx`) on every build,
so browsers always load the latest files after a deploy (cache busting).

### Card viewer (shared on every page)

Any element with `data-card` inside a `data-deck` container becomes an expandable card:
click or tap to open, swipe or mouse-drag left/right (also arrow buttons, ←/→ keys and
trackpad gestures) to move within the same deck, swipe down / click outside / Esc / × to close.
The × sits on the top-right of the card photo. The scroll position is kept on close.
Each deck sets the opened size with `data-vw`, `data-vh` and the photo ratio with `data-mar`,
so all cards of a deck open at the same size. Cards also open from a URL hash, e.g.
`artmakeup.html#art-award`.

## Publishing

Hosted on GitHub Pages from the `main` branch (root). Every push to `main` redeploys.

## Before going live on kanaedental.com

1. Set `PREVIEW = False` in `build.py` and run `python3 build.py` (removes `noindex`, adds canonical).
2. Point the domain to GitHub Pages (add a `CNAME` file with `kanaedental.com`).
3. Confirm the open items listed in the proposal report (Saturday hours, contact form, campaign news,
   medical advertising guideline review).
