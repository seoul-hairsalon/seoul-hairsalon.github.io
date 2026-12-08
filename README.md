# RE.LABEL Hair · Eunju — Myeongdong hair salon & Korean head spa

English one-page site for stylist **Eunju** at RE.LABEL Hair (Parkjun Beauty Lab Myeongdong 2nd Branch, Seoul), published with GitHub Pages:

**https://skymicky1-wq.github.io/**

## What's here

| Path | Purpose |
| --- | --- |
| `index.html` | The whole site — hero, stylist, head spa, reels, menu & prices, booking form, map, FAQ. |
| `videos/reels_blonde_eunju_ig.mp4` | Blonde transformation reel (autoplay, muted, loop, controls). |
| `videos/reels_before_after_v4.mp4` | Before & after reel. |
| `assets/poster_*.jpg` | Poster frames for the two videos (also the Open Graph image). |
| `robots.txt`, `sitemap.xml` | Crawling and the single-page sitemap (with video/image entries). |

## Editing

- **Prices / menu:** the visible list is in the `#menu` section; the same services feed the booking form in the `SERVICES` array near the bottom of `index.html`. Change both.
- **Hours:** the booking slots are `SLOTS` (10:00–19:00) plus `THU_SLOT` (20:00 on Thursdays).
- **Booking:** the form builds a plain-text message; guests copy it and send it by Instagram DM to [@re.label.hair_eunju](https://www.instagram.com/re.label.hair_eunju/). There is no server and no stored data.
- **Language:** elements marked `data-ko="…"` carry the Korean text for the 한국어 toggle.
- **SEO:** title, description, keywords, Open Graph and two JSON-LD blocks (`HairSalon`, `FAQPage`) are in `<head>`. Update `sitemap.xml` `lastmod` when content changes.

Push to `main` and GitHub Pages rebuilds automatically (usually under a minute).
