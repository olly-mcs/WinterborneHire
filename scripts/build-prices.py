#!/usr/bin/env python3
"""Builds /wedding-prices: what our florals, hire and styling cost, from the price list the quote builder uses
(js/quote-data.js, the "Styling Catalogue & Pricing Guide 2027/28").

It's written to be found and quoted by search engines and AI assistants ("how much do faux wedding flowers cost in
Dorset?"), so it is indexable, in the sitemap and in llms.txt, but not linked from the site's menu or pages (Olly,
2026-11-28). Prices change in js/quote-data.js only; rebuild after changing them:

    python3 scripts/build-prices.py   (it then runs scripts/apply-page-meta.py)
"""
import importlib.util
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.winterbornehireandstyling.co.uk"
SLUG = "wedding-prices"
# Unpublished at Olly's request (2026-12-01): the page is not built, /wedding-prices redirects to Our Services
# (netlify.toml), and it is out of the sitemap and llms.txt. Set True to bring it back (and undo those).
PUBLISHED = False

# the venue pages' template, styles and helpers (scripts/build-venues.py)
_spec = importlib.util.spec_from_file_location("build_venues", os.path.join(ROOT, "scripts", "build-venues.py"))
V = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(V)
e = V.e


def catalogue():
    """js/quote-data.js as Python: [{title, intro, items: [{name, note, price, unit, from}]}]."""
    js = open(os.path.join(ROOT, "js", "quote-data.js"), encoding="utf-8").read()
    groups = []
    for block in re.split(r"\n  \{\n    id: ", js)[1:]:
        g = {"title": re.search(r'title: "([^"]*)"', block).group(1), "intro": re.search(r'intro: "([^"]*)"', block).group(1),
             "items": []}
        for line in re.findall(r"\{ id: [^\n]*\}", block):
            field = lambda k: (re.search(k + r': "([^"]*)"', line) or [None, None])[1]
            g["items"].append({"name": field("name"), "note": field("note"), "unit": field("unit"),
                               "price": float(re.search(r"price: ([\d.]+)", line).group(1)),
                               "from": "from: true" in line})
        groups.append(g)
    return groups


def money(p):
    return f"£{p:,.0f}" if p == int(p) else f"£{p:,.2f}"


def price_text(i):
    return ("from " if i["from"] else "") + money(i["price"]) + (f" {i['unit']}" if i["unit"] else "")


def item(groups, name):
    for g in groups:
        for i in g["items"]:
            if i["name"] == name:
                return i
    raise SystemExit(f"price list has no {name!r}")


