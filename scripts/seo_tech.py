"""Technical SEO pass over a built page (Olly, 2026-11-16). scripts/apply-page-meta.py runs it on every page as the
last step of every build, so these hold whatever a build script writes. It changes no visible page copy, apart from
the footer's contact numbers and social links. Every step is idempotent: running it twice changes nothing.

- Business details: one main phone number (01305 889656) first in the footer, the mobiles under it; the footer's
  old Instagram and Facebook links point at the current accounts; the "Site by DT1" credit is removed.
- Structured data: every page's WebPage carries dateModified, the day its own content last changed (the same date
  as its sitemap lastmod). The full LocalBusiness block stays on the homepage, Contact and Showroom only. Every other page
  gets its own block instead: a WebPage with its BreadcrumbList, and a Service for florals, hire and styling pages,
  each linked to the business by its @id.
- Alt text for photos that had an empty alt, from the page's subject and the photo's file name (hover duplicates of
  a photo already described keep an empty alt).
- Images: 800px copies in every srcset that has 600px and 1200px ones (phones were loading the 1200px file), and
  WebP in place of the footer PNGs and the founders' photo.
- Loading: the header logo loads straight away (it is at the top of the page), the main image on image-led pages
  gets fetchpriority="high" or a preload, page scripts are deferred, and Cinzel loads only the weights in use.
"""
import html as H
import importlib.util
import json
import os
import re
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.winterbornehireandstyling.co.uk"
BUSINESS = {"@id": SITE + "/#business"}

# pages that keep the full LocalBusiness block (path without .html)
BUSINESS_PAGES = {"index", "contact-us", "showroom"}

FOOTER_OLD = "winterbornevintage@gmail.com<br>07869136939 | 07776062211<br>"
FOOTER_NEW = "winterbornevintage@gmail.com<br>01305 889656<br>07869 136939 | 07776 062211<br>"
SOCIAL = {
    'href="https://www.instagram.com/winterborne_vintage"': 'href="https://www.instagram.com/winterbornehireandstyling/"',
    'href="https://www.facebook.com/winterbornevintage/"': 'href="https://www.facebook.com/WinterborneHireAndStyling/"',
}
FONTS = ("Cinzel:wght@400;500;600;700;800;900", "Cinzel:wght@400;500;600;700")

# PNGs replaced by a single WebP (their PNG srcsets made phones download 500px+ PNGs)
WEBP = {"/images/2.png": "/images/2.webp", "/images/festival-brides-badge.png": "/images/festival-brides-badge.webp",
        "/images/cwm-featured.png": "/images/cwm-featured.webp", "/images/two-souls-blog.png": "/images/two-souls-blog.webp",
        "/images/profile.png": "/images/profile.webp"}

# measured largest paint on pages without a fetchpriority image: a photo, a CSS background or a video poster
PRIORITY_IMG = {"bridal-bouquets-delivery": "/images/bespoke-florals/bridal-bouquets/autumn-bouquet-600.webp"}
PRELOAD = {"should-i-use-a-wedding-stylist": "/images/Dorset-Prop-Hire.webp",
           "showroom": "/videos/Website-Hero-Section---with-Music-16x9---30-Sec-poster-00001.jpg"}
PRELOAD_MARK = "<!-- preload:main-image -->"

# the Showroom booking form runs inline jQuery (date pickers) as the page loads, so its scripts stay as they are
NO_DEFER = {"showroom"}

# when each page's own content last changed: the same record the sitemap's lastmod comes from (scripts/build-sitemap.py)
_spec = importlib.util.spec_from_file_location("build_sitemap", os.path.join(ROOT, "scripts", "build-sitemap.py"))
_sitemap = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_sitemap)
_DATES_FILE = os.path.join(ROOT, "data", "page-dates.json")
_DATES = json.load(open(_DATES_FILE, encoding="utf-8")) if os.path.exists(_DATES_FILE) else {}


def modified(page, rel):
    """The page's last content change; today if it has changed since the dates were last recorded (the sitemap step
    that runs straight after records it the same way)."""
    stored = _DATES.get(rel, {})
    return stored["date"] if stored.get("key") == _sitemap.content_key(page) else date.today().isoformat()


HIRE_SECTIONS = ("table-decor", "signage", "small-props", "seating-areas", "large-prop-collection")


def text_of(fragment):
    return " ".join(H.unescape(re.sub(r"<[^>]+>", " ", fragment)).split())


