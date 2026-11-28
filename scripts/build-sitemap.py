#!/usr/bin/env python3
"""Writes sitemap.xml and robots.txt for https://www.winterbornehireandstyling.co.uk.

The sitemap lists every published page except those in SKIP (hidden or prototype pages), using each page's
canonical address. Run it after adding or removing pages:  python3 scripts/build-sitemap.py

robots.txt allows everything and points crawlers to the sitemap.
"""
import glob, hashlib, json, os, re, subprocess
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.winterbornehireandstyling.co.uk"

# Not in the sitemap: the error page, mock-ups and prototypes, and pages hidden from the menu
SKIP = {"404", "bridal-bouquets-delivery", "quote-builder", "large-props", "wedding-venues"}
SKIP_FOLDERS = ("large-prop-collection/", "wedding-venues/")


DATES = os.path.join(ROOT, "data", "page-dates.json")


def content_key(text):
    """A page's own content: its words and photos from the main heading to the footer. Site-wide changes to the
    head, menu, footer, scripts or image sizes don't count as the page changing."""
    start = text.find("<h1")
    ends = [i for i in (text.find('class="badgesection"'), text.find("footergrid")) if i > 0]
    body = text[start if start > 0 else 0:min(ends) if ends else len(text)]
    body = re.sub(r"<script\b.*?</script>|<style\b.*?</style>", " ", body, flags=re.S)
    photos = sorted(set(re.sub(r"-(?:\d+|p-\d+)(?=\.\w+$)", "", os.path.basename(src))
                        for src in re.findall(r'<img\b[^>]*\bsrc="([^"]+)"', body)))
    words = " ".join(re.sub(r"<[^>]+>", " ", body).split())
    return hashlib.sha1((words + "|" + "|".join(photos)).encode()).hexdigest()


def lastmod(page, text, dates):
    """The day the page's own content last changed (data/page-dates.json), so dates stay true however often the
    shared parts of every page are rebuilt."""
    key = content_key(text)
    if dates.get(page, {}).get("key") != key:
        dates[page] = {"key": key, "date": date.today().isoformat()}
    return dates[page]["date"]


def priority(url):
    if url == "/":
        return "1.0"
    depth = url.strip("/").count("/")
    return "0.8" if depth == 0 else "0.6"


if __name__ == "__main__":
    dates = json.load(open(DATES, encoding="utf-8")) if os.path.exists(DATES) else {}
    entries = []
    for path in sorted(glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True)):
        rel = os.path.relpath(path, ROOT)
        page = rel[:-5].replace(os.sep, "/")
        if rel.startswith(("node_modules", "netlify")) or page in SKIP or page.startswith(SKIP_FOLDERS):
            continue
        text = open(path, encoding="utf-8").read()
        m = re.search(r'<link href="(https://[^"]+)" rel="canonical">', text)
        url = m.group(1) if m else SITE + "/" + ("" if page == "index" else page.replace("/index", ""))
        path_part = url[len(SITE):] or "/"
        entries.append((path_part, url, lastmod(page, text, dates)))
    entries.sort(key=lambda e: (e[0] != "/", e[0].count("/"), e[0]))
    urls = "\n".join(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{d}</lastmod>\n    <priority>{priority(p)}</priority>\n  </url>"
                     for p, u, d in entries)
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "\n</urlset>\n")
    open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write(
        "# Winterborne Hire & Styling\nUser-agent: *\nAllow: /\n\nSitemap: " + SITE + "/sitemap.xml\n")
    json.dump(dates, open(DATES, "w", encoding="utf-8"), indent=1, sort_keys=True)
    print(f"sitemap.xml: {len(entries)} pages; robots.txt written")
