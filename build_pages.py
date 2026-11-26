#!/usr/bin/env python3
"""Build Marisol's Bakery & Café site (template v2, t_3469abda, 2026-11-26).
Facts ONLY from card-verified sources: GBP place panel (live 2026-11-26), own FB Page
(m.facebook render), order.online store page (hydrated, owner's platform), PA Dept of Ag
inspection writeup via LancasterOnline. Unknown details omitted."""
import json, pathlib, datetime

ORIGIN = "https://marisols-bakery-cafe-demo.up.railway.app"
SITE = "Marisol's Bakery & Café"
SITE_HTML = "Marisol&rsquo;s Bakery &amp; Caf\u00e9"
LLC = "Marisol's Bakery and Cafe LLC"
ADDR1, CITYSTATEZIP = "2903 Pricetown Rd", "Temple, PA 19560"
MAPQ = "2903+Pricetown+Rd,+Temple,+PA+19560"
TEL = "tel:+14847092388"
PHONE = "(484) 709-2388"
EMAIL = "Info.marisolsbakerycafe@gmail.com"
ORDER = "https://order.online/store/marisol%27s-bakery-and-cafe-llc-temple-2787996"
FB = "https://www.facebook.com/marisolscreation/"
IG = "https://www.instagram.com/marisolsbakery_and_cafe/"
LAT, LNG = "40.387871", "-75.887741"
TODAY = "2026-11-26"
ROOT = pathlib.Path(__file__).resolve().parent
PUB = ROOT / "public"

def head(title, desc, path):
    canon = ORIGIN + ("" if path == "/" else path)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<!-- BUILT-{TODAY} -->
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{canon}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{ORIGIN}/og.png">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>"""

MARK = """<svg class="mark" viewBox="0 0 100 100" role="img" aria-label="Marisol's Bakery &amp; Café emblem: a candle above two cake tiers on a plate, in a round badge">
<circle cx="50" cy="50" r="48" fill="#4C1F42" stroke="#D7A94A" stroke-width="4"/>
<path d="M26 68h48" stroke="#D7A94A" stroke-width="4.4" stroke-linecap="round"/>
<rect x="31" y="46" width="38" height="20" rx="5" fill="#FAF1E0"/>
<path d="M37 46v20M50 46v20M63 46v20" stroke="#E5CDB2" stroke-width="2.2"/>
<rect x="37" y="31" width="26" height="14" rx="4" fill="#E58DA1"/>
<path d="M50 10c-4.4 6.4-8.4 9.6-8.4 14.6a8.4 8.4 0 0 0 16.8 0C58.4 19.6 54.4 16.4 50 10Z" fill="#D7A94A"/>
<path d="M50 18c-2 3-3.6 4.6-3.6 6.8a3.6 3.6 0 0 0 7.2 0C53.6 22.6 52 21 50 18Z" fill="#FAF1E0"/>
<rect x="48.4" y="26" width="3.2" height="5.4" fill="#C8462F"/>
</svg>"""

def header():
    return f"""<header class="top"><div class="wrap"><a class="brand" href="/">{MARK}<span class="word">Marisol&rsquo;s<small>Bakery &amp; Caf\u00e9 · Pricetown Rd · Temple, PA</small></span></a><nav class="main" aria-label="Main"><ul><li><a href="/menu">Menu</a></li><li><a href="/custom-cakes-temple-pa">Custom cakes</a></li><li><a href="/catering-temple-pa">Catering</a></li><li><a href="/visit">Visit</a></li><li><a class="btn ghost" href="/contact">Contact</a></li></ul></nav></div></header>"""

STARS = """<svg class="stars" viewBox="0 0 130 24" role="img" aria-label="Rated 4.5 out of 5 on Google, 92 reviews"><defs><linearGradient id="hf"><stop offset="50%" stop-color="currentColor"/><stop offset="50%" stop-color="rgba(215,169,74,.25)"/></linearGradient></defs><g fill="currentColor"><path d="M12 1.5l3.1 6.9 7.4.7-5.6 5 1.6 7.3L12 17.9l-6.5 3.5 1.6-7.3-5.6-5 7.4-.7Z"/><path d="M38 1.5l3.1 6.9 7.4.7-5.6 5 1.6 7.3L38 17.9l-6.5 3.5 1.6-7.3-5.6-5 7.4-.7Z"/><path d="M64 1.5l3.1 6.9 7.4.7-5.6 5 1.6 7.3L64 17.9l-6.5 3.5 1.6-7.3-5.6-5 7.4-.7Z"/><path d="M90 1.5l3.1 6.9 7.4.7-5.6 5 1.6 7.3L90 17.9l-6.5 3.5 1.6-7.3-5.6-5 7.4-.7Z"/><path d="M116 1.5l3.1 6.9 7.4.7-5.6 5 1.6 7.3L116 17.9l-6.5 3.5 1.6-7.3-5.6-5 7.4-.7Z" fill="url(#hf)"/></g></svg>"""

FOOTER = f"""<footer class="site"><div class="wrap"><div class="footgrid">
<div class="footline"><p class="fname">{SITE_HTML}</p>
<address>{ADDR1}<br>{CITYSTATEZIP}<br><a href="{TEL}">{PHONE}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></address>
<p style="margin-top:10px"><a href="{FB}" rel="noopener">Facebook</a> · <a href="{IG}" rel="noopener">Instagram</a> · <a href="{ORDER}" rel="noopener">Order online</a></p></div>
<nav aria-label="Footer"><ul><li><a href="/menu">Menu</a></li><li><a href="/custom-cakes-temple-pa">Custom cakes</a></li><li><a href="/catering-temple-pa">Catering</a></li><li><a href="/visit">Visit</a></li><li><a href="/contact">Contact</a></li><li><a href="/privacy">Privacy</a></li></ul></nav>
</div><p class="copyline">© 2026 {SITE_HTML} · {ADDR1}, {CITYSTATEZIP} · {PHONE}</p></div></footer>"""

