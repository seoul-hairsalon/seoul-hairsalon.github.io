# Seoul Hair Salon in Myeongdong · Eunju

English one-page site for stylist **Eunju**, a Seoul hair salon in Myeongdong (RE.LABEL Hair, 6F above Ediya Coffee, 7 Myeongdong 8ga-gil), published with GitHub Pages.

- **https://seoul-hair.com/**
- **https://seoul-hair.com/in-myeongdong/** (same page at the keyword path)

## What's here

| Path | Purpose |
| --- | --- |
| `index.html` | The whole site — hero, stylist, Korean head spa, reels, official price list, booking form, map & directions, FAQ. |
| `in-myeongdong/index.html` | Generated copy of the same page at the keyword URL (relative asset paths one folder up; canonical, og:url and JSON-LD still point to `https://seoul-hair.com/` so it is not indexed as a duplicate). Rebuild with `python3 tools/build-landing.py` after editing `index.html`. |
| `images/directions-map.jpg` | Walk-in directions graphic (Exit 6 → Nature Republic → LIFEWORK COFFEE → 6F above EDIYA COFFEE). |
| `videos/perm-before-after.mp4` | Wave-perm before & after reel (the perm band on the page). |
| `videos/balayage-featured.mp4` | Balayage film on the featured balayage band (just under the perm band). |
| `videos/balayage-01…04.mp4` | The four balayage clips in the `07 Portfolio` gallery (`#work`). `01` is the same guest before her colour. |
| `videos/reels_before_after_v4.mp4` | Before & after reel (the work section). |
| `assets/poster_*.jpg`, `assets/perm-before-after-poster.jpg`, `assets/balayage-*.jpg` | Poster frames for the videos. |
| `robots.txt`, `sitemap.xml` | Crawling and sitemap — both URLs, with video and image entries. |

## The price list (as supplied by the salon)

- **Scalp Treatment:** Full 9 steps ≈60 min 120,000 · MAX 15 steps ≈90 min 180,000 · MAX+ 18 steps ≈100 min 250,000
- **Cut:** Healing Cut 70,000 · Hair Cut Master Director (Eunju) 45,000 (Stylist 35,000)
- **High-Premium Perm (cut included):** Texture Perm (men) 130/150/170 · Digital Setting Perm 180/210/230 · Magic Straight 200/230/260 · Wavy & Straight 250/280/310 · Wavy & Iron Volume 350/380/410
- **Hair Treatment:** Basic 80,000 · Shiseido 140/160/180 · Cinderella 250/300/350
- **Hair Color:** Root 70,000–100,000 · Bleach 140/160/180 · Basic Color 140/160/180 · Balayage 180/210 · Highlight Design Balayage 270/330/390 · Toning 80/90/100
- **Styling / Partial Perm / Make-up / Extras:** see `index.html` §VI
- S / M / L = hair length. Final price may vary with length and condition.

## Editing

- **Prices:** the visible list is in the `#menu` section; the booking form uses the `CATS` array further down `index.html`. Change both, then rebuild the landing page.
- **Hours:** booking slots are `SLOTS` (10:00–19:00) plus `THU_SLOT` (20:00 on Thursdays).
- **Booking:** the form builds a plain-text message (services, S/M/L, date, time, name, requests, estimate); guests copy it and send it by Instagram DM to [@re.label.hair_eunju](https://www.instagram.com/re.label.hair_eunju/). There is no server and nothing is stored.
- **Language:** elements marked `data-ko="…"` carry the Korean text for the 한국어 toggle.
- **SEO:** title, description, keywords, Open Graph and three JSON-LD blocks (`HairSalon`, `OfferCatalog`, `FAQPage`) are in `<head>`.

Push to `main`; GitHub Pages rebuilds automatically (usually under a minute).
