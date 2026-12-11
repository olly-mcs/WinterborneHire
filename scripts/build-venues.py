#!/usr/bin/env python3
"""Builds the Wedding Venues We've Styled pages: wedding-venues.html (an illustrated map of Dorset and a grid
of every venue) and wedding-venues/<slug>.html (Wedding Styling at <venue>). Content is in scripts/venues_data.py,
the map and drawings in scripts/venue_art.py.

Published 2026-11-28: indexable and in the sitemap. To hide them again, set NOINDEX below to the robots meta tag
('  <meta name="robots" content="noindex">\n') and put "wedding-venues" back in SKIP in scripts/build-sitemap.py.

Run:  python3 scripts/build-venues.py   (it then runs scripts/apply-page-meta.py, which also refreshes the sitemap)
"""
import hashlib
import html
import json
import math
import os
import re
import subprocess
import sys
from urllib.parse import quote_plus

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from venues_data import VENUES  # noqa: E402
from areas_data import AREA_OF  # noqa: E402
import venue_art  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SITE = "https://www.winterbornehireandstyling.co.uk"
HUB = "/wedding-venues"
HUB_NAME = "Wedding Venues We've Styled"
NOINDEX = ""



# Nearest towns, shown in each venue page's details panel (local search: town names couples search with, Olly
# 2026-12-07). Keep to three, nearest first.
NEAR = {
    "minterne-house": "Cerne Abbas, Dorchester and Sherborne",
    "kingston-maurward": "Dorchester, Puddletown and Weymouth",
    "lulworth-castle": "Wool, Wareham and Swanage",
    "pennsylvania-castle": "Portland, Weymouth and Chickerell",
    "rudge-farm": "Bridport, West Bay and Burton Bradstock",
    "the-shrubbery-hotel": "Ilminster, Chard and Crewkerne",
    "abbotsbury-subtropical-gardens": "Abbotsbury, Weymouth and Bridport",
    "upwey-wishing-well": "Weymouth, Dorchester and Chickerell",
    "gorwell-farm": "Abbotsbury, Dorchester and Bridport",
    "abbots-court": "Bere Regis, Blandford Forum and Wimborne Minster",
    "mapperton": "Beaminster, Bridport and Crewkerne",
    "hope-farm": "Beaminster, Bridport and Crewkerne",
    "symondsbury-tithe-barn": "Bridport, West Bay and Lyme Regis",
    "upwey-house": "Weymouth, Dorchester and Chickerell",
    "the-italian-villa": "Poole, Sandbanks and Bournemouth",
    "kingston-country-courtyard": "Corfe Castle, Swanage and Wareham",
    "moor-farm-barn": "Chickerell, Weymouth and Portland",
    "larmer-tree-gardens": "Shaftesbury, Blandford Forum and Salisbury",
    "orchardleigh": "Frome, Warminster and Bath",
    "almer-manor": "Wimborne Minster, Blandford Forum and Bere Regis",
}

# Links from every venue page back to the main service pages, with the words people search for.
HELP_LINKS = ('<a href="/bespoke-florals">Bespoke faux florals</a>, '
              '<a href="/wedding-prop-hire-collection">wedding prop hire</a> and '
              '<a href="/dorset-wedding-styling">full venue styling</a>')

def version(path):
    """A short hash of a file, added to its link so browsers fetch it again whenever it changes (/css and /js are
    cached for an hour, netlify.toml)."""
    return hashlib.sha1(open(os.path.join(ROOT, path), "rb").read()).hexdigest()[:8]


CSS = ('  <link href="/css/bespoke-product.css" rel="stylesheet" type="text/css">\n'
       f'  <link href="/css/venues.css?v={version("css/venues.css")}" rel="stylesheet" type="text/css">\n')
JS = f'  <script src="/js/venues.js?v={version("js/venues.js")}" type="text/javascript" defer></script>\n'
e = lambda s: html.escape(s, quote=True)


def read(path):
    return open(os.path.join(ROOT, path), encoding="utf-8").read()


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(text)


TPL = read("bespoke-florals/index.html")
HEAD = TPL[:TPL.index('  <section class="bf-hero"')]
FOOT = TPL[TPL.index('  <div class="badgesection">'):]


