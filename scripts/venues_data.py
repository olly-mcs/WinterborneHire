"""Wedding Venues We've Styled (test pages, not in search: /wedding-venues and /wedding-venues/<slug>).

Built by scripts/build-venues.py. Each venue: where it is (lat/lon for the map pin, icon = which hand-drawn
illustration, label = where the illustration sits on the map, in map units), its address, and the page copy.

Copy is drawn from what's already on the site: the couples' stories and reviews on /our-testimonials and the
product pages, and the photo descriptions. Facts about each venue are kept general; check them, and the addresses
marked check=False, with the venue before these pages go live.

Photos: T = a testimonial photo (images/testimonials/<couple>/<file>, resized by the build), B = a Bespoke Florals
photo (600/800/1200px copies already exist), H = a hire collection photo.
"""

T = "testimonials/"
B = "bespoke-florals/"
H = "hire-collection/"

SHOWROOM = "/showroom"

VENUES = [
    dict(
        slug="minterne-house", name="Minterne House", short="Minterne House",
        town="Minterne Magna, near Dorchester", county="Dorset",
        address="Minterne House, Minterne Magna, Dorchester, Dorset DT2 7AU", check=False,
        map_query="Minterne House, Minterne Magna, Dorset", website="https://minterne.co.uk/weddings/",
        lat=50.8546, lon=-2.4798, icon="manor", label=(498, 255),
        card="An Edwardian country house in the Dorset hills, full of drama and character.",
        hero=(T + "laura-alexandra/02-ceremony-aisle.jpg",
              "The outdoor ceremony at Minterne House, with floral columns and meadow arrangements at the end of the aisle"),
        intro=["Minterne House is an Edwardian country house set in landscaped gardens in the hills north of "
               "Dorchester. It has huge character of its own, so our approach here is always to complement the venue "
               "rather than compete with it.",
               "We style ceremonies both outside in the gardens and inside the house, and bring the same florals "
               "through to the reception."],
        experience=["We've styled weddings at Minterne inside and out: floral columns and meadow arrangements for "
                    "outdoor ceremonies, urns on plinths beneath the chandelier, statement backdrops, mantelpiece "
                    "arrangements and dressed reception tables.",
                    "For Laura and Alexandra, who loved the drama of the house, we created two statement backdrops, a "
                    "mantelpiece arrangement, centrepieces and all of their personal flowers. They styled the reception "
                    "themselves the day before, and we returned on the morning of the wedding to dress their outdoor "
                    "ceremony."],
        quote=("They brought such incredible drama to our day. Every part of our experience with you has just been "
               "perfect.", "Laura & Alexandra", "/our-testimonials#laura-alexandra"),
        weddings=[
            (T + "laura-alexandra/01-floral-archway.jpg", "Laura and Alexandra beneath the stone archway, framed by columns of burgundy and crimson florals",
             "Laura & Alexandra", "Burgundy and crimson columns beneath the stone archway", "/our-testimonials#laura-alexandra"),
            (B + "pillars/minterne-house", "Couple at Minterne House between pillars of deep red, burgundy and pink florals",
             "Floral pillars", "Deep red, burgundy and pink pillars framing the couple", "/bespoke-florals/the-ceremony/pillars"),
            (B + "urns-and-plinths/minterne-house", "Couple kissing at Minterne House between white floral urns on plinths, beneath a crystal chandelier",
             "Urns & plinths", "White florals on plinths beneath the crystal chandelier", "/bespoke-florals/the-ceremony/urns-and-plinths"),
            (H + "minterne-reception", "Reception at Minterne House from above, with round tables dressed in gold and florals",
             "The reception", "Round tables from above, dressed with hire pieces and florals", "/wedding-prop-hire-collection"),
        ],
        considerations=[
            ("Complement the house", "Minterne has strong colours, panelling and tapestries. Rich, deep palettes and "
             "dramatic shapes sit well against it, where pale schemes can disappear."),
            ("Inside or out", "Outdoor ceremonies in the gardens need a wet-weather plan. Our faux florals don't mind the "
             "weather, and can move inside if the day turns."),
            ("Scale", "The rooms are grand and high-ceilinged, so statement pieces such as columns, urns on plinths and "
             "backdrops hold their own where smaller arrangements would get lost."),
            ("Reuse", "Ceremony pieces can move to the reception to frame the top table or the fireplace, so they work "
             "twice."),
        ],
        details=[("Setting", "Edwardian country house and landscaped gardens"),
                 ("From our showroom", "A short drive north of Dorchester")],
        planning=["Most couples come to see us around six months to a year before the wedding. We'll talk through "
                  "the house and how you'd like each space to feel, then design florals and choose hire pieces to suit.",
                  "Some couples like us to style the whole day; others style the reception themselves and ask us to "
                  "dress the ceremony. Both work well at Minterne."],
    ),
    dict(
        slug="kingston-maurward", name="Kingston Maurward", short="Kingston Maurward",
        town="Dorchester", county="Dorset",
        address="Kingston Maurward, Dorchester, Dorset DT2 8PY", check=False,
        map_query="Kingston Maurward, Dorchester, Dorset", website="https://www.kmc.ac.uk/weddings/",
        lat=50.7206, lon=-2.4039, icon="kingston", label=(522, 352),
        card="A Georgian house and gardens on the edge of Dorchester, where we're a recommended supplier.",
        hero=(B + "pillars/kingston-courtyard-aisle", "Outdoor courtyard ceremony at Kingston Maurward with soft blue and white florals"),
        intro=["Kingston Maurward is an 18th-century Georgian house set in gardens just outside Dorchester, a few miles "
               "from our showroom. We're one of its recommended suppliers, so we know the spaces and the team well.",
               "Its classic, light-filled rooms and courtyard suit soft palettes as well as bolder colour."],
        experience=["We style ceremonies in the courtyard and inside the house, and we often show our florals at "
                    "Kingston Maurward wedding fairs, so many couples first see our work here.",
                    "Pastel blue and peach pillars framing the tall windows, soft blue and white courtyard aisles and "
                    "meadow arrangements along the rows are some of the looks we've created at the venue."],
        quote=None,
        weddings=[
            (B + "pillars/kingston-courtyard-aisle", "Outdoor courtyard ceremony with soft blue and white florals",
             "Courtyard ceremony", "Soft blue and white florals for an outdoor aisle", "/bespoke-florals/the-ceremony/pillars"),
            (B + "pillars/kingston-maurward", "Pastel blue and peach floral pillars framing a tall window at Kingston Maurward",
             "At a wedding fair", "Pastel blue and peach pillars framing a tall window", "/bespoke-florals/the-ceremony/pillars"),
            (B + "aisle-meadows/kingston-maurward-detail", "Close up of pale blue, peach and white meadow arrangements along an aisle at Kingston Maurward",
             "At a wedding fair", "Pale blue, peach and white aisle meadows", "/bespoke-florals/the-ceremony/aisle-meadows"),
        ],
        considerations=[
            ("Tall windows", "The house's tall Georgian windows make natural frames. Pillars either side of a window "
             "create a ceremony backdrop with the gardens behind."),
            ("Courtyard ceremonies", "Outdoor aisles in the courtyard work beautifully with meadow arrangements at the "
             "ends of the rows, and faux florals stay fresh whatever the weather."),
            ("Light, classic rooms", "Soft blues, peaches and whites suit the light interiors, and stronger colour stands "
             "out well against the pale walls."),
        ],
        details=[("Setting", "Georgian house and gardens"),
                 ("From our showroom", "A few miles, just the other side of Dorchester")],
        planning=["As a recommended supplier we know how the venue runs on the day, including set-up and pack-down "
                  "times, so planning is straightforward.",
                  "Come and see us at the showroom, or at the next Kingston Maurward wedding fair, and we'll talk "
                  "through which spaces you're using and how you'd like them to feel."],
    ),
    dict(
        slug="lulworth-castle", name="Lulworth Castle", short="Lulworth Castle",
        town="East Lulworth, near Wareham", county="Dorset",
        address="Lulworth Castle, East Lulworth, Wareham, Dorset BH20 5QS", check=False,
        map_query="Lulworth Castle, East Lulworth, Dorset", website="https://lulworth.com/weddings",
        lat=50.6411, lon=-2.2135, icon="castle", label=(617, 507),
        card="A 17th-century castle near the Jurassic Coast, with a grand hall made for statement florals.",
        hero=(B + "urns-and-plinths/lulworth-castle-aisle", "Aisle at Lulworth Castle lined with white floral urns, leading to a grand chandelier"),
        intro=["Lulworth Castle is a 17th-century castle on the Lulworth Estate, close to the Jurassic Coast. Its "
               "stone walls and grand chandelier give ceremonies a real sense of occasion.",
               "White and green schemes look especially striking against the old stonework."],
        experience=["We've lined the aisle at Lulworth with white floral urns on plinths leading up to the chandelier, "
                    "and dressed the rows with white meadow arrangements for couples walking back down as newlyweds."],
        quote=None,
        weddings=[
            (B + "urns-and-plinths/lulworth-castle-aisle", "Aisle at Lulworth Castle lined with white floral urns, leading to a grand chandelier",
             "Urns along the aisle", "White florals on plinths leading to the chandelier", "/bespoke-florals/the-ceremony/urns-and-plinths"),
            (B + "aisle-meadows/lulworth-castle", "Couple walking back down an aisle at Lulworth Castle lined on both sides with white meadow arrangements",
             "Aisle meadows", "White meadow arrangements on both sides of the aisle", "/bespoke-florals/the-ceremony/aisle-meadows"),
            (B + "urns-and-plinths/lulworth-castle-exit", "Couple walking back down the aisle at Lulworth Castle between white floral urns",
             "Just married", "Walking back down between white urns", "/bespoke-florals/the-ceremony/urns-and-plinths"),
        ],
        considerations=[
            ("Height", "The ceilings are high and the walls are bold stone, so tall pieces such as urns on plinths give "
             "the aisle presence."),
            ("A clear aisle", "Florals at the ends of the rows frame the walk without crowding it, and look good in the "
             "photographs from both ends."),
            ("Palette", "White and green feel timeless here; soft colour works too, if it's kept to a few tones."),
        ],
        details=[("Setting", "17th-century castle on the Lulworth Estate"),
                 ("From our showroom", "About half an hour east, towards Wareham")],
        planning=["Tell us which rooms you're using and your guest numbers, and we'll suggest how many aisle pieces "
                  "you need and which can move on to the reception afterwards."],
    ),
    dict(
        slug="pennsylvania-castle", name="Pennsylvania Castle", short="Pennsylvania Castle",
        town="Portland", county="Dorset",
        address="Pennsylvania Castle, Pennsylvania Road, Portland, Dorset DT5 1HZ", check=False,
        map_query="Pennsylvania Castle, Portland, Dorset", website="https://www.thepennestate.co.uk/weddings/",
        lat=50.5470, lon=-2.4285, icon="gothic", label=(529, 557),
        card="A clifftop castle on Portland with bright rooms and sea views.",
        hero=(T + "sophie-ben/08-clifftop-kiss.jpg", "Sophie and Ben kissing on the clifftop terrace above the sea at Pennsylvania Castle"),
        intro=["Pennsylvania Castle sits above the sea on the Isle of Portland. Its bright white rooms and clifftop "
               "terrace suit soft, pretty palettes as well as bolder colour.",
               "Ben and Sophie chose blush pinks and delicate blues, which worked beautifully against the grandeur of "
               "Penn Castle."],
        experience=["For Ben and Sophie's ceremony, our floral urns and plinths created a statement backdrop. For the "
                    "reception, we made a mix of high and low centrepieces to bring height, colour and floral detail to "
                    "the tables, and designed all of their personal flowers to match.",
                    "Living abroad meant their plans came together gradually, so we kept things simple and flexible "
                    "as they developed."],
        quote=("The flowers were stunning. They came out better than we could have ever imagined.", "Ben & Sophie",
               "/our-testimonials#sophie-ben"),
        weddings=[
            (T + "sophie-ben/04-ceremony-kiss.jpg", "Sophie and Ben's first kiss at the ceremony, framed by pastel floral pedestals",
             "Ben & Sophie", "The first kiss, framed by pastel urns", "/our-testimonials#sophie-ben"),
            (T + "sophie-ben/01-reception-floral-centrepieces.jpg", "The reception room at Pennsylvania Castle with tall centrepieces of blush, ivory and pale blue",
             "High and low centrepieces", "Blush, ivory and pale blue on every table", "/bespoke-florals/the-reception/podiums"),
            (B + "podiums/pennsylvania-castle", "Round table set beneath a tall pastel podium arrangement in a bright white room",
             "Podium arrangements", "Tall pastel arrangements above round tables", "/bespoke-florals/the-reception/podiums"),
            (T + "sophie-ben/06-chair-florals.jpg", "Long tables with blush napkins and florals tied to the chair backs",
             "Chair florals", "Small sprays tied to the chair backs", "/our-testimonials#sophie-ben"),
        ],
        considerations=[
            ("Bright rooms", "The white rooms let colour do the talking. Soft pastels look fresh, and stronger colours "
             "really pop."),
            ("Height on the tables", "Mixing tall and low centrepieces fills the room without blocking guests' views "
             "across the tables."),
            ("The terrace", "The clifftop terrace is a favourite for photographs, so bouquets that work from every angle "
             "are worth the thought."),
            ("Getting there", "Portland is reached by a single causeway, so we plan delivery and set-up times with the "
             "venue in advance."),
        ],
        details=[("Setting", "Clifftop castle on the Isle of Portland"),
                 ("From our showroom", "About half an hour south, through Weymouth")],
        planning=["If you're planning from a distance, as Ben and Sophie were, we can do much of the planning by email "
                  "and video call, with a showroom visit when you're next in Dorset."],
    ),
    dict(
        slug="rudge-farm", name="Rudge Farm", short="Rudge Farm",
        town="near Bridport", county="Dorset",
        address="Rudge Farm, Chilcombe, near Bridport, Dorset DT6 4NF", check=False,
        map_query="Rudge Farm, Chilcombe, Bridport, Dorset", website="https://www.rudgefarmcottages.co.uk/weddings/",
        lat=50.7240, lon=-2.6660, icon="farm", label=(332, 417),
        card="A relaxed farm venue near Bridport, with a lake and room for a marquee.",
        hero=(T + "steph-karl/01-rowing-boat-florals.jpg", "Steph and Karl in a wooden rowing boat on the lake at Rudge Farm, the boat filled with bright meadow florals"),
        intro=["Rudge Farm is a relaxed farm venue in the countryside near Bridport, with a lake and space for a "
               "marquee. It's a natural fit for colourful, festival-style weddings.",
               "Karl and Steph wanted their day to feel like a festival, and they definitely weren't afraid of more is "
               "more."],
        experience=["We created meadow-style florals through the day, from the ceremony space to the reception, with "
                    "colourful floral runners along the tables and personal flowers to match.",
                    "They chose our peacock chairs, Mexican-inspired signage and plenty of disco balls, and brought lots "
                    "of their own pieces too. We styled and set up the whole venue, bringing it all together into one "
                    "colourful, flower-filled space. We even filled a rowing boat on the lake with flowers."],
        quote=("You made it so so special and got everything spot on.", "Karl & Steph", "/our-testimonials#steph-karl"),
        weddings=[
            (T + "steph-karl/01-rowing-boat-florals.jpg", "Steph and Karl in a wooden rowing boat on the lake, the boat filled with bright meadow florals",
             "Karl & Steph", "A rowing boat full of meadow flowers", "/our-testimonials#steph-karl"),
            (T + "steph-karl/02-peacock-chairs-and-florals.jpg", "Steph and Karl on peacock chairs beside disco balls and a bright meadow arrangement",
             "Peacock chairs", "Hire pieces with disco balls and meadow florals", "/seating-areas/chairs"),
            (T + "steph-karl/05-marquee-reception.jpg", "The marquee reception with pink and orange streamers and colourful table florals",
             "The marquee", "Colourful floral runners along the tables", "/our-testimonials#steph-karl"),
            (B + "pillars/rudge-farm", "Couple at Rudge Farm in front of a wall of bright, colourful florals",
             "Floral pillars", "A wall of bright, colourful florals", "/bespoke-florals/the-ceremony/pillars"),
        ],
        considerations=[
            ("Outdoors and marquees", "Outdoor and marquee weddings need florals that cope with sun, wind and rain; ours "
             "are faux, so they stay fresh all day."),
            ("Make it personal", "A relaxed farm setting is the perfect place to mix our hire pieces with your own."),
            ("Colour", "Bright meadow palettes look at home in the countryside, and floral runners carry the colour down "
             "long tables."),
        ],
        details=[("Setting", "Countryside farm venue with a lake and marquee space"),
                 ("Weddings we've styled", "Ceremony, lakeside and marquee reception styling"),
                 ("From our showroom", "About 20 minutes west, towards Bridport")],
        planning=["For a farm or marquee wedding, think about which spaces you'll use through the day. We'll plan "
                  "florals and hire pieces that move with you from ceremony to evening."],
    ),
    dict(
        slug="the-shrubbery-hotel", name="The Shrubbery Hotel", short="The Shrubbery",
        town="Ilminster", county="Somerset",
        address="The Shrubbery Hotel, Ilminster, Somerset TA19 9AR", check=False,
        map_query="The Shrubbery Hotel, Ilminster, Somerset", website="https://www.shrubberyhotel.com/",
        lat=50.9265, lon=-2.9105, icon="hotel", label=(313, 232),
        card="A boutique hotel just over the border in Somerset, ideal for intimate weddings.",
        hero=(T + "hannah-dave/02-reception-arch-and-tables.jpg", "The reception room at The Shrubbery Hotel, with the floral arch and long tables dressed with colourful florals"),
        intro=["The Shrubbery is a boutique hotel in Ilminster, just over the border in Somerset. It's a lovely size "
               "for an intimate wedding, and a great example of how far colour and florals can transform a room.",
               "Hannah and Dave's brief was simple: bright colour, lots of personality and no playing it safe."],
        experience=["We created a custom floral backdrop, styled the tables with colourful bud vases and candles, and "
                    "designed all of their personal florals to match. We even made a little floral collar for their dog.",
                    "They asked us to take care of the full set-up, so the hotel was ready for them to enjoy from the "
                    "moment they arrived."],
        quote=("You truly transformed the space with beautiful blooms and quirky design ideas!", "Hannah & Dave",
               "/our-testimonials#hannah-dave"),
        weddings=[
            (T + "hannah-dave/01-kiss-under-floral-arch.jpg", "Hannah and Dave kissing beneath a rainbow floral arch of pink, orange, yellow and blue blooms",
             "Hannah & Dave", "A rainbow floral arch", "/our-testimonials#hannah-dave"),
            (T + "hannah-dave/02-reception-arch-and-tables.jpg", "The reception room at The Shrubbery Hotel, with the floral arch and long tables",
             "The reception", "Long tables with bud vases and candles", "/bespoke-florals/the-reception/bud-vases"),
            (T + "hannah-dave/03-bridal-bouquet.jpg", "Hannah's bridal bouquet of orange dahlias, hot-pink roses, blue cornflowers and purple asters",
             "The bouquet", "Orange, hot pink, blue and purple", "/bespoke-florals/your-florals/bridal-bouquets"),
            (T + "hannah-dave/06-bridesmaids-bouquets.jpg", "Two bridesmaids in burnt orange holding bright mixed bouquets",
             "Bridesmaids", "Bright mixed bouquets to match", "/bespoke-florals/your-florals/bridesmaids-bouquets"),
        ],
        considerations=[
            ("One room, two uses", "In a hotel the ceremony and reception are often close together. A floral backdrop "
             "can frame the vows and then the top table."),
            ("Fill the tables", "Bud vases and candles bring colour along long tables without blocking conversation."),
            ("Full set-up", "We can set everything up before you arrive, so the day starts relaxed."),
        ],
        details=[("Setting", "Boutique hotel in Ilminster"),
                 ("Weddings we've styled", "Intimate ceremony and reception in one room"),
                 ("From our showroom", "About 40 minutes north-west, over the Somerset border")],
        planning=["We style weddings across Dorset and the surrounding counties. For venues further afield we'll talk "
                  "through delivery and set-up times when you visit the showroom."],
    ),
    dict(
        slug="abbotsbury-subtropical-gardens", name="Abbotsbury Subtropical Gardens", short="Subtropical Gardens",
        town="Abbotsbury, near Weymouth", county="Dorset",
        address="Abbotsbury Subtropical Gardens, Bullers Way, Abbotsbury, Weymouth, Dorset DT3 4LA", check=False,
        map_query="Abbotsbury Subtropical Gardens, Dorset", website="https://abbotsbury-tourism.co.uk/gardens/",
        lat=50.6547, lon=-2.6288, icon="garden", label=(288, 478),
        card="Woodland gardens by the coast at Abbotsbury, where we're a recommended supplier.",
        hero=(B + "pillars/subtropical-gardens", "Couple beneath a wooden gazebo at Abbotsbury Subtropical Gardens, framed by peach and white floral pillars"),
        intro=["Abbotsbury Subtropical Gardens are woodland gardens near the coast at Abbotsbury, with exotic planting "
               "and a wooden gazebo that makes a natural ceremony spot. We're one of the venue's recommended suppliers.",
               "Lush green surroundings mean florals don't need to work hard: they frame the moment."],
        experience=["We've framed the gazebo with peach and white floral pillars, a look that's soft and romantic "
                    "against the greenery."],
        quote=None,
        weddings=[
            (B + "pillars/subtropical-gardens", "Couple beneath a wooden gazebo at Abbotsbury Subtropical Gardens, framed by peach and white floral pillars",
             "Ceremony at the gazebo", "Peach and white pillars framing the gazebo", "/bespoke-florals/the-ceremony/pillars"),
        ],
        considerations=[
            ("Frame, don't fill", "With so much greenery around, a pair of pillars or arrangements either side of the "
             "gazebo is all you need."),
            ("Outdoor-ready", "Faux florals stay fresh in the sun and the sea breeze."),
            ("Palette", "Soft peaches, whites and pinks glow against the green, and brighter colour looks at home too."),
        ],
        details=[("Setting", "Woodland subtropical gardens near the coast"),
                 ("From our showroom", "About 15 minutes west, towards the coast")],
        planning=["As a recommended supplier we're familiar with the gardens. Bring your ideas to the showroom and "
                  "we'll show you pillars and arrangements that suit the gazebo."],
    ),
    dict(
        slug="upwey-wishing-well", name="Upwey Wishing Well", short="Upwey Wishing Well",
        town="Upwey, near Weymouth", county="Dorset",
        address="Upwey Wishing Well, Upwey, Weymouth, Dorset DT3 5QE", check=False,
        map_query="Upwey Wishing Well, Upwey, Dorset", website="https://upweywishingwell.co.uk/weddings-main-landing-page/",
        lat=50.6627, lon=-2.4795, icon="well", label=(252, 566),
        card="Gardens around the historic wishing well at Upwey, a pretty spot for an outdoor ceremony.",
        hero=(B + "pillars/upwey-wishing-well", "Couple and flower girl walking out between pastel floral pillars at Upwey Wishing Well"),
        intro=["Upwey Wishing Well is a pretty garden venue around the historic wishing well in Upwey, between "
               "Dorchester and Weymouth and just a few miles from our showroom.",
               "Its small, green spaces suit soft pastels and a relaxed, romantic feel."],
        experience=["We've created pastel floral pillars for couples to walk out between after their ceremony, with "
                    "room for a flower girl too."],
        quote=None,
        weddings=[
            (B + "pillars/upwey-wishing-well", "Couple and flower girl walking out between pastel floral pillars at Upwey Wishing Well",
             "Walking out", "Pastel floral pillars after the ceremony", "/bespoke-florals/the-ceremony/pillars"),
        ],
        considerations=[
            ("Pathways", "Pillars either side of the path make a beautiful moment as you walk back down."),
            ("Soft colour", "Pastels suit the garden setting, and look lovely in the photographs."),
            ("Close to us", "We're just a few miles away, so set-up is simple."),
        ],
        details=[("Setting", "Gardens around a historic wishing well"),
                 ("From our showroom", "A few minutes away, between Dorchester and Weymouth")],
        planning=["Come and see pillars and arrangements at our showroom and we'll talk through how they'll sit in "
                  "the garden."],
    ),
    dict(
        slug="gorwell-farm", name="Gorwell Farm", short="Gorwell Farm",
        town="near Abbotsbury", county="Dorset",
        address="Gorwell Farm, near Abbotsbury, Dorset DT3 4JX", check=False,
        map_query="Gorwell Farm, Abbotsbury, Dorset", website="https://www.gorwellfarm.co.uk/the-barn/",
        lat=50.6795, lon=-2.5935, icon="barn", label=(404, 341),
        card="A farm venue in the valley above Abbotsbury, where we're a recommended supplier.",
        hero=(B + "aisle-meadows/gorwell", "Outdoor ceremony at Gorwell Farm with colourful meadow florals leading to a gazebo"),
        intro=["Gorwell Farm is a farm venue in the countryside near Abbotsbury, and we're one of its recommended "
               "suppliers. Outdoor ceremonies lead up to a gazebo, a lovely setting for meadow-style florals.",
               "Its natural, relaxed feel suits colourful wildflower mixes as well as softer palettes."],
        experience=["We've lined the aisle with colourful meadow florals leading to the gazebo, and created "
                    "arrangements designed to match couples' fresh flowers.",
                    "Aimee and Adam visited our showroom a few months before their wedding. We delivered and installed "
                    "everything ready for the day, so they didn't need to lift a finger."],
        quote=("The arrangements really elevated our ceremony area.", "Aimee & Adam", None),
        weddings=[
            (B + "aisle-meadows/gorwell", "Outdoor ceremony with colourful meadow florals leading to a gazebo",
             "Outdoor ceremony", "Colourful meadow florals leading to the gazebo", "/bespoke-florals/the-ceremony/aisle-meadows"),
        ],
        considerations=[
            ("Mix with fresh", "Faux florals can be designed to sit alongside fresh flowers, if you're using both."),
            ("Outdoor aisles", "Meadow arrangements at the row ends bring colour to an outdoor aisle and won't wilt in "
             "the sun."),
            ("Delivery and set-up", "We deliver and install everything, ready for the day."),
        ],
        details=[("Setting", "Countryside farm venue with an outdoor ceremony gazebo"),
                 ("From our showroom", "About 15 minutes west")],
        planning=["As a recommended supplier we know the venue well. Visit the showroom and we'll talk through your "
                  "ceremony and how florals can carry on into the reception."],
    ),
    dict(
        slug="abbots-court", name="Abbots Court", short="Abbots Court",
        town="Winterborne Kingston, near Blandford", county="Dorset",
        address="Abbots Court, Muston Lane, Winterborne Kingston, Blandford Forum, Dorset DT11 9BH", check=False,
        map_query="Abbots Court, Muston Lane, Winterborne Kingston, Dorset DT11 9BH", website="https://www.abbots-court.co.uk/",
        lat=50.7830, lon=-2.2050, icon="abbots", label=(614, 308),
        card="A countryside venue at Winterborne Kingston, near Blandford, where we're a recommended supplier.",
        hero=("venues/abbots-court/abbots-court-wedding-venue-winterborne-hire-and-styling-1", "Couple kissing beneath the iron gazebo in the walled garden at Abbots Court, framed by white and pale blue floral pillars"),
        intro=["Abbots Court is a wedding venue in the countryside at Winterborne Kingston, near Blandford, and "
               "we're one of its recommended suppliers.",
               "We work closely with couples there on florals and styling that suit their colours and the spaces "
               "they're using."],
        experience=["Lucy and Grant came to us with a clear vision for their day, and we designed florals around it."],
        quote=("Dawn was amazing at listening to the vision we wanted to create for our wedding! Great communication "
               "and the flowers looked so real!", "Lucy & Grant", None),
        # photos from weddings we've styled there, in gallery order (supplied Nov 2026)
        # the 5th field: the Bespoke Florals pages for the florals in the photo (shown as chips on the photo)
        weddings=[
            ("venues/abbots-court/abbots-court-wedding-venue-winterborne-hire-and-styling-1", "Couple kissing beneath the iron gazebo in the walled garden at Abbots Court, framed by white and pale blue floral pillars", "Abbots Court", "", ["/bespoke-florals/the-ceremony/pillars"]),
            ("venues/abbots-court/abbots-court-wedding-venue-winterborne-hire-and-styling-2", "Guests watching the first kiss beneath the gazebo at Abbots Court, between lilac and white floral pillars, with lavender lining the aisle", "Abbots Court", "", ["/bespoke-florals/the-ceremony/pillars"]),
            ("venues/abbots-court/abbots-court-wedding-venue-winterborne-hire-and-styling-3", "Bride and groom beneath the gazebo at Abbots Court, with lilac, white and blue floral pillars either side", "Abbots Court", "", ["/bespoke-florals/the-ceremony/pillars"]),
            ("venues/abbots-court/abbots-court-wedding-venue-winterborne-hire-and-styling-4", "Couple under the gazebo at Abbots Court, framed by peach, orange and white floral pillars", "Abbots Court", "", ["/bespoke-florals/the-ceremony/pillars"]),
            ("venues/abbots-court/abbots-court-wedding-venue-winterborne-hire-and-styling-5", "Bride and groom walking the lavender-lined path from the gazebo at Abbots Court, with her pink and white bridal bouquet", "Abbots Court", "", ["/bespoke-florals/your-florals/bridal-bouquets"]),
            ("venues/abbots-court/abbots-court-wedding-venue-winterborne-hire-and-styling-6", "The gazebo in the walled garden at Abbots Court dressed with peach and white floral pillars, ready for the ceremony", "Abbots Court", "", ["/bespoke-florals/the-ceremony/pillars"]),
            ("venues/abbots-court/abbots-court-wedding-venue-winterborne-hire-and-styling-7", "Ceremony set up in the walled garden at Abbots Court: chairs with draped sashes and lavender along the aisle to the gazebo and its floral pillars", "Abbots Court", "", ["/bespoke-florals/the-ceremony/pillars"]),
            ("venues/abbots-court/abbots-court-wedding-venue-winterborne-hire-and-styling-8", "Reception room at Abbots Court with tall white and blush podium arrangements, festoon lights and foliage chandeliers", "Abbots Court", "", ["/bespoke-florals/the-reception/podiums", "/bespoke-florals/installations/chandeliers"]),
            ("venues/abbots-court/abbots-court-wedding-venue-winterborne-hire-and-styling-9", "Reception tables at Abbots Court with white, peach and green podium arrangements beneath foliage chandeliers", "Abbots Court", "", ["/bespoke-florals/the-reception/podiums", "/bespoke-florals/installations/chandeliers"]),
            ("venues/abbots-court/abbots-court-wedding-venue-winterborne-hire-and-styling-10", "Round table set with gold chargers beneath a white and peach podium arrangement and a foliage chandelier at Abbots Court", "Abbots Court", "", ["/bespoke-florals/the-reception/podiums", "/bespoke-florals/installations/chandeliers"]),
            ("venues/abbots-court/abbots-court-wedding-venue-winterborne-hire-and-styling-11", "Reception room at Abbots Court with floral pillars at the far end, foliage chandeliers and fairy lights", "Abbots Court", "", ["/bespoke-florals/the-ceremony/pillars", "/bespoke-florals/installations/chandeliers"]),
            ("venues/abbots-court/abbots-court-wedding-venue-winterborne-hire-and-styling-12", "Reception tables at Abbots Court with gold chargers and chair sashes beneath foliage chandeliers", "Abbots Court", "", ["/bespoke-florals/installations/chandeliers"]),
            ("venues/abbots-court/abbots-court-wedding-venue-winterborne-hire-and-styling-13", "Wide view of the reception room at Abbots Court with podium arrangements and foliage chandeliers", "Abbots Court", "", ["/bespoke-florals/the-reception/podiums", "/bespoke-florals/installations/chandeliers"]),
            ("venues/abbots-court/abbots-court-wedding-venue-winterborne-hire-and-styling-14", "Tables dressed with podium arrangements beneath foliage chandeliers in the reception room at Abbots Court", "Abbots Court", "", ["/bespoke-florals/the-reception/podiums", "/bespoke-florals/installations/chandeliers"]),
            ("venues/abbots-court/abbots-court-wedding-venue-winterborne-hire-and-styling-15", "Round table at Abbots Court with terracotta napkins and a peach and white podium arrangement", "Abbots Court", "", ["/bespoke-florals/the-reception/podiums"]),
            ("venues/abbots-court/abbots-court-wedding-venue-winterborne-hire-and-styling-16", "Round table with rust napkins and woven chargers beneath a peach and white podium arrangement at Abbots Court", "Abbots Court", "", ["/bespoke-florals/the-reception/podiums"]),
            ("venues/abbots-court/abbots-court-wedding-venue-winterborne-hire-and-styling-17", "Place settings with black plates, gold chargers and cutlery beneath a podium arrangement at Abbots Court", "Abbots Court", "", ["/bespoke-florals/the-reception/podiums"]),
            ("venues/abbots-court/abbots-court-wedding-venue-winterborne-hire-and-styling-18", "Place settings at Abbots Court with terracotta napkins on woven chargers and a green table number", "Abbots Court", "", []),
            ("venues/abbots-court/abbots-court-wedding-venue-winterborne-hire-and-styling-19", "Top table at Abbots Court with white top table florals and candles, the couple and their guests seated beneath a floral garland", "Abbots Court", "", ["/bespoke-florals/the-reception/top-table"]),
            ("venues/abbots-court/abbots-court-wedding-venue-winterborne-hire-and-styling-20", "Indoor ceremony in the barn at Abbots Court, with a foliage and white floral arch and petals along the aisle", "Abbots Court", "", []),
        ],
        considerations=[
            ("Your vision first", "Every design starts with your colours, flowers and style, then we fit it to the "
             "venue."),
            ("Real-looking florals", "Our high-quality silk and real-touch flowers look real even up close."),
            ("Recommended supplier", "We know the venue, which makes planning and set-up easier."),
        ],
        details=[("Setting", "Countryside wedding venue"),
                 ("From our showroom", "About half an hour north-east")],
        planning=["Book a showroom visit and bring your ideas. We'll talk through the spaces at Abbots Court and design "
                  "florals to suit them."],
    ),
    dict(
        slug="mapperton", name="Mapperton", short="Mapperton",
        town="near Beaminster", county="Dorset",
        address="Mapperton, Beaminster, Dorset DT8 3NR", check=False,
        map_query="Mapperton House, Beaminster, Dorset", website="https://mappertonweddings.com/",
        lat=50.7957, lon=-2.7085, icon="mapperton", label=(403, 264),
        card="A Jacobean manor and Italianate gardens tucked into the west Dorset hills.",
        hero=None,
        intro=["Mapperton is a Jacobean manor house near Beaminster, set deep in the west Dorset countryside and known "
               "for its terraced Italianate gardens.",
               "It's a romantic, historic setting that suits florals with a natural, garden-gathered feel."],
        experience=["We've styled weddings at Mapperton, bringing our bespoke faux florals and hire pieces down its "
                    "narrow country lanes to dress the house and gardens."],
        quote=None, weddings=[],
        considerations=[
            ("Garden-gathered florals", "Loose, natural shapes in soft colours echo the gardens and the honey-coloured "
             "stone."),
            ("Getting there", "The lanes to Mapperton are narrow, so we plan deliveries and set-up times carefully "
             "with the venue."),
            ("Inside and out", "Faux florals can move between the gardens and the house if the weather changes."),
        ],
        details=[("Setting", "Jacobean manor house with Italianate gardens"),
                 ("From our showroom", "About 25 minutes north-west, near Beaminster")],
        planning=["Book a showroom visit and tell us how you're using the house and gardens, and we'll design florals "
                  "and choose hire pieces to suit."],
    ),
    dict(
        slug="hope-farm", name="Hope Farm", short="Hope Farm",
        town="Netherbury, near Beaminster", county="Dorset",
        address="Hope Farm, Netherbury, Dorset DT6 5LZ", check=False,
        map_query="Hope Farm, Netherbury, Dorset", website="https://hopefarmdorset.co.uk/",
        lat=50.776, lon=-2.747, icon="farmhouse", label=(312, 295),
        card="A countryside farm venue at Netherbury, in the Brit valley.",
        hero=None,
        intro=["Hope Farm is a farm wedding venue at Netherbury, in the countryside between Beaminster and Bridport.",
               "Farm venues are a lovely blank canvas for colour, personality and a relaxed feel."],
        experience=["We've styled weddings at Hope Farm, bringing in florals and hire pieces to dress the spaces for "
                    "the ceremony and the celebration afterwards."],
        quote=None, weddings=[],
        considerations=[
            ("A blank canvas", "Farm spaces take colour beautifully: meadow-style florals, runners down long tables and "
             "a few statement pieces go a long way."),
            ("Weatherproof", "Our faux florals stay fresh outdoors, in barns and in marquees."),
            ("Bring your own", "Relaxed venues are perfect for mixing our hire pieces with your own."),
        ],
        details=[("Setting", "Countryside farm venue"),
                 ("From our showroom", "About 25 minutes west, near Beaminster")],
        planning=["Visit the showroom and we'll talk through the spaces you're using and how you'd like each to feel."],
    ),
    dict(
        slug="symondsbury-tithe-barn", name="Symondsbury Tithe Barn", short="Symondsbury Tithe Barn",
        town="Symondsbury, near Bridport", county="Dorset",
        address="Symondsbury Tithe Barn, Symondsbury, Bridport, Dorset DT6 6HG", check=True,
        map_query="Symondsbury Tithe Barn, Symondsbury, Bridport, Dorset",
        lat=50.7357, lon=-2.7867, icon="tithebarn", label=(258, 352),
        card="A thatched medieval tithe barn in the village of Symondsbury, just outside Bridport.",
        hero=None,
        intro=["Symondsbury Tithe Barn is a thatched stone barn in the village of Symondsbury, just west of "
               "Bridport, with high beamed ceilings and plenty of rustic character."],
        experience=[], quote=None, weddings=[],
        considerations=[
            ("A tall space", "The high beamed roof suits hanging installations and tall arrangements that draw the "
             "eye upwards."),
            ("Long tables", "Floral runners, bud vases and candles along long tables bring warmth to the stone walls."),
            ("A focal point", "A floral backdrop or pillars at one end of the barn frame the ceremony."),
        ],
        details=[("Setting", "Thatched medieval tithe barn"),
                 ("From our showroom", "About half an hour west, past Bridport")],
        planning=["Visit our showroom and we'll talk through how you'd like the barn to feel, and which pieces "
                  "suit its scale."],
    ),
    dict(
        slug="upwey-house", name="Upwey House", short="Upwey House",
        town="Upwey, near Weymouth", county="Dorset",
        address="Upwey House, 75 Church Street, Upwey, Weymouth, Dorset DT3 5QE", check=False,
        map_query="Upwey House, Upwey, Weymouth, Dorset", website="https://www.upweyhouse.co.uk/weddings",
        lat=50.664, lon=-2.477, icon="townhouse", label=(534, 485),
        card="A wedding venue in Upwey, a few minutes from our showroom.",
        hero=None,
        intro=["Upwey House is a wedding venue in Upwey, between Dorchester and Weymouth, and just a few minutes from "
               "our showroom. (It's a different venue from Upwey Wishing Well, which is also in the village.)"],
        experience=["We've styled weddings at Upwey House, and being so close means set-up is simple and we can pop "
                    "over to see the spaces with you."],
        quote=None, weddings=[],
        considerations=[
            ("Close to us", "We're only a few minutes away, which makes visits, deliveries and set-up easy."),
            ("Your colours", "Every design is built around your palette and style."),
            ("Reuse", "Ceremony pieces can move to the reception, so they work twice."),
        ],
        details=[("Setting", "Wedding venue in Upwey"),
                 ("From our showroom", "A few minutes away, between Dorchester and Weymouth")],
        planning=["Book a showroom visit and bring your ideas; we're close enough to talk through the venue in "
                  "detail."],
    ),
    dict(
        slug="the-italian-villa", name="The Italian Villa", short="The Italian Villa",
        town="Compton Acres, Poole", county="Dorset",
        address="The Italian Villa, Compton Acres, Canford Cliffs Road, Poole, Dorset BH13 7ES", check=False,
        map_query="The Italian Villa, Compton Acres, Poole", website="https://www.comptonacres.co.uk/the-italian-villa",
        lat=50.7027, lon=-1.9431, icon="villa", label=(784, 438),
        card="An Italianate villa in the Compton Acres gardens, between Poole and Bournemouth.",
        hero=None,
        intro=["The Italian Villa is set within the Compton Acres gardens in Poole, close to Bournemouth and the coast. "
               "Its Mediterranean styling and garden setting suit elegant, romantic florals."],
        experience=["We've styled weddings at The Italian Villa, bringing our florals and hire pieces east along the "
                    "coast from our showroom."],
        quote=None, weddings=[],
        considerations=[
            ("Mediterranean feel", "Whites and greens, soft citrus tones or blush and terracotta all suit the villa's "
             "Italianate look."),
            ("Gardens", "Outdoor ceremonies in the gardens call for florals that cope with sun and breeze; ours do."),
            ("Planning ahead", "It's further from our showroom, so we agree delivery and set-up times early."),
        ],
        details=[("Setting", "Italianate villa within the Compton Acres gardens"),
                 ("From our showroom", "About 50 minutes east, towards Bournemouth")],
        planning=["Come and see our florals at the showroom, and we'll talk through the villa's spaces and how you'd "
                  "like them styled."],
    ),
    dict(
        slug="kingston-country-courtyard", name="Kingston Country Courtyard", short="Kingston Courtyard",
        town="Kingston, near Corfe Castle", county="Dorset",
        address="Kingston Country Courtyard, Kingston, Corfe Castle, Wareham, Dorset BH20 5LR", check=False,
        map_query="Kingston Country Courtyard, Kingston, Corfe Castle", website="https://kingstoncountrycourtyard.com/weddings/",
        lat=50.616, lon=-2.063, icon="courtyard", label=(713, 510),
        card="Purbeck stone buildings around a courtyard, with views out to sea.",
        hero=None,
        intro=["Kingston Country Courtyard is a wedding venue in the village of Kingston, near Corfe Castle, on the "
               "Isle of Purbeck, with views across the Purbeck countryside towards the sea."],
        experience=["We've styled weddings at Kingston Country Courtyard, where the stone buildings and open views make "
                    "a beautiful backdrop for florals."],
        quote=None, weddings=[],
        considerations=[
            ("Stone and sea views", "Soft, natural palettes and loose shapes look at home against Purbeck stone."),
            ("Outdoor moments", "Faux florals hold up in the sea breeze, inside or out."),
            ("Planning ahead", "Purbeck is a drive from our showroom, so we agree delivery and set-up times early."),
        ],
        details=[("Setting", "Purbeck stone courtyard venue near Corfe Castle"),
                 ("From our showroom", "About 45 minutes east, on the Isle of Purbeck")],
        planning=["Book a showroom visit and we'll talk through the spaces you're using at the courtyard."],
    ),
    dict(
        slug="moor-farm-barn", name="Moor Farm Barn", short="Moor Farm Barn",
        town="Knights in the Bottom, near Chickerell", county="Dorset",
        address="Moor Farm Barn, Knights in the Bottom, Chickerell, Weymouth, Dorset DT3 4EA", check=False,
        map_query="Moor Farm, Knights in the Bottom, Chickerell, Dorset",
        lat=50.632, lon=-2.528, icon="barn", label=(432, 520),
        card="A barn venue near Chickerell, close to the coast and to our showroom.",
        hero=None,
        intro=["Moor Farm Barn is a barn wedding venue near Chickerell, between Weymouth and the Fleet, a short drive "
               "from our showroom."],
        experience=["We've styled weddings at Moor Farm Barn, where a barn setting is the perfect canvas for colourful "
                    "florals and relaxed styling."],
        quote=None, weddings=[],
        considerations=[
            ("Barn styling", "Long tables with floral runners, bud vases and candles bring warmth to a barn."),
            ("Statement pieces", "A floral backdrop or pillars give the ceremony a focal point."),
            ("Close to us", "We're a short drive away, so visits and set-up are easy."),
        ],
        details=[("Setting", "Barn wedding venue"),
                 ("From our showroom", "About 15 minutes south, towards Weymouth")],
        planning=["Visit our showroom and we'll talk through how you'd like the barn to feel."],
    ),
    dict(
        slug="larmer-tree-gardens", name="Larmer Tree Gardens", short="Larmer Tree",
        town="Tollard Royal, on the Dorset and Wiltshire border", county="Wiltshire",
        address="Larmer Tree Gardens, Tollard Royal, Salisbury, Wiltshire SP5 5PT", check=False,
        map_query="Larmer Tree Gardens, Tollard Royal", website="https://larmertree.co.uk/weddings",
        lat=50.952, lon=-2.073, icon="pavilion", label=(699, 266), further=True,
        card="Victorian pleasure gardens on the Dorset and Wiltshire border, with ornate garden pavilions.",
        hero=None,
        intro=["Larmer Tree Gardens are Victorian pleasure gardens at Tollard Royal, right on the border of Dorset and "
               "Wiltshire, with ornate pavilions and woodland walks."],
        experience=["We've styled weddings here for many couples. The gardens' colourful, whimsical spaces suit our "
                    "florals beautifully."],
        quote=None, weddings=[],
        considerations=[
            ("Whimsical gardens", "Colourful florals and playful styling suit the pavilions and gardens."),
            ("Outdoors", "Our faux florals stay fresh all day, whatever the weather."),
            ("Planning ahead", "It's further from our showroom, so we agree delivery and set-up times early."),
        ],
        details=[("Setting", "Victorian pleasure gardens with pavilions"),
                 ("From our showroom", "About an hour north-east")],
        planning=["Planning a wedding at Larmer Tree? Book a showroom visit and we'll talk through your ideas."],
    ),
    dict(
        slug="orchardleigh", name="Orchardleigh", short="Orchardleigh",
        town="near Frome", county="Somerset",
        address="Orchardleigh, near Frome, Somerset", check=False,
        map_query="Orchardleigh Estate, Frome, Somerset", website="https://www.orchardleigh.net/weddings",
        lat=51.258, lon=-2.333, icon="orchardleigh", label=(559, 24), further=True,
        card="A Victorian country estate near Frome, in Somerset.",
        hero=None,
        intro=["Orchardleigh is a Victorian country estate near Frome in Somerset, with a grand house set in parkland."],
        experience=["We've styled weddings here for many couples. The house and grounds make a wonderful setting for "
                    "statement florals."],
        quote=None, weddings=[],
        considerations=[
            ("Grand rooms", "Statement pieces such as urns on plinths and floral backdrops hold their own in large "
             "spaces."),
            ("Parkland", "Outdoor ceremonies call for florals that cope with the weather; ours do."),
            ("Planning ahead", "It's further from our showroom, so we agree delivery and set-up times early."),
        ],
        details=[("Setting", "Victorian country estate with parkland"),
                 ("From our showroom", "About an hour and a half north")],
        planning=["Planning a wedding at Orchardleigh? Book a showroom visit and we'll talk through your ideas."],
    ),
    dict(
        slug="almer-manor", name="Almer Manor", short="Almer Manor",
        town="Almer, near Sturminster Marshall", county="Dorset",
        address="Almer Manor, Almer, Blandford Forum, Dorset DT11 9EP", check=False,
        map_query="Almer Manor, Almer, Dorset", website="https://www.almermanor.co.uk/weddings",
        lat=50.767, lon=-2.100, icon="almer", label=(693, 369),
        card="A country manor in the hamlet of Almer, between Blandford and Wimborne.",
        hero=None,
        intro=["Almer Manor is a country manor in the small hamlet of Almer, near Sturminster Marshall, between "
               "Blandford Forum and Wimborne."],
        experience=["We've styled weddings at Almer Manor, bringing our bespoke faux florals and hire pieces to dress "
                    "its spaces for the ceremony and the celebration."],
        quote=None, weddings=[],
        considerations=[
            ("Country house style", "Classic arrangements, urns and statement pieces suit a manor setting."),
            ("Inside and out", "Faux florals can move inside if the weather turns."),
            ("Reuse", "Ceremony pieces can move to the reception, so they work twice."),
        ],
        details=[("Setting", "Country manor"),
                 ("From our showroom", "About 40 minutes east")],
        planning=["Book a showroom visit and we'll talk through the spaces you're using at Almer Manor."],
    ),
]