def page(title, desc, path, body, ld=None):
    ldtag = ""
    if ld:
        ldtag = "\n<script type=\"application/ld+json\">\n" + json.dumps(ld, ensure_ascii=False, indent=1) + "\n</script>\n"
    return head(title, desc, path) + "\n" + header() + "\n<main id=\"main\">\n\n" + body + "\n</main>\n\n" + FOOTER + ldtag + "</body>\n</html>"

CAKE_ART = """<div class="heroart" aria-hidden="true"><svg viewBox="0 0 420 420">
<path d="M64 312c58-118 132-108 146-64-46 30-112 62-146 64Z" fill="#1F7A4D"/><path d="M76 306c40-64 88-86 120-76" stroke="#3E9C5F" stroke-width="5" fill="none" stroke-linecap="round"/>
<path d="M356 312c-58-118-132-108-146-64 46 30 112 62 146 64Z" fill="#1F7A4D"/><path d="M344 306c-40-64-88-86-120-76" stroke="#3E9C5F" stroke-width="5" fill="none" stroke-linecap="round"/>
<ellipse cx="210" cy="360" rx="162" ry="20" fill="#D7A94A"/><ellipse cx="210" cy="354" rx="150" ry="14" fill="#E7C377"/>
<rect x="103" y="236" width="214" height="112" rx="12" fill="#FDF6E9"/>
<path d="M103 250c0-8 6-14 14-14h26c8 0 14 6 14 14 0 10 8 16 16 16s16-6 16-16c0-8 6-14 14-14h26c8 0 14 6 14 14 0 10 8 16 16 16s16-6 16-16c0-8 6-14 14-14h10v-1h-234v1h10Z" fill="#FFFFFF"/>
<path d="M113 236h184" stroke="#E5CDB2" stroke-width="3"/>
<circle cx="135" cy="300" r="7" fill="#E58DA1"/><circle cx="210" cy="308" r="7" fill="#C8462F"/><circle cx="285" cy="300" r="7" fill="#E58DA1"/>
<rect x="133" y="160" width="154" height="80" rx="10" fill="#F4C9CF"/>
<path d="M133 174c0-8 6-14 14-14h22c8 0 14 6 14 14 0 9 7 15 15 15s15-6 15-15c0-8 6-14 14-14h22c8 0 14 6 14 14 0 9 7 15 15 15 8 0 9-6 9-15" fill="#FDF6E9" stroke="#FDF6E9" stroke-width="2"/>
<rect x="133" y="212" width="154" height="10" fill="#E58DA1" opacity=".8"/>
<rect x="160" y="98" width="100" height="66" rx="9" fill="#FDF6E9"/>
<path d="M160 112c0-8 6-14 14-14h18c8 0 14 6 14 14 0 9 7 15 15 15s15-6 15-15c0-8 6-14 14-14h18c8 0 14 6 14 14" fill="#C8462F"/>
<path d="M199 98h6" stroke="#FDF6E9" stroke-width="3"/>
<rect x="193.4" y="42" width="6" height="54" rx="3" fill="#E58DA1"/><path d="M117 228h6" stroke="#C8462F" stroke-width="3"/><path d="M196.4 30c-5 7-9.5 10.8-9.5 16a9.6 9.6 0 0 0 19.2 0c0-5.2-4.5-9-9.7-16Z" fill="#D7A94A"/><path d="M196.4 40c-2 3-3.7 4.7-3.7 7a3.7 3.7 0 0 0 7.4 0c0-2.3-1.7-4-3.7-7Z" fill="#FFF8ED"/>
<rect x="221.4" y="48" width="6" height="48" rx="3" fill="#1F7A4D"/><path d="M224.4 36c-5 7-9.5 10.8-9.5 16a9.6 9.6 0 0 0 19.2 0c0-5.2-4.5-9-9.7-16Z" fill="#D7A94A"/><path d="M224.4 46c-2 3-3.7 4.7-3.7 7a3.7 3.7 0 0 0 7.4 0c0-2.3-1.7-4-3.7-7Z" fill="#FFF8ED"/>
<g fill="#C8462F"><circle cx="88" cy="176" r="13"/><circle cx="112" cy="164" r="13"/><circle cx="120" cy="186" r="13"/><circle cx="96" cy="200" r="13"/><circle cx="76" cy="192" r="13"/></g><circle cx="100" cy="182" r="7" fill="#D7A94A"/>
<g fill="#E58DA1"><circle cx="332" cy="176" r="13"/><circle cx="308" cy="164" r="13"/><circle cx="300" cy="186" r="13"/><circle cx="324" cy="200" r="13"/><circle cx="344" cy="192" r="13"/></g><circle cx="320" cy="182" r="7" fill="#D7A94A"/>
<circle cx="70" cy="96" r="6" fill="#D7A94A" opacity=".85"/><circle cx="352" cy="88" r="5" fill="#E58DA1" opacity=".85"/><circle cx="120" cy="60" r="4.4" fill="#3E9C5F" opacity=".85"/><circle cx="300" cy="52" r="5" fill="#D7A94A" opacity=".85"/><circle cx="210" cy="26" r="4.4" fill="#E58DA1" opacity=".85"/>
</svg></div>"""

ENTITY = {
    "@type": ["Bakery", "Restaurant"], "@id": ORIGIN + "/#bakery",
    "name": SITE, "legalName": LLC,
    "image": ORIGIN + "/og.png", "url": ORIGIN + "/",
    "telephone": "+14847092388", "email": EMAIL,
    "priceRange": "$10–20", "servesCuisine": "Puerto Rican",
    "address": {"@type": "PostalAddress", "streetAddress": ADDR1, "addressLocality": "Temple",
                "addressRegion": "PA", "postalCode": "19560", "addressCountry": "US"},
    "geo": {"@type": "GeoCoordinates", "latitude": float(LAT), "longitude": float(LNG)},
    "hasMap": "https://www.google.com/maps/search/?api=1&query=ChIJW3kFpsp5xokR9yolD_UdYec",
    "aggregateRating": {"@type": "AggregateRating", "ratingValue": "4.5", "reviewCount": 92},
    "sameAs": [FB, IG, ORDER],
}

