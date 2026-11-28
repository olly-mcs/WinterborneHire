#!/usr/bin/env python3
"""Builds the Wedding Venues We've Styled test pages: wedding-venues.html (an illustrated map of Dorset and a grid
of every venue) and wedding-venues/<slug>.html (Wedding Styling at <venue>). Content is in scripts/venues_data.py,
the map and drawings in scripts/venue_art.py.

They're test pages: kept out of search (robots noindex), the sitemap and the menu. To publish them, remove the
NOINDEX tag below, take "wedding-venues" out of SKIP in scripts/build-sitemap.py and link them from the menu.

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
import venue_art  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SITE = "https://www.winterbornehireandstyling.co.uk"
HUB = "/wedding-venues"
HUB_NAME = "Wedding Venues We've Styled"
NOINDEX = '  <meta name="robots" content="noindex">\n'


def version(path):
    """A short hash of a file, added to its link so browsers fetch it again whenever it changes (/css and /js are
    cached for an hour, netlify.toml)."""
    return hashlib.sha1(open(os.path.join(ROOT, path), "rb").read()).hexdigest()[:8]


CSS = ('  <link href="/css/bespoke-product.css" rel="stylesheet" type="text/css">\n'
       f'  <link href="/css/venues.css?v={version("css/venues.css")}" rel="stylesheet" type="text/css">\n')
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
    return s + body + FOOT


def url(v):
    return f"{HUB}/{v['slug']}"


def photo(spec, alt, sizes, cls="", priority=False, width=800):
    """A photo with 600/800/1200px copies: B/H specs are paths without an extension; T specs are testimonial JPGs."""
    base = "/images/" + re.sub(r"\.(jpe?g)$", "", spec, flags=re.I)
    for w in (600, 800, 1200):
        if not os.path.exists(os.path.join(ROOT, base.lstrip("/") + f"-{w}.webp")):
            raise SystemExit(f"missing image {base}-{w}.webp")
    load = ' fetchpriority="high"' if priority else ' loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="{base}-{width}.webp" srcset="{base}-600.webp 600w, {base}-800.webp 800w, {base}-1200.webp 1200w" '
            f'sizes="{sizes}" alt="{e(alt)}"{load} decoding="async">')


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
    <div class="vn-map-scroll">{venue_art.venue_map(VENUES, url)}</div>
    <p class="vn-map-note">Venue drawings are illustrative. Boundaries contain OS data &copy; Crown copyright and database right.</p>
  </section>
  <section class="vn-all" aria-labelledby="vn-all-title">
    <h2 id="vn-all-title" class="vn-h2">All the venues we've styled</h2>
    <ul class="vn-grid" role="list">{"".join(card(v) for v in venues)}</ul>
  </section>
  <section class="vn-all vn-further" aria-labelledby="vn-further-title">
    <h2 id="vn-further-title" class="vn-h2">Further afield</h2>
    <p>We style weddings across Dorset and the surrounding counties. These are venues a little further away that we'd
      love to style.</p>
    <ul class="vn-grid" role="list">{"".join(card(v) for v in further)}</ul>
  </section>
{cta("Planning a wedding at one of these venues?", "Come and see our florals and hire pieces at the showroom near Dorchester, and we'll talk through how we'd style your venue.")}  </main>
'''
    write("wedding-venues.html", page(f"{HUB_NAME} | Winterborne Hire & Styling",
                                      "The Dorset wedding venues we've styled with bespoke faux florals and prop hire, "
                                      "from country houses and castles to farms and gardens.", HUB, body))


# ---------------- a venue ----------------

def wedding_card(w):
    spec, alt, title, text, link = w
    inner = (f'<div class="vn-wed-media">{photo(spec, alt, "(max-width: 767px) 100vw, 25vw")}</div>'
             f'<p class="vn-wed-title">{e(title)}</p><p class="vn-wed-text">{e(text)}</p>')
    return f'<li class="vn-wed">' + (f'<a href="{link}" class="vn-wed-link">{inner}</a>' if link else inner) + "</li>"


def page_title(link):
    """A site page's own heading, for linking to it by name."""
    path = link.split("#")[0].strip("/")
    for f in (path + ".html", path + "/index.html"):
        f = os.path.join(ROOT, f)
        if os.path.exists(f):
            m = re.search(r"<h1\b[^>]*>(.*?)</h1>", open(f, encoding="utf-8").read(), re.S)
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
    quote = ""
    if v.get("quote"):
        q, who, link = v["quote"]
        cite = f'<a href="{link}">{e(who)}</a>' if link else e(who)
        quote = f'<figure class="vn-quote"><blockquote><p>{e(q)}</p></blockquote><figcaption>{cite}</figcaption></figure>'
    weddings = [wedding_card(w) for w in v["weddings"][:4]]
    if weddings and len(weddings) < 4:
        weddings.append(f'<li class="vn-wed vn-wed-next"><a href="/showroom" class="vn-wed-link"><div class="vn-wed-media vn-wed-art">'
                        f'{venue_art.illustration(v["icon"])}</div><p class="vn-wed-title">Your wedding at {e(v["short"])}?</p>'
                        f'<p class="vn-wed-text">Book a showroom visit and we\'ll start planning.</p></a></li>')
    used = []
    for w in v["weddings"]:
        link = w[4] if len(w) > 4 else None
        if link and link.startswith("/bespoke-florals/") and link not in [u for u, _ in used] and page_title(link):
            used.append((link, page_title(link)))
    florals_used = (f'<p class="vn-used"><span>Florals in these photos:</span> '
                    + " ".join(f'<a href="{u}" class="vn-chip">{e(t)}</a>' for u, t in used) + "</p>") if used else ""
    considerations = "".join(f'<li class="vn-con"><h3 class="vn-con-title">{e(t)}</h3><p>{e(p)}</p></li>' for t, p in v["considerations"])
    details = "".join(f"<div><dt>{e(k)}</dt><dd>{e(val)}</dd></div>" for k, val in [("Venue address", v["address"])] + v["details"])
    if v.get("website"):
        host = re.sub(r"^https?://(www\.)?", "", v["website"]).split("/")[0]
        details += (f'<div><dt>Venue website</dt><dd><a href="{e(v["website"])}" target="_blank" rel="noopener">{e(host)}</a></dd></div>')
    q = quote_plus(v["map_query"])
    # photos of weddings at the venue, when the site has some
    weddings_section = (f'''  <section class="vn-section" aria-labelledby="vn-weds">
    <h2 id="vn-weds" class="vn-h2">Weddings at {e(name)}</h2>
    <ul class="vn-weds" role="list">{"".join(weddings)}</ul>
    {florals_used}
  </section>
''' if weddings else "")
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
  <section class="vn-section vn-experience" aria-labelledby="vn-exp">
    <div class="vn-cols">
      <div>
        <h2 id="vn-exp" class="vn-h2">{"Styling a wedding at" if v.get("further") else "Our experience at"} {e(name)}</h2>
        {"".join(f"<p>{e(p)}</p>" for p in v["experience"])}
      </div>
      {quote}
    </div>
  </section>
{weddings_section}  <section class="vn-section vn-tint" aria-labelledby="vn-cons">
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
    <p class="vn-used"><span>How we can help:</span> <a href="/bespoke-florals" class="vn-chip">Bespoke faux florals</a> <a href="/dorset-wedding-styling" class="vn-chip">Wedding styling</a> <a href="/wedding-prop-hire-collection" class="vn-chip">Prop hire</a> <a href="/our-testimonials" class="vn-chip">Real weddings</a></p>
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
    """The venues we've styled closest to this one ("further afield" venues aren't ones we've styled)."""
    return sorted((o for o in VENUES if o is not v and not o.get("further")), key=lambda o: km(v, o))[:n]


if __name__ == "__main__":
    hub()
    for v in VENUES:
        venue(v, nearby(v))
    print(f"built {HUB}.html and {len(VENUES)} venue pages")
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "apply-page-meta.py")], check=True)
