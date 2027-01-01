#!/usr/bin/env python3
"""Put the shared menu on every page. Edit LINKS here, run from the repo root, and commit.

    python3 tools/apply-site-menu.py
"""
import glob
import re

LINKS = [
    ("Stories", "/stories/"),
    ("Opinion", "/#opinion"),
    ("Events", "/#events"),
    ("Street Names", "/honorary-street-names/"),
    ("About", "/about/"),
]
SUBSCRIBE = "https://eastnewyorktimes1.substack.com"

items = "\n".join(f'          <li><a href="{u}">{t}</a></li>' for t, u in LINKS)
MENU = f"""<header class="site-menu">
    <div class="site-menu-bar">
      <a href="/" class="site-menu-logo" aria-label="East New York Times home">
        <span class="site-menu-name">East New York <span>Times</span></span>
        <span class="site-menu-tag">East New York &middot; Brooklyn &middot; Est. 2026</span>
      </a>
      <nav class="site-menu-links" id="site-menu-links" aria-label="Primary">
        <ul>
{items}
        </ul>
      </nav>
      <a href="{SUBSCRIBE}" class="site-menu-subscribe" target="_blank" rel="noopener">Subscribe</a>
      <button type="button" class="site-menu-toggle" aria-expanded="false" aria-controls="site-menu-links" aria-label="Open menu"><span></span></button>
    </div>
  </header>"""
CSS = '<link rel="stylesheet" href="/site-menu.css" />'
JS = '<script src="/site-menu.js" defer></script>'

pages = ["index.html"] + sorted(glob.glob("*/index.html"))
for page in pages:
    with open(page, encoding="utf-8", newline="") as f:
        text = original = f.read()
    body = text.index("<body")
    start = text.index("<header", body)
    end = text.index("</header>", start) + len("</header>")
    if 'class="header"' not in text[start:start + 60] and 'class="site-menu"' not in text[start:start + 60]:
        raise SystemExit(f"{page}: page header not recognized")
    text = text[:start] + MENU + text[end:]
    # Some pages kept a separate phone menu right after the header.
    after = start + len(MENU)
    text = text[:after] + re.sub(r'^\s*<nav class="mobile-nav".*?</nav>', "", text[after:], count=1, flags=re.S)
    if CSS not in text:
        text = text.replace("</head>", f"  {CSS}\n  {JS}\n</head>", 1)
    if text != original:
        with open(page, "w", encoding="utf-8", newline="") as f:
            f.write(text)
print(f"Menu applied to {len(pages)} pages")