def crumbs(*items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": ORIGIN + p}
        for i, (n, p) in enumerate([("Home", "/")] + list(items))]}

# ---------- HOME ----------
FEAT_HOME = [("Bistec (steak)", "$15.00"), ("Pernil (pork)", "$13.00"), ("Camarones (shrimp)", "$15.00"), ("Pollo frito (fried chicken)", "$11.00"),
             ("Cubano", "$11.00"), ("2 eggs, bacon, hashbrown & toast", "$7.50"), ("Tostones (fried plantain)", "$4.00"), ("Omelets", "$7.00")]
home_body = f"""<section class="hero"><div class="wrap"><div class="herotext">
<p class="kick">Pricetown Road · Temple, PA · Puerto Rican bakery &amp; caf\u00e9</p>
<h1>Puerto Rican cakes &amp; plates,<br><em>on Pricetown Road.</em></h1>
<p class="herosub">{SITE_HTML} bakes the custom cakes Temple orders for its celebrations — and cooks the breakfast, pernil, mofongo and tostones people come back for. Order online for pickup or delivery, or eat in.</p>
<p class="hourschip"><span class="dot" aria-hidden="true"></span>Online ordering — <strong>8:30 AM to 4:45 PM</strong>, breakfast till noon</p>
<p class="heract"><a class="btn big" href="/menu">See the menu</a> <a class="btn ghost" href="https://maps.google.com/maps?q={MAPQ}" rel="noopener">Get directions</a> <a class="btn onink" href="{ORDER}" rel="noopener">Order online</a></p>
<p class="ratingline">{STARS}<span>4.5 on Google · 92 reviews</span></p>
</div>{CAKE_ART}</div><div class="frostband" aria-hidden="true"></div></section>

<section class="block"><div class="wrap">
<h2>What {SITE_HTML.split()[0]}&rsquo;s known for</h2>
<p class="lede">The bakery&rsquo;s own Facebook page says it plainly: specializing in custom cakes, pastries, catering and much more for your special day — over a full Puerto Rican kitchen besides.</p>
<div class="grid4">
<div class="mcard"><svg viewBox="0 0 100 100" aria-hidden="true"><rect x="22" y="52" width="56" height="28" rx="6" fill="none" stroke="#C8462F" stroke-width="5"/><rect x="30" y="32" width="40" height="18" rx="5" fill="none" stroke="#1F7A4D" stroke-width="5"/><path d="M50 10c-4 6-8 9-8 13.5a8 8 0 0 0 16 0C58 19 54 16 50 10Z" fill="#D7A94A"/><path d="M18 84h64" stroke="#D7A94A" stroke-width="5" stroke-linecap="round"/></svg><h3>Custom cakes</h3><p>Birthdays, parties, any special day — custom cakes are the shop&rsquo;s stated specialty.</p></div>
<div class="mcard"><svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="44" cy="52" r="26" fill="none" stroke="#C8462F" stroke-width="5"/><path d="M70 42l20-10" stroke="#1F7A4D" stroke-width="5" stroke-linecap="round"/><circle cx="36" cy="48" r="7" fill="#D7A94A"/><circle cx="54" cy="56" r="7" fill="#E58DA1"/><path d="M40 62c2 3 6 3 8 0" stroke="#FDF6E9" stroke-width="3" fill="none"/></svg><h3>Breakfast till 12</h3><p>Two eggs — bacon or sausage — with hashbrown and toast, omelets, bacon-egg-&amp;-cheese sandwiches, served until noon.</p></div>
<div class="mcard"><svg viewBox="0 0 100 100" aria-hidden="true"><path d="M18 46c0 24 14 34 32 34s32-10 32-34Z" fill="none" stroke="#1F7A4D" stroke-width="5"/><path d="M14 46h72" stroke="#C8462F" stroke-width="5" stroke-linecap="round"/><circle cx="38" cy="36" r="8" fill="#D7A94A"/><circle cx="56" cy="30" r="8" fill="#E58DA1"/><circle cx="66" cy="40" r="7" fill="#3E9C5F"/></svg><h3>Pernil, mofongo &amp; plates</h3><p>Pernil, bistec, pollo, camarones — and the pernil mofongo that heads the Google menu highlights.</p></div>
<div class="mcard"><svg viewBox="0 0 100 100" aria-hidden="true"><path d="M22 62a28 28 0 0 1 56 0Z" fill="none" stroke="#C8462F" stroke-width="5" stroke-linejoin="round"/><path d="M22 62a28 28 0 0 1 56 0" stroke="#D7A94A" stroke-width="4" stroke-dasharray="6 7" fill="none" transform="translate(0,-3)"/><path d="M38 50l4-6M50 46v-7M62 50l-4-6" stroke="#1F7A4D" stroke-width="4" stroke-linecap="round"/><path d="M18 70h64" stroke="#E58DA1" stroke-width="5" stroke-linecap="round"/></svg><h3>Pastries &amp; empanadillas</h3><p>An empanadillas section all its own, desserts and pastries — plus tres leches the reviewers keep asking for.</p></div>
</div>
<p class="blockact"><a class="btn" href="/menu">Full menu &amp; prices</a> <a class="btn ghost" href="{TEL}">Call {PHONE}</a></p>
</div></section>

<section class="featband"><div class="wrap">
<h2>Straight off the order page</h2>
<div class="pricelist">
{''.join(f'<p class="pi"><b>{n}</b><s>{p}</s></p>' for n, p in FEAT_HOME)}
</div>
<p class="note">Prices from {SITE_HTML}&rsquo;s own online-ordering menu, November 2026. The order page works in English or Espa\u00f1ol. Today&rsquo;s case and platter options: call {PHONE}.</p>
<p class="blockact"><a class="btn" href="{ORDER}" rel="noopener">Order online · pickup &amp; delivery</a> <a class="btn ghost" href="/custom-cakes-temple-pa">Order a custom cake</a></p>
</div></section>

<section class="story"><div class="wrap"><div class="storygrid"><div class="storytext">
<h2>Open, inspected — and reviewed</h2>
<p>The Pennsylvania Department of Agriculture put {LLC} on its Berks County list with an <strong>Opening</strong> entry after the November 12, 2026 inspections — pass, no violations — and the Google page carries it at 4.5 stars from 92 reviews.</p>
<blockquote>&ldquo;She did an amazing job on my daughter&rsquo;s birthday cake. Everyone loved it and was even afraid to cut it, because it was so beautiful.&rdquo;<span class="who">— a Google reviewer, on a custom cake</span></blockquote>
<blockquote>&ldquo;Good attention, good service, friendliness and excellent food.&rdquo;<span class="who">— Google review</span></blockquote>
<p class="src">Sources: LancasterOnline Berks County restaurant inspections writeup (Nov 25, 2026) · {SITE_HTML}&rsquo;s Facebook page · {SITE_HTML}&rsquo;s Google listing.</p>
</div><div class="storyside">
<div class="chipcard"><p class="big">{STARS}</p><p class="bigt">4.5 out of 5 on Google</p><p class="sm">92 reviews — reviewers call out the service, the desserts and the cakes.</p></div>
<div class="chipcard"><p class="bigt">Combo platters</p><p class="sm">&ldquo;Served with choice of yellow or white rice and beans or salad and freshly prepared choice of meat&rdquo; — the platter for feeding the whole family, from the order page.</p></div>
<div class="chipcard"><p class="bigt">English · Espa\u00f1ol</p><p class="sm">The online order page runs in English or Espa\u00f1ol — pick either and order the same menu.</p></div>
</div></div></div></section>

<section class="block alt"><div class="wrap">
<h2>Find the bakery</h2>
<div class="mapgrid"><div class="mapcell"><iframe src="https://www.google.com/maps?q={MAPQ}&output=embed" title="Map: {SITE}, {ADDR1}, {CITYSTATEZIP}"></iframe></div><div class="infocards">
<div class="infocard"><h3>Address</h3><address>{ADDR1}<br>{CITYSTATEZIP}</address><p><a href="https://maps.google.com/maps?q={MAPQ}" rel="noopener">Open in Google Maps →</a></p></div>
<div class="infocard"><h3>Ordering &amp; breakfast</h3><p>Online ordering runs 8:30 AM to 4:45 PM, with breakfast available until 12 noon. The shop&rsquo;s hours aren&rsquo;t published — call {PHONE} before a trip and they&rsquo;ll tell you what&rsquo;s on.</p></div>
<div class="infocard"><h3>Phone</h3><p><a href="{TEL}">{PHONE}</a> — the number on the bakery&rsquo;s Google and Facebook pages. Cakes and platters: call and talk to a person.</p></div>
<div class="infocard"><h3>Seating</h3><p>Dine-in and outdoor seating, as the shop&rsquo;s Facebook page lists them. Order at the counter or by phone; eat in when the weather is good.</p></div>
</div></div>
</div></section>"""

