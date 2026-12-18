# tilinthecloud.com (redirect only)

`tilinthecloud.com` was the front door of Thiago de Faria's consulting practice until December 2026.
The site now lives at **https://thiagodefaria.com** (source: `thiagoavadore/tilinthecloud-site`, ADR 0023).
This repo keeps the old domain on GitHub Pages and forwards every path to the same path there.

- `index.html`, `delivery-lab/index.html`: forward the two pages that existed.
- `404.html`: GitHub Pages serves it for every other path; it forwards to the same path on the new domain.
- `assets/brand/social/*.png`: the share cards at their old URLs, so links shared before the move keep an image.
- `CNAME` (`tilinthecloud.com`) is added at cutover, once the site repo has released the domain. The DNS zone is unchanged; it also carries the mail records and the
  `writing` subdomain (the newsletter), which this repo does not touch.

GitHub Pages cannot send an HTTP 301, so each page uses `location.replace` with a meta refresh
fallback and a canonical link to the new URL.

Check before pushing: `python3 check.py`.
