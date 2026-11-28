"""Links to the Wedding Venues We've Styled page from the rest of the site (Olly, 2026-11-28). Run on every page by
scripts/apply-page-meta.py, so they hold whatever a build script writes. Idempotent.

- Footer: "Venues we've styled" at the top of the About us column.
- Main menu: "Who we are" between Showroom and Testimonials (MENU_* below), marked current on its own page.
- Venue banner: map snapshot on the left (images/venues-map-banner-*.webp, a still of the map taken 2026-11-28;
  retake it if the map changes a lot), title and synopsis on the right, linking to the venues page. Placed on the
  pages in BANNER_PAGES, before the marker given for each. It links css/venue-banner.css itself.
"""
import hashlib
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HUB = "/wedding-venues"

FOOTER_ANCHOR = '<a href="/who-we-are" class="footer-link">Who we are</a>'
FOOTER_LINK = '<a href="/wedding-venues" class="footer-link">Venues we&#x27;ve styled</a>'

MENU_ANCHOR = re.compile(r'<a href="/our-testimonials"[^>]*class="mainnavstyling w-nav-link')
MENU_LINK = '<a href="/who-we-are" class="mainnavstyling w-nav-link{cur}"{aria}>Who we are</a>\n          '
MENU_RE = re.compile(r'<a href="/who-we-are" class="mainnavstyling w-nav-link[^"]*"[^>]*>Who we are</a>\n          ')

# page (path without .html) -> the markup the banner goes in front of
BADGES = '<div class="badgesection">'
BANNER_PAGES = {p: BADGES for p in (
    "dorset-wedding-styling",
    "bespoke-florals/the-ceremony", "bespoke-florals/the-reception", "bespoke-florals/your-florals",
    "bespoke-florals/installations",
    "table-decor", "signage", "small-props", "seating-areas",
)}

TITLE = "Wedding Venues We&#x27;ve Styled"
SYNOPSIS = ("From Minterne House to Pennsylvania Castle, explore our illustrated map of the Dorset venues where "
            "we&#x27;ve styled weddings, with real photos, couples&#x27; own words and styling notes for each one.")


def version(path):
    return hashlib.sha1(open(os.path.join(ROOT, path), "rb").read()).hexdigest()[:8]


def banner():
    img = "/images/venues-map-banner"
    return ('<!-- venue-banner:start -->'
            f'<link href="/css/venue-banner.css?v={version("css/venue-banner.css")}" rel="stylesheet" type="text/css">'
            f'<section class="vb" aria-labelledby="vb-title"><a href="{HUB}" class="vb-inner">'
            f'<span class="vb-map"><img src="{img}-800.webp" srcset="{img}-600.webp 600w, {img}-800.webp 800w, {img}-1200.webp 1200w" '
            'sizes="(max-width: 767px) 100vw, 420px" alt="Illustrated map of Dorset with the wedding venues we&#x27;ve styled" '
            'loading="lazy" decoding="async"></span>'
            f'<span class="vb-text"><span id="vb-title" class="vb-title">{TITLE}</span>'
            f'<span class="vb-lead">{SYNOPSIS}</span>'
            '<span class="vb-more">Explore the map<span aria-hidden="true"> &rarr;</span></span></span></a></section>'
            '<!-- venue-banner:end -->\n  ')


def process(page, rel):
    page = MENU_RE.sub("", page)
    m = MENU_ANCHOR.search(page)
    if m:
        here = rel == "who-we-are"
        link = MENU_LINK.format(cur=" w--current" if here else "", aria=' aria-current="page"' if here else "")
        page = page[:m.start()] + link + page[m.start():]
    if FOOTER_ANCHOR in page and FOOTER_LINK not in page:
        page = page.replace(FOOTER_ANCHOR, FOOTER_LINK + "\n              " + FOOTER_ANCHOR)
    page = re.sub(r"<!-- venue-banner:start -->.*?<!-- venue-banner:end -->\n  ", "", page, flags=re.S)
    if rel in BANNER_PAGES and BANNER_PAGES[rel] in page:
        page = page.replace(BANNER_PAGES[rel], banner() + BANNER_PAGES[rel], 1)
    return page
