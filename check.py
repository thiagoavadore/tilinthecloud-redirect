#!/usr/bin/env python3
"""Check that each redirect page forwards to the right URL on thiagodefaria.com. Stdlib only."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NEW = "https://thiagodefaria.com"
PAGES = {"index.html": "/", "404.html": "/", "delivery-lab/index.html": "/delivery-lab/"}
JS = f'location.replace("{NEW}" + location.pathname + location.search + location.hash);'

failures = 0


def report(ok, msg):
    global failures
    print(f"{'PASS' if ok else 'FAIL'}  {msg}")
    failures += 0 if ok else 1


for name, path in PAGES.items():
    html = (ROOT / name).read_text()
    report(f'<link rel="canonical" href="{NEW}{path}" />' in html, f"{name}: canonical is {NEW}{path}")
    report(f'<meta http-equiv="refresh" content="0; url={NEW}{path}" />' in html, f"{name}: meta refresh goes to {NEW}{path}")
    report(JS in html, f"{name}: script keeps path, query and fragment")
    report(html.index("<script>") < html.index("http-equiv"), f"{name}: script runs before the meta refresh")
# CNAME is added at cutover (site repo BACKLOG T44, step 4), once the site repo has released the domain.
cname = ROOT / "CNAME"
report(not cname.exists() or cname.read_text().strip() == "tilinthecloud.com", "CNAME is absent (before cutover) or tilinthecloud.com")
report((ROOT / ".nojekyll").exists(), ".nojekyll present")
for card in ("og-cover.png", "og-delivery-lab.png"):
    report((ROOT / "assets/brand/social" / card).is_file(), f"old share card {card} kept at its old path")

print()
if failures:
    print(f"{failures} FAIL")
    sys.exit(1)
print("redirect checks green")
