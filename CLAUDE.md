# Winterborne Hire & Styling website: notes for Claude

The Winterborne Hire & Styling site (wedding styling and prop hire, Dorset), moved from Webflow to Netlify.
It is the plain Webflow export: static HTML, no build step. Every push to `main` deploys automatically.

## Working on it

There is nothing to install or build. To preview locally, serve the repo root, for example:

```bash
npx serve .      # http://localhost:3000
```

## Where things live

| What | File |
| --- | --- |
| Pages | `*.html` in the repo root (served without `.html`, e.g. `/contact-us`), plus `bespoke-florals/` |
| Styles | `css/winterborne-vintage.webflow.css` (the Webflow export), `css/site.css` (our additions, loaded after it), `css/webflow.css`, `css/normalize.css` |
| Scripts | `js/webflow.js` (animations, menu, tabs), `js/jquery-3.5.1.min.js`, `js/contact-form.js` |
| Images, video, fonts | `images/`, `videos/`, `fonts/` |
| Netlify settings (redirects, headers) | `netlify.toml` |

The navigation and footer are repeated in every page, so a change there must be made in each `.html` file.

## Forms

- `bouquet-order`: the "UK-wide delivery / Bouquets & buttonholes" block in the menu bar (every page) opens a small dark pop-up form
  (name, wedding date, location, email, phone, bridal bouquet and/or buttonholes ticked, their ideas) for made-to-order
  bouquets and buttonholes to buy, not hire
  (`ORDER_DIALOG` in `scripts/build-bespoke-florals.py`, `js/bouquet-order.js`).

The forms use **Netlify Forms**. Submissions appear in the Netlify dashboard under *Forms*:

- `contact` on `contact-us.html`
- `showroom` on `showroom.html`
- `quote` on `quote-builder.html` (sent by `js/quote-builder.js`, see below)

`js/contact-form.js` sends the form and shows the Webflow thank-you or error message. The wrapper div has the class
`netlify-form` instead of Webflow's `w-form`, so `webflow.js` doesn't take over the submit. Spam is filtered with a honeypot field.

## Instagram feed

The homepage ends with a "Follow us on Instagram" grid of the latest 8 posts (4 across, 2 across on phones), from Olly's
Behold feed (behold.so, 2026-12-23). Behold keeps the Instagram connection and token up to date.

- The section is in `index.html` (`hp-insta`, after "Visit our showroom"). Its `data-behold-feed` holds the feed ID
  (`Q1hGboMyowT4yBt8gPuX`) and `data-count` the number of posts.
- `js/instagram-feed.js` fetches `https://feeds.behold.so/<feed ID>` in the browser and draws the grid with Behold's
  square image copies; `css/instagram-feed.css` styles it. If the feed can't load, only the
  "Follow @winterbornehireandstyling" button shows. To change which posts appear, use the Behold dashboard.
- To add the grid to another page, copy the section and link the CSS and JS (apply-page-meta.py versions them).
- `netlify/functions/instagram*.mjs` are the older direct Instagram API feed (needs `INSTAGRAM_ACCESS_TOKEN`); nothing
  uses them now.

## Hire collection (menu and structure)

The hire collection mirrors Bespoke Florals: an overview, four sections and a page per product. Everything is in
`scripts/hire_products.py` (sections, products, their colours or styles, copy, and which old Webflow products each one
replaces); `scripts/build-bespoke-florals.py` builds the pages, the **Hire Collection** menu (two columns, like Bespoke
Florals) and the footer's Hire Collection list. Styles: `css/hire-collection.css` on top of the Bespoke Florals ones.

- `/wedding-prop-hire-collection`: the overview (hero, section strip, a block per section with its products)
- `/table-decor`, `/signage`, `/small-props`, `/seating-areas`: a section each (Seating Areas is chairs, tables, rugs
  and runners; it replaced Furniture & Rugs)
- `/<section>/<product>`: product pages. Each merges several old products. Their options ("variants") show as colour
  swatches (`options="swatches"`, e.g. Coloured Napkins) or a row of style names; choosing one moves the slider to its
  photos and sets what "Add to your wish list" adds (`js/hire-options.js`). A product or option with no photos yet
  shows "Photos coming soon".
- **Old URLs:** every old product page redirects (301) to the product it was merged into, or to its section if it's no
  longer hired. The build writes these into `netlify.toml` between `# hire-redirects:start` / `end`; don't edit them by
  hand. Old product pages are deleted by the build.