def page(title, desc, path, body, head=""):
    s = re.sub(r"<title>.*?</title>", f"<title>{e(title)}</title>", HEAD, count=1)
    for attr in ('name="description"', 'property="og:description"', 'name="twitter:description"'):
        s = re.sub(r'<meta content="[^"]*" ' + re.escape(attr) + ">", f'<meta content="{e(desc)}" {attr}>', s, count=1)
    for attr in ('property="og:title"', 'name="twitter:title"'):
        s = re.sub(r'<meta content="[^"]*" ' + re.escape(attr) + ">", f'<meta content="{e(title)}" {attr}>', s, count=1)
    s = re.sub(r'<link href="https://www\.winterbornehireandstyling\.co\.uk[^"]*" rel="canonical">',
               f'<link href="{SITE}{path}" rel="canonical">', s, count=1)
    # the template is a live page: drop its own page data and current-menu marks
    s = re.sub(r'  <script type="application/ld\+json" id="page-data">.*?</script>\n', "", s, flags=re.S)
    s = s.replace("</head>", NOINDEX + CSS + head + "</head>", 1)
    s = s.replace(' aria-current="page"', "").replace(" w--current", "")
    return s + body + FOOT.replace("</body>", JS + "</body>", 1)


def url(v):
    return f"{HUB}/{v['slug']}"


def webp_size(path):
    """Width and height of a WebP file, from its header (lossy VP8, lossless VP8L or extended VP8X)."""
    with open(path, "rb") as f:
        head = f.read(30)
    kind = head[12:16]
    if kind == b"VP8X":
        return int.from_bytes(head[24:27], "little") + 1, int.from_bytes(head[27:30], "little") + 1
    if kind == b"VP8L":
        bits = int.from_bytes(head[21:25], "little")
        return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    return int.from_bytes(head[26:28], "little") & 0x3FFF, int.from_bytes(head[28:30], "little") & 0x3FFF


def photo(spec, alt, sizes, cls="", priority=False, width=800):
    """A photo with 600/800/1200px copies: B/H specs are paths without an extension; T specs are testimonial JPGs."""
    base = "/images/" + re.sub(r"\.(jpe?g)$", "", spec, flags=re.I)
    for w in (600, 800, 1200):
        if not os.path.exists(os.path.join(ROOT, base.lstrip("/") + f"-{w}.webp")):
            raise SystemExit(f"missing image {base}-{w}.webp")
    load = ' fetchpriority="high"' if priority else ' loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    # the photo's own shape, so the page doesn't jump as photos load (CSS sets the size shown)
    w, h = webp_size(os.path.join(ROOT, base.lstrip("/") + "-600.webp"))
    return (f'<img{c} src="{base}-{width}.webp" srcset="{base}-600.webp 600w, {base}-800.webp 800w, {base}-1200.webp 1200w" '
            f'sizes="{sizes}" alt="{e(alt)}" width="{w}" height="{h}"{load} decoding="async">')


def cta(heading, text):
    return f'''  <section class="vn-cta">
    <div class="vn-cta-inner">
      <h2 class="vn-h2">{e(heading)}</h2>
      <p>{e(text)}</p>
      <div class="vn-buttons"><a href="/showroom" class="hp-button">Book a showroom visit</a><a href="/contact-us" class="hp-button hp-button-outline">Contact us</a></div>
    </div>
  </section>
'''


# ---------------- the hub ----------------

def card(v):
    # a photo from a wedding there, with the venue's drawing inset in the corner; the drawing alone until we have one
    if v.get("hero"):
        media = (photo(v["hero"][0], v["hero"][1], "(max-width: 767px) 100vw, (max-width: 1100px) 50vw, 33vw")
                 + f'<span class="vn-card-thumb">{venue_art.illustration(v["icon"])}</span>')
    else:
        media = f'<div class="vn-card-art">{venue_art.illustration(v["icon"])}</div>'
    return (f'<li class="vn-card"><a href="{url(v)}" class="vn-card-link">'
            f'<div class="vn-card-media">{media}</div>'
            f'<div class="vn-card-body"><h3 class="vn-card-name">{e(v["name"])}</h3>'
            f'<p class="vn-card-town">{e(v["town"])}, {e(v["county"])}</p>'
            f'<p class="vn-card-text">{e(v["card"])}</p>'
            f'<span class="vn-card-more">Wedding styling at {e(v["short"])}</span></div></a></li>')


