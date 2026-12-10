"""All editable content for the generated parts of the site."""

SITE = {
    # Booking calendar on contact.html#book. Paste the Web app URL of your booking
    # script here (see booking/SETUP.md), then run build.py.
    # Left empty, the live site shows email and WhatsApp buttons instead.
    "booking_api": "https://script.google.com/macros/s/AKfycbwQ04Uq5SE5yJThZRg88Gun65sAleZvUFCWih-otHUgdkQ1rppSLzVRgHMXaLW9UNZP/exec",
    "mailto": "mailto:ellenjoydcalaor@gmail.com?subject=Discovery%20Call%20Inquiry&amp;body=Hi%20Ellen%2C%0A%0AI%20came%20across%20your%20portfolio%20and%20I%27d%20like%20to%20learn%20more%20about%20working%20together.%0A%0ABusiness%20Name%3A%0AWebsite%20or%20Instagram%3A%0AWhat%20I%20need%20help%20with%3A%0AMy%20biggest%20bottleneck%20right%20now%3A%0AMonthly%20support%20budget%3A%0A%0AThank%20you%21",
    "whatsapp": "https://wa.me/639619568203?text=Hi%20Ellen%2C%20I%20came%20across%20your%20portfolio%20and%20I%27d%20like%20to%20learn%20more%20about%20working%20together.",
}

EXPERIENCE = [
    {
        "dates": "2026 – Present",  # WAITING ON ELLEN: exact start month and title at Servedia
        "role": "Media Buyer",
        "org": "Servedia · Med spa growth agency",
        "summary": "Run Meta Ads, offers, funnels, and creative for a portfolio of med spa clients across the US and Canada, with a focus on lead quality and booked consultations.",
        "did": [
            "Own Meta Ads strategy, launches, testing, and optimization for multiple med spa accounts",
            "Shape treatment offers and campaign angles with each clinic",
            "Build conversion-focused GoHighLevel funnels and booking flows",
            "Direct and produce static and video ad creative",
            "Track CPL, cost per booking, and show rate to guide the next test",
        ],
    },
    {
        "dates": "Jan 2024 – Jun 2026",
        "role": "Marketing Automation & Media Buying Specialist",
        "org": "RLR Studios · CA",
        "summary": "Planned and optimized Meta Ads campaigns while building funnels, landing pages, CRM automations, and booking journeys for med spa businesses.",
        "did": [
            "Conducted market analysis and competitor research for med spa campaigns",
            "Developed treatment offers, campaign angles, messaging, and creative direction",
            "Built conversion-focused funnels, landing pages, opt-in pages, and booking journeys",
            "Built GoHighLevel automations and CRM workflows for lead capture, nurture, reactivation, and follow-up",
            "Planned, launched, managed, and optimized Meta Ads campaigns",
            "Analyzed CPL, CPB, CTR, CPC, CPM, ROAS, lead quality, and booking performance",
        ],
    },
    {
        "dates": "Jan 2025 – Aug 2025",
        "role": "Real Estate Virtual Assistant",
        "org": "Real Estate Investor · TX",
        "summary": "Supported lead sourcing, CRM and sales pipelines, automated follow-up, landing pages, KPI tracking, calendars, and client communication.",
        "did": [
            "Managed lead sourcing and FSBO research using Zillow, MLS, Redfin, iSpeedToLead, and Facebook Marketplace",
            "Managed GoHighLevel CRM and sales pipelines",
            "Automated follow-ups with Zapier and supported email and SMS campaigns",
            "Built landing pages, tracked KPIs, maintained calendars, and handled marketing and technical tasks",
        ],
    },
    {
        "dates": "Jun 2022 – Jan 2024",
        "role": "Technical Support Expert with Sales",
        "org": "Asurion",
        "summary": "Provided remote technical support for smartphones and smart-home electronics while delivering solutions-focused customer service and supporting sales goals.",
        "did": [
            "Supported device setup, billing concerns, service troubleshooting, and technical questions",
            "Explained complex technical issues clearly to customers with different levels of technical knowledge",
            "Maintained strong customer satisfaction while supporting sales goals",
        ],
    },
    {
        "dates": "Jul 2020 – Jun 2022",
        "role": "Healthcare Provider Services Support",
        "org": "Legato Health Technologies",
        "summary": "Supported U.S. healthcare providers with insurance workflows while maintaining HIPAA compliance and high accuracy.",
        "did": [
            "Assisted providers with eligibility, coordination of benefits, claims review, pre-authorizations, and appeals",
            "Maintained HIPAA compliance while handling sensitive patient and insurance information",
            "Developed working knowledge of ICD-10, CPT codes, insurance approval processes, and provider communication workflows",
        ],
    },
    {
        "dates": "Jun 2017 – Jul 2020",
        "role": "Back Office Support Specialist",
        "org": "iQor",
        "summary": "Handled appointment scheduling, CRM updates, account verification, case queues, and follow-up coordination.",
        "did": [
            "Scheduled appointments and updated customer records in CRM systems",
            "Verified account data and managed case queues",
            "Coordinated follow-ups to meet service-level requirements",
        ],
    },
    {
        "dates": "Oct 2015 – Jun 2017",
        "role": "Customer Service Representative with Sales",
        "org": "TeleTech",
        "summary": "Handled inbound inquiries for home-improvement services, identified customer needs, and coordinated sales or service handoffs.",
        "did": [
            "Handled inbound inquiries for remodeling, patio installation, HVAC support, and related services",
            "Identified customer needs and connected callers with the appropriate sales or service teams",
            "Updated customer records and scheduled follow-ups",
        ],
    },
]

