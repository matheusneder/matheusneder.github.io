#!/usr/bin/env python3
"""Sanity checks for the static site (no dependencies).

- every local href/src/srcset reference in the HTML files resolves to a file
- every <img> has a non-empty alt (Bing's Site Scan reports alt="" as missing)
- llms.txt has its H1 and its links to the site resolve to pages and anchors
- sitemap.xml is well-formed XML
- CNAME contains exactly the expected custom domain
- the IndexNow key file is unique, holds its own name and is published
"""
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = "matheusneder.com"
errors = []


class Refs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []
        self.imgs_without_alt = []

    def handle_starttag(self, tag, attrs):
        if tag == "img" and not (dict(attrs).get("alt") or "").strip():
            self.imgs_without_alt.append(self.getpos()[0])
        for k, v in attrs:
            if not v:
                continue
            if k in ("href", "src"):
                self.refs.append(v)
            elif k == "srcset":
                self.refs += [p.split()[0] for p in v.split(",") if p.strip()]


def is_local(ref):
    u = urlparse(ref)
    return not u.scheme and not u.netloc and not ref.startswith(("#", "//", "mailto:", "tel:", "data:"))


for page in sorted(ROOT.glob("**/*.html")):
    if any(p in page.relative_to(ROOT).parts for p in (".git", ".claude", "_site")):
        continue
    parser = Refs()
    parser.feed(page.read_text(encoding="utf-8"))
    for ref in parser.refs:
        if not is_local(ref):
            continue
        path = unquote(urlparse(ref).path)
        base = ROOT if path.startswith("/") else page.parent
        target = (base / path.lstrip("/")).resolve()
        if target.is_dir():
            target = target / "index.html"
        if not target.exists():
            errors.append(f"{page.relative_to(ROOT)}: broken reference '{ref}'")
    for line in parser.imgs_without_alt:
        errors.append(f"{page.relative_to(ROOT)}:{line}: <img> without descriptive alt text")

# llms.txt: starts with the H1 the llmstxt.org format requires, and every link
# to this site points to an existing page and, when it has one, anchor.
llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
if not llms.startswith("# "):
    errors.append("llms.txt: must start with an H1 ('# Title')")
for url in re.findall(r"\]\((https://" + re.escape(DOMAIN) + r"/[^)\s]*)\)", llms):
    u = urlparse(url)
    target = ROOT / unquote(u.path).lstrip("/")
    if target.is_dir():
        target = target / "index.html"
    if not target.exists():
        errors.append(f"llms.txt: broken link '{url}'")
    elif u.fragment and f'id="{u.fragment}"' not in target.read_text(encoding="utf-8"):
        errors.append(f"llms.txt: missing anchor in '{url}'")

try:
    ET.parse(ROOT / "sitemap.xml")
except Exception as e:  # noqa: BLE001
    errors.append(f"sitemap.xml: {e}")

cname = (ROOT / "CNAME").read_text(encoding="utf-8").strip() if (ROOT / "CNAME").exists() else None
if cname != DOMAIN:
    errors.append(f"CNAME must contain '{DOMAIN}', found {cname!r}")

# IndexNow key (scripts/indexnow.py): one <32 hex digits>.txt at the root that
# holds its own name, copied to the published site by the deploy workflow.
keys = [p for p in ROOT.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem)]
if len(keys) != 1:
    errors.append(f"IndexNow: expected one key file (<32 hex digits>.txt) at the root, found {len(keys)}")
else:
    key = keys[0]
    if key.read_text(encoding="utf-8").strip() != key.stem:
        errors.append(f"IndexNow: {key.name} must contain its own name, without '.txt'")
    if key.name not in (ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8"):
        errors.append(f"IndexNow: {key.name} is not copied to the site in .github/workflows/pages.yml")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print("Site checks passed.")