def hub():
    the_map = venue_art.venue_map(VENUES, url)
    order = lambda v: v["name"].replace("The ", "")
    venues = sorted((v for v in VENUES if not v.get("further")), key=order)
    further = sorted((v for v in VENUES if v.get("further")), key=order)
    body = f'''  <main class="vn">
  <section class="vn-intro">
    <h1 class="vn-h1">{e(HUB_NAME)}</h1>
    <p class="vn-lede">From country houses and castles to farms and gardens, these are some of the venues we've styled
      with our bespoke faux florals and prop hire, across Dorset and just over the border. Choose a venue on the map to
      see how we work there.</p>
  </section>
  <section class="vn-map" aria-label="Map of the venues">
    <div class="vn-map-frame">
      <div class="vn-map-scroll" tabindex="0" aria-label="Map of the venues; scroll sideways to see it all">{the_map}</div>
      <button type="button" class="vn-map-nav vn-map-prev" aria-label="Scroll the map left">&#8249;</button>
      <button type="button" class="vn-map-nav vn-map-next" aria-label="Scroll the map right">&#8250;</button>
      <p class="vn-map-hint" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h16M8 8l-4 4 4 4M16 8l4 4-4 4"/></svg>Swipe to explore the map</p>
    </div>
    <p class="vn-map-note">Venue drawings are illustrative. Boundaries contain OS data &copy; Crown copyright and database right.</p>
  </section>
  <section class="vn-all" aria-labelledby="vn-all-title">
    <h2 id="vn-all-title" class="vn-h2">All the venues we've styled</h2>
    <ul class="vn-grid" role="list">{"".join(card(v) for v in venues)}</ul>
  </section>
  <section class="vn-all vn-further" aria-labelledby="vn-further-title">
    <h2 id="vn-further-title" class="vn-h2">Further afield</h2>
    <p>We style weddings across Dorset and the surrounding counties, and these venues a little further away are
      ones we&#x27;ve styled beautifully for many couples over the years.</p>
    <ul class="vn-grid" role="list">{"".join(card(v) for v in further)}</ul>
  </section>
{cta("Planning a wedding at one of these venues?", "Come and see our florals and hire pieces at the showroom near Dorchester, and we'll talk through how we'd style your venue.")}  </main>
'''
    write("wedding-venues.html", page(f"{HUB_NAME} | Winterborne Hire & Styling",
                                      "The Dorset wedding venues we've styled, from country houses and castles to farms "
                                      "and gardens: venue styling with bespoke faux florals and prop hire.", HUB, body))


# ---------------- photos and testimonials from the rest of the site ----------------

# other names a venue goes by in photo file names, alt text and testimonials
ALIASES = {"abbotsbury-subtropical-gardens": ["subtropical gardens", "sub tropical gardens"],
           "gorwell-farm": ["gorwell"], "moor-farm-barn": ["moor farm"], "lulworth-castle": ["lulworth"],
           "minterne-house": ["minterne"], "kingston-maurward": ["kingston courtyard aisle"],
           "the-shrubbery-hotel": ["shrubbery"], "the-italian-villa": ["italian villa"]}


def norm(text):
    return " ".join(re.sub(r"[^a-z0-9]+", " ", text.lower()).split())


def mentions(v, text):
    text = norm(text)
    for term in [norm(v["name"])] + ALIASES.get(v["slug"], []):
        if re.search(r"\b" + re.escape(term) + r"\b", text) or term.replace(" ", "") in text.replace(" ", ""):
            return True
    return False


def image_base(src):
    """/images/x/y-600.webp or /images/x/y.jpg -> x/y (testimonial JPGs keep their .jpg), if it has sized copies."""
    m = re.match(r"/images/(.+?)(?:-(?:600|800|1200|p-\d+))?\.(webp|jpe?g|png)$", src)
    if not m:
        return None
    base = m.group(1)
    if not all(os.path.exists(os.path.join(ROOT, "images", f"{base}-{w}.webp")) for w in (600, 800, 1200)):
        return None
    return base + (".jpg" if m.group(2).startswith("jp") and base.startswith("testimonials/") else "")


def attr(tag, name):
    m = re.search(r'\b' + name + r'="([^"]*)"', tag)
    return html.unescape(m.group(1)) if m else ""