def build():
    groups = catalogue()
    p = lambda name: price_text(item(groups, name))
    # quick answers to the questions couples ask, from the price list itself
    answers = [
        ("How much does wedding styling cost in Dorset?",
         f"Our full wedding styling and set-up starts {p('Full wedding styling & set-up')}: a two-person team sets up "
         f"your ceremony and reception and packs everything down the next day. An outdoor ceremony set-up starts "
         f"{p('Outdoor ceremony set-up')}. Florals, hire pieces and signage are priced on top, so you only pay for what you choose."),
        ("How much do faux wedding flowers cost?",
         f"A bespoke faux bridal bouquet starts {p('Bespoke bridal bouquet')}, bridesmaid bouquets {p('Bespoke bridesmaid bouquets')} "
         f"and buttonholes {p('Bespoke buttonholes')}. Ceremony statement pieces include XL floral pillars at "
         f"{p('XL floral pillars')}, a full floral arch at {p('Full floral arch')} and a moongate at {p('Moongate')}."),
        ("How much are wedding table centrepieces?",
         f"Tall podium arrangements are {p('Tall podium arrangements')}, footed bowl arrangements {p('Footed bowl arrangements')}, "
         f"large bowl arrangements {p('Large bowl arrangements')} and bud vases with stems about {money(item(groups, 'Budvases & stems')['price'])} each "
         f"(£8 to £12). A top table centrepiece starts {p('Top table centrepiece')}."),
        ("How much do floral installations cost?",
         f"Made-to-measure installations include installation: ladder decor {p('Ladder decor')}, chandelier decor "
         f"{p('Chandelier decor')} and a custom arbor design {p('Custom arbor design')}."),
    ]
    faq = [
        ("Are these prices fixed?",
         "They're our 2027/28 prices. Every design is bespoke, so your quote depends on your colours, flowers, venue and "
         "how much you choose; \"from\" prices are where a design starts."),
        ("Are the flowers real?",
         "No. They're a mix of high-quality silk and real-touch artificial flowers, so they look fresh all day and in "
         "every photo, whatever the weather."),
        ("How do we get a quote?",
         "Book a visit to our showroom near Dorchester, or add florals and hire pieces to the wish list on our website "
         "and send it to us. Your date is secured with a holding deposit."),
        ("Do you style weddings outside Dorset?",
         "Yes. We're based near Dorchester and style weddings across Dorset and the surrounding counties."),
    ]

    rows = "".join(
        f'''  <section class="vn-section wp-group" aria-labelledby="wp-{i}">
    <h2 id="wp-{i}" class="vn-h2">{e(g["title"])}</h2>
    <p class="vn-sub">{e(g["intro"])}</p>
    <table class="wp-table">
      <thead><tr><th scope="col">Item</th><th scope="col">Price</th></tr></thead>
      <tbody>{"".join(f'<tr><th scope="row">{e(it["name"])}' + (f'<span class="wp-note">{e(it["note"])}</span>' if it["note"] else "") + f'</th><td>{e(price_text(it))}</td></tr>' for it in g["items"])}</tbody>
    </table>
  </section>
''' for i, g in enumerate(groups))
    qa = "".join(f'<div class="wp-qa"><h3 class="vn-con-title">{e(q)}</h3><p>{e(a)}</p></div>' for q, a in answers)
    faq_html = "".join(f'<div class="wp-qa"><h3 class="vn-con-title">{e(q)}</h3><p>{e(a)}</p></div>' for q, a in faq)
    body = f'''  <main class="vn wp">
  <section class="vn-hero wp-hero">
    <div class="vn-hero-text">
      <h1 class="vn-h1">Wedding florals, hire and styling prices</h1>
      <p class="vn-where">Our 2027/28 prices, Dorset</p>
      <p class="vn-lede">What our bespoke faux wedding florals, prop hire and wedding styling cost. Every design is made in your
        colours and for your venue, so these are guide prices: your quote depends on what you choose.</p>
    </div>
  </section>
  <section class="vn-section vn-tint" aria-labelledby="wp-answers">
    <h2 id="wp-answers" class="vn-h2">At a glance</h2>
    <div class="wp-qas">{qa}</div>
  </section>
{rows}  <section class="vn-section vn-tint" aria-labelledby="wp-faq">
    <h2 id="wp-faq" class="vn-h2">Questions about our prices</h2>
    <div class="wp-qas">{faq_html}</div>
  </section>
{V.cta("Ready to talk about your wedding?", "Come and see our florals and hire pieces at the showroom near Dorchester, and we'll put together a quote for your day.")}  </main>
'''
    offers = [{"@type": "Offer", "name": it["name"], "category": g["title"], "priceCurrency": "GBP",
               "priceSpecification": {"@type": "PriceSpecification", "priceCurrency": "GBP",
                                      ("minPrice" if it["from"] else "price"): it["price"]}}
              for g in groups for it in g["items"]]
    data = {"@context": "https://schema.org", "@graph": [
        {"@type": "OfferCatalog", "@id": SITE + "/" + SLUG + "#prices", "name": "Winterborne Hire & Styling prices 2027/28",
         "url": SITE + "/" + SLUG, "provider": {"@id": SITE + "/#business"}, "itemListElement": offers},
        {"@type": "FAQPage", "@id": SITE + "/" + SLUG + "#faq",
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                        for q, a in answers + faq]}]}
    head = (f'  <link href="/css/prices.css?v={V.version("css/prices.css")}" rel="stylesheet" type="text/css">\n'
            '  <script type="application/ld+json" id="prices-data">\n' + json.dumps(data, indent=2, ensure_ascii=False) + "\n  </script>\n")
    desc = (f"What bespoke faux wedding florals, prop hire and wedding styling cost in Dorset: bridal bouquets "
            f"{p('Bespoke bridal bouquet')}, full styling {p('Full wedding styling & set-up')}. Our 2027/28 prices.")
    V.write(SLUG + ".html", V.page("Wedding Florals & Styling Prices in Dorset | Winterborne", desc, "/" + SLUG, body, head))
    print(f"built {SLUG}.html ({sum(len(g['items']) for g in groups)} prices, desc {len(desc)} chars)")


if __name__ == "__main__":
    if PUBLISHED:
        build()
    elif os.path.exists(os.path.join(ROOT, SLUG + ".html")):
        os.remove(os.path.join(ROOT, SLUG + ".html"))
        print(f"removed {SLUG}.html (unpublished)")
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "apply-page-meta.py")], check=True)