def h1(page):
    m = re.search(r"<h1\b[^>]*>(.*?)</h1>", page, re.S)
    return text_of(m.group(1)) if m else ""


def title(page):
    m = re.search(r"<title>(.*?)</title>", page, re.S)
    return H.unescape(m.group(1)).strip() if m else ""


def meta(page, attr):
    m = re.search(r'<meta content="([^"]*)" ' + re.escape(attr) + ">", page)
    return H.unescape(m.group(1)) if m else ""


def url_of(rel):
    path = "" if rel == "index" else "/" + re.sub(r"/index$", "", rel)
    return SITE + path


def page_name(page, rel):
    name = h1(page) or title(page).split("|")[0].strip()
    return name[:1].upper() + name[1:] if name.isupper() or name.islower() else name


def breadcrumbs(page, rel):
    """From the page's visible breadcrumb trail when it has one, else from its address."""
    items = [("Home", SITE)]
    nav = re.search(r'<nav class="pd-crumbs"[^>]*>(.*?)</nav>', page, re.S)
    if nav:
        for href, label in re.findall(r'<a href="([^"]+)">(.*?)</a>', nav.group(1)):
            items.append((text_of(label), SITE + href))
    else:
        parts = rel.split("/")
        for i in range(1, len(parts)):
            parent = "/".join(parts[:i])
            f = os.path.join(ROOT, parent + ".html")
            if not os.path.exists(f):
                f = os.path.join(ROOT, parent, "index.html")
            if os.path.exists(f):
                items.append((page_name(open(f, encoding="utf-8").read(), parent), url_of(parent)))
    if rel != "index":
        items.append((page_name(page, rel), url_of(rel)))
    return {"@type": "BreadcrumbList", "@id": url_of(rel) + "#breadcrumb",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}


def main_image(page):
    m = re.search(r'<img\b[^>]*\bfetchpriority="high"[^>]*\bsrc="(/[^"]+)"|<img\b[^>]*\bsrc="(/[^"]+)"[^>]*\bfetchpriority="high"', page)
    src = (m.group(1) or m.group(2)) if m else None
    return SITE + src if src else meta(page, 'property="og:image"')


def service_type(rel):
    if rel.startswith("bespoke-florals"):
        return "Bespoke faux wedding florals"
    if rel.split("/")[0] in HIRE_SECTIONS or rel in ("wedding-prop-hire-collection", "large-props"):
        return "Wedding prop hire"
    if rel == "dorset-wedding-styling":
        return "Wedding styling"
    if rel == "bridal-bouquets-delivery":
        return "Made-to-order faux bridal bouquets and buttonholes"
    return None


def page_data(page, rel):
    url = url_of(rel)
    name = page_name(page, rel)
    desc = meta(page, 'name="description"')
    graph = [{"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title(page), "description": desc,
              "isPartOf": {"@type": "WebSite", "url": SITE + "/", "name": "Winterborne Hire & Styling"},
              "publisher": BUSINESS,
              "primaryImageOfPage": {"@type": "ImageObject", "url": main_image(page)}, "inLanguage": "en-GB",
              "dateModified": modified(page, rel)}]
    # the homepage has no trail; a "breadcrumb" pointing at a list that isn't there reads to Google as an empty
    # BreadcrumbList ("Missing field itemListElement", Search Console, 2026-11-17)
    if rel != "index":
        graph[0]["breadcrumb"] = {"@id": url + "#breadcrumb"}
        graph.append(breadcrumbs(page, rel))
    kind = service_type(rel)
    if kind and rel not in BUSINESS_PAGES:
        graph[0]["mainEntity"] = {"@id": url + "#service"}
        graph.append({"@type": "Service", "@id": url + "#service", "name": name, "serviceType": kind, "description": desc,
                      "url": url, "image": main_image(page), "provider": BUSINESS,
                      "areaServed": [{"@type": "AdministrativeArea", "name": "Dorset"},
                                     {"@type": "AdministrativeArea", "name": "South West England"}]})
    return ('  <script type="application/ld+json" id="page-data">\n'
            + json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=2, ensure_ascii=False) + "\n  </script>\n")


def structured_data(page, rel):
    page = re.sub(r'  <script type="application/ld\+json" id="page-data">.*?</script>\n', "", page, flags=re.S)
    if rel not in BUSINESS_PAGES:
        def drop_business(m):
            try:
                data = json.loads(m.group(1))
            except ValueError:
                return m.group(0)
            return "" if isinstance(data, dict) and data.get("@type") == "LocalBusiness" else m.group(0)
        page = re.sub(r'[ \t]*<script type="application/ld\+json">(.*?)</script>\n?', drop_business, page, flags=re.S)
    return page.replace("</head>", page_data(page, rel) + "</head>", 1)