def read_testimonials():
    page = open(os.path.join(ROOT, "our-testimonials.html"), encoding="utf-8").read()
    stories, cards = [], []
    for m in re.finditer(r'<article class="tm" id="([^"]+)".*?</article>', page, re.S):
        a = m.group(0)
        q = re.search(r'<blockquote class="tm-quote">(.*?)</blockquote>', a, re.S)
        venue = re.search(r'<p class="tm-meta"><span>(.*?)</span>', a)
        names = re.search(r'<h2[^>]*class="tm-names"[^>]*>(.*?)</h2>', a, re.S)
        imgs = [(image_base(attr(t, "src")), attr(t, "alt")) for t in re.findall(r"<img\b[^>]*>", a)]
        stories.append(dict(id=m.group(1), venue=html.unescape(venue.group(1)) if venue else "",
                            names=" ".join(html.unescape(re.sub(r"<[^>]+>", "", names.group(1))).split()) if names else "",
                            quote=q.group(1).strip() if q else "", photos=[(b, al) for b, al in imgs if b]))
    for li in re.findall(r'<li class="kw-card">.*?</li>', page, re.S):
        img = re.search(r"<img\b[^>]*>", li)
        q = re.search(r'<blockquote class="kw-quote">(.*?)</blockquote>', li, re.S)
        meta = re.search(r'<p class="kw-meta">(.*?)</p>', li)
        names = re.search(r'<h3 class="kw-names">(.*?)</h3>', li)
        base = image_base(attr(img.group(0), "src")) if img else None
        cards.append(dict(venue=html.unescape(meta.group(1)) if meta else "", names=html.unescape(names.group(1)) if names else "",
                          quote=q.group(1).strip() if q else "", photo=(base, attr(img.group(0), "alt")) if base else None,
                          position=attr(img.group(0), "style") if img else ""))
    return stories, cards


def site_photos():
    """(base, alt, page url) for every photo on the site's own pages, outside the venue pages."""
    found = []
    for dirpath, dirs, files in os.walk(ROOT):
        rel_dir = os.path.relpath(dirpath, ROOT)
        if rel_dir.split(os.sep)[0] in ("node_modules", ".git", "wedding-venues", "scripts", "images"):
            dirs[:] = []
            continue
        for f in files:
            if not f.endswith(".html") or f in ("404.html", "wedding-venues.html", "our-testimonials.html"):
                continue
            rel = os.path.normpath(os.path.join(rel_dir, f[:-5]))
            link = "/" + re.sub(r"/?index$", "", rel)
            body = open(os.path.join(dirpath, f), encoding="utf-8").read()
            body = body[body.find("<body"):]
            for t in re.findall(r"<img\b[^>]*>", body):
                base = image_base(attr(t, "src"))
                if base:
                    found.append((base, attr(t, "alt"), link if link != "/." else "/"))
    return found


STORIES, CARDS = read_testimonials()
PHOTOS = site_photos()


def testimonial(v):
    """The venue's featured story from the testimonials page, else a kind-words review there, else nothing."""
    for st in STORIES:
        if mentions(v, st["venue"]) and st["quote"]:
            return dict(names=st["names"], quote=st["quote"], photo=st["photos"][0] if st["photos"] else None,
                        position="", link=f"/our-testimonials#{st['id']}", more=f"Read {st['names']}'s story")
    for c in CARDS:
        if mentions(v, c["venue"]) and c["quote"]:
            return dict(names=c["names"], quote=c["quote"], photo=c["photo"], position=c["position"],
                        link="/our-testimonials", more="More kind words from our couples")
    return None


def gallery(v, skip):
    """Real photos from weddings at the venue: its stories, the photos on our florals and hire pages, and reviews."""
    items, seen = [], set(skip)

    def add(base, alt, links):
        links = [links] if isinstance(links, str) else list(links or [])
        if base and base not in seen:
            seen.add(base)
            items.append((base, alt, [l for l in links if l]))
    for st in STORIES:
        if mentions(v, st["venue"]):
            for b, al in st["photos"]:
                add(b, al, f"/our-testimonials#{st['id']}")
    for spec, alt, _title, _text, link in v["weddings"]:
        add(spec, alt, link)
    for b, al, link in PHOTOS:
        if mentions(v, b.replace("/", " ") + " " + al):
            add(b, al, link)
    for c in CARDS:
        if mentions(v, c["venue"]) and c["photo"]:
            add(c["photo"][0], f'{c["names"]} at {v["name"]}', "/our-testimonials")
    return items


# ---------------- a venue ----------------

def page_title(link):
    """A site page's own heading, for linking to it by name."""
    path = link.split("#")[0].strip("/")
    for f in (path + ".html", path + "/index.html"):
        f = os.path.join(ROOT, f)
        if os.path.exists(f):
            text = open(f, encoding="utf-8").read()
            # the page's short name: its breadcrumb's last item, else its main heading
            m = (re.search(r'<span aria-current="page">(.*?)</span></nav>', text, re.S)
                 or re.search(r"<h1\b[^>]*>(.*?)</h1>", text, re.S))
            if m:
                t = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", m.group(1))).split())
                return t[:1].upper() + t[1:].lower() if t.isupper() else t
    return None