# Turnaround case studies.
# Numbers: Meta Ads Manager exports (campaign level, monthly), Jun 2025 - Dec 2026,
# saved privately in _source/meta-exports/. Leads = Meta lead results. CPL = spend / leads.
# Bookings: Servedia CPL/CPB tracker (30-day snapshots, Sep 22 and Oct 28, 2026).
# Monthly chart data: series.json (generated from the exports).
import json as _json, pathlib as _pl
SERIES = _json.loads((_pl.Path(__file__).parent / "series.json").read_text())
WAIT = "Waiting on Ellen"
ROLE = ["Offer strategy", "Funnel build", "Ad creative", "Meta Ads buying & optimization"]
CLINIC = "The clinic's own team handled calls, follow-up, and booking."
CASES = [
    {
        "id": "dailey-aesthetics", "feature": True, "series": "dailey",
        "client": "Dailey Aesthetics", "kicker": "Aesthetics & hormone clinic",
        "headline": "cost per lead down 75%, and four times the leads.",
        "hero_stat": "−75% cost per lead",
        "chips": ["−75% CPL", "4× leads", "2.6× bookings"],
        "image": "assets/img/work/dailey-bbl.jpg", "image_alt": "Dailey Aesthetics Big Booty Lift provider ad",
        "situation": "For five months the account cycled through offers (facelift, Mommy Tummy, Turkey Neck, Tattoo Rescue) and paid $33 to $76 per lead. About 30 leads a month weren't enough to keep the clinic's calendar busy.",
        "did": ["Repositioned the clinic around a Big Booty Lift offer (EMS muscle toning + RF skin tightening) at a clear $499 price",
                "Launched provider-led creative that put the clinic's own practitioner in front of the offer",
                "Added a Morpheus8 Non-Surgical Jaw Lift as a second offer, then a Morpheus8 Cool facelift",
                "Stopped the cycle of short-lived relaunches and let winning ads run"],
        "result": "On roughly the same monthly budget, leads went from about 31 a month to about 130, at $12 each instead of $48, and booked consults went from under 5 a month to 12.",
        "metrics": [{"label": "Cost per lead", "before": "$47.52", "after": "$12.05", "note": "Apr–Aug vs. Sep–Oct 2026"},
                    {"label": "Leads / month", "before": "31", "after": "130", "note": "≈ 4× on similar spend"},
                    {"label": "Booked consults / month", "before": "4.6", "after": "12", "note": "Cost per booking $316 → $130 (Hub)"}],
        "period": "Meta Ads Manager + Servedia Hub, monthly, Apr–Oct 2026. Nov 2026 was a holiday dip.",
        "shots": [{"src": "assets/img/work/dailey-bbl.jpg", "title": "Provider hook", "caption": "Big Booty Lift: 127 leads at $11 in its first month."},
                  {"src": "assets/img/work/dailey-jaw.jpg", "title": "Winning B&A", "caption": "Non-Surgical Jaw Lift before-and-after."},
                  {"src": "assets/img/work/dailey-firmer.jpg", "title": "Editorial", "caption": "Firmer. Defined. You."}],
    },
    {
        "id": "sf-aesthetics", "feature": True, "series": "sf",
        "client": "SF Aesthetics", "kicker": "Med spa · Illinois · 3 locations",
        "headline": "cost per lead cut in half, leads more than doubled.",
        "hero_stat": "−48% cost per lead",
        "chips": ["−48% CPL", "2.2× leads", "1.9× bookings"],
        "image": "assets/img/work/sf-winner.jpg", "image_alt": "SF Aesthetics Double Chin Rescue winning ad",
        "situation": "From March to September the account averaged $34 per lead, peaking at $60 in June, across a rotating set of offers. With three locations to fill, the clinic was close to cancelling.",
        "did": ["Rebuilt the Double Chin Rescue offer around Morpheus8 at a clear intro price",
                "Split campaigns by location (Shorewood, New Lenox & Bourbonnais) so each clinic's budget went where it booked",
                "Built matching opt-in funnels for Double Chin Rescue and Perfect Pout",
                "Tested before-and-after, progression, and offer-hook creatives; the winner brought leads in under $10"],
        "result": "In October the account produced 249 leads at $17.60 and 53 booked consults at $83 each, its best month of the year, and the clinic renewed.",
        "metrics": [{"label": "Cost per lead", "before": "$34.01", "after": "$17.60", "note": "Mar–Sep avg vs. Oct 2026"},
                    {"label": "Leads / month", "before": "114", "after": "249", "note": "+119% on similar spend"},
                    {"label": "Booked consults / month", "before": "28", "after": "53", "note": "Cost per booking $138 → $83 (Hub)"}],
        "period": "Meta Ads Manager + Servedia Hub, monthly, Jan–Nov 2026. Nov 2026 was a holiday dip.",
        "shots": [{"src": "assets/img/work/sf-winner.jpg", "title": "Winning ad", "caption": "Double Chin Rescue winner: 21 leads at $9.51 each."},
                  {"src": "assets/img/work/sf-progression.jpg", "title": "Progression concept", "caption": "Before, mid-series, and after in one frame."},
                  {"src": "assets/img/work/sf-pout.jpg", "title": "Perfect Pout", "caption": "Second offer for the same clinic."},
                  {"src": "assets/img/work/funnel-sf-dcr.jpg", "title": "Funnel", "caption": "Double Chin Rescue opt-in page I built."}],
    },
    {
        "id": "elle-medi-spa", "feature": True, "series": "elle",
        "client": "Elle Medi Spa", "kicker": "Med spa · Prince Edward Island, Canada",
        "headline": "so many bookings they had to pause the ads.",
        "hero_stat": "Calendar fully booked",
        "chips": ["57 bookings in month one", "$15 per booking", "Calendar full"],
        "image": "assets/img/work/elle-valuestack.jpg", "image_alt": "Elle Medi Spa offer ad",
        "situation": "A new client whose own campaign had been paying $22 to $54 per lead and hadn't produced a steady flow of bookings in a long time.",
        "did": ["Launched a Wrinkle Rescue offer with a clear, simple price",
                "Built the opt-in funnel and booking path so leads could book themselves",
                "Produced the creative set and launched it as a fresh campaign"],
        "result": "The first month brought 171 leads at $4.61 each and 57 booked appointments at $15.15 each. Leads booked themselves straight onto the calendar, which filled up so fast that the clinic paused the campaign because it had no appointment slots left.",
        "metrics": [{"label": "Cost per lead", "before": "$25.39", "after": "$4.61", "note": "Clinic's old campaign Apr–Aug vs. my launch, Nov 2026"},
                    {"label": "Leads / month", "before": "35", "after": "171"},
                    {"label": "Booked appointments / month", "before": "4", "after": "57", "note": "Cost per booking $207 → $15.15 (Hub)"}],
        "period": "Meta Ads Manager + Servedia Hub, monthly, Mar–Nov 2026.",
        "proof": {"src": "assets/img/work/proof-elle-hub.jpg", "caption": "Servedia Hub, Elle Medi Spa, Nov 1–30, 2026: 172 leads, 57 booked appointments, $15.15 cost per booking."},
        "shots": [{"src": "assets/img/work/elle-valuestack.jpg", "title": "Offer ad", "caption": "Value-stack offer creative."},
                  {"src": "assets/img/work/funnel-elle.jpg", "title": "Funnel", "caption": "Opt-in page I built for Elle Medi Spa."}],
    },
    {
        "id": "avu-collective", "feature": False, "series": "avu",
        "client": "AVU Collective", "kicker": "Med spa · Illinois",
        "headline": "from 19 bookings a month to 135.",
        "hero_stat": "7× monthly bookings",
        "chips": ["7× bookings", "4× leads", "CPB −51%"],
        "image": "assets/img/work/avu-winner.jpg", "image_alt": "AVU Collective winning before-and-after ad",
        "situation": "The clinic wanted more booked patients and needed proof that a much bigger budget would still produce affordable leads.",
        "did": ["Built the account around the Clearlift Pro Non-Surgical Facelift at a clear $199 intro price",
                "Ran a 14-ad creative test and scaled the winning minimalist before-and-after",
                "Turned off ads that broke cost-per-lead rules within days to protect a $14K+ monthly budget",
                "Kept the funnel and ads saying the same offer, word for word"],
        "result": "In September and October the account averaged 624 leads a month at $19.83, while scaling to $12K+ a month in spend, and 135 booked consults a month at $91 each, up from about 19 a month at $188. The clinic renewed.",
        "metrics": [{"label": "Booked consults / month", "before": "19", "after": "135", "note": "Cost per booking $188 → $91 (Hub)"},
                    {"label": "Leads / month", "before": "156", "after": "624", "note": "Jan–Aug avg vs. Sep–Oct 2026"},
                    {"label": "Cost per lead", "before": "$21.63", "after": "$19.83", "note": "Lower, at nearly 4× the spend"}],
        "period": "Meta Ads Manager, monthly, Jan–Nov 2026.",
        "shots": [{"src": "assets/img/work/avu-winner.jpg", "title": "Winning ad", "caption": "Minimalist before-and-after: about $30 per lead and ~90% of spend."},
                  {"src": "assets/img/work/avu-3reasons.jpg", "title": "Educational", "caption": "3 Reasons Why concept."},
                  {"src": "assets/img/work/avu-splitface.jpg", "title": "Split face", "caption": "Benefit callouts on a split-face visual."},
                  {"src": "assets/img/work/avu-gradient.jpg", "title": "Winner variation", "caption": "The winning offer in a new layout."}],
    },
    {
        "id": "mon-petit", "feature": False, "series": "monpetit",
        "client": "Mon Petit Salon et Spa Médical", "kicker": "Salon & medical spa",
        "headline": "from $33 leads back down to $17.",
        "hero_stat": "−48% cost per lead",
        "chips": ["−48% CPL", "2× leads", "+71% bookings"],
        "image": "assets/img/work/mp-nsfr.jpg", "image_alt": "Mon Petit Non-Surgical Face Rejuvenation ad",
        "situation": "Over the summer, repeated Double Chin Rescue relaunches stopped working: cost per lead climbed to $29–36 and leads fell to under 50 a month.",
        "did": ["Relaunched Double Chin Rescue with fresh creative and a cleaner structure",
                "Added a Non-Surgical Facelift offer and a $799 Face Rejuvenation (CO2 + Solaria) offer",
                "Built new funnels in the clinic's own look"],
        "result": "September brought 105 leads at $16.98 and 20 booked consults at $89 each, the account's best month since spring, on the same budget.",
        "metrics": [{"label": "Cost per lead", "before": "$32.93", "after": "$16.98", "note": "Jun–Aug avg vs. Sep 2026"},
                    {"label": "Leads / month", "before": "48", "after": "105"},
                    {"label": "Booked consults / month", "before": "11.7", "after": "20", "note": "Cost per booking $136 → $89 (Hub)"}],
        "period": "Meta Ads Manager + Servedia Hub, monthly, Jan–Nov 2026.",
        "shots": [{"src": "assets/img/work/mp-nsfr.jpg", "title": "Face Rejuvenation", "caption": "$799 CO2 + Solaria offer."},
                  {"src": "assets/img/work/mp-concerns.jpg", "title": "Educational", "caption": "4 skin concerns, one treatment."},
                  {"src": "assets/img/work/mp-dcr.jpg", "title": "Outcome hook", "caption": "Double Chin Rescue relaunch."},
                  {"src": "assets/img/work/mp-fat.jpg", "title": "This vs that", "caption": "Stubborn Fat Rescue."}],
    },
    {
        "id": "the-live-well-clinic", "feature": False, "series": "livewell",
        "client": "The Live Well Clinic", "kicker": "Med spa · Arkansas",
        "headline": "from $546 per lead to $16.50.",
        "hero_stat": "−97% cost per lead",
        "chips": ["$16.50 CPL", "320 leads in 3 months"],
        "image": "assets/img/work/lw-sideprofile.jpg", "image_alt": "Live Well Clinic side-profile ad",
        "situation": "In October and November 2025 the account spent $1,637 for just 3 leads.",
        "did": ["Relaunched with a new Non-Surgical Facelift offer and funnel",
                "Tested fresh creative and scaled the winners",
                "Later launched Double Chin Rescue with Morpheus8 at a $499 intro price"],
        "result": "The next three months brought 320 leads at $16.50 each, and the clinic renewed.",
        "metrics": [{"label": "Cost per lead", "before": "$545.80", "after": "$16.50", "note": "Oct–Nov 2025 vs. Dec 2025–Feb 2026"},
                    {"label": "Leads / month", "before": "2", "after": "107"}],
        "period": "Meta Ads Manager, monthly, Oct 2025–Feb 2026.",
        "shots": [{"src": "assets/img/work/lw-sideprofile.jpg", "title": "Winning ad", "caption": "Side profile: 10 leads at $10.82 each."},
                  {"src": "assets/img/work/lw-offerhook.jpg", "title": "Offer hook", "caption": "Before-and-after with the offer up front."},
                  {"src": "assets/img/work/funnel-livewell.jpg", "title": "Funnel", "caption": "Double Chin Rescue opt-in page I built."}],
    },
    {
        "id": "namaste", "feature": False, "series": "namaste",
        "client": "Namaste Day Spa & Medical Spa", "kicker": "Med spa · Kelowna, Canada",
        "headline": "its first real lead flow from Meta ads.",
        "hero_stat": "76 leads in 2 months",
        "chips": ["76 leads", "Higher-ticket offers", "2 funnels"],
        "image": "assets/img/work/nm-outcome.jpg", "image_alt": "Namaste XERF Non-Surgical Facelift winning ad",
        "situation": "Over the previous 16 months the account had spent about $2,000, mostly on boosted posts, for 8 leads in total.",
        "did": ["Launched a $1,500 XERF Non-Surgical Facelift as one session with a free consultation and aftercare",
                "Built a premium funnel for the facelift and a second funnel for a $6,000 laser hair removal package",
                "Tested age-specific before-and-afters (30s, 40s, 50s); two winners came in around CA$16–22 per lead"],
        "result": "In its first two months the account brought in 76 leads for a $1,500 treatment, compared with 8 in the 16 months before.",
        "metrics": [{"label": "Leads", "before": "8", "after": "76", "note": "16 months before vs. my first 2 months"},
                    {"label": "Cost per lead", "before": "CA$255.79", "after": "CA$28.31"},
                    {"label": "Booked consults", "before": "0", "after": "13", "note": "First 2 months (Hub)"}],
        "period": "Meta Ads Manager, monthly, Jun 2025–Nov 2026.",
        "shots": [{"src": "assets/img/work/nm-outcome.jpg", "title": "Winning ad", "caption": "Outcome Hook 40s: 12 leads at CA$15.92."},
                  {"src": "assets/img/work/nm-3reasons.jpg", "title": "Winning ad", "caption": "3 Reasons 50s."},
                  {"src": "assets/img/work/funnel-namaste-xerf.jpg", "title": "Facelift funnel", "caption": "XERF opt-in page I built."},
                  {"src": "assets/img/work/funnel-namaste-lhr.jpg", "title": "Laser funnel", "caption": "Laser hair removal opt-in page I built."}],
    },
]