home_ld = {"@graph": [dict(ENTITY, hasMenu={"@id": ORIGIN + "/menu/#menu"})]}

# ---------- MENU ----------
FEAT_MENU = [("Bistec (Steak)", "$15.00"), ("Camarones (Shrimp)", "$15.00"), ("Pernil (Pork)", "$13.00"), ("Pollo (Chicken)", "$11.00"),
             ("Fried chicken / Pollo Frito", "$11.00"), ("Cubano", "$11.00"), ("Pork", "$10.00"), ("Bacon, Egg & Cheese Sandwich", "$8.00"),
             ("2 Eggs, Bacon, Hashbrown & Toast", "$7.50"), ("Omelets", "$7.00"), ("2 Eggs, Sausage, Hashbrown & Toast", "$7.00"),
             ("Chicken Sandwich", "$6.00"), ("Cheese Fries", "$4.50"), ("Tostones (Fried Plantain)", "$4.00")]
def dl(items):
    return '<ul class="dl">' + ''.join(f'<li><b>{n}</b><em>{p}</em></li>' for n, p in items) + '</ul>'
menu_body = f"""<section class="pageband"><div class="wrap">
<p class="kick">Menu</p>
<h1>Cooked to order, boxed to go</h1>
<p class="bandsub">Prices from {SITE_HTML}&rsquo;s online-ordering menu (November 2026). Breakfast runs till 12 noon; the order page stays open 8:30 AM to 4:45 PM. The case and the specials change — call {PHONE} for today.</p>
<p class="heract"><a class="btn big" href="{ORDER}" rel="noopener">Order online</a> <a class="btn onink" href="{TEL}">Call {PHONE}</a></p>
</div></section>

<section class="block"><div class="wrap">
<div class="menugrid">
<div class="msec"><h3>Featured — from the order page</h3><p class="mnote">The order page&rsquo;s featured picks, at its prices.</p>{dl(FEAT_MENU)}</div>
<div class="msec"><h3>Breakfast · till 12 noon</h3><p class="mnote">&ldquo;Breakfast — Available till 12pm (noon)&rdquo;, listed that way on the order page.</p><p>The two-egg plates ($7.00&ndash;$7.50 with hashbrown &amp; toast), omelets ($7.00) and the bacon-egg-&amp;-cheese sandwich ($8.00) are on the featured list above.</p><p style="margin-top:10px">Ask at the counter about the Puerto Rican breakfast plates the order page carries on top of these.</p></div>
<div class="msec"><h3>Sandwiches — hot</h3><p class="mnote">Sandwiches come toasted with lettuce, tomato, onion, ketchup and mayo, unless specified in description.</p><p>Cubano $11.00 · Chicken sandwich $6.00 · Bacon, egg &amp; cheese $8.00 — more on the order page.</p></div>
<div class="msec"><h3>Sandwiches — cold</h3><p class="mnote">Sandwiches come with lettuce, tomato, onion, ketchup and mayo, unless specified in description.</p><p>The order page keeps its own cold-sandwich section for the milder picks.</p></div>
<div class="msec"><h3>Sides</h3><p class="mnote">Straight from the order page.</p>{dl([("Tostones (Fried Plantain)", "$4.00"), ("Cheese Fries", "$4.50")])}<p style="margin-top:10px">The side list on the order page is longer — ask for the full one when you call.</p></div>
<div class="msec"><h3>Empanadillas</h3><p class="mnote">Their own section on the order page.</p><p>Reviewers search {SITE_HTML}&rsquo;s reviews for &ldquo;empanadillas&rdquo; — they&rsquo;re a reason people come back.</p></div>
<div class="msec"><h3>Combo platters</h3><p class="mnote">Listed as a section on the order page.</p><p>&ldquo;Combo Platters served with choice of yellow or white rice and beans or salad and freshly prepared choice of meat.&rdquo; Bistec $15.00 · Camarones $15.00 · Pernil $13.00 · Pollo $11.00 · Pork $10.00.</p></div>
<div class="msec"><h3>Desserts &amp; pastries · beverages</h3><p class="mnote">Both run as sections on the order page.</p><p>Desserts and pastries out of the bakery case — the Google reviewers keep mentioning <strong>tres leches</strong> by name. Beverages to drink with it.</p><div class="tags"><span class="tag">pernil mofongo — Google menu highlight</span><span class="tag">tripleta sandwich — Google menu highlight</span><span class="tag">tres leches — reviewer favorite</span></div></div>
</div>
<p class="blockact"><a class="btn" href="{ORDER}" rel="noopener">Order online · 8:30 AM&ndash;4:45 PM</a> <a class="btn ghost" href="/custom-cakes-temple-pa">Custom cakes</a> <a class="btn ghost" href="/catering-temple-pa">Catering platters</a></p>
</div></section>"""