- **Large Props** was retired on 2026-11-28: its pages are gone and each product 301-redirects to the Bespoke Florals
  page that covers it (moongates, pillars, urns & plinths, arbors; `netlify.toml`, "Large Props"). The 6m twinkle light
  curtain moved to Small Props > Other Props.
- **Florals & Foliage** is gone (Bespoke Florals covers it). Each old product redirects to its closest Bespoke
  Florals product, or `/bespoke-florals` where there's no match (`netlify.toml`).
- `js/hire-items.js` (written by the build) names the hire products and options for the wish list; no stock count or
  price is shown.
- Copy still to come: the Table Decor, Small Props and Seating Areas section text (lorem ipsum for now).

## Products and older testimonials (from the Webflow CMS)

The Webflow CMS exports (CSV) were converted to `data/webflow-content.json`: Florals & Foliage, Signage, Rugs & Runners,
Large Props, Small Props, Table Decor, Furniture, the Faux Florals gallery and the older testimonials. `scripts/build-webflow-content.py` builds from it:

- no product pages any more (`COLLECTIONS` is empty since Large Props was retired); the hire collection is built from
  `scripts/hire_products.py`, above, and its photos still come from `images/webflow-sized/`;
- the "More kind words" section on `our-testimonials.html` (between `kind-words` markers).

Images: `scripts/fetch-webflow-images.mjs` saves them from Webflow's CDN into `images/webflow/`; the build uses a saved
copy when it exists, otherwise Webflow's URL. `scripts/resize-webflow-images.mjs` (needs `npm install --no-save sharp`)
makes WebP copies at 600px and 1200px wide in `images/webflow-sized/`; pages use those with `srcset` and never load the
originals, which are kept as the archive. The GitHub Action `.github/workflows/save-webflow-images.yml` runs both
(it can be started by hand from the Actions tab). To change a product, edit the JSON and run the build script.
`netlify.toml` rewrites `/signage` and `/florals-foliage` to their `.html` pages because a folder of
product pages shares each name. Styles: `css/products.css`.

## Old Webflow URLs

`data/webflow-sitemap.xml` is the old Webflow site's sitemap (saved by `.github/workflows/fetch-webflow-sitemap.yml`).
`python3 scripts/check-sitemap.py` lists every old URL that has no page or redirect yet. Keep new pages at the old
addresses where they exist, so launch needs as few redirects as possible.

## Bespoke Florals

A top-level menu item, right of Collection, on every page. It has four sections, each with its types:

- **The Ceremony**: Aisle Meadows, Moongates, Pillars, Urns & Plinths
- **The Reception**: Bud Vases, Footed Bowls, Podiums, Top Table
- **Your Florals**: Bridal Bouquets, Bridesmaids' Bouquets, Buttonholes
- **Installations**: Arbors, Chandeliers, Ladders