GALLERY = _json.loads((_pl.Path(__file__).parent / "gallery.json").read_text())

# Funnel formats for the Work page (full-page captures of live funnels, Dec 2026)
FUNNELS = [
    {"format": "Format 1", "name": "The core opt-in", "client": "SF Aesthetics", "offer": "Double Chin Rescue · $499",
     "desc": "My default layout. A photo hero with the offer and price up front, a value bar, the form, then treatment education, how it works, before-and-after sliders, reviews, the provider, and FAQs.",
     "src": "assets/img/funnels/format-1-sf.jpg"},
    {"format": "Format 2", "name": "Higher-ticket offers", "client": "Namaste Day Spa & Medical Spa", "offer": "XERF Non-Surgical Facelift · CA$1,500",
     "desc": "Built to justify a bigger price. Adds a device deep-dive with a see-more video, a stats bar, and a safety check on the form, so leads arrive informed and qualified.",
     "src": "assets/img/funnels/format-2-namaste.jpg"},
    {"format": "Format 4", "name": "Results first", "client": "Mon Petit Salon et Spa Médical", "offer": "Non-Surgical Face Rejuvenation · $799",
     "desc": "Leads with results, not education. A split hero with a real transformation, a clear “what happens next” path, and a centred before-and-after carousel; all the education comes after the form.",
     "src": "assets/img/funnels/format-4-mon-petit.jpg"},
    {"format": "Format 5", "name": "Hybrid split-test", "client": "The Live Well Clinic", "offer": "Double Chin Rescue · $499",
     "desc": "Format 1’s proven hero on top of Format 4’s results-first body. I built it as a split-test variation against the original page to find the higher-converting layout.",
     "src": "assets/img/funnels/format-5-live-well.jpg"},
]

# Reels (compressed copies in assets/video)
REELS = [
    {"group": "Mon Petit — Wrinkle Rescue", "items": [
        ("mp-wrinkle-painpoint", "Pain point"), ("mp-wrinkle-transformation", "Transformation"), ("mp-wrinkle-urgency", "Urgency offer")]},
    {"group": "Integrated Med Spa — Metabolic Reset", "items": [
        ("ims-metabolic-valuestack", "Value stack"), ("ims-metabolic-within", "Provider hook"), ("ims-metabolic-questions", "3 questions")]},
    {"group": "AVU Collective — Non-Surgical Facelift", "items": [
        ("avu-montage", "Montage"), ("avu-pov-lunch", "POV"), ("avu-voiceover-myth", "Myth-buster voiceover")]},
]