menu_ld = {"@graph": [
    {"@type": "Menu", "@id": ORIGIN + "/menu/#menu", "name": SITE + " Menu",
     "url": ORIGIN + "/menu", "inLanguage": ["en", "es"], "isPartOf": {"@id": ORIGIN + "/#bakery"},
     "hasItem": [{"@type": "MenuItem", "name": n, "offers": {"@type": "Offer", "price": p.replace("$", ""), "priceCurrency": "USD"}} for n, p in FEAT_MENU]},
    crumbs(("Menu", "/menu"))]}

# ---------- CUSTOM CAKES ----------
cakes_body = f"""<section class="pageband"><div class="wrap">
<p class="kick">Custom cakes</p>
<h1>The cake is the point</h1>
<p class="bandsub">&ldquo;Specializing in custom cakes, pastries, catering and much more for your special day&rdquo; — that&rsquo;s the bakery&rsquo;s own Facebook intro. Birthdays are where the cake reputation was built.</p>
<p class="heract"><a class="btn big" href="{TEL}">Call {PHONE}</a> <a class="btn onink" href="/contact">Send a note</a></p>
</div></section>

<section class="block"><div class="wrap prose">
<h2>How to get one</h2>
<p>Call {PHONE} — the number on the bakery&rsquo;s Google and Facebook pages — or send the <a href="/contact">contact form</a> with the occasion, the date, the size and what the cake should say or look like. A person answers; that&rsquo;s how custom orders work.</p>
<blockquote>&ldquo;She did an amazing job on my daughter&rsquo;s birthday cake. Everyone loved it and was even afraid to cut it, because it was so beautiful. Thank you so much!&rdquo;<span class="who">— Google review, {SITE_HTML} listing</span></blockquote>
<blockquote>&ldquo;Easy parking, nice clean and cute cafe&hellip; They also do specialty cakes and catering. Cool, right?&rdquo;<span class="who">— Google review</span></blockquote>
<h2>Beyond the birthday cake</h2>
<p>The same kitchen boxes pastries and dessert trays for parties — and when the guest list is bigger than a cake stand, the <a href="/catering-temple-pa">combo platters</a> carry dinner too.</p>
<p class="src">Cakes are made to order — give the shop as much lead time as you can when you call.</p>
</div></section>

<section class="block alt"><div class="wrap">
<h2>While the cake bakes</h2>
<div class="grid4">
<div class="mcard"><svg viewBox="0 0 100 100" aria-hidden="true"><rect x="22" y="52" width="56" height="28" rx="6" fill="none" stroke="#C8462F" stroke-width="5"/><rect x="30" y="32" width="40" height="18" rx="5" fill="none" stroke="#1F7A4D" stroke-width="5"/><path d="M50 10c-4 6-8 9-8 13.5a8 8 0 0 0 16 0C58 19 54 16 50 10Z" fill="#D7A94A"/><path d="M18 84h64" stroke="#D7A94A" stroke-width="5" stroke-linecap="round"/></svg><h3>Tell them the design</h3><p>Colors, characters, the lettering — describe it on the phone or in the form.</p></div>
<div class="mcard"><svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="30" fill="none" stroke="#1F7A4D" stroke-width="5"/><path d="M50 20v30l18 12" stroke="#C8462F" stroke-width="5" stroke-linecap="round" fill="none"/></svg><h3>Give lead time</h3><p>Custom cakes take notice — call earlier rather than the night before.</p></div>
<div class="mcard"><svg viewBox="0 0 100 100" aria-hidden="true"><path d="M30 30h40l-6 44H36Z" fill="none" stroke="#C8462F" stroke-width="5" stroke-linejoin="round"/><path d="M28 24h44" stroke="#D7A94A" stroke-width="5" stroke-linecap="round"/></svg><h3>Add the extras</h3><p>Pastries and dessert trays from the same kitchen round out the table.</p></div>
<div class="mcard"><svg viewBox="0 0 100 100" aria-hidden="true"><path d="M24 60c0-14 12-22 26-22s26 8 26 22" fill="none" stroke="#1F7A4D" stroke-width="5"/><path d="M18 78h64" stroke="#D7A94A" stroke-width="5" stroke-linecap="round"/><path d="M38 60v8M50 58v12M62 60v8" stroke="#E58DA1" stroke-width="4" stroke-linecap="round"/></svg><h3>Pick up fresh</h3><p>Pick up at the bakery on Pricetown Road — the address is on the <a href="/visit">visit page</a>.</p></div>
</div>
</div></section>"""

