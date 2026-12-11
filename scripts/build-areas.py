#!/usr/bin/env python3
"""Local area landing pages (Olly, 2026-12-11): /wedding-styling-dorchester, -weymouth, -bridport and -east-dorset.

The wording is in scripts/areas_data.py (approved by Olly). Everything else comes from the venue pages: the venue
cards, the featured venue's testimonial (word for word from the Testimonials page) and real photos from the area's
venues, so the pages stay current. Uses the venue pages' template, styles and helpers (scripts/build-venues.py).

Run after build-venues.py and before apply-page-meta.py (see CLAUDE.md for the full rebuild loop).
"""
import importlib.util
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from areas_data import AREAS, SERVICES  # noqa: E402

_spec = importlib.util.spec_from_file_location("build_venues", os.path.join(ROOT, "scripts", "build-venues.py"))
V = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(V)
e = V.e
SITE = V.SITE
BY_SLUG = {v["slug"]: v for v in V.VENUES}
GALLERY_MAX = 12


def testimonial_section(v):
    tm = V.testimonial(v)
    if not tm:
        return "", []
    pic = (f'<div class="vn-tm-photo">{V.photo(tm["photo"][0], tm["photo"][1], "(max-width: 767px) 100vw, 40vw")}</div>'
           if tm["photo"] else "")
    if tm["photo"] and tm["position"]:
        pic = pic.replace("<img ", f'<img style="{e(tm["position"])}" ', 1)
    html = (f'  <section class="vn-section vn-testimonial" aria-label="What {e(tm["names"])} said">\n'
            f'    <figure class="vn-tm{"" if pic else " vn-tm-text-only"}">{pic}<div class="vn-tm-body">\n'
            f'      <blockquote class="vn-tm-quote">{tm["quote"]}</blockquote>\n'
            f'      <figcaption class="vn-tm-cite"><span class="vn-tm-name">{e(tm["names"])}</span>'
            f'<span class="vn-tm-where">Married at {e(v["name"])}</span><a href="{tm["link"]}" class="vn-back">{e(tm["more"])}</a></figcaption>\n'
            f'    </div></figure>\n  </section>\n')
    return html, [tm["photo"][0]] if tm["photo"] else []


def chips(links):
    out = [f'<a href="{l}" class="vn-chip">{e(V.page_title(l))}</a>' for l in links
           if l.startswith("/bespoke-florals/") and V.page_title(l)]
    return f'<span class="vn-gal-chips">{"".join(out)}</span>' if out else ""


def gallery_section(a, venues, skip):
    """Real photos from the area's venues, taken in turn from each so every venue shows up."""
    per = [V.gallery(v, skip) for v in venues]
    key = lambda b: re.sub(r"[.]jpe?g$", "", b, flags=re.I)  # the same photo can be listed with or without .jpg
    pics, seen = [], {key(b) for b in skip}
    while len(pics) < GALLERY_MAX and any(per):
        for lst in per:
            while lst:
                b, alt, links = lst.pop(0)
                if key(b) not in seen:
                    seen.add(key(b))
                    pics.append((b, alt, links))
                    break
            if len(pics) >= GALLERY_MAX:
                break
    if not pics:
        return ""
    items = "".join(
        f'<li class="vn-gal-item"><button type="button" class="vn-gal-open" '
        f'data-full="/images/{re.sub(r"[.]jpe?g$", "", b)}-1200.webp" data-link="{links[0] if links else ""}" aria-label="View larger: {e(alt)}">'
        f'{V.photo(b, alt, "(max-width: 991px) 50vw, 33vw", width=600)}</button>{chips(links)}</li>'
        for b, alt, links in pics)
    return (f'  <section class="vn-section vn-gallery" aria-labelledby="vn-gal">\n'
            f'    <h2 id="vn-gal" class="vn-h2">Weddings we\'ve styled near {e(a["name"])}</h2>\n'
            f'    <p class="vn-sub">Real photos from weddings at these venues, with our florals and styling just as they looked on the day.</p>\n'
            f'    <ul class="vn-gal" role="list">{items}</ul>\n  </section>\n')