def humanise(src):
    name = os.path.splitext(os.path.basename(src))[0]
    name = re.sub(r"-(?:p-)?\d+(?:w)?$", "", name)
    name = re.sub(r"^\d+[-_]", "", name)
    name = re.sub(r"-hover$", "", name)
    words = name.replace("_", " ").replace("-", " ").split()
    return " ".join(words)[:1].upper() + " ".join(words)[1:] if words else ""


def alt_text(page, rel):
    subject = page_name(page, rel)
    testimonials = rel == "our-testimonials"

    def fill(m):
        tag = m.group(0)
        if 'alt=""' not in tag or "hover" in tag.split('class="')[-1].split('"')[0] or 'aria-hidden="true"' in tag:
            return tag
        src = re.search(r'\bsrc="([^"]+)"', tag)
        what = humanise(src.group(1)) if src else ""
        if not what:
            return tag
        if testimonials:
            alt = f"{what} at a Winterborne wedding"
        elif subject and subject.lower() not in what.lower():
            alt = f"{subject}: {what[:1].lower() + what[1:]}"
        else:
            alt = what
        return tag.replace('alt=""', f'alt="{H.escape(alt, quote=True)}"', 1)
    body = page.find("<body")
    return page[:body] + re.sub(r"<img\b[^>]*>", fill, page[body:])


def srcset_800(page):
    def add(m):
        base = m.group(1)
        if not os.path.exists(os.path.join(ROOT, base.lstrip("/") + "-800.webp")):
            return m.group(0)
        return f"{base}-600.webp 600w, {base}-800.webp 800w, {base}-1200.webp 1200w"
    return re.sub(r"(/images/[^\s\",]+)-600\.webp 600w, \1-1200\.webp 1200w", add, page)


def webp_swaps(page):
    def swap(m):
        tag = m.group(0)
        src = re.search(r'\bsrc="([^"]+)"', tag).group(1)
        if src not in WEBP:
            return tag
        tag = tag.replace(f'src="{src}"', f'src="{WEBP[src]}"', 1)
        return re.sub(r'\s(?:srcset|sizes)="[^"]*"', "", tag)
    return re.sub(r'<img\b[^>]*\bsrc="[^"]+"[^>]*>', swap, page)


def loading(page, rel):
    # the header logo is at the very top of every page
    page = page.replace('<img src="/images/winterborne-centred.jpg" loading="lazy" ', '<img src="/images/winterborne-centred.jpg" ', 1)
    src = PRIORITY_IMG.get(rel)
    if src and 'fetchpriority="high"' not in page:
        page = re.sub(r'<img\b([^>]*\bsrc="' + re.escape(src) + r'"[^>]*)>',
                      lambda m: "<img" + m.group(1).replace(' loading="lazy"', "") + ' fetchpriority="high">', page, count=1)
    if rel in PRELOAD and PRELOAD_MARK not in page:
        page = page.replace("</head>", f'  {PRELOAD_MARK}<link rel="preload" as="image" href="{PRELOAD[rel]}" fetchpriority="high">\n</head>', 1)
    if rel not in NO_DEFER:
        body = page.find("<body")
        page = page[:body] + re.sub(r'<script src="(/js/[^"]+)" type="text/javascript"></script>',
                                    r'<script src="\1" type="text/javascript" defer></script>', page[body:])
    return page.replace(*FONTS)


# the web designer's credit in the footer, removed (Olly, 2026-11-28)
CREDIT = re.compile(r'\s*<div class="copyrightsml">\s*<a href="https://www\.dt-1\.co\.uk"><strong>Site by DT1</strong></a>\s*</div>')


def details(page):
    page = CREDIT.sub("", page)
    page = page.replace(FOOTER_OLD, FOOTER_NEW)
    for old, new in SOCIAL.items():
        page = page.replace(old, new)
    return page


def process(page, rel):
    """rel: the page's path without .html, e.g. "signage/menus" or "index"."""
    if "<head>" not in page or "</body>" not in page:
        return page
    page = details(page)
    page = webp_swaps(page)
    page = srcset_800(page)
    page = alt_text(page, rel)
    page = loading(page, rel)
    return structured_data(page, rel)