cakes_ld = {"@graph": [
    {"@type": "Service", "@id": ORIGIN + "/custom-cakes-temple-pa/#service", "name": "Custom cakes",
     "serviceType": "Custom cake orders",
     "description": "Custom cakes for birthdays and special occasions — the stated specialty of Marisol's Bakery & Café in Temple, PA. Orders by phone: (484) 709-2388.",
     "provider": {"@id": ORIGIN + "/#bakery"}, "areaServed": "Temple, Pennsylvania",
     "serviceOutput": "Made-to-order custom cake"},
    crumbs(("Custom cakes", "/custom-cakes-temple-pa"))]}

# ---------- CATERING ----------
catering_body = f"""<section class="pageband"><div class="wrap">
<p class="kick">Catering</p>
<h1>Platters for the whole guest list</h1>
<p class="bandsub">Catering is on the bakery&rsquo;s own list of specialties — and the order page&rsquo;s combo platters are how it feeds a crowd: rice, beans or salad, and the meat you pick.</p>
<p class="heract"><a class="btn big" href="{TEL}">Call {PHONE}</a> <a class="btn onink" href="/contact">Send a note</a></p>
</div></section>

<section class="block"><div class="wrap prose">
<h2>What a platter looks like</h2>
<p>&ldquo;Combo Platters served with choice of yellow or white rice and beans or salad and freshly prepared choice of meat&rdquo; — the order page&rsquo;s own description. The mains people order by the plate: bistec ($15.00), camarones ($15.00), pernil ($13.00), pollo ($11.00), pork ($10.00).</p>
<blockquote>&ldquo;They also do specialty cakes and catering. Cool, right? Thanks and wishing you much success.&rdquo;<span class="who">— Google review, {SITE_HTML} listing</span></blockquote>
<blockquote>&ldquo;super nice Marisol herself let me get a sampler plate with a little of each: steak, pork, meatballs, ribs and yellow rice.&rdquo;<span class="who">— Google review</span></blockquote>
<h2>Book it</h2>
<p>Call {PHONE} with the date and the headcount, or send the <a href="/contact">contact form</a> — the shop answers directly. Pair the platters with a <a href="/custom-cakes-temple-pa">custom cake</a> and the party comes from one kitchen.</p>
<p class="src">Platter pricing for groups isn&rsquo;t published — the shop quotes it on the phone.</p>
</div></section>

<section class="block alt"><div class="wrap">
<h2>From the bakery case too</h2>
<div class="grid4">
<div class="mcard"><svg viewBox="0 0 100 100" aria-hidden="true"><rect x="22" y="52" width="56" height="28" rx="6" fill="none" stroke="#C8462F" stroke-width="5"/><rect x="30" y="32" width="40" height="18" rx="5" fill="none" stroke="#1F7A4D" stroke-width="5"/><path d="M50 10c-4 6-8 9-8 13.5a8 8 0 0 0 16 0C58 19 54 16 50 10Z" fill="#D7A94A"/><path d="M18 84h64" stroke="#D7A94A" stroke-width="5" stroke-linecap="round"/></svg><h3>Dessert table</h3><p>Pastries and desserts travel well — the case specials and the reviewer favorite, tres leches.</p></div>
<div class="mcard"><svg viewBox="0 0 100 100" aria-hidden="true"><path d="M22 62a28 28 0 0 1 56 0Z" fill="none" stroke="#C8462F" stroke-width="5" stroke-linejoin="round"/><path d="M18 70h64" stroke="#E58DA1" stroke-width="5" stroke-linecap="round"/><path d="M38 50l4-6M50 46v-7M62 50l-4-6" stroke="#1F7A4D" stroke-width="4" stroke-linecap="round"/></svg><h3>Empanadillas</h3><p>The order page&rsquo;s empanadillas section makes an easy crowd starter.</p></div>
<div class="mcard"><svg viewBox="0 0 100 100" aria-hidden="true"><path d="M18 46c0 24 14 34 32 34s32-10 32-34Z" fill="none" stroke="#1F7A4D" stroke-width="5"/><path d="M14 46h72" stroke="#C8462F" stroke-width="5" stroke-linecap="round"/><circle cx="38" cy="36" r="8" fill="#D7A94A"/><circle cx="56" cy="30" r="8" fill="#E58DA1"/></svg><h3>Rice &amp; beans</h3><p>Yellow or white rice, beans or salad — every platter comes with them.</p></div>
<div class="mcard"><svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="30" fill="none" stroke="#1F7A4D" stroke-width="5"/><path d="M50 20v30l18 12" stroke="#C8462F" stroke-width="5" stroke-linecap="round" fill="none"/></svg><h3>Give notice</h3><p>Feed the date to the shop early — call {PHONE} or send the <a href="/contact">form</a>.</p></div>
</div>
</div></section>"""

catering_ld = {"@graph": [
    {"@type": "Service", "@id": ORIGIN + "/catering-temple-pa/#service", "name": "Catering & party platters",
     "serviceType": "Catering",
     "description": "Catering and combo platters from Marisol's Bakery & Café in Temple, PA — platters served with yellow or white rice, beans or salad and a choice of freshly prepared meat. Group quotes by phone: (484) 709-2388.",
     "provider": {"@id": ORIGIN + "/#bakery"}, "areaServed": "Temple, Pennsylvania"},
    crumbs(("Catering", "/catering-temple-pa"))]}

