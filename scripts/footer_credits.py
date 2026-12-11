"""Photo credits in the footer (Olly, 2026-11-28): under the contact details in the footer's left column, on every
page. Run by scripts/apply-page-meta.py, so it holds whatever a build script writes. Idempotent.

Also the "Site by Studio DT1" strip at the very bottom of every page, linking to studiodt1.co.uk in a new tab.

To add or change a photographer, edit PHOTOGRAPHERS (name, website or None). Styles: css/footer-credits.css, linked
from the block itself so it is styled on every page.
"""
import hashlib
import html
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANCHOR = '<div class="copyrightsml"><strong>Steven&#x27;s Farm, Martinstown,<br>Dorchester DT2 9JR</strong><br>Mon to Sat, 9am to 6pm. Visits by appointment.</div>'

# (name, link): the photographer's own website, else their directory listing (Bridebook, Rock My Wedding, UKBride)
# until we have their site. None shows the name without a link.
PHOTOGRAPHERS = [
    ("Hollyhock Photography", "https://bridebook.com/uk/wedding-photographers/hollyhock-photography-piddlehinton-dorset-csNg0rbER8"),
    ("Charlotte Bryer-Ash Photography", "https://bridebook.com/uk/wedding-photographers/charlotte-bryer-ash-photography-poole-dorset-csA8xBEEg0"),
    ("Swains Photography", "https://www.swainsphotography.co.uk/"),
    ("Sadie Osborne Photography", "https://bridebook.com/uk/wedding-photographers/sadie-osborne-photography-preston-dorset-csy8JMEZYl"),
    ("Ben Braybrooke Photography", "https://www.rockmywedding.co.uk/wedding-suppliers/ben-braybrooke-photography"),
    ("Zara Rowlands Photography", "https://www.zararowlandsphotography.co.uk/"),
    ("Bon Amour Wedding Photography", None),
    ("Emine Weddings", "https://bridebook.com/uk/wedding-photographers/emine-weddings-wimborne-dorset-csNg0rbRR8"),
    ("We Are Found", None),
    ("Robin Goodlad Photography", "https://www.robingoodlad.com/"),
    ("Shell Lawrence Photography", "https://bridebook.com/uk/wedding-photographers/shell-lawrence-photography-shepton-beauchamp-somerset-csQgvxx1J8"),
    ("Daniel Pitts Wedding Photo & Video", "https://www.ukbride.co.uk/wedding-photographers/daniel-pitts-wedding-photo-video"),
]


def version(path):
    return hashlib.sha1(open(os.path.join(ROOT, path), "rb").read()).hexdigest()[:8]


def block():
    """A small "Site Photography Credits (i)" button in the footer; the credits open in a little dialog, so they don't
    make the footer taller (js/footer-credits.js)."""
    items = "".join(
        f'<li><a href="{html.escape(url, quote=True)}" target="_blank" rel="noopener">{html.escape(name)}</a></li>' if url
        else f"<li>{html.escape(name)}</li>" for name, url in PHOTOGRAPHERS)
    info = ('<svg class="footer-credits-icon" viewBox="0 0 20 20" aria-hidden="true" focusable="false">'
            '<circle cx="10" cy="10" r="8.5" fill="none" stroke="currentColor" stroke-width="1.4"/>'
            '<path d="M10 9v5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>'
            '<circle cx="10" cy="6.2" r="1" fill="currentColor"/></svg>')
    return (f'<!-- photo-credits:start --><link href="/css/footer-credits.css?v={version("css/footer-credits.css")}" rel="stylesheet" type="text/css">'
            f'<div class="footer-credits"><button type="button" class="footer-credits-open" aria-haspopup="dialog" '
            f'aria-controls="credits-dialog">Site Photography Credits {info}</button></div>'
            '<dialog class="credits-dialog" id="credits-dialog" aria-labelledby="credits-title">'
            '<button type="button" class="credits-close" aria-label="Close" data-credits-close>'
            '<svg viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M5 5l10 10M15 5L5 15" stroke="currentColor" '
            'stroke-width="1.6" stroke-linecap="round"/></svg></button>'
            '<h2 class="credits-title" id="credits-title">Site photography credits</h2>'
            '<p class="credits-thanks">With thanks to these wonderful photographers</p>'
            f'<ul class="credits-list" role="list">{items}</ul></dialog>'
            f'<script src="/js/footer-credits.js?v={version("js/footer-credits.js")}" defer></script><!-- photo-credits:end -->')


# Local area pages (scripts/build-areas.py), linked from every page's footer
AREAS_LINE = ('<div class="footer-areas"><span class="footer-areas-label">Areas we cover:</span> '
              '<a href="/wedding-styling-dorchester">Dorchester</a><span aria-hidden="true"> · </span>'
              '<a href="/wedding-styling-weymouth">Weymouth &amp; Portland</a><span aria-hidden="true"> · </span>'
              '<a href="/wedding-styling-bridport">Bridport &amp; West Dorset</a><span aria-hidden="true"> · </span>'
              '<a href="/wedding-styling-east-dorset">Blandford, Purbeck &amp; Poole</a></div>')

SITE_BY = ('  <!-- site-by:start -->' + AREAS_LINE + '<div class="site-by"><a href="https://studiodt1.co.uk" target="_blank" rel="noopener" '
           'class="site-by-link"><span>Site by</span><img src="/images/studio-dt1-logo-24.webp" '
           'srcset="/images/studio-dt1-logo-24.webp 1x, /images/studio-dt1-logo-48.webp 2x" width="55" height="24" '
           'alt="Studio DT1"><span class="site-by-url">studiodt1.co.uk</span></a></div><!-- site-by:end -->\n')


def process(page):
    page = re.sub(r"\s*<!-- photo-credits:start -->.*?<!-- photo-credits:end -->", "", page, flags=re.S)
    page = re.sub(r"  <!-- site-by:start -->.*?<!-- site-by:end -->\n", "", page, flags=re.S)
    if ANCHOR in page:
        page = page.replace(ANCHOR, ANCHOR + "\n        " + block(), 1)
        # the strip goes after the footer and any page scripts, at the very end of the page
        page = page.replace("</body>", SITE_BY + "</body>", 1)
    return page
