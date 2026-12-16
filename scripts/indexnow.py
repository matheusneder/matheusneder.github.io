#!/usr/bin/env python3
"""Notify IndexNow of the site's pages that changed (no dependencies).

IndexNow tells the search engines that support it (Bing, Yandex, Seznam,
Naver and others; not Google) to recrawl a URL now instead of on their own
schedule. One request to api.indexnow.org reaches all of them.

The URLs come from sitemap.xml, and each one maps to its file in the
repository (https://matheusneder.com/en/ -> en/index.html). With --since
COMMIT, only the URLs whose file changed between COMMIT and HEAD are sent.
All of them are sent without it, when COMMIT is not in the local history
(first push, force push, manual run) or when the key file is new. When no
page changed, nothing is sent.

The key is the name and the content of the only <32 hex digits>.txt file at
the repository root. It is published at https://matheusneder.com/<key>.txt,
where the search engines fetch it to confirm that the request comes from the
site. Run this only after a deploy, so the key file and the pages are live.

Usage: python scripts/indexnow.py [--since COMMIT] [--dry-run]
"""
import argparse
import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = "matheusneder.com"
ENDPOINT = "https://api.indexnow.org/indexnow"
SITEMAP_NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
KEY_NAME = re.compile(r"[0-9a-f]{32}")


def find_key():
    files = [p for p in ROOT.glob("*.txt") if KEY_NAME.fullmatch(p.stem)]
    if len(files) != 1:
        sys.exit(f"Expected one IndexNow key file (<32 hex digits>.txt) at the root, found {len(files)}.")
    key = files[0].stem
    if files[0].read_text(encoding="utf-8").strip() != key:
        sys.exit(f"{files[0].name} must contain its own name, without '.txt'.")
    return key


def sitemap_urls():
    root = ET.parse(ROOT / "sitemap.xml").getroot()
    return [loc.text.strip() for loc in root.findall("sm:url/sm:loc", SITEMAP_NS)]


def source_file(url):
    path = urlparse(url).path.lstrip("/")
    return path + "index.html" if path == "" or path.endswith("/") else path


def changed_files(since):
    """Files changed between `since` and HEAD, or None when that can't be told."""
    if not since or set(since) == {"0"}:  # no previous commit, or a new branch
        return None
    diff = subprocess.run(
        ["git", "diff", "--name-only", since, "HEAD"],
        cwd=ROOT, capture_output=True, text=True,
    )
    return set(diff.stdout.splitlines()) if diff.returncode == 0 else None


def main():
    parser = argparse.ArgumentParser(description="Notify IndexNow of the site's pages that changed.")
    parser.add_argument("--since", help="commit to compare with HEAD; only pages changed since then are sent")
    parser.add_argument("--dry-run", action="store_true", help="print the request instead of sending it")
    args = parser.parse_args()

    key = find_key()
    urls = sitemap_urls()
    changed = changed_files(args.since)
    if changed is None:
        print("No earlier commit to compare with: sending every page in the sitemap.")
    elif f"{key}.txt" in changed:
        print("The key is new: sending every page in the sitemap.")
    else:
        urls = [u for u in urls if source_file(u) in changed]
        if not urls:
            print("No page in the sitemap changed: nothing to send.")
            return

    body = {
        "host": DOMAIN,
        "key": key,
        "keyLocation": f"https://{DOMAIN}/{key}.txt",
        "urlList": urls,
    }
    if args.dry_run:
        print(json.dumps(body, indent=2))
        return

    request = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8"},
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            status = response.status
    except urllib.error.HTTPError as e:
        # 400 bad request, 403 key not valid, 422 URL or key outside the host, 429 too many requests.
        sys.exit(f"IndexNow refused the request: HTTP {e.code} {e.reason}\n{e.read().decode('utf-8', 'replace')}")
    except urllib.error.URLError as e:
        sys.exit(f"Could not reach IndexNow: {e.reason}")
    # 200: received. 202: received, the key is still being checked.
    print(f"IndexNow answered HTTP {status} for:")
    print("\n".join(urls))


if __name__ == "__main__":
    main()
