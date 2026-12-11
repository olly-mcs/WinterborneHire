"""Local area landing pages (Olly, 2026-12-11): one page per area we style weddings in, each covering styling, faux
florals and prop hire. Copy approved in the doc "Winterborne: local landing pages (copy for approval)".

Built by scripts/build-areas.py. Each page features the venues we've styled in that area (their cards, a testimonial
from the featured venue, and real photos from all of them), so the pages stay distinct and current as venue pages
change. Linked from the footer ("Areas we cover") and from each of the area's venue pages ("Local area").
"""

SERVICES = [("Wedding styling", "/dorset-wedding-styling"),
            ("Bespoke faux florals", "/bespoke-florals"),
            ("Wedding prop hire", "/wedding-prop-hire-collection")]

AREAS = [
    dict(
        slug="wedding-styling-dorchester", name="Dorchester", link_name="Dorchester",
        venues=["minterne-house", "kingston-maurward"],
        featured="minterne-house",
        hero="testimonials/laura-alexandra/05-confetti-exit.jpg",  # a photo from the featured venue (its gallery), cropped to 4:3
        title="Wedding Styling & Faux Florals in Dorchester | Winterborne",
        desc=("Wedding styling, bespoke faux florals and prop hire in Dorchester, from our showroom just outside town. "
              "We've styled Minterne House and Kingston Maurward."),
        h1="Wedding styling, faux florals & prop hire in Dorchester",
        intro=["Our showroom is at Steven's Farm in Martinstown, just outside Dorchester, so Dorchester weddings are right "
               "on our doorstep. We design bespoke faux florals, style ceremonies and receptions, and hire out everything "
               "from table decor and signage to rugs and lounge furniture.",
               "Around Dorchester we've styled weddings at Minterne House in the hills to the north, and at Kingston "
               "Maurward, where we're a recommended supplier. The showroom is a short drive from town, so it's easy to pop "
               "in, talk through your plans and see your florals mocked up before the day."],
        help=["Our two-person team sets up your ceremony and reception at your Dorchester venue, then comes back to pack "
              "everything down.",
              "Bridal bouquets, ceremony pillars, arches and centrepieces, designed in your colours and fresh-looking all day.",
              "Collect from our showroom near Dorchester, or we'll deliver to your venue."],
        faq=[("Where is your showroom?",
              "At Steven's Farm in Martinstown, just outside Dorchester (DT2 9JR). We're open Monday to Saturday, 9am to "
              "6pm, and visits are by appointment."),
             ("Which Dorchester venues have you styled?",
              "Minterne House and Kingston Maurward, where we're a recommended supplier, and Upwey House and Upwey Wishing "
              "Well, just down the road towards Weymouth."),
             ("Can we collect hire items ourselves?",
              "Yes. You can collect and return hire pieces at our showroom, or we can deliver them to your venue and "
              "collect them afterwards.")],
        places=["Dorchester"],
    ),
    dict(
        slug="wedding-styling-weymouth", name="Weymouth & Portland", link_name="Weymouth & Portland",
        venues=["pennsylvania-castle", "upwey-house", "upwey-wishing-well", "moor-farm-barn",
                "abbotsbury-subtropical-gardens"],
        featured="pennsylvania-castle",
        hero="testimonials/sophie-ben/03-ceremony-aisle.jpg",  # a photo from the featured venue (its gallery), cropped to 4:3
        title="Wedding Styling & Faux Florals in Weymouth | Winterborne",
        desc=("Wedding styling, bespoke faux florals and prop hire in Weymouth and Portland. We've styled Pennsylvania "
              "Castle, Upwey House and Abbotsbury Gardens."),
        h1="Wedding styling, faux florals & prop hire in Weymouth & Portland",
        intro=["Weymouth is about 15 minutes from our showroom just outside Dorchester, so we style weddings across the "
               "town, Portland and the coast around them. We design bespoke faux florals, set up ceremonies and "
               "receptions, and hire out tables, chairs, rugs, table decor and signage.",
               "We've styled weddings at Pennsylvania Castle on Portland, Upwey House and Upwey Wishing Well, Moor Farm "
               "Barn near Chickerell, and Abbotsbury Subtropical Gardens, where we're a recommended supplier. Faux florals "
               "suit a coastal wedding: sea breezes, sunshine and the odd shower won't spoil them."],
        help=["We set up your ceremony and reception, whether that's a clifftop castle, a garden or a barn, and pack "
              "everything down afterwards.",
              "Arches, pillars and aisle meadows that stay fresh-looking outdoors all day, and move to your reception "
              "afterwards.",
              "We deliver across Weymouth and Portland, or you can collect from our showroom."],
        faq=[("Do you style weddings on Portland?",
              "Yes. We've styled weddings at Pennsylvania Castle, and we deliver and set up across Portland and Weymouth."),
             ("Will faux flowers cope with an outdoor coastal wedding?",
              "Yes. Our faux flowers don't wilt in the sun or droop in the wind, so they look as fresh at the end of the "
              "evening as they did at the ceremony."),
             ("Which venues near Weymouth have you styled?",
              "Pennsylvania Castle, Upwey House, Upwey Wishing Well, Moor Farm Barn and Abbotsbury Subtropical Gardens, "
              "where we're a recommended supplier.")],
        places=["Weymouth", "Portland"],
    ),
    dict(
        slug="wedding-styling-bridport", name="Bridport & West Dorset", link_name="Bridport & West Dorset",
        venues=["rudge-farm", "symondsbury-tithe-barn", "hope-farm", "mapperton", "gorwell-farm"],
        featured="rudge-farm",
        hero="testimonials/steph-karl/04-confetti-walk.jpg",  # a photo from the featured venue (its gallery), cropped to 4:3
        title="Wedding Styling & Faux Florals in Bridport | Winterborne",
        desc=("Wedding styling, bespoke faux florals and prop hire in Bridport and West Dorset. We've styled Rudge Farm, "
              "Symondsbury Tithe Barn, Mapperton and Hope Farm."),
        h1="Wedding styling, faux florals & prop hire in Bridport & West Dorset",
        intro=["West Dorset is full of beautiful barns, farms and manor houses, and our showroom just outside Dorchester is "
               "about 25 minutes from Bridport. We design bespoke faux florals, style ceremonies and receptions, and hire "
               "out everything you need to dress a venue, from tables and chairs to rugs, lanterns and signage.",
               "We've styled weddings at Rudge Farm near Bridport, Symondsbury Tithe Barn, Hope Farm at Netherbury, "
               "Mapperton near Beaminster, and Gorwell Farm near Abbotsbury, where we're a recommended supplier."],
        help=["We dress barns, marquees and gardens from top to bottom, then come back to pack everything down.",
              "Statement pieces sized for big spaces, such as hanging installations, floral pillars and arches, plus your "
              "bouquets and buttonholes.",
              "Lounge areas, rugs, tables and table decor, delivered across West Dorset."],
        faq=[("Do you style barn weddings?",
              "Yes. We've styled barn and farm weddings across West Dorset, including Symondsbury Tithe Barn, Rudge Farm, "
              "Hope Farm and Gorwell Farm. Hanging installations, floral pillars and lounge areas help a big barn feel "
              "warm and finished."),
             ("How far do you travel in West Dorset?",
              "We style weddings all over West Dorset, from Bridport and Beaminster to Lyme Regis and the Marshwood Vale."),
             ("Which venues near Bridport have you styled?",
              "Rudge Farm, Symondsbury Tithe Barn, Hope Farm, Mapperton and Gorwell Farm, where we're a recommended "
              "supplier.")],
        places=["Bridport", "Beaminster", "Lyme Regis"],
    ),
    dict(
        slug="wedding-styling-east-dorset", name="Blandford, Purbeck & Poole", link_name="Blandford, Purbeck & Poole",
        venues=["abbots-court", "almer-manor", "larmer-tree-gardens", "lulworth-castle", "kingston-country-courtyard",
                "the-italian-villa"],
        featured="abbots-court",
        hero="venues/abbots-court/abbots-court-wedding-venue-winterborne-hire-and-styling-2",  # a photo from the featured venue (its gallery), cropped to 4:3
        title="Wedding Styling in Blandford, Purbeck & Poole | Winterborne",
        desc=("Wedding styling, bespoke faux florals and prop hire across East Dorset. We've styled Abbots Court, Lulworth "
              "Castle, Larmer Tree and the Italian Villa."),
        h1="Wedding styling, faux florals & prop hire in Blandford, Purbeck & Poole",
        intro=["We style weddings across East Dorset, from country estates around Blandford Forum to the Isle of Purbeck "
               "and the gardens of Poole. Our showroom just outside Dorchester is about half an hour from Blandford and "
               "Lulworth, and under an hour from Poole.",
               "We're a recommended supplier at Abbots Court near Blandford, and we've also styled weddings at Almer "
               "Manor, Larmer Tree Gardens, Lulworth Castle, Kingston Country Courtyard near Corfe Castle, and the "
               "Italian Villa at Compton Acres."],
        help=["We travel across East Dorset to set up your ceremony and reception, and pack everything down afterwards.",
              "Designed for your venue, from castle courtyards to Italian gardens, in your colours.",
              "Delivered to your venue anywhere in East Dorset, or collected from our showroom."],
        faq=[("Do you travel to Poole and Bournemouth?",
              "Yes. We've styled weddings at the Italian Villa at Compton Acres in Poole, and we deliver and set up across "
              "Poole and Bournemouth."),
             ("Do you style weddings on the Isle of Purbeck?",
              "Yes. We've styled weddings at Lulworth Castle and at Kingston Country Courtyard near Corfe Castle."),
             ("Which venues near Blandford have you styled?",
              "Abbots Court, where we're a recommended supplier, Almer Manor and Larmer Tree Gardens.")],
        places=["Blandford Forum", "Wareham", "Swanage", "Poole", "Bournemouth"],
    ),
]

# venue slug -> its area
AREA_OF = {s: a for a in AREAS for s in a["venues"]}