def head_data(a, path):
    service = {"@context": "https://schema.org", "@type": "Service",
               "name": f"Wedding styling, faux florals and prop hire in {a['name']}",
               "serviceType": "Wedding styling", "url": SITE + path,
               "provider": {"@id": SITE + "/#business"},
               "areaServed": [{"@type": "Place", "name": f"{p}, Dorset"} for p in a["places"]]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}}
                          for q, ans in a["faq"]]}
    return "".join(f'  <script type="application/ld+json" id="{i}">\n{json.dumps(d, indent=2, ensure_ascii=False)}\n  </script>\n'
                   for i, d in (("area-service", service), ("area-faq", faq)))


def area(a):
    path = "/" + a["slug"]
    venues = [BY_SLUG[s] for s in a["venues"]]
    feat = BY_SLUG[a["featured"]]
    tm_html, skip = testimonial_section(feat)
    skip += [v["hero"][0] for v in venues if v.get("hero")]  # shown on the venue cards
    # the hero: the chosen photo from the featured venue (not the one on its card or in the testimonial)
    spec, alt, _links = next(g for g in V.gallery(feat, skip) if re.sub(r"[.]jpe?g$", "", g[0]) == re.sub(r"[.]jpe?g$", "", a["hero"]))
    skip.append(spec)
    hero = V.photo(spec, alt, "(max-width: 991px) 100vw, 50vw", priority=True, width=1200)
    helps = "".join(f'<li class="vn-con"><h3 class="vn-con-title">{e(name)}</h3><p>{e(text)} '
                    f'<a href="{link}" class="vn-back ar-more">More about {e(name.lower())}</a></p></li>'
                    for (name, link), text in zip(SERVICES, a["help"]))
    faq = "".join(f'<div class="ar-faq-item"><h3 class="ar-faq-q">{e(q)}</h3><p>{e(ans)}</p></div>' for q, ans in a["faq"])
    body = f'''  <main class="vn">
  <section class="vn-hero">
    <div class="vn-hero-text">
      <h1 class="vn-h1">{e(a["h1"])}</h1>
      {"".join(f'<p class="vn-lede">{e(p)}</p>' for p in a["intro"])}
      <div class="vn-buttons"><a href="/showroom#book" class="hp-button">Book a showroom visit</a><a href="#venues" class="hp-button hp-button-outline">See the venues</a></div>
    </div>
    <div class="vn-hero-media ar-hero">{hero}</div>
  </section>
  <section class="vn-section vn-tint" aria-labelledby="ar-help">
    <h2 id="ar-help" class="vn-h2">How we can help</h2>
    <ul class="vn-cons" role="list">{helps}</ul>
  </section>
  <section class="vn-section" id="venues" aria-labelledby="ar-venues">
    <h2 id="ar-venues" class="vn-h2">Venues we've styled near {e(a["name"])}</h2>
    <ul class="vn-grid" role="list">{"".join(V.card(v) for v in venues)}</ul>
    <p class="ar-all"><a href="{V.HUB}" class="vn-back">See all the venues we've styled</a></p>
  </section>
{tm_html}{gallery_section(a, venues, skip)}  <section class="vn-section vn-tint" aria-labelledby="ar-faq">
    <h2 id="ar-faq" class="vn-h2">Questions about weddings near {e(a["name"])}</h2>
    <div class="ar-faq">{faq}</div>
  </section>
{V.cta(f"Planning a wedding near {a['name']}?", "Steven's Farm, Martinstown, Dorchester DT2 9JR. Open Monday to Saturday, 9am to 6pm. Visits are by appointment.")}  </main>
'''
    V.write(a["slug"] + ".html", V.page(a["title"], a["desc"], path, body, head_data(a, path)))


if __name__ == "__main__":
    for a in AREAS:
        area(a)
    print(f"built {len(AREAS)} area pages")
