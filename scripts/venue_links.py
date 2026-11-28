"""Links to the Wedding Venues We've Styled page from the rest of the site (Olly, 2026-11-28). Run on every page by
scripts/apply-page-meta.py, so they hold whatever a build script writes. Idempotent.

- Footer: "Venues we've styled" at the top of the About us column.
- Venue banner: map thumbnail on the left, title and synopsis on the right, linking to the venues page. Placed on
  the pages in BANNER_PAGES, before the marker given for each (styles: "Venue banner" in css/site.css).
"""
import hashlib
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HUB = "/wedding-venues"

FOOTER_ANCHOR = '<a href="/who-we-are" class="footer-link">Who we are</a>'
FOOTER_LINK = '<a href="/wedding-venues" class="footer-link">Venues we&#x27;ve styled</a>'

# page (path without .html) -> the markup the banner goes in front of
BANNER_PAGES = {"dorset-wedding-styling": '<div class="badgesection">'}

TITLE = "Wedding Venues We&#x27;ve Styled"
SYNOPSIS = ("From Minterne House to Pennsylvania Castle, explore our illustrated map of the Dorset venues where "
            "we&#x27;ve styled weddings, with real photos, couples&#x27; own words and styling notes for each one.")


def thumb_url():
    path = os.path.join(ROOT, "images", "venues-map-thumb.svg")
    if not os.path.exists(path):
        return None
    return "/images/venues-map-thumb.svg?v=" + hashlib.sha1(open(path, "rb").read()).hexdigest()[:8]


def banner():
    src = thumb_url()
    if not src:
        return ""
    return ('<!-- venue-banner:start --><section class="vb" aria-labelledby="vb-title"><a href="' + HUB + '" class="vb-inner">'
            f'<span class="vb-map"><img src="{src}" alt="Illustrated map of Dorset with the wedding venues we&#x27;ve styled" '
            'width="812" height="672" loading="lazy" decoding="async"></span>'
            f'<span class="vb-text"><span id="vb-title" class="vb-title">{TITLE}</span>'
            f'<span class="vb-lead">{SYNOPSIS}</span>'
            '<span class="vb-more">Explore the map<span aria-hidden="true"> &rarr;</span></span></span></a></section><!-- venue-banner:end -->\n  ')


def process(page, rel):
    if FOOTER_ANCHOR in page and FOOTER_LINK not in page:
        page = page.replace(FOOTER_ANCHOR, FOOTER_LINK + "\n              " + FOOTER_ANCHOR)
    page = re.sub(r"<!-- venue-banner:start -->.*?<!-- venue-banner:end -->\n  ", "", page, flags=re.S)
    if rel in BANNER_PAGES and BANNER_PAGES[rel] in page:
        page = page.replace(BANNER_PAGES[rel], banner() + BANNER_PAGES[rel], 1)
    return page