# ---------- VISIT ----------
faqs = [
    ("Where is Marisol&rsquo;s Bakery &amp; Caf\u00e9?", f"At {ADDR1}, {CITYSTATEZIP}. Every page on this site has a <em>Get directions</em> link that opens it in Google Maps."),
    ("How do I order online?", f"The shop&rsquo;s own online-ordering page runs pickup and delivery, with online ordering hours 8:30 AM to 4:45 PM. It works in English or Espa\u00f1ol — same menu either way."),
    ("What time does breakfast end?", "Breakfast is listed as available till 12 noon on the order page; online ordering opens at 8:30 AM."),
    ("Is there seating?", "The shop&rsquo;s Facebook page lists dine-in and outdoor seating. Reviewers mention easy parking."),
    ("Can I ask about today&rsquo;s case?", f"Yes — call {PHONE}. The bakery case changes, and hours aren&rsquo;t published, so a call is the surest way to know what&rsquo;s on."),
]
def faq_html():
    out = []
    for q, a in faqs:
        out.append(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>')
    return ''.join(out)
def faq_plain(s):
    import re
    return re.sub(r'&rsquo;', "'", re.sub(r'&amp;', "&", re.sub(r'<[^>]+>', "", re.sub(r'&mdash;', "—", s))))
visit_body = f"""<section class="pageband"><div class="wrap">
<p class="kick">Visit</p>
<h1>{ADDR1.title().replace("Rd", "Rd")}, Temple</h1>
<p class="bandsub">Between Temple and Robeson on the Berks side — the Puerto Rican bakery with 4.5 Google stars and an open order page. Dine-in and outdoor seating; takeout the way you&rsquo;d expect.</p>
<p class="heract"><a class="btn big" href="https://maps.google.com/maps?q={MAPQ}" rel="noopener">Get directions</a> <a class="btn onink" href="{TEL}">Call {PHONE}</a></p>
</div></section>

<section class="block"><div class="wrap">
<div class="mapgrid"><div class="mapcell"><iframe src="https://www.google.com/maps?q={MAPQ}&output=embed" title="Map: {SITE}, {ADDR1}, {CITYSTATEZIP}"></iframe></div><div class="infocards">
<div class="infocard"><h3>Address</h3><address>{ADDR1}<br>{CITYSTATEZIP}<br><a href="https://maps.google.com/maps?q={MAPQ}" rel="noopener">Open in Google Maps →</a></address></div>
<div class="infocard"><h3>Online ordering</h3><p>8:30 AM to 4:45 PM for pickup and delivery — <a href="{ORDER}" rel="noopener">the order page</a> in English or Espa\u00f1ol. Breakfast until 12 noon.</p></div>
<div class="infocard"><h3>Hours &amp; today&rsquo;s case</h3><p>The shop doesn&rsquo;t publish store hours — call {PHONE} and ask. Whatever the case holds, the phone will know.</p></div>
<div class="infocard"><h3>Phone &amp; email</h3><p><a href="{TEL}">{PHONE}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a> — both published by the bakery itself.</p></div>
</div></div>
</div></section>

<section class="block alt"><div class="wrap">
<h2>Questions people ask</h2>
<div style="max-width:760px">{faq_html()}</div>
</div></section>"""

visit_ld = {"@graph": [
    {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": faq_plain(q), "acceptedAnswer": {"@type": "Answer", "text": faq_plain(a)}} for q, a in faqs]},
    crumbs(("Visit", "/visit"))]}

# ---------- CONTACT ----------
contact_body = f"""<section class="pageband"><div class="wrap">
<p class="kick">Contact</p>
<h1>Talk to the bakery</h1>
<p class="bandsub">For cakes, platters and today&rsquo;s case, {PHONE} is the fastest — a person answers. For anything else, the form goes straight to the shop&rsquo;s inbox.</p>
</div></section>

<section class="block"><div class="wrap">
<div class="formgrid">
<form class="contact" method="post" action="/contact">
<label for="cn">Name <span class="req">*</span></label><input id="cn" name="name" maxlength="120" required autocomplete="name">
<label for="cp">Phone</label><input id="cp" name="phone" maxlength="60" autocomplete="tel" placeholder="(484) 555-0123">
<label for="ce">Email</label><input id="ce" name="email" maxlength="120" autocomplete="email" placeholder="you@example.com">
<label for="cm">Message <span class="req">*</span> — the occasion, the date, what you want</label><textarea id="cm" name="message" maxlength="4000" required placeholder="A sheet cake for 30 kids on Saturday the 6th..."></textarea>
<button class="btn big" type="submit">Send to the shop</button>
</form>
<div class="sidecards">
<div class="infocard"><h3>Call — fastest</h3><p><a href="{TEL}">{PHONE}</a> — the number on the bakery&rsquo;s Google and Facebook pages.</p></div>
<div class="infocard"><h3>Email</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a> — the address the bakery publishes on its Facebook page.</p></div>
<div class="infocard"><h3>Order online</h3><p><a href="{ORDER}" rel="noopener">The shop&rsquo;s order page</a> runs 8:30 AM to 4:45 PM for pickup and delivery, in English or Espa\u00f1ol.</p></div>
<div class="infocard"><h3>Follow along</h3><p><a href="{FB}" rel="noopener">Facebook</a> · <a href="{IG}" rel="noopener">Instagram</a> — the bakery&rsquo;s own pages.</p></div>
</div></div>
</div></section>"""

contact_ld = {"@graph": [crumbs(("Contact", "/contact"))]}  # noqa: C401

# ---------- PRIVACY / THANKS / 404 ----------
privacy_body = f"""<section class="pageband"><div class="wrap">
<p class="kick">Privacy</p>
<h1>What this site knows about you</h1>
<p class="bandsub">Short version: nothing tracks you here. The only information this site collects is what you type into the contact form.</p>
<p class="heract"><a class="btn" href="/contact">Contact the shop</a></p>
</div></section>

<section class="block"><div class="wrap prose">
<h2>Contact form</h2>
<p>The form on the contact page collects the name, phone, email and message you enter. The note is delivered to {SITE_HTML}&rsquo;s own email inbox so the shop can answer. Nothing is sold, shared or added to a marketing list.</p>
<h2>Cookies &amp; tracking</h2>
<p>This site sets no cookies and runs no analytics or advertising scripts. There is no visitor counter and no third-party tracker.</p>
<h2>Google Maps</h2>
<p>The visit and home pages show a Google Maps embed. When those pages load, Google receives standard request data (IP address, browser information) as part of delivering the map. See Google&rsquo;s own privacy policy for details on that request.</p>
<h2>Hosting</h2>
<p>Pages are served from a standard hosting provider, which logs ordinary web requests (page, time, approximate location) for reliability.</p>
<h2>Questions</h2><p>Ask the shop directly — same form, or <a href="{TEL}">{PHONE}</a>.</p>
</div></section>"""

thanks_body = f"""<section class="pageband"><div class="wrap">
<p class="kick">Sent</p>
<h1>Note on its way</h1>
<p class="bandsub">Your message went straight to the shop&rsquo;s inbox. The sooner you call {PHONE}, the sooner you get an answer — but the reply will come.</p>
<p class="heract"><a class="btn" href="/menu">While you wait: the menu</a> <a class="btn ghost" href="/">Back to the front page</a></p>
</div></section>"""

nf_body = f"""<section class="pageband"><div class="wrap">
<p class="kick">404</p>
<h1>That page&rsquo;s gone</h1>
<p class="bandsub">This page isn&rsquo;t here — but the menu, the cake page and the order link all still are. The last pan of pastries, on the other hand, really might be gone.</p>
<p class="heract"><a class="btn" href="/">Front page</a> <a class="btn ghost" href="/menu">See the menu</a></p>
</div></section>"""

pages = [
    ("index.html", f"Marisol&rsquo;s Bakery &amp; Caf\u00e9 — Puerto Rican Bakery &amp; Caf\u00e9, Temple PA",
     f"Custom cakes, pastries and Puerto Rican plates on Pricetown Rd, Temple PA — breakfast till noon, pernil, mofongo, empanadillas. Online ordering 8:30 AM to 4:45 PM, dine-in and outdoor seating. {PHONE}.",
     "/", home_body, home_ld),
    ("menu.html", f"Menu — Marisol&rsquo;s Bakery &amp; Caf\u00e9, Temple PA",
     "Breakfast till noon, bistec, pernil, camarones, tostones, empanadillas, combo platters, desserts and pastries — with online-order prices. Pickup and delivery 8:30 AM to 4:45 PM.",
     "/menu", menu_body, menu_ld),
    ("custom-cakes-temple-pa.html", "Custom Cakes — Marisol&rsquo;s Bakery &amp; Caf\u00e9, Temple PA",
     f"Custom cakes for birthdays and special days — the stated specialty of Marisol&rsquo;s Bakery &amp; Caf\u00e9 on Pricetown Rd, Temple, PA. Call {PHONE} to order.",
     "/custom-cakes-temple-pa", cakes_body, cakes_ld),
    ("catering-temple-pa.html", "Catering &amp; Party Platters — Marisol&rsquo;s Bakery &amp; Caf\u00e9, Temple PA",
     f"Catering and combo platters from Marisol&rsquo;s Bakery &amp; Caf\u00e9, Temple PA — rice, beans or salad and your choice of freshly prepared meat. Quotes: {PHONE}.",
     "/catering-temple-pa", catering_body, catering_ld),
    ("visit.html", "Visit &amp; Directions — Marisol&rsquo;s Bakery &amp; Caf\u00e9, Temple PA",
     f"Find Marisol&rsquo;s Bakery &amp; Caf\u00e9 at {ADDR1}, {CITYSTATEZIP} — dine-in and outdoor seating, online ordering 8:30 AM to 4:45 PM, {PHONE}.",
     "/visit", visit_body, visit_ld),
    ("contact.html", "Contact — Marisol&rsquo;s Bakery &amp; Caf\u00e9, Temple PA",
     f"Contact Marisol&rsquo;s Bakery &amp; Caf\u00e9, {ADDR1}, {CITYSTATEZIP} — call {PHONE} or send a note to the shop.",
     "/contact", contact_body, contact_ld),
    ("privacy.html", "Privacy Policy — Marisol&rsquo;s Bakery &amp; Caf\u00e9, Temple PA",
     f"Privacy at Marisol&rsquo;s Bakery &amp; Caf\u00e9&rsquo;s site: no cookies, no trackers — only what you send through the contact form.",
     "/privacy", privacy_body,
     {"@graph": [{"@type": "WebPage", "@id": ORIGIN + "/privacy",
                 "name": "Privacy — Marisol\u2019s Bakery & Caf\u00e9", "url": ORIGIN + "/privacy"},
                crumbs(("Privacy", "/privacy"))]}),
    ("thanks.html", f"Message sent — Marisol&rsquo;s Bakery &amp; Caf\u00e9",
     "Your note reached the shop. For anything urgent, call the bakery directly.",
     "/thanks", thanks_body, None),
    ("404.html", f"Page not found — Marisol&rsquo;s Bakery &amp; Caf\u00e9",
     "This page isn&rsquo;t on the Marisol&rsquo;s Bakery &amp; Caf\u00e9 site — the menu, custom-cake, catering and contact pages are all still here.",
     "/404", nf_body, None),
]
for fname, title, desc, path, body, ld in pages:
    (PUB / fname).write_text(page(title, desc, path, body, ld), encoding="utf-8")
    print("wrote", fname, len(body))

(PUB / "robots.txt").write_text(f"""User-agent: *
Disallow: /thanks
Disallow: /404

Sitemap: {ORIGIN}/sitemap.xml
""", encoding="utf-8")
urls = ["/", "/menu", "/custom-cakes-temple-pa", "/catering-temple-pa", "/visit", "/contact", "/privacy"]
(PUB / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'<url><loc>{ORIGIN + u if u != "/" else ORIGIN + "/"}</loc><lastmod>{TODAY}</lastmod></url>\n' for u in urls) +
    "</urlset>\n", encoding="utf-8")
print("wrote robots.txt + sitemap.xml")
