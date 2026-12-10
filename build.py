#!/usr/bin/env python3
"""Builds the site: wraps each src/pages/*.html in src/layout.html and writes it to the repo root.

Each page starts with a JSON line inside an HTML comment, e.g.
<!--{"title": "About · Ellen Calaor", "description": "...", "page": "about"}-->
Pages can include {{name}} for any src/parts/name.html, plus the generated
blocks below ({{featured}}, {{rail}}, {{timeline}}, {{cases}}).
Edit content in data.py. Run: python3 build.py
"""
import html, json, pathlib, re
from data import SITE, EXPERIENCE, CASES, FUNNELS, ROLE, CLINIC, SERIES, GALLERY, REELS

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "src"
e = html.escape


def rail():
    out = []
    for j in EXPERIENCE:
        out.append(f'<li class="rail__item reveal"><span class="rail__date">{e(j["dates"])}</span>'
                   f'<h3>{e(j["role"])}</h3><p class="rail__org">{e(j["org"])}</p></li>')
    return "\n".join(out)


def timeline():
    out = []
    for i, j in enumerate(EXPERIENCE):
        items = "".join(f"<li>{e(x)}</li>" for x in j["did"])
        out.append(f'''<details class="job reveal"{" open" if i == 0 else ""}>
  <summary><span class="job__date">{e(j["dates"])}</span><span class="job__role">{e(j["role"])}<small>{e(j["org"])}</small></span><span class="svc__icon" aria-hidden="true"></span></summary>
  <div class="job__body"><p>{e(j["summary"])}</p><ul class="dashes">{items}</ul></div>
</details>''')
    return "\n".join(out)


def metric_html(m):
    return (f'<div class="metric"><span class="metric__k">{e(m["label"])}</span>'
            f'<span class="metric__v"><s>{e(m["before"])}</s><b>{e(m["after"])}</b></span>'
            f'<span class="metric__note">{e(m.get("note", ""))}</span></div>')


def featured():
    cards = []
    for c in CASES:
        if not c.get("feature"):
            continue
        cards.append(f'''<a class="feat reveal" href="work.html#{c["id"]}">
  <div class="feat__img"><img src="{c["image"]}" alt="{e(c["image_alt"])}" loading="lazy"></div>
  <div class="feat__body">
    <p class="feat__meta">{e(c["kicker"])}</p>
    <h3>{e(c["client"])}</h3>
    <p>{e(c["headline"])}</p>
    <span class="feat__stat">{e(c["hero_stat"])}</span>
  </div>
</a>''')
    return f'<div class="feat-grid">{"".join(cards)}</div>'


MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def chart(key):
    pts = [p for p in SERIES.get(key, []) if p["cpl"]]
    if len(pts) < 2:
        return ""
    cur = "CA$" if key == "namaste" else "$"
    W, H, pad, top = 640, 220, 34, 26
    mx = max(p["cpl"] for p in pts) * 1.15
    bw = (W - pad * 2) / len(pts)
    bars = []
    for i, p in enumerate(pts):
        h = (H - top - 40) * p["cpl"] / mx
        x = pad + i * bw + bw * 0.18
        y = H - 40 - h
        cls = "bar bar--mine" if p["mine"] else "bar"
        mo = MONTHS[int(p["m"][5:7]) - 1] + ("" if p["m"][2:4] == "26" else " '" + p["m"][2:4])
        val = f'{cur}{p["cpl"]:.0f}'
        bars.append(f'<g class="{cls}"><title>{mo}: {val} per lead · {p["leads"]} leads · {cur}{p["spend"]:,} spend</title>'
                    f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw*0.64:.1f}" height="{h:.1f}" rx="5"/>'
                    f'<text class="bar__v" x="{x + bw*0.32:.1f}" y="{y - 7:.1f}">{val}</text>'
                    f'<text class="bar__m" x="{x + bw*0.32:.1f}" y="{H - 18}">{mo}</text></g>')
    return (f'<figure class="chart"><figcaption><span>Cost per lead by month</span>'
            f'<span class="chart__key"><i class="k k--other"></i>Before me <i class="k k--mine"></i>My months</span></figcaption>'
            f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Monthly cost per lead">{"".join(bars)}</svg></figure>')


def case_card(n, c, body_html, dark=False):
    chips = "".join(f"<li>{e(x)}</li>" for x in c.get("chips", []))
    dk = " cs--dark" if dark else ""
    return f'''<article class="cs{dk} reveal" id="{c["id"]}">
  <div class="cs__head">
    <div class="cs__thumb"><img src="{c["image"]}" alt="{e(c["image_alt"])}" loading="lazy"></div>
    <div class="cs__intro">
      <p class="cs__kicker">Case study {n:02d} · {e(c["kicker"])}</p>
      <h3 class="cs__title">{e(c["client"])}: <em>{e(c["headline"])}</em></h3>
      <ul class="cs__chips">{chips}</ul>
      <button class="cs__toggle" aria-expanded="false" aria-controls="{c["id"]}-body"><span class="cs__open">See full case study</span><span class="cs__close">Hide case study</span><i aria-hidden="true"></i></button>
    </div>
  </div>
  <div class="cs__body" id="{c["id"]}-body" hidden><div class="cs__inner">{body_html}</div></div>
</article>'''


def proof_html(p):
    if not p:
        return ""
    return (f'<button class="hubproof" data-full="{p["src"]}" data-caption="{e(p["caption"])}">'
            f'<span class="hubproof__k">Booking proof · Servedia Hub</span><img src="{p["src"]}" alt="{e(p["caption"])}" loading="lazy">'
            f'<span class="hubproof__c">{e(p["caption"])}</span></button>')


def turn_body(c):
    metrics = "".join(metric_html(m) for m in c["metrics"])
    did = "".join(f"<li>{e(x)}</li>" for x in c["did"])
    shots = "".join(
        f'<button class="shot" data-full="{s["src"]}" data-caption="{e(s["caption"])}">'
        f'<img src="{s["src"]}" alt="{e(s["caption"])}" loading="lazy"><span class="shot__cap"><b>{e(s["title"])}</b>{e(s["caption"])}</span></button>'
        for s in c["shots"])
    return f'''<div class="turn__grid">
    <div class="turn__story">
      <h4>The situation</h4><p>{e(c["situation"])}</p>
      <h4>What I did</h4><ul class="dashes">{did}</ul>
      <h4>The result</h4><p>{e(c["result"])}</p>
      {chart(c.get("series", ""))}
      {proof_html(c.get("proof"))}
    </div>
    <div class="turn__metrics">{metrics}<p class="turn__period">{e(c["period"])}</p>
      <div class="role"><p class="role__k">My role</p><ul>{"".join(f"<li>{e(r)}</li>" for r in ROLE)}</ul><p class="role__note">{e(CLINIC)}</p></div>
    </div>
  </div>
  <div class="turn__shots">{shots}</div>'''


GROWTH = {"id": "growth-system", "image": "assets/img/proof-meta-ads.jpg", "image_alt": "Meta Ads results for the med spa growth system",
          "kicker": "Med spa growth system", "client": "Busy med spa owner",
          "headline": "better leads, more bookings, and a full calendar.",
          "chips": ["Fully booked in month one", "Landing-page strategy", "$50 no-show policy"]}


def cases():
    out = [case_card(1, GROWTH, (SRC / "parts" / "growth_body.html").read_text(), dark=True)]
    for n, c in enumerate(CASES, 2):
        out.append(case_card(n, c, turn_body(c)))
    return "\n".join(out)


def gallery():
    angles = []
    for g in GALLERY:
        if g["angle"] not in angles:
            angles.append(g["angle"])
    btns = '<button class="gf is-on" data-f="all">All <span>' + str(len(GALLERY)) + '</span></button>' + "".join(
        f'<button class="gf" data-f="{e(a)}">{e(a)} <span>{sum(1 for g in GALLERY if g["angle"] == a)}</span></button>' for a in angles)
    tiles = "".join(
        f'<button class="gt" data-angle="{e(g["angle"])}" data-full="{g["src"]}" data-caption="{e(g["angle"])} · {e(g["treatment"])}">'
        f'<img src="{g["src"]}" alt="{e(g["angle"])} ad, {e(g["treatment"])}" loading="lazy"><span>{e(g["angle"])}</span></button>'
        for g in GALLERY)
    return (f'<div class="gfilters" role="toolbar" aria-label="Filter creatives by angle">{btns}</div><div class="ggrid" id="ggrid">{tiles}</div>'
            '<div class="more"><button class="more__btn" data-more="gallery" aria-controls="ggrid"></button></div>')


def funnels():
    out = []
    for f in FUNNELS:
        out.append(f'''<article class="fmt reveal">
  <button class="fmt__frame" data-full="{f["src"]}" data-caption="{e(f["format"])} · {e(f["client"])} · {e(f["offer"])}" data-tall="1" aria-label="View the full {e(f["format"])} page">
    <span class="fmt__bar"><i></i><i></i><i></i></span>
    <span class="fmt__view"><img src="{f["src"]}" alt="Full page of {e(f["client"])} {e(f["offer"])} funnel, {e(f["format"])}" loading="lazy"></span>
    <span class="fmt__hint" aria-hidden="true"></span>
  </button>
  <div class="fmt__text">
    <p class="fmt__k">{e(f["format"])}</p>
    <h3>{e(f["name"])}</h3>
    <p>{e(f["desc"])}</p>
    <p class="fmt__ex"><b>Live example:</b> {e(f["client"])}, {e(f["offer"])}</p>
  </div>
</article>''')
    return f'<div class="fmt-list">{"".join(out)}</div>'


def reels():
    groups = []
    for g in REELS:
        items = "".join(
            f'<figure class="reel"><div class="reel__phone"><video src="assets/video/{k}.mp4" poster="assets/video/{k}.jpg" preload="none" playsinline muted loop></video>'
            f'<button class="reel__play" aria-label="Play {e(label)} video with sound"><span></span></button></div><figcaption>{e(label)}</figcaption></figure>'
            for k, label in g["items"])
        groups.append(f'<div class="reel-group reveal"><h4>{e(g["group"])}</h4><div class="reel-row">{items}</div></div>')
    return ('<div class="reel-groups" id="reel-groups">' + "".join(groups) + '</div>'
            '<div class="more"><button class="more__btn" data-more="reels" aria-controls="reel-groups"></button></div>')


def calendar():
    api = SITE.get("booking_api", "").strip()
    widget = f'''<div class="bk" data-api="{e(api)}" data-len="30">
  <aside class="bk__side">
    <p class="bk__k">discovery call</p>
    <h3>Free <em>discovery call</em></h3>
    <ul class="bk__meta">
      <li><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>30 minutes</li>
      <li><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="6" width="13" height="12" rx="2"/><path d="m16 10 5-3v10l-5-3"/></svg>Google Meet</li>
      <li><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><ellipse cx="12" cy="12" rx="4" ry="9"/><path d="M3 12h18"/></svg><span class="bk__tz">Your time zone</span></li>
    </ul>
    <p class="bk__note">A short call to see if I can support your business. Times show in your own time zone.</p>
    <p class="bk__chosen" hidden></p>
  </aside>
  <div class="bk__main" aria-live="polite">
    <div class="bk__step bk__pick">
      <div class="bk__cal">
        <div class="bk__mhead"><button type="button" class="bk__nav" data-dir="-1" aria-label="Previous month">←</button><span class="bk__month"></span><button type="button" class="bk__nav" data-dir="1" aria-label="Next month">→</button></div>
        <div class="bk__dow" aria-hidden="true"><span>Mo</span><span>Tu</span><span>We</span><span>Th</span><span>Fr</span><span>Sa</span><span>Su</span></div>
        <div class="bk__days" role="grid"></div>
      </div>
      <div class="bk__slots">
        <p class="bk__day">Pick a day</p>
        <div class="bk__times"><p class="bk__msg">Loading times…</p></div>
      </div>
    </div>
    <form class="bk__step bk__form" hidden novalidate>
      <button type="button" class="bk__back">← Change time</button>
      <p class="bk__when"></p>
      <div class="bk__fields">
        <label>Name<input name="name" autocomplete="name" required></label>
        <label>Email<input name="email" type="email" autocomplete="email" required></label>
        <label class="bk__wide">Business name or website<input name="business" autocomplete="organization"></label>
        <label class="bk__wide">What do you need help with?<textarea name="notes" rows="3"></textarea></label>
        <label class="bk__hp" aria-hidden="true">Leave empty<input name="website" tabindex="-1" autocomplete="off"></label>
      </div>
      <p class="bk__err" role="alert" hidden></p>
      <button type="submit" class="btn btn--ink btn--lg bk__submit">Confirm booking</button>
    </form>
    <div class="bk__step bk__done" hidden>
      <span class="bk__tick" aria-hidden="true">✓</span>
      <h3>You’re <em>booked.</em></h3>
      <p class="bk__done-when"></p>
      <p class="bk__done-note"></p>
    </div>
  </div>
</div>'''
    fallback = ('<div class="cal__empty bk-fallback" hidden><p>My booking calendar is being set up. In the meantime, message me and I’ll send you a time.</p>'
                f'<div class="contact__actions"><a class="btn btn--ink" href="{SITE["mailto"]}">Email me</a>'
                f'<a class="btn btn--ghost" href="{SITE["whatsapp"]}" target="_blank" rel="noopener">WhatsApp</a></div></div>')
    return widget + fallback


GENERATED = {"calendar": calendar, "reels": reels, "gallery": gallery, "funnels": funnels, "featured": featured, "rail": rail, "timeline": timeline, "cases": cases}

import time
ASSET_V = str(int(time.time()))
layout = (SRC / "layout.html").read_text().replace("assets/css/style.css", "assets/css/style.css?v=" + ASSET_V).replace("assets/js/main.js", "assets/js/main.js?v=" + ASSET_V).replace("assets/js/booking.js", "assets/js/booking.js?v=" + ASSET_V)
parts = {p.stem: p.read_text() for p in (SRC / "parts").glob("*.html")}

for page in sorted((SRC / "pages").glob("*.html")):
    raw = page.read_text()
    m = re.match(r"\s*<!--(\{.*?\})-->\s*", raw, re.S)
    meta = json.loads(m.group(1))
    out = layout.replace("{{content}}", raw[m.end():])
    out = out.replace("{{pageurl}}", "" if page.name == "index.html" else page.name)
    for k, v in parts.items():
        out = out.replace("{{" + k + "}}", v)
    for k, fn in GENERATED.items():
        if "{{" + k + "}}" in out:
            out = out.replace("{{" + k + "}}", fn())
    for k, v in {**SITE, **meta}.items():
        out = out.replace("{{" + k + "}}", v)
    left = re.findall(r"\{\{\w+\}\}", out)
    assert not left, f"{page.name}: unfilled {left}"
    (ROOT / page.name).write_text(out)
    print("built", page.name)