def place_data(v):
    """The venue as a place (its own address, not ours), for search engines."""
    place = {"@context": "https://schema.org", "@type": "Place", "name": v["name"], "address": v["address"],
             "geo": {"@type": "GeoCoordinates", "latitude": v["lat"], "longitude": v["lon"]}}
    if v.get("website"):
        place["url"] = v["website"]
    return ('  <script type="application/ld+json" id="venue-place">\n'
            + json.dumps(place, indent=2, ensure_ascii=False) + "\n  </script>\n")


def venue(v, others):
    name = v["name"]
    hero = (photo(v["hero"][0], v["hero"][1], "(max-width: 991px) 100vw, 50vw", priority=True, width=1200)
            if v.get("hero") else f'<div class="vn-hero-art">{venue_art.illustration(v["icon"], f"Illustration of {name}")}</div>')
    tm = testimonial(v)
    testimonial_section = ""
    if tm:
        pic = (f'<div class="vn-tm-photo">{photo(tm["photo"][0], tm["photo"][1], "(max-width: 767px) 100vw, 40vw")}</div>'
               if tm["photo"] else "")
        if tm["photo"] and tm["position"]:
            pic = pic.replace("<img ", f'<img style="{e(tm["position"])}" ', 1)
        testimonial_section = (
            f'  <section class="vn-section vn-testimonial" aria-label="What {e(tm["names"])} said">\n'
            f'    <figure class="vn-tm{"" if pic else " vn-tm-text-only"}">{pic}<div class="vn-tm-body">\n'
            f'      <blockquote class="vn-tm-quote">{tm["quote"]}</blockquote>\n'
            f'      <figcaption class="vn-tm-cite"><span class="vn-tm-name">{e(tm["names"])}</span>'
            f'<span class="vn-tm-where">Married at {e(name)}</span><a href="{tm["link"]}" class="vn-back">{e(tm["more"])}</a></figcaption>\n'
            f'    </div></figure>\n  </section>\n')
    # the gallery: every real photo we have from the venue, apart from the ones already above
    skip = [tm["photo"][0]] if tm and tm["photo"] else []
    if v.get("hero"):
        skip.append(v["hero"][0])
    pics = gallery(v, skip)
    fairs = any("wedding fair" in w[2].lower() for w in v["weddings"])

    def chips(links):
        # the Bespoke Florals products in the photo, as lozenges on it
        out = [f'<a href="{l}" class="vn-chip">{e(page_title(l))}</a>' for l in links
               if l.startswith("/bespoke-florals/") and page_title(l)]
        return f'<span class="vn-gal-chips">{"".join(out)}</span>' if out else ""
    items = "".join(
        f'<li class="vn-gal-item"><button type="button" class="vn-gal-open" '
        f'data-full="/images/{re.sub(r"[.]jpe?g$", "", b)}-1200.webp" data-link="{links[0] if links else ""}" aria-label="View larger: {e(alt)}">'
        f'{photo(b, alt, "(max-width: 991px) 50vw, 33vw", width=600)}</button>{chips(links)}</li>'
        for b, alt, links in pics)
    gallery_section = (
        f'  <section class="vn-section vn-gallery" aria-labelledby="vn-gal">\n'
        f'    <h2 id="vn-gal" class="vn-h2">{e(name)} Gallery</h2>\n'
        f'    <p class="vn-sub">Real photos from weddings we\'ve styled at {e(name)}'
        f'{" and from its wedding fairs" if fairs else ""}, with our florals and styling just as they looked on the day.</p>\n'
        f'    <ul class="vn-gal" role="list">{items}</ul>\n  </section>\n') if pics else ""
    considerations = "".join(f'<li class="vn-con"><h3 class="vn-con-title">{e(t)}</h3><p>{e(p)}</p></li>' for t, p in v["considerations"])
    rows = [("Venue address", v["address"])] + ([("Nearby towns", NEAR[v["slug"]])] if v["slug"] in NEAR else []) + v["details"]
    details = "".join(f"<div><dt>{e(k)}</dt><dd>{e(val)}</dd></div>" for k, val in rows)
    if v["slug"] in AREA_OF:
        # the venue's local area page (scripts/build-areas.py), straight after "Nearby towns"
        ar = AREA_OF[v["slug"]]
        row = f'<div><dt>Local area</dt><dd><a href="/{ar["slug"]}">Wedding styling in {e(ar["name"])}</a></dd></div>'
        at = details.index("</dd></div>", details.index("<dt>Nearby towns</dt>")) + len("</dd></div>") if v["slug"] in NEAR \
            else details.index("</dd></div>") + len("</dd></div>")
        details = details[:at] + row + details[at:]
    details += f'<div><dt>How we can help</dt><dd>{HELP_LINKS}</dd></div>'
    if v.get("website"):
        host = re.sub(r"^https?://(www\.)?", "", v["website"]).split("/")[0]
        details += (f'<div><dt>Venue website</dt><dd><a href="{e(v["website"])}" target="_blank" rel="noopener">{e(host)}</a></dd></div>')
    q = quote_plus(v["map_query"])
    more = "".join(f'<li><a href="{url(o)}" class="vn-more-link">{venue_art.illustration(o["icon"], cls="vn-more-art")}'
                   f'<span>{e(o["name"])}</span></a></li>' for o in others)
    body = f'''  <main class="vn">
  <nav class="pd-crumbs" aria-label="Breadcrumb"><a href="{HUB}">{e(HUB_NAME)}</a><span aria-hidden="true">/</span><span aria-current="page">{e(name)}</span></nav>
  <section class="vn-hero">
    <div class="vn-hero-text">
      <h1 class="vn-h1">Wedding Styling at {e(name)}</h1>
      <p class="vn-where">{e(v["town"])}, {e(v["county"])}</p>
      {"".join(f'<p class="vn-lede">{e(p)}</p>' for p in v["intro"])}
    </div>
    <div class="vn-hero-media">{hero}</div>
  </section>
{testimonial_section}{gallery_section}  <section class="vn-section vn-tint" aria-labelledby="vn-cons">
    <h2 id="vn-cons" class="vn-h2">Styling considerations</h2>
    <ul class="vn-cons" role="list">{considerations}</ul>
  </section>
  <section class="vn-section" aria-labelledby="vn-about">
    <h2 id="vn-about" class="vn-h2">About the venue</h2>
    <div class="vn-about">
      <div class="vn-about-text">
        <dl class="vn-details">{details}</dl>
        <p class="vn-where-note">This is the venue's own address. We're based at our showroom near Dorchester, open by appointment.</p>
      </div>
      <div class="vn-mapbox is-loaded">
        <iframe src="https://maps.google.com/maps?q={q}&amp;z=14&amp;output=embed" title="Map of {e(name)}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
        <p class="vn-mapbox-note"><a href="https://www.google.com/maps/search/?api=1&amp;query={q}" target="_blank" rel="noopener">Open in Google Maps</a></p>
      </div>
    </div>
  </section>
  <section class="vn-section vn-plan" aria-labelledby="vn-plan">
    <h2 id="vn-plan" class="vn-h2">Planning a wedding at {e(name)}</h2>
    {"".join(f"<p>{e(p)}</p>" for p in v["planning"])}
    <div class="vn-buttons"><a href="/showroom" class="hp-button">Book a showroom visit</a><a href="/contact-us?venue={quote_plus(name)}" class="hp-button hp-button-outline">Ask us about {e(v["short"])}</a></div>
  </section>
  <section class="vn-section vn-more" aria-labelledby="vn-more">
    <h2 id="vn-more" class="vn-h2">Nearby wedding venues we've styled</h2>
    <ul class="vn-more-list" role="list">{more}</ul>
    <p><a href="{HUB}" class="vn-back">Back to {e(HUB_NAME)}</a></p>
  </section>
  </main>
'''
    desc = (f"Bespoke wedding styling and faux flowers at {name}, {v['county']}. "
            + ("Explore real weddings styled by Winterborne." if v["weddings"] else "See how we'd style your wedding there."))
    write(f"wedding-venues/{v['slug']}.html", page(f"Wedding Styling at {name} | Winterborne", desc, url(v), body, place_data(v)))


def km(a, b):
    """Straight-line distance between two venues."""
    la1, lo1, la2, lo2 = map(math.radians, (a["lat"], a["lon"], b["lat"], b["lon"]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 12742 * math.asin(math.sqrt(h))


def nearby(v, n=3):
    """The venues we've styled closest to this one."""
    return sorted((o for o in VENUES if o is not v), key=lambda o: km(v, o))[:n]


if __name__ == "__main__":
    hub()
    for v in VENUES:
        venue(v, nearby(v))
    print(f"built {HUB}.html and {len(VENUES)} venue pages")
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "apply-page-meta.py")], check=True)