Everything is generated by `scripts/build-bespoke-florals.py` from its `SECTIONS` list (names and short text) and
`scripts/bespoke_products.py` (each type's slider photos, four paragraphs, "Good to know" details and extra questions),
so edit those and run `python3 scripts/build-bespoke-florals.py`. Types are always sorted alphabetically. It writes:

- `bespoke-florals/index.html`: the overview. Under the hero, a strip of the four sections, then a numbered block per
  section with its types as a row of cards.
- `bespoke-florals/<section>.html` (`the-ceremony`, `the-reception`, `your-florals`, `installations`): a numbered block
  per type, each with an anchor, e.g. `/bespoke-florals/the-ceremony#pillars`. Built in the old Faux Florals style
  (its `ff-` classes in `site.css`) plus `css/bespoke-florals.css`. `netlify.toml` rewrites each section's URL to its
  `.html` page because a folder of product pages shares its name.
- `bespoke-florals/<section>/<type>.html`, e.g. `/bespoke-florals/the-ceremony/aisle-meadows`: a product page per
  type. A photo slider on the left (`js/bespoke-gallery.js`; arrows, thumbnails and the counter only show with more
  than one photo), the name, price and four paragraphs on the right, then "Good to know" and questions, the section's
  other types and tiles for the other three sections. Styles: `css/bespoke-product.css`. Prices come from the
  price guide (the same figures as `js/quote-data.js`).
- **Adding product photos**: put the originals in `images/bespoke-florals/<type>/originals/` with short names
  (e.g. `minterne-house.jpg`), run `node scripts/resize-bespoke-images.mjs` (needs `npm install --no-save sharp`) to
  make the 600px and 1200px WebP copies beside them, then list them in the type's `gallery` in
  `scripts/bespoke_products.py` without the extension (e.g. `P + "minterne-house"`) and run the build. The first photo
  is also the type's photo on the overview and section pages. With more than five photos the thumbnail row scrolls.
- **Sliding between sections**: the overview and the four section pages load `css/bespoke-slide.css` and
  `js/bespoke-slide.js` (in `<head>`), so moving between them slides sideways (forward to the right along the strip,
  back to the left) with the header and section strip held still. It uses the browser's cross-page View Transitions:
  Chrome, Edge and Safari 18.2+; other browsers load the page normally. Product pages don't slide.
- **the menu on every page**: a two-column dropdown. Sections on the left; hovering one shows its types on the right
  (The Ceremony's show by default). Clicking "Bespoke Florals" on desktop opens `/bespoke-florals` (`js/nav.js`).
  On phones the dropdown lists everything, types indented under their section, after an "All bespoke florals" link.

Photos are the old Webflow product photos plus site and testimonial photos for now (a wireframe).

## Floral wish list

The wish list tab (bottom right) is on every page (`ensure_wishlist` in `scripts/build-bespoke-florals.py`). Under the
list, "Add more florals" lists the Bespoke Florals sections and "Add hire collection items" lists Table Decor, Signage,
Small Props and Seating Areas; a hire product with colours or styles opens a nested list of its options
(`window.HIRE_SECTIONS` in `js/hire-items.js`, written by the build).

Every Bespoke Florals page loads `js/wishlist.js` and `css/wishlist.css` (added by the build script). Product pages
have an "Add to your wish list" button; a panel slides out from the right where couples change quantities and send
the list with their name, email, phone, wedding date, venue, how they heard about us and (optional, in "Why not book a
showroom appointment?") a day and time to visit. No prices or estimates are shown to them; the email includes a guide
total from the price list for Winterborne only. It posts to the Netlify form `quote` (subject "Floral wish list from <name>"); the
extra fields are declared as hidden inputs in that form in `quote-builder.html`, so Netlify keeps them. It's emailed to winterbornevintage@gmail.com like the quote builder. Under the list, "Add more florals" shows the four sections collapsed, each listing its products not yet in the list
with "+ Add" buttons, so the whole range can be added from the panel; the sections and page names come from `js/bespoke-sections.js`, which
the build script writes. A "Your wish list" tab stays bottom-right on every
Bespoke Florals page. The list is kept in the browser and shared with `/quote-builder`. Each product's `quote` in
`scripts/bespoke_products.py` is its id in `js/quote-data.js`, whose guide prices feed the estimate.

## Bridal bouquet shop (mock-up)

A design prototype for selling bouquets with UK delivery. `/bridal-bouquets-delivery` (`bridal-bouquets-delivery.html`,
built by `scripts/build-shop.py` from its `PRODUCTS` list: 6 bridal bouquets and 2 buttonholes, placeholder names,
copy and prices). "Add to basket" opens a basket panel (`js/shop.js`, `css/shop.css`), kept in the visitor's browser;
checkout isn't built. Kept out of search (noindex, `PAGE_NOINDEX` in `scripts/apply-page-meta.py`) and not linked from anywhere: the menu-bar tab is a button that opens the enquiry form. Every page has a "UK-wide delivery / Bouquets & buttonholes" block at the right-hand end of the menu bar
(the menu runs from the left beside it), added by
`scripts/build-bespoke-florals.py` (set `SHOP_TAB = False` there to remove it everywhere).

## Quote builder (prototype)

Kept live because the wish list sends through its `quote` form (Netlify only registers forms found in published pages),
but out of search (noindex). The 404 page is noindex too.

`/quote-builder` lets couples add florals, hire pieces and services, see an estimated range, then save it.

- **Prices** are in `js/quote-data.js`, taken from the "Styling Catalogue & Pricing Guide 2027/28". "From £X" uses X;
  "£8-£12" uses the midpoint. Update this file when the price list changes.
- **The range** is 20% below to 20% above the total, rounded to £5 (`QUOTE_RANGE` in `js/quote-builder.js`).
- **Saving** posts the quote to the Netlify form `quote` (name, email, venue, date, estimate and the full item list as
  text; the hidden `subject` field sets the notification email's subject). Netlify emails it to
  winterbornevintage@gmail.com via a form notification set up in the Netlify dashboard, and downloads a PDF made in the browser with jsPDF (`js/vendor/jspdf.umd.min.js`, v2.5.2, hosted with the site).
- The half-built quote is remembered in the visitor's browser (localStorage) until they clear it.
- The page isn't linked from the navigation yet.

## Testimonials

`/our-testimonials` is plain HTML (no CMS): one `<article class="tm">` per couple in `our-testimonials.html`, newest
first, with styles in `css/testimonials.css` and the slider/full-screen viewer in `js/testimonials.js`. Photos live in
`images/testimonials/<names>/`. To add a couple, follow `.claude/skills/add-testimonial/SKILL.md` so every block matches.

## Notes from the Webflow move

- Removed later: the Faux Florals page (now redirects to `/bespoke-florals`) and the Commercial page (redirects to
  the homepage). Both redirects are in `netlify.toml`.
- Removed: the test pages, `small-props-old`, the search page, the password page and the empty `detail_*` CMS templates.
  Old URLs for the removed pages redirect in `netlify.toml`.
- **The Webflow export does not include CMS content.** The product collections and testimonials have been rebuilt from
  the CSV exports (see above). The blog and wedding packages haven't been yet.
- The hero video, jQuery and share images are hosted with the site. Fonts, jQuery UI, Masonry, Elfsight and
  still load from their own CDNs.

## Search indexing: on

The site is live at https://www.winterbornehireandstyling.co.uk (DNS at GoDaddy pointing to Netlify: A `@` 75.2.60.5,
CNAME `www` winterbornehire.netlify.app) and open to search engines (noindex removed).

To hide it from search again: set `NOINDEX = True` in `scripts/apply-page-meta.py` (adds
`<meta name="robots" content="noindex, nofollow">` to every page) and run it, and add an `X-Robots-Tag: noindex, nofollow`
header for `/*` in `netlify.toml`. Keep `robots.txt` allowing everything, or crawlers never see the noindex.

## SEO

**Sitemap and robots:** `scripts/build-sitemap.py` writes `sitemap.xml` (every published page except the 404, the shop
mock-up and the quote builder, which are also noindex) and `robots.txt` (allows everything and points to the sitemap). Run it after
adding or removing pages. The Blog and Gallery pages are retired for now and redirect to the homepage
(`netlify.toml`); the Elfsight widget has been removed from every page.

**Page titles and meta descriptions** are signed off in `data/page-meta.json` (one entry per page, keyed by its path
without `.html`). `scripts/apply-page-meta.py` writes them into each page's `<title>`, meta description and the
og:/twitter: tags, and every build script runs it last, so it wins over anything a build script sets. Change a title
or description there, not in the build scripts. Keep titles to about 60 characters and descriptions to about 155.

- **Business details for Google** (the `LocalBusiness` structured data, with `knowsAbout`/`makesOffer` listing the services, in every page's `<head>`): Steven's
  Farm, Dorchester DT2 9JR, 01305 889656, visits by appointment (no opening hours listed), 5.0 from 101 Google reviews.
  Keep these identical to the Google Business Profile (primary category: Wedding service); update the rating and count as they change.
- **Homepage** is six sections: hero, Bespoke Florals (the four sections), why couples choose Winterborne (facts),
  how it works, styling & hire, reviews and questions (with `FAQPage` structured data), then the showroom call to
  action. Its questions and answers are in `index.html` (both the visible text and the structured data).

- One `<h1>` per page. Headings retagged from the Webflow export carry `was-h1` / `was-h2` so they keep their old
  spacing (rules at the end of `css/bespoke-florals.css`).
- Titles about 60 characters and meta descriptions 70-160. Product pages get them from `seo_title` / `seo_description`
  in `scripts/build-webflow-content.py`; Bespoke Florals pages from `page()` / `meta_description` in its build script.
- **Wedding Venues We've Styled (published 2026-11-28):** `/wedding-venues` (illustrated map of Dorset plus a grid
  of venues) and `/wedding-venues/<slug>` ("Wedding Styling at <venue>"). Indexable and in the sitemap; not in the
  main menu (linked from the homepage hero, footer and the venue banners).
  - Content is in `scripts/venues_data.py`: copy, photos, address, map pin, drawing and where it sits on the map.
    Addresses marked `check=True` need confirming with the venue before going live (the rest were checked against the
    venue's own site or Dorset Council's listing, Nov 2026). `website` is the venue's own site, shown under the address.
  - Drawings and the map are in `scripts/venue_art.py`. Kingston Maurward and Abbots Court are drawn from photos.
  - **Links to the venues page** (`scripts/venue_links.py`, run on every page by `apply-page-meta.py`): "Venues we've
    styled" at the top of the footer's About us column, and the venue banner (map thumbnail beside a title and
    synopsis) on the pages in `BANNER_PAGES` (Our Services, the four Bespoke Florals sections and the four Hire Collection sections, above the badges). The map is a still snapshot,
    `images/venues-map-banner-{600,800,1200}.webp`; styles in `css/venue-banner.css`, linked from the banner itself. The homepage hero has a
    "Venues we've styled" button, and the venue names in "Why couples choose Winterborne" link to their pages.
  - "Our showroom" on the map is a peach label (white text, black on hover) linking to `/showroom`.
  - On phones the map scrolls sideways (820px wide), starting on mid-Dorset, with arrows and a "Swipe to explore
    the map" hint that fades once it's moved (`js/venues.js`).
  - Each venue page has a testimonial and a "<Venue> Gallery", both pulled from the rest of the site at build time
    (`testimonial()` / `gallery()` in `scripts/build-venues.py`): the couple's featured story on
    `our-testimonials.html` (else a "More kind words" review there), and every photo whose file name, alt text or
    testimonial names the venue (`ALIASES` adds other spellings). To add photos, put them on the site (or in the
    venue's `weddings` list) and rebuild. Photos supplied for a venue go in `images/venues/<slug>/`, named
    `<venue>-wedding-venue-winterborne-hire-and-styling-<n>` with 600/800/1200px WebP copies, listed in order in its
    `weddings` (Abbots Court: 20, photo 1 is also its hero). A photo's 5th field lists the Bespoke Florals pages for the
    florals in it; they show as lozenges (chips) on the photo, named by the product page's heading. Photos taken
    from a Bespoke Florals page get that page's chip automatically. Alt text uses the product names (pillars, not
    columns; podium arrangements). Only tag a product you're sure of: Abbots Court's hanging greenery hoops are
    not our Chandeliers. No testimonial, no panel; no photos, no gallery. Photos open full screen
    (`js/venues.js`).
  - 20 venues (Morden Lake removed, Symondsbury Tithe Barn added). Larmer Tree Gardens and Orchardleigh are `further=True`: an outlined pin on the map and a separate
    "Further afield" group on the hub. Venues with no photos yet use their drawing as the hero and skip the weddings grid.
  - Map labels: each venue's `label=(x, y)` places its drawing and name. The dotted lines are drawn first, under
    everything, and stop short of their own drawing and name (`leader()` / `label_box()`); trees keep off them. When
    moving a label, keep every line clear of other drawings, names, pins and town labels (town label sides are the
    last field in `TOWNS`).
  - County outlines are in `data/dorset-map.json`, projected from the ceremonial counties boundaries
    (evansd/uk-ceremonial-counties; OS data, Crown copyright, credited under the map).
  - Each venue page ends with "Nearby wedding venues we've styled": the 3 closest venues by map pin (`nearby()`;
    further-afield venues are never suggested).
  - Each venue page shows its Google map straight away (an embed, lazy-loaded), with an "Open in Google Maps" link.
  - Hub cards lead with a wedding photo, with the venue's drawing inset bottom right; venues with no photos show the
    drawing alone.
  - Build with `python3 scripts/build-venues.py`. To hide the pages again, see the note at the top of that script.
- **Main headings (H1) name what people search for** (approved SEO copy, 2026-11-30): "Wedding & venue styling in
  Dorset", "Wedding prop hire", "Floral pillars", "Table decor hire" and so on, while menus, breadcrumbs, cards and the
  wish list keep the short names. Maps: `H1_SECTIONS`, `H1_PRODUCTS`, `H1_HIRE`, `H1_HIRE_PRODUCTS` in
  `scripts/build-bespoke-florals.py`; Our Services in `scripts/build-services.py`; the homepage and Showroom headings are
  in their pages. Your Florals and Seating Areas keep their names. The Our Services page also has "What venue styling
  includes", "Where we style weddings" and an FAQ (with FAQPage data), `venue_styling()` in `scripts/build-services.py`.
- **Prices page** `/wedding-prices` is **unpublished** (2026-12-01): `PUBLISHED = False` in `scripts/build-prices.py`, so
  the page isn't built, and `/wedding-prices` 301s to Our Services (`netlify.toml`). To bring it back, set it True, remove
  that redirect, and add it back to llms.txt (the sitemap picks it up on its own).
- **Photo credits:** a small "Site Photography Credits (i)" button in the footer's left column, on every page, opens
  the photographers in a dialog (`js/footer-credits.js`). The list is `PHOTOGRAPHERS` in `scripts/footer_credits.py`
  (name and link; no link shows the name unlinked), styles in `css/footer-credits.css`.
- **Site by Studio DT1:** a slim strip at the very bottom of every page with the Studio DT1 logo
  (`images/studio-dt1-logo-{24,48}.webp`), linking to studiodt1.co.uk in a new tab (same script and stylesheet).
- Technical SEO pass (`scripts/seo_tech.py`, run last by `scripts/apply-page-meta.py` on every build, 2026-11-16):
  - **Structured data:** the full LocalBusiness block only on the homepage, Contact and Showroom. Every other page gets
    its own `page-data` block: WebPage plus BreadcrumbList, and a Service on florals, hire and styling pages, linked to
    the business by `@id`.
  - **Alt text:** photos with an empty alt get one from the page subject and file name (hover duplicates stay empty).
  - **Images:** 800px copies are added to srcsets for phones, and the footer PNGs and founders' photo are swapped for WebP.
  - **Loading:** the header logo loads straight away, the main image is prioritised on image-led pages, page scripts
    are deferred (not on Showroom, whose booking form runs inline jQuery), and Cinzel loads weights 400-700 only.
  - **Footer:** shows 01305 889656 first with the mobiles under it, and links to the current Instagram and Facebook.
  - Resize scripts now write 600, 800 and 1200px copies. Use all three for new photos, or the srcset stays 600/1200.
- `sitemap.xml` dates follow each page's own content (words and photos between the main heading and the footer), kept
  in `data/page-dates.json`; site-wide changes don't move them. Every build regenerates the sitemap.
- `llms.txt` (site root): a plain summary for AI assistants, written only from signed-off titles, descriptions and
  the homepage FAQ. Update it when services or contact details change.
- `netlify.toml` caches `/images/*` for a week and `/css/*` and `/js/*` for an hour (file names aren't versioned).
- Cookie banner (`js/cookies.js`, `css/cookies.css`, added to every page by `scripts/apply-page-meta.py`): Google
  Analytics runs in Google Consent Mode with consent denied, so it sets no cookies until a visitor clicks Accept. The
  choice is kept in localStorage (`winterborne-cookies`) and re-applied in the Google tag on later pages; Reject also
  deletes any `_ga` cookies. "Cookie settings" in the footer (after Booking & Cancellation Fees) reopens the banner.
- `scripts/seo-images.py` sets every page's sharing image (`og:image` with its size and alt, and `twitter:image`) to
  one photo, `images/Garden-Ceremony-Floral-Arch.jpg` (Olly, 2026-11-10), so a link to any page shows it on WhatsApp,
  Facebook, iMessage, LinkedIn and X. Both build scripts run it at the end. Change `IMAGE` there to swap it.
- Pages load only Cinzel and Raleway from Google Fonts (a plain stylesheet link). jQuery UI loads only on the showroom
  page, for its date picker. Don't add Masonry, reCAPTCHA or the WebFont loader back.
- `sitemap.xml` and `robots.txt` added; search indexing is on (see "Search indexing"). Google Analytics (GA4, `G-962GWFVQZX`) is added to every page's `<head>` by `scripts/apply-page-meta.py`, which every build runs last; the old `UA-` tag is removed.
  and redirect or rebuild the 7 blog posts and 7 wedding packages that `scripts/check-sitemap.py` lists.

## "Captured at a real Winterborne wedding"

A small white caption (`.real-caption`, bottom right) on photos from real weddings, across the site: Bespoke Florals
(`REAL_CAPTION_PAGES`), the Our Services photos and the hire overview's real-wedding photos (`REAL_WEDDING_PHOTOS`).
Never on the testimonials page, product photos (hire and shop), photos with an overlay or hover effect (heroes,
homepage cards and panels), or wedding fair photos.

## Menu

The main menu is Bespoke Florals, Hire Collection, Our Services, Showroom, Who we are, Testimonials, Contact. "Who we
are" is added on every page by `scripts/venue_links.py` (final build pass). The menu stays on one line at every desktop
width: tighter spacing and type steps at 1440, 1280, 1200 and 1050px (end of `css/bespoke-florals.css`), and the
menu-bar tab drops its "UK-wide delivery" line below 1200px. The About us dropdown (Who we are, The Wedding Blog,
Testimonials) stays hidden.

- **Who we are** (`who-we-are.html`, hand-edited): a large photo of Dawn and Christine at work (`images/dawn-and-christine-{600,800,1200}.webp`) beside the H1, their names, the intro and a "Book your showroom visit" button, in `css/who-we-are.css` (Showroom-page styles; versioned by apply-page-meta). Then the reviews and badges.
Founders: Dawn Morley-Norris and Christine Mooney (in the LocalBusiness data on Home, Contact and Showroom, the homepage
"Why couples choose" copy, Who we are and llms.txt). Testimonials and friendly sign-offs keep first names. To bring it back, swap the Testimonials link in every page's menu (marked with an
"About us dropdown ... hidden for now" comment) for the dropdown markup from git history.

## Reviews block

"Kind words from our couples" (homepage, Who we are and every Bespoke Florals product page) is built by
`scripts/reviews_block.py` from the four featured couples' reviews on `our-testimonials.html`. Each block holds all
four; `js/reviews.js` shows a random one per visit. To change a quote, edit the review on the testimonials page and
rebuild (`python3 scripts/build-bespoke-florals.py`). The old per-product `testimonial` entries in
`scripts/bespoke_products.py` are no longer shown.

## Rules for changes

- **Fonts: only these three, ever.** Don't bring in fonts from mockups or designs; translate them to these:
  - **Cinzel** for headlines, buttons and navigation (not for sentences or paragraphs; it's hard to read at length);
  - **Raleway** for all body copy, including lead paragraphs, quotes, labels and captions;
  - **Fake serif** (`"Fake serif", serif`, self-hosted in `fonts/`) for stylised, handwritten-looking headings
    such as "& styling".

- Keep the Webflow class names and `data-w-id` / `data-wf-page` attributes. `js/webflow.js` uses them.
- Link pages as `/page-name` and assets as `/images/...` (root-relative), so the 404 page works at any URL.
- Commit to `main` with a clear message. Netlify deploys it within about a minute.

## Local search (2026-12-07, from Whitespark's 2026 Local Search Ranking Factors)
- **Address and hours** match the Google Business Profile exactly: "Steven's Farm, Martinstown, Dorchester DT2 9JR",
  Monday to Saturday 9am to 6pm, visits by appointment. They appear in every page's footer (the footer line is also
  `ANCHOR` in `scripts/footer_credits.py`, so change both together), the Contact page, the homepage "Visit our
  showroom" block (with a Google map) and FAQ, the LocalBusiness data (`openingHoursSpecification`) on Home, Contact
  and Showroom, and llms.txt.
- **/review** (and /reviews) 302 to the Google "write a review" form (`netlify.toml`); use it on cards and in emails.
- **Venue pages** show "Nearby towns" (`NEAR` in `scripts/build-venues.py`) and "How we can help", linking to
  Bespoke Florals, the hire collection and Our Services (`HELP_LINKS`).
- **Area pages** (2026-12-11): /wedding-styling-dorchester, /wedding-styling-weymouth, /wedding-styling-bridport and
  /wedding-styling-east-dorset. Wording is in `scripts/areas_data.py` (approved by Olly; changes need his OK); built by
  `scripts/build-areas.py`, which pulls the venue cards, the featured venue's testimonial (unchanged) and photos from
  the venue pages. Linked from the footer "Areas we cover" line (`AREAS_LINE` in `scripts/footer_credits.py`), each
  area venue's "Local area" row, the "Where we style weddings" block on Our Services (`scripts/build-services.py`)
  and llms.txt. Full rebuild order: build-webflow-content, build-bespoke-florals, build-shop, build-services,
  build-venues, build-areas, build-prices, apply-page-meta.
- The AggregateRating (5 from 101 Google reviews) stays in the LocalBusiness data for now, at Olly's request (2026-12-07). Don't remove it without asking.
