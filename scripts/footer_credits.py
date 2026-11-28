"""Photo credits in the footer (Olly, 2026-11-28): under the contact details in the footer's left column, on every
page. Run by scripts/apply-page-meta.py, so it holds whatever a build script writes. Idempotent.

To add or change a photographer, edit PHOTOGRAPHERS (name, website or None). Styles: css/footer-credits.css, linked
from the block itself so it is styled on every page.
"""
import hashlib
import html
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANCHOR = '<div class="copyrightsml"><strong>Steven&#x27;s farm, Dorchester DT2 9JR</strong></div>'

# (name, website). No website yet: the name shows without a link.
PHOTOGRAPHERS = [
    ("Hollyhock Photography", None),
    ("Charlotte Byer Photography", None),
    ("Swains Photography", "https://www.swainsphotography.co.uk/"),
    ("Sadie Osborne Photography", None),
    ("Ben Brooke Photography", None),
    ("Zara Rowlands Photography", "https://www.zararowlandsphotography.co.uk/"),
    ("Bon Amour Wedding Photography", None),
    ("Emine Weddings", None),
    ("We Are Found", None),
    ("Robin Goodlad Photography", "https://www.robingoodlad.com/"),
    ("Shell Laurence Photography", None),
    ("Daniel Pitts Media", None),
]


def block():
    v = hashlib.sha1(open(os.path.join(ROOT, "css", "footer-credits.css"), "rb").read()).hexdigest()[:8]
    items = "".join(
        f'<li><a href="{html.escape(url, quote=True)}" target="_blank" rel="noopener">{html.escape(name)}</a></li>' if url
        else f"<li>{html.escape(name)}</li>" for name, url in PHOTOGRAPHERS)
    return (f'<!-- photo-credits:start --><link href="/css/footer-credits.css?v={v}" rel="stylesheet" type="text/css">'
            '<div class="footer-credits"><p class="footer-credits-title">Photo credits</p>'
            '<p class="footer-credits-thanks">With thanks to these wonderful photographers</p>'
            f'<ul class="footer-credits-list" role="list">{items}</ul></div><!-- photo-credits:end -->')


def process(page):
    page = re.sub(r"\s*<!-- photo-credits:start -->.*?<!-- photo-credits:end -->", "", page, flags=re.S)
    if ANCHOR in page:
        page = page.replace(ANCHOR, ANCHOR + "\n        " + block(), 1)
    return page
