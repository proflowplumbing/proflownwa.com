"""Build the ProFlow site: one shared header, footer and head for every page.

Run from the repo root:  python3 src/build.py
It writes index.html and one folder per page (residential/index.html, ...).
Edit the page text here (or the partials), never the generated HTML.
"""
import math, street
import areamap
import json, os, re, sys, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))

PHONE, TEL = '479.871.5200', 'tel:+14798715200'
EMAIL = 'info@proflownwa.com'
FB = 'https://www.facebook.com/p/ProFlow-Plumbing-Solutions-61552983860910/'
IG = 'https://www.instagram.com/proflow_plumbing_solutions/'
SITE = 'https://proflownwa.com'
part = lambda n: open(os.path.join(ROOT, 'src', 'partials', n)).read().strip()

NAV = [('/service-areas/', 'Service Areas'), ('/about/', 'About'), ('/faq/', 'FAQ'), ('/careers/', 'Careers')]
# Services menu: (overview page, group label, [(link, title, line, icon path)])
_I = lambda d: f'<svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="{d}" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SVC = [('/residential/', 'For Homes', [
          ('/residential/#repairs', 'Repairs & Service', 'Leaks, clogs, water heaters and fixtures', 'M12 3c3.5 4.4 5.5 7.6 5.5 10.2a5.5 5.5 0 0 1-11 0C6.5 10.6 8.5 7.4 12 3z'),
          ('/residential/#remodels', 'Remodels', 'Kitchen and bath, rough-in to final fixture', 'M4 12h16v2a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5zM6 12V6a2 2 0 0 1 4 0M7 19l-1 2M17 19l1 2')]),
       ('/commercial/', 'For Businesses', [
          ('/commercial/#commercial-service', 'Commercial Service', 'Repairs and scheduled service for businesses', 'M4 21V7l8-4 8 4v14M9 21v-5h6v5M8 10h2M14 10h2M8 13h2M14 13h2M2 21h20'),
          ('/commercial/#tenant-finish-out', 'Tenant Finish-Out', 'Plumbing for new retail, office and restaurant spaces', 'M3 4h18v16H3zM3 9h7v11M10 14h11M15 4v5')])]
CHEV = '<svg class="chev" width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PHONE_IC = '<svg width="20" height="20" viewBox="2.5 2.5 19 19" aria-hidden="true"><path d="M6.6 3.5 9 3l1.6 4-2 1.5a11 11 0 0 0 6.9 6.9l1.5-2 4 1.6-.5 2.4a2 2 0 0 1-2 1.6A16.6 16.6 0 0 1 5 5.5a2 2 0 0 1 1.6-2z" fill="currentColor"/></svg>'

BIZ_ID, WEB_ID = SITE + '/#business', SITE + '/#website'
MAIN_TOWNS = ('Bentonville', 'Rogers', 'Springdale', 'Fayetteville', 'Bella Vista', 'Siloam Springs', 'Lowell', 'Centerton',
              'Cave Springs', 'Pea Ridge', 'Tontitown', 'Elm Springs', 'Johnson', 'Farmington', 'Prairie Grove', 'Greenland',
              'West Fork', 'Gentry', 'Gravette', 'Lincoln', 'Elkins', 'Goshen')
BUSINESS = {"@type": "Plumber", "@id": BIZ_ID, "name": "ProFlow Plumbing & Supply", "url": SITE + '/',
            "logo": SITE + "/logo.png", "image": SITE + "/assets/img/hero-home-1200.jpg",
            "telephone": "+1-479-871-5200", "email": EMAIL,
            "address": {"@type": "PostalAddress", "addressLocality": "Springdale", "addressRegion": "AR", "postalCode": "72762", "addressCountry": "US"},
            "areaServed": [{"@type": "AdministrativeArea", "name": n} for n in ("Benton County, Arkansas", "Washington County, Arkansas")]
                          + [{"@type": "City", "name": f"{t}, AR"} for t in MAIN_TOWNS],
            "founder": {"@type": "Person", "name": "Austin Stamps", "jobTitle": "Arkansas Master Plumber"},
            "foundingDate": "2023-10-26",
            "knowsAbout": ["Plumbing repair", "Drain cleaning", "Water heater repair and installation", "Tankless water heaters",
                           "Kitchen and bathroom remodel plumbing", "Commercial plumbing", "Tenant finish-out plumbing", "Backflow", "Gas lines"],
            "sameAs": [FB, IG]}
WEBSITE = {"@type": "WebSite", "@id": WEB_ID, "url": SITE + '/', "name": "ProFlow Plumbing & Supply", "publisher": {"@id": BIZ_ID}}
_strip = lambda h: re.sub(r'<[^>]+>', '', h).replace('&amp;', '&').replace('&#8209;', '-')


def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": _strip(q), "acceptedAnswer": {"@type": "Answer", "text": _strip(a)}} for q, a in items]}


def lean_clip(cid, w, h, rad=16):
    """Clip shape for a w x h photo: the left side leans 13 degrees like the logo, corners stay round."""
    pts = [(h * math.tan(math.radians(13)), 0), (w, 0), (w, h), (0, h)]
    d = ''
    for i, (x, y) in enumerate(pts):
        a, b = (((ax - x) * rad / math.hypot(ax - x, ay - y) + x, (ay - y) * rad / math.hypot(ax - x, ay - y) + y)
                for ax, ay in (pts[i - 1], pts[(i + 1) % 4]))
        d += f'{"L" if d else "M"}{a[0]/w:.4f} {a[1]/h:.4f}Q{x/w:.4f} {y/h:.4f} {b[0]/w:.4f} {b[1]/h:.4f}'
    return f'<clipPath id="{cid}" clipPathUnits="objectBoundingBox"><path d="{d}Z"/></clipPath>'


LEANS = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'
         + lean_clip('lean65', 624, 520) + lean_clip('lean32', 624, 416) + lean_clip('lean43', 596, 447) + '</defs></svg>')


def page(path, title, desc, body, schema=None, robots=None, h1=None):
    cur = lambda href: ' aria-current="page"' if href == path else ''
    nav = ''.join(f'<a href="{h}"{cur(h)}>{t}</a>' for h, t in NAV)
    insvc = path in ('/residential/', '/commercial/')
    item = lambda h, t, d, ic: f'<a class="si" href="{h}"><span class="sic">{_I(ic)}</span><span><b>{t}</b><small>{d}</small></span></a>'
    ddcols = ''.join(f'<div class="ddc"><a class="ddh" href="{o}"{cur(o)}>{g} <span aria-hidden="true">&rarr;</span></a>' + ''.join(item(*x) for x in xs) + '</div>' for o, g, xs in SVC)
    dd = (f'<div class="dd"><button class="ddb" type="button" aria-expanded="false" aria-controls="svcmenu"{" data-current" if insvc else ""}>Services{CHEV}</button>'
          f'<div class="ddp" id="svcmenu"><div class="ddg">{ddcols}</div>'
          f'<div class="ddf"><span>Not sure what you need? Just tell us what\'s going on.</span><a class="textlink" href="/requestservice/">Request Service</a></div></div></div>')
    mcols = ''.join(f'<p class="mh"><a href="{o}"{cur(o)}>{g}</a></p>' + ''.join(item(*x) for x in xs) for o, g, xs in SVC)
    name = _strip(h1 or title.split(' | ')[0])
    graph = [BUSINESS, WEBSITE, {"@type": "WebPage", "@id": SITE + path + '#page', "url": SITE + path, "name": _strip(title),
                                 "description": _strip(desc), "isPartOf": {"@id": WEB_ID}, "about": {"@id": BIZ_ID}}]
    if path != '/' and not robots:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + '/'},
                                                                      {"@type": "ListItem", "position": 2, "name": name, "item": SITE + path}]})
    graph += schema or []
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace('</', '<\\/')
    meta_robots = f'<meta name="robots" content="{robots}">' if robots else f'<link rel="canonical" href="{SITE}{path}">'
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{meta_robots}
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.png" sizes="64x64" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website"><meta property="og:site_name" content="ProFlow Plumbing &amp; Supply"><meta property="og:locale" content="en_US">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}/assets/img/hero-home-1200.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="800"><meta property="og:image:alt" content="A ProFlow plumber walking from the ProFlow van to a customer's front door">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header><div class="hd">
  <a class="brand" href="/" aria-label="ProFlow Plumbing &amp; Supply home"><img src="/mark.png" alt="" width="38" height="38"><span><b>PROFLOW</b><small>PLUMBING &amp; SUPPLY</small></span></a>
  <nav aria-label="Main">{dd}{nav}</nav>
  <a class="phone" href="{TEL}"><span class="pic">{PHONE_IC}</span><span>{PHONE}</span></a>
  <a class="btn" href="/requestservice/">Request Service</a>
  <button class="menu" id="menu" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Menu"><span></span><span></span><span></span></button>
</div>
<nav class="mnav" id="mnav" aria-label="Mobile"><div class="mwrap">
  <p class="mlab">Services</p>{mcols}
  <div class="mlinks">{nav}</div>
  <div class="mcta">{ctas(label='Request Service')}</div>
</div></nav>
</header>
<main id="main">
{body}
</main>
<footer class="band"><div class="wrap">
  <div class="ft">
    <div><div class="lockup foot" role="img" aria-label="ProFlow Plumbing &amp; Supply"><img src="/mark.png" alt=""><b>PROFLOW</b><small>PLUMBING &amp; SUPPLY</small></div><p style="margin-top:14px">Residential, remodel and commercial plumbing in Northwest Arkansas.</p></div>
    <div><p class="fh">Services</p><ul><li><a href="/residential/">Residential repairs</a></li><li><a href="/residential/#remodels">Remodels</a></li><li><a href="/commercial/">Commercial</a></li><li><a href="/commercial/#tenant-finish-out">Tenant finish-out</a></li></ul></div>
    <div><p class="fh">Company</p><ul><li><a href="/about/">About</a></li><li><a href="/service-areas/">Service areas</a></li><li><a href="/careers/">Careers</a></li><li><a href="/faq/">FAQ</a></li></ul></div>
    <div><p class="fh">Contact</p><ul><li><a href="{TEL}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul><div class="social"><a href="{FB}" aria-label="ProFlow on Facebook" rel="noopener" target="_blank"><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M13.5 21v-7.5h2.6l.4-3h-3V8.6c0-.9.3-1.5 1.5-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4v2.2H7.8v3h2.6V21z"/></svg></a><a href="{IG}" aria-label="ProFlow on Instagram" rel="noopener" target="_blank"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="16.8" cy="7.2" r="1.15" fill="currentColor" stroke="none"/></svg></a></div></div>
  </div>
  <div class="legal"><span>© 2026 ProFlow Plumbing &amp; Supply</span><span>Arkansas Master Plumber License MP7136</span></div>
</div></footer>
{LEANS}
<div class="callbar" aria-label="Contact ProFlow"><a class="btn ghost" href="{TEL}" aria-label="Call {PHONE}">{PHONE_IC}<span>{PHONE}</span></a><a class="btn" href="/requestservice/">Request Service</a></div>
<script src="/assets/area.js" defer></script><script src="/assets/site.js" defer></script>
</body>
</html>
'''


def photo(label, cls=''):
    return f'<div class="photo {cls}"><span class="ph">Photo: {label}</span></div>'


ART = {'house': '36 172 738 492', 'market': '1380 172 738 492', 'van': '652 226 588 441'}


def art(kind, label):
    """A close crop of the street drawing, standing in until there's a real photo for this spot."""
    return (f'<div class="photo art"><svg viewBox="{ART[kind]}" preserveAspectRatio="xMidYMid slice" role="img" aria-label="{label}">'
            + '\n'.join(p for p in street.scene(trees=kind != 'van').split('\n') if kind == 'van' or not ('class="truck"' in p or 'class="drift' in p)) + '</svg></div>')


def picture(name, alt, pos='50% 50%', cls='', eager=False, w=2496, h=1664):
    """A real photo in a .photo frame: AVIF/WebP/JPEG at 800-2000px from assets/img/<name>-<w>.<ext>."""
    sizes = '(max-width:860px) 100vw, 640px'
    src = lambda ext: ', '.join(f'/assets/img/{name}-{x}.{ext} {x}w' for x in (800, 1200, 1600, 2000))
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<div class="photo has-img {cls}"><picture>'
            f'<source type="image/avif" srcset="{src("avif")}" sizes="{sizes}">'
            f'<source type="image/webp" srcset="{src("webp")}" sizes="{sizes}">'
            f'<img src="/assets/img/{name}-1200.jpg" srcset="{src("jpg")}" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" style="object-position:{pos}" {load}>'
            '</picture></div>')


def ctas(quote='/requestservice/', label='Request service'):
    return f'<div class="ctas"><a class="btn reqb" href="{quote}">{label}</a><a class="btn ghost callb" href="{TEL}" aria-label="Call {PHONE}">{PHONE_IC}<span><span class="cw">Call </span>{PHONE}</span></a></div>'


def checks(items):
    return '<ul class="checks">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def faq(items, open_first=True):
    return ''.join(f'<details{" open" if (i == 0 and open_first) else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(items))


def faq_band(title, items, sid='faq'):
    return f'''<section class="band areas" id="{sid}"><div class="wrap faqg">
  <div class="faqh"><h2>{title}</h2><p class="mute">Still have a question? Call <a href="{TEL}">{PHONE}</a> or see <a href="/faq/">all FAQs</a>.</p></div>
  <div class="faql">{faq(items)}</div>
</div></section>'''


def cta_band(h, p, quote='/requestservice/', label='Request service'):
    return f'''<section class="band cta"><div class="wrap ctain">
  <div><h2>{h}</h2><p>{p}</p></div>
  {ctas(quote, label)}
</div></section>'''


def steps_html(items):
    return '<div class="steps n">' + ''.join(f'<div class="step" style="--i:{i}"><div class="num">{i+1}</div><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(items)) + '</div>'


def rows(g):
    return '<div class="rows">' + ''.join(f'<a class="row" href="{h}"><span class="sic">{_I(ic)}</span><span><b>{t}</b><small>{d}</small></span></a>' for h, t, d, ic in SVC[g][2]) + '</div>'


TBD = lambda t: t   # unconfirmed wording: tracked privately in the 'Site claims to confirm' doc, not marked on the page
STEPS = [('Request service', f'Call {PHONE} or <a href="/requestservice/">request online</a>. Tell us what\'s going on and where{TBD(", and add a photo if you can")}.'),
         ('Get on the schedule fast', f'We\'ll find a time that works for you, usually within a couple of days.{TBD(" You\'ll get a text when we\'re on the way.")}'),
         ('Approve the price first', f'A clear, competitive quote before any work starts{TBD(", right on your phone")}. Nothing happens until you say yes.'),
         ('Fixed, tested, cleaned up', f'We fix it, test it and clean up.{TBD(" Pay by card before we leave, and the receipt lands in your inbox.")}')]
STREET = ('<svg class="street" viewBox="0 0 2138 736" preserveAspectRatio="xMidYMax slice" role="img" '
          'aria-label="Illustrated Northwest Arkansas street: a house and Main Street Market with the ProFlow van driving between them, and a blue water main under the road">'
          + street.scene() + '</svg>')

REVIEWS = '''<div class="quotes">
    <figure><svg class="qm" width="34" height="26" viewBox="0 0 34 26" aria-hidden="true"><path d="M0 26V15C0 6.5 4.6 1.4 12.6 0l1.6 3.6C9.5 5 7.4 8 7.2 11.6H13V26zm20 0V15c0-8.5 4.6-13.6 12.6-15l1.4 3.6C29.5 5 27.4 8 27.2 11.6H33V26z" fill="currentColor"/></svg><blockquote>Great company. Austin shows up when he says he’ll be there and will fix your problem fast and efficiently. Highly recommend!</blockquote><figcaption><b>Mark B.</b><span>Facebook review, January 2024</span></figcaption></figure>
    <figure><svg class="qm" width="34" height="26" viewBox="0 0 34 26" aria-hidden="true"><path d="M0 26V15C0 6.5 4.6 1.4 12.6 0l1.6 3.6C9.5 5 7.4 8 7.2 11.6H13V26zm20 0V15c0-8.5 4.6-13.6 12.6-15l1.4 3.6C29.5 5 27.4 8 27.2 11.6H33V26z" fill="currentColor"/></svg><blockquote>I was very impressed with Austin from ProFlow Plumbing Solutions. He was extremely easy to ahold of, showed up on time, completed the job and charged a fair price. I will use him in the future!</blockquote><figcaption><b>Stewart O.</b><span>Facebook review, January 2024</span></figcaption></figure>
  </div>'''

ZIPFORM = '''<form class="zip" id="zipf" novalidate>
      <label for="zip">Do we serve your area?</label>
      <div class="ziprow"><input id="zip" name="zip" inputmode="numeric" maxlength="5" placeholder="ZIP code" autocomplete="postal-code" aria-label="ZIP code"><button class="btn" type="submit">Check</button></div>
      <button class="locb" id="locb" type="button"><svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z" fill="currentColor"/></svg>Use my location</button>
      <p class="zipres" id="zipres" role="status" aria-live="polite"></p>
    </form>'''

FAQ_GENERAL = [
    ('How quickly can you come out?', f'Most regular service calls are scheduled within a couple of days. Call {PHONE} and we\'ll give you the first opening.'),
    ('Do you post your prices?', 'Every job is different, so we quote it before we start. Our pricing is competitive, and you\'ll know the cost up front.'),
    ('Which areas do you serve?', f'All of Northwest Arkansas, across Benton and Washington counties. Check your ZIP on our <a href="/service-areas/">service areas</a> page, or call {PHONE}.'),
    ('Are you licensed and insured?', 'Yes. ProFlow is fully insured, and our work is done under Arkansas Master Plumber License MP7136.'),
    ('Do you work on commercial projects?', 'Yes. We do commercial service and installs, and tenant finish-out plumbing for new retail, office and restaurant spaces. See <a href="/commercial/">commercial plumbing</a>.'),
    ('Do you help with remodels?', 'Yes. We handle kitchen and bathroom remodel plumbing, from moving lines for a new layout to installing the final fixtures. See <a href="/residential/#remodels">remodels</a>.'),
    ('Something is leaking right now. What should I do?', f'Turn off the water at your main shut-off valve. It\'s usually near the water heater, in a utility closet or crawl space, or at the meter by the street. Then call {PHONE} and we\'ll find you the soonest opening we have.'),
]

RES_FAQ = [FAQ_GENERAL[0], FAQ_GENERAL[6], FAQ_GENERAL[1], FAQ_GENERAL[5], ('Do you work with my remodel contractor?', 'Yes. We can work straight for you or as the plumber on your contractor\'s crew, and we\'ll fit the rough-in and finish visits to their schedule.'), FAQ_GENERAL[3]]
COM_FAQ = [('Do you work with general contractors?', 'Yes. On a tenant finish-out we\'re the plumber on the GC\'s team, and we plan our rough-in and finish visits around their schedule.'), ('Can you work around our business hours?', 'Tell us when the space is open and we\'ll plan service visits to keep the disruption small.'), FAQ_GENERAL[1], FAQ_GENERAL[3], FAQ_GENERAL[2]]
FAQ_GROUPS = [
    ('scheduling', 'Scheduling and pricing', [FAQ_GENERAL[0], FAQ_GENERAL[6], FAQ_GENERAL[1],
        ('What should I put in my request?', 'Your name, phone number, address and a quick description of what\'s going on. A photo of the problem helps too. You can <a href="/requestservice/">send a request online</a> or call ' + PHONE + '.')]),
    ('services', 'Our services', [FAQ_GENERAL[5], RES_FAQ[4], FAQ_GENERAL[4], COM_FAQ[0], COM_FAQ[1]]),
    ('about', 'About ProFlow', [FAQ_GENERAL[2], FAQ_GENERAL[3],
        ('Are you hiring?', 'We\'re growing and always glad to hear from good plumbers and people who want to learn the trade. See open positions on our <a href="/careers/">careers page</a>.')]),
]
ALL_FAQ = [qa for _, _, items in FAQ_GROUPS for qa in items]

# ---------------------------------------------------------------- home
home = f'''<section class="hero"><div class="wrap hgrid">
  <div>
    <h1>Reliable plumbing, <span class="hl">done right</span>, across Northwest Arkansas.</h1>
    <p class="lede">From quick repairs to full installations, ProFlow keeps the water moving and your property running smoothly.<span class="lt"> Homes, remodels and businesses in Bentonville, Rogers, Springdale, Fayetteville and the rest of NWA.</span></p>
    {ctas()}
    <figure class="hq"><blockquote>“Extremely easy to ahold of, showed up on time, completed the job and charged a fair price.”</blockquote><figcaption>Stewart O., Facebook review</figcaption></figure>
  </div>
  {picture('hero-home', 'A ProFlow plumber with his tool bag walking from the ProFlow van to the front door of a stone and brick home', pos='56% 62%', eager=True)}
</div></section>
<section class="trust"><div class="wrap">
  {part('facts.html')}
</div></section>

<section class="band dark"><div class="wrap">
  <div class="head"><h2>Plumbing for homes and businesses</h2><p class="mute">From a dripping faucet to the rough-in for a new restaurant, one crew handles it. Tell us about the job and we'll give you a straight quote before any work starts.</p></div>
  <div class="svc2">
    <div class="sc">
      <h3>Residential</h3><p class="mute">Repairs, service and remodels for homes across NWA.</p>
      <div class="cols"><div><h4>Repairs and service</h4><ul><li>Leaks, clogs and slow drains</li><li>Water heaters</li><li>Faucets, toilets and fixtures</li></ul></div>
      <div><h4>Remodels</h4><ul><li>Kitchen and bath rough-in</li><li>Shower and tub installs</li><li>Fixture moves and upgrades</li></ul></div></div>
      {rows(0)}
      <a class="more" href="/residential/">Residential plumbing</a>
    </div>
    <div class="sc">
      <h3>Commercial</h3><p class="mute">Service, installs and build-outs for businesses and new spaces.</p>
      <div class="cols"><div><h4>Commercial service</h4><ul><li>Restrooms and break rooms</li><li>Commercial water heaters</li><li>Backflow and gas lines</li></ul></div>
      <div><h4>Tenant finish-out</h4><ul><li>Shell-space build-outs</li><li>Restaurant and salon layouts</li><li>Works to GC schedules</li></ul></div></div>
      {rows(1)}
      <a class="more" href="/commercial/">Commercial plumbing</a>
    </div>
  </div>
</div></section>

<section class="band howto"><div class="wrap">
  <h2 style="max-width:16em">Getting a plumber shouldn't take a week</h2>
  {steps_html(STEPS)}
</div>
{STREET}
</section>

<section class="band"><div class="wrap">
  <div class="head"><h2>What customers are saying</h2><p class="mute">Real reviews from ProFlow's Facebook page. <a class="textlink" href="/about/#reviews">Leave a review</a></p></div>
  {REVIEWS}
</div></section>

<section class="band areas"><div class="wrap agrid">
  <div class="acopy">
    <h2>Serving all of Northwest Arkansas</h2>
    <p class="mute">From Bella Vista to Farmington and out to Siloam Springs, ProFlow covers every town in Benton and Washington counties.</p>
    {ZIPFORM}
  </div>
  <div class="amap" id="amap">
    {areamap.svg()}
  </div>
</div></section>
{cta_band('Need a plumber? We make it easy.', 'Call or send a quick request and we\'ll get you on the schedule, usually within a couple of days.')}
'''

# ---------------------------------------------------------------- residential
residential = f'''<section class="hero phero"><div class="wrap hgrid">
  <div>
    <span class="eyebrow">Residential plumbing</span>
    <h1>Home plumbing repairs and remodels in Northwest Arkansas</h1>
    <p class="lede">Leaks, clogs, water heaters and full kitchen or bath remodels. Most service calls are scheduled within a couple of days, and you get a straight quote before any work starts.</p>
    {ctas('/requestservice/')}
  </div>
  {art('house', 'Illustrated Northwest Arkansas home with the water main running under the street')}
</div></section>

<section class="band"><div class="wrap">
  <div class="split" id="repairs">
    <div><span class="sic big">{_I("M12 3c3.5 4.4 5.5 7.6 5.5 10.2a5.5 5.5 0 0 1-11 0C6.5 10.6 8.5 7.4 12 3z")}</span><h2>Repairs and service</h2><p class="mute">When something's leaking, backing up or running cold, you want someone who picks up the phone and shows up when he says he will. That's what ProFlow's customers say about Austin.</p></div>
    <div class="chk"><p class="chkh">What we handle</p>{checks(['Leaks, clogs and slow drains', 'Water heaters, tank and tankless', 'Faucets, toilets and fixtures', 'Water lines and repipes'])}</div>
  </div>
  <div class="split" id="remodels">
    <div><span class="sic big">{_I("M4 12h16v2a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5zM6 12V6a2 2 0 0 1 4 0M7 19l-1 2M17 19l1 2")}</span><h2>Remodels</h2><p class="mute">Kitchen and bath remodels, from rough-in to the last fixture. We work with you or alongside your contractor, so the plumbing is ready when the cabinets and tile go in.</p></div>
    <div class="chk"><p class="chkh">What we handle</p>{checks(['Rough-in for new layouts', 'Fixture moves and upgrades', 'Shower and tub installs', 'Work alongside your contractor', 'Final fixture installs and testing'])}</div>
  </div>
</div></section>

<section class="band areas"><div class="wrap">
  <figure class="pull"><svg class="qm" width="34" height="26" viewBox="0 0 34 26" aria-hidden="true"><path d="M0 26V15C0 6.5 4.6 1.4 12.6 0l1.6 3.6C9.5 5 7.4 8 7.2 11.6H13V26zm20 0V15c0-8.5 4.6-13.6 12.6-15l1.4 3.6C29.5 5 27.4 8 27.2 11.6H33V26z" fill="currentColor"/></svg><blockquote>Great company. Austin shows up when he says he’ll be there and will fix your problem fast and efficiently. Highly recommend!</blockquote><figcaption><b>Mark B.</b> Facebook review</figcaption></figure>
</div></section>

{faq_band('Home plumbing questions', RES_FAQ)}
{cta_band('Need a plumber at home?', 'Tell us what\'s going on and we\'ll get you on the schedule, usually within a couple of days.', '/requestservice/')}
'''

# ---------------------------------------------------------------- commercial
commercial = f'''<section class="hero phero"><div class="wrap hgrid">
  <div>
    <span class="eyebrow">Commercial plumbing</span>
    <h1>Commercial plumbing and tenant finish-outs in Northwest Arkansas</h1>
    <p class="lede">Service and installs for shops, offices and restaurants, plus the plumbing for new spaces as NWA keeps growing. We work to your schedule and your general contractor's.</p>
    {ctas('/requestservice/', 'Get a quote')}
  </div>
  {art('market', 'Illustrated Main Street shop with the water main running under the street')}
</div></section>

<section class="band"><div class="wrap">
  <div class="split" id="commercial-service">
    <div><span class="sic big">{_I("M4 21V7l8-4 8 4v14M9 21v-5h6v5M8 10h2M14 10h2M8 13h2M14 13h2M2 21h20")}</span><h2>Commercial service</h2><p class="mute">Repairs, installs and scheduled service for businesses that can't afford a restroom out of order. Tell us your hours and we'll plan around them.</p></div>
    <div class="chk"><p class="chkh">What we handle</p>{checks(['Restrooms and break rooms', 'Commercial water heaters', 'Backflow and gas lines', 'Scheduled service and repairs'])}</div>
  </div>
  <div class="split" id="tenant-finish-out">
    <div><span class="sic big">{_I("M3 4h18v16H3zM3 9h7v11M10 14h11M15 4v5")}</span><h2>Tenant finish-out</h2><p class="mute">In-fill plumbing for retail, office and restaurant spaces moving into new buildings. We rough in to your layout, work to the GC's schedule and leave it ready for inspection.</p></div>
    <div class="chk"><p class="chkh">What we handle</p>{checks(['Shell-space build-outs', 'Restaurant and salon layouts', 'Works to GC schedules', 'Inspection-ready rough-ins'])}</div>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <div class="head"><h2>Easy to work with on the business side</h2><p class="mute">Property managers, owners and GCs get a plumber who's as organized on paper as on the job.</p></div>
  <div class="count c4">
    <div><span class="cic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h3"/><path d="M14 16l1.5 1.5L18 15"/></svg></span><b>Quotes your team can approve</b><span>Clear, itemized quotes by email{TBD(' that a manager can approve online')}.</span></div>
    <div><span class="cic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/></svg></span><b>Invoices that fit your books</b><span>{TBD('Invoices emailed straight to whoever pays them, and card or check accepted.')}</span></div>
    <div><span class="cic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7h16v13H4z"/><path d="M9 7V4h6v3M8 12h8M8 16h5"/></svg></span><b>A record of every visit</b><span>{TBD('Job notes and photos kept for each location')}, so the next visit starts where the last one ended.</span></div>
    <div><span class="cic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></span><b>Planned around your hours</b><span>Service visits scheduled when the space is closed or quiet, to keep the disruption small.</span></div>
  </div>
</div></section>
{faq_band('Commercial plumbing questions', COM_FAQ)}
{cta_band('Planning a build&#8209;out or need service?', 'Send us the address and what you need, and we\'ll come back with a straight quote.', '/requestservice/', 'Get a quote')}
'''

# ---------------------------------------------------------------- service areas
areas = f'''<section class="band areas"><div class="wrap agrid">
  <div class="acopy">
    <span class="eyebrow">Service areas</span>
    <h1 style="font-size:clamp(32px,4vw,48px)">Serving all of Northwest Arkansas</h1>
    <p class="mute">From Bella Vista to Farmington and out to Siloam Springs, ProFlow covers every town in Benton and Washington counties, up and down the I-49 corridor. We're based in Springdale, right in the middle of it.</p>
    {ZIPFORM}
  </div>
  <div class="amap" id="amap">
    {areamap.svg()}
  </div>
</div></section>
{cta_band('Need a plumber in Northwest Arkansas?', 'Tell us what\'s going on and where, and we\'ll get you on the schedule.')}
'''

# ---------------------------------------------------------------- about
about = f'''<section class="band abt"><div class="wrap about">
  <div>
    <span class="eyebrow">About ProFlow</span>
    <h1 style="font-size:clamp(32px,4vw,48px)">A local crew that answers the phone</h1>
    <p class="mute" style="margin-top:16px">ProFlow Plumbing &amp; Supply is a Northwest Arkansas plumbing company built for the way this area is growing: new homes, remodels, and a steady stream of shops, offices and restaurants moving into new spaces. We handle the whole range, from service calls in a single bathroom to commercial build-outs.</p>
    <p class="mute">ProFlow opened its doors in October 2023, based in Springdale and led by Arkansas master plumber Austin Stamps. Customers keep saying the same thing: Austin picks up the phone, shows up when he says he will, and charges a fair price.</p>
    <p class="mute">Austin has been a licensed plumber since 2018. He spent more than five years as a journeyman before starting ProFlow, and he now holds an Arkansas master plumber license, the highest level the state issues.</p>
    {ctas()}
  </div>
  {art('van', 'Illustrated ProFlow van on a Northwest Arkansas street')}
</div></section>
<section class="band areas"><div class="wrap">
  <div class="head"><h2>What you can count on</h2><p class="mute">The same standards on every job, from a single faucet to a full build-out.</p></div>
  <div class="count">
    <div><span class="cic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l7 3v5c0 4.5-3 8.3-7 10-4-1.7-7-5.5-7-10V6z"/><path d="M9 12l2 2 4-4"/></svg></span><b>Licensed and insured</b><span>Arkansas Master Plumber License MP7136.</span></div>
    <div><span class="cic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12V5a2 2 0 0 1 2-2h7l9 9-9 9z"/><circle cx="8" cy="8" r="1.4"/></svg></span><b>Straight pricing</b><span>Competitive quotes before we start, with no surprise add-ons.</span></div>
    <div><span class="cic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/><path d="M9 15l2 2 4-4"/></svg></span><b>Quick scheduling</b><span>Regular service usually within a couple of days.</span></div>
    <div><span class="cic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3h6v1M9 10h6M9 14h6M9 18h3"/></svg></span><b>Organized from start to finish</b><span>{TBD('Text updates, quotes and invoices by email, and a record of every job, so the next visit starts where the last one ended.')}</span></div>
    <div><span class="cic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 3.5l1.9 4.9 4.9 1.9-4.9 1.9L11 17.1l-1.9-4.9-4.9-1.9 4.9-1.9z"/><path d="M18.5 15l.8 1.9 1.9.8-1.9.8-.8 1.9-.8-1.9-1.9-.8 1.9-.8z"/></svg></span><b>Clean job sites</b><span>We protect floors, test our work and haul off the mess.</span></div>
    <div><span class="cic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-6-5.3-6-10a6 6 0 0 1 12 0c0 4.7-6 10-6 10z"/><circle cx="12" cy="11" r="2.2"/></svg></span><b>Local to Northwest Arkansas</b><span>Based in Springdale since 2023, serving every town in Benton and Washington counties.</span></div>
  </div>
</div></section>
<section class="band areas" id="reviews"><div class="wrap">
  <div class="head"><h2>What customers are saying</h2><p class="mute">Real reviews from ProFlow's Facebook page.</p></div>
  {REVIEWS}
</div></section>
<section class="band rev"><div class="wrap revin">
  <div><h2>Worked with ProFlow?</h2><p>A quick review helps neighbors find a plumber they can trust, and it means a lot to a young local business.</p></div>
  <a class="btn" href="{FB}" rel="noopener" target="_blank">Leave a review</a>
</div></section>
'''

# ---------------------------------------------------------------- careers
JOBS = [('Journeyman Plumber', 'Lead residential and commercial jobs. Arkansas journeyman license required.'),
        ('Plumbing Apprentice', "Learn the trade on real jobs. We'll help you work toward your license."),
        ('Service Technician', 'Run service calls across NWA. Clean driving record required.')]
careers = f'''<section class="band"><div class="wrap">
  <div class="head"><div><span class="eyebrow">Careers at ProFlow</span><h1 style="font-size:clamp(32px,4vw,48px)">Plumbing jobs in Northwest Arkansas</h1></div><p class="mute">We're growing and looking for people who take pride in clean, code-right work. Experienced or just starting out, we'd like to hear from you.</p></div>
  <h2 class="sr">Open positions</h2>
  <div class="jobs" id="jobs">{''.join(f'<div class="job"><h3>{t}</h3><p>{d}</p><a class="btn ghost" href="#apply" data-role="{t}">Apply</a></div>' for t, d in JOBS)}</div>
</div></section>
<section class="band areas"><div class="wrap cgrid2">
  <div class="why">
    <h2>Apply to join the crew</h2>
    <p class="mute">Pick a role, or choose "Other / not sure" and tell us what you're looking for. A resume helps, but it's optional.</p>
    {checks(['Steady work across Northwest Arkansas', 'Residential and commercial experience', 'Room to grow toward your next license'])}
  </div>
  <form id="apply" name="careers" method="POST" action="/thanks-apply.html" enctype="multipart/form-data" data-netlify="true" netlify-honeypot="company" novalidate class="apply">
    <input type="hidden" name="form-name" value="careers"><p hidden><label>Leave blank<input name="company"></label></p>
    <label>Name<input id="a-name" name="name" autocomplete="name" required></label>
    <label>Phone<input id="a-phone" name="phone" type="tel" autocomplete="tel" required></label>
    <label>Email<input id="a-email" name="email" type="email" autocomplete="email"></label>
    <label>Position<select id="a-role" name="position"><option>Journeyman Plumber</option><option>Plumbing Apprentice</option><option>Service Technician</option><option>Other / not sure</option></select></label>
    <label>Arkansas license<select id="a-lic" name="license"><option>None yet</option><option>Apprentice</option><option>Journeyman</option><option>Master</option></select></label>
    <label>Years in the trade<input id="a-yrs" name="years" inputmode="numeric"></label>
    <label class="full">Resume (optional, PDF or Word)<input id="a-file" name="resume" type="file" accept=".pdf,.doc,.docx"></label>
    <label class="full">Tell us about yourself<textarea id="a-msg" name="message" placeholder="Where you've worked, what kind of jobs you like, when you can start"></textarea></label>
    <p class="err" id="a-err">Please add your name and a phone number.</p>
    <button class="btn full" type="submit">Send application</button>
    <p class="ok" id="a-ok" role="status"></p>
  </form>
</div></section>
'''

# ---------------------------------------------------------------- request a quote
# The form is ProFlow's own Jobber form ("Website request"), so requests land straight in Jobber.
# Edit its questions in Jobber: Settings > Requests and Bookings. Nothing here needs to change when you do.
JOBBER_HUB, JOBBER_FORM = '0f3df890-58d5-4a7b-b2e6-ef80fa97bf99', '5467083'
JOBBER_ID = f'{JOBBER_HUB}-{JOBBER_FORM}'
JOBBER_CDN = 'https://d3ey4dbjkt2f6s.cloudfront.net/assets'
JOBBER_LINK = f'https://clienthub.getjobber.com/hubs/{JOBBER_HUB}/public/requests/{JOBBER_FORM}/new'
quote = f'''<section class="band dark"><div class="wrap cgrid rq">
  <div class="rq-intro">
    <span class="eyebrow" style="color:#4d9bff">Request service or a quote</span>
    <h1 style="font-size:clamp(32px,4vw,48px)">Tell us about the job</h1>
    <p class="mute" style="margin-top:14px">Send a few details and we'll call you back to schedule. For anything urgent, the phone is fastest.</p>
  </div>
  <div class="jform">
    <div class="jslot" id="{JOBBER_ID}"></div>
    <div class="jmiss"><h2>The form didn't load.</h2><p><a class="tl" href="{JOBBER_LINK}">Open the request form here</a>, call <a class="tl" href="{TEL}">{PHONE}</a> or email <a class="tl" href="mailto:{EMAIL}">{EMAIL}</a>.</p></div>
    <noscript><style>.jslot{{display:none}}</style><div class="jno"><h2>Send us your request</h2><p><a class="tl" href="{JOBBER_LINK}">Open the request form</a>, call <a class="tl" href="{TEL}">{PHONE}</a> or email <a class="tl" href="mailto:{EMAIL}">{EMAIL}</a>.</p></div></noscript>
    <link rel="stylesheet" href="{JOBBER_CDN}/external/work_request_embed.css">
    <script defer src="{JOBBER_CDN}/static_link/work_request_embed_snippet.js" clienthub_id="{JOBBER_ID}" form_url="https://clienthub.getjobber.com/client_hubs/{JOBBER_HUB}/public/work_request/embedded_work_request_form?form_id={JOBBER_FORM}"></script>
  </div>
  <div class="rq-more">
    <ol class="next"><li><b>We call you back</b><span>{TBD('Usually the same business day,')} to ask a few questions and set a time.</span></li><li><b>You get the price first</b><span>A clear quote before any work starts{TBD(', which you can approve on your phone')}.</span></li><li><b>We do the work</b><span>Fixed, tested and cleaned up{TBD(', and you pay on the spot by card')}.</span></li></ol>
    <p class="biglab">Prefer to talk? Call</p>
    <a class="big" href="{TEL}">{PHONE}</a>
    <div class="cinfo">
      <div><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></div>
      <div><b>Hours</b>Mon–Fri, 7:30 am–5:00 pm</div>
      <div><b>Service area</b>Bentonville, Rogers, Springdale, Fayetteville and the rest of <a href="/service-areas/">Northwest Arkansas</a></div>
      <div><b>Questions first?</b><a href="/faq/">Read our FAQ</a></div>
    </div>
  </div>
</div></section>
'''

# ---------------------------------------------------------------- FAQ
faqpage = f"""<section class="band phero"><div class="wrap">
  <span class="eyebrow">FAQ</span>
  <h1>Frequently asked questions</h1>
  <p class="lede">Quick answers about scheduling, pricing and the work we do. Don't see your question? Call <a class="tl" href="{TEL}">{PHONE}</a>.</p>
</div></section>
<section class="band"><div class="wrap faqpage">
  <nav class="faqnav" aria-label="FAQ topics">{''.join(f'<a href="#{gid}">{gt}</a>' for gid, gt, _ in FAQ_GROUPS)}</nav>
  <div class="faqgroups">{''.join(f'<div class="fgroup" id="{gid}"><h2>{gt}</h2><div class="faql">{faq(items, open_first=False)}</div></div>' for gid, gt, items in FAQ_GROUPS)}</div>
</div></section>
{cta_band('Ready to get on the schedule?', 'Tell us what\'s going on and we\'ll take it from there, usually within a couple of days.')}"""

# ---------------------------------------------------------------- application thanks + 404 (not in the sitemap, noindex)
thanks_apply = f"""<section class="band"><div class="wrap msg">
  <span class="eyebrow">Application sent</span>
  <h1>Thanks for applying.</h1>
  <p class="lede">Your application is on its way to ProFlow. We read every one, and we'll reach out by phone or email if it's a fit.</p>
  <div class="ctas"><a class="btn" href="/">Back to home</a><a class="btn ghost" href="/about/">About ProFlow</a></div>
</div></section>"""
notfound = f"""<section class="band"><div class="wrap msg">
  <span class="eyebrow">Page not found</span>
  <h1>This page went down the drain.</h1>
  <p class="lede">The link may be old, or the page may have moved. These should get you where you're going:</p>
  <ul class="nflinks"><li><a href="/residential/">Residential plumbing</a></li><li><a href="/commercial/">Commercial plumbing</a></li><li><a href="/service-areas/">Service areas</a></li><li><a href="/requestservice/">Request service</a></li></ul>
  {ctas()}
</div></section>"""

svc_schema = lambda name, stype, desc, path: [{"@type": "Service", "@id": SITE + path + '#service', "name": name, "serviceType": stype, "description": desc,
                                              "url": SITE + path, "areaServed": {"@type": "AdministrativeArea", "name": "Northwest Arkansas"}, "provider": {"@id": BIZ_ID}}]
# (path, file, <title>, meta description, body, extra schema, h1 for the breadcrumb)
PAGES = [
    ('/', 'index.html', 'Plumber in Northwest Arkansas | ProFlow Plumbing &amp; Supply',
     'Licensed master plumber for homes, remodels and businesses in Bentonville, Rogers, Springdale, Fayetteville and all of NWA. Up-front quotes. 479.871.5200', home, None, 'Home'),
    ('/residential/', 'residential/index.html', 'Home Plumbing Repair &amp; Remodels in NWA | ProFlow',
     'Leak and drain repair, water heaters, fixtures and kitchen or bath remodel plumbing across Northwest Arkansas. Up-front quotes. Call 479.871.5200.', residential,
     svc_schema('Residential plumbing and remodels', 'Residential plumbing', 'Home plumbing repairs, drains, water heaters, fixtures and kitchen or bath remodel plumbing in Northwest Arkansas.', '/residential/') + [faq_ld(RES_FAQ)], 'Residential plumbing'),
    ('/commercial/', 'commercial/index.html', 'Commercial Plumbing &amp; Tenant Finish-Out in NWA | ProFlow',
     'Commercial plumbing service, installs and tenant finish-outs for retail, office and restaurant spaces in Northwest Arkansas. Works to GC schedules.', commercial,
     svc_schema('Commercial plumbing and tenant finish-out', 'Commercial plumbing', 'Commercial plumbing service, installs and tenant finish-out plumbing for retail, office and restaurant spaces in Northwest Arkansas.', '/commercial/') + [faq_ld(COM_FAQ)], 'Commercial plumbing'),
    ('/service-areas/', 'service-areas/index.html', 'Plumbing Service Areas in Northwest Arkansas | ProFlow',
     'ProFlow serves every town in Benton and Washington counties, from Bella Vista to Fayetteville and Siloam Springs. Check your ZIP code in seconds.', areas, None, 'Service areas'),
    ('/about/', 'about/index.html', 'About ProFlow Plumbing &amp; Supply | Springdale, AR',
     'Springdale-based plumbing company led by Arkansas master plumber Austin Stamps, serving homes and businesses across Northwest Arkansas since 2023.', about, None, 'About'),
    ('/careers/', 'careers/index.html', 'Plumbing Jobs in Northwest Arkansas | ProFlow',
     'Join the ProFlow crew. Journeyman plumber, apprentice and service technician openings in Northwest Arkansas. Apply online in a few minutes.', careers, None, 'Careers'),
    ('/requestservice/', 'requestservice/index.html', 'Request Plumbing Service or a Quote | ProFlow',
     'Request plumbing service or a quote from ProFlow, or call 479.871.5200. Quick scheduling and up-front pricing across Northwest Arkansas.', quote, None, 'Request service'),
    ('/faq/', 'faq/index.html', 'Plumbing FAQ | ProFlow Plumbing &amp; Supply',
     'Answers about scheduling, pricing, service areas, licensing, remodels and commercial work from ProFlow Plumbing &amp; Supply in Northwest Arkansas.', faqpage, [faq_ld(ALL_FAQ)], 'FAQ'),
]
EXTRA = [('/thanks-apply.html', 'thanks-apply.html', 'Application sent | ProFlow Plumbing &amp; Supply', 'Your application was sent to ProFlow Plumbing &amp; Supply.', thanks_apply),
         ('/404.html', '404.html', 'Page not found | ProFlow Plumbing &amp; Supply', 'This page could not be found.', notfound)]

if __name__ == '__main__':
    for path, out, title, desc, body, schema, h1 in PAGES:
        f = os.path.join(ROOT, out)
        os.makedirs(os.path.dirname(f), exist_ok=True)
        open(f, 'w').write(page(path, title, desc, body, schema, h1=h1))
    for path, out, title, desc, body in EXTRA:
        open(os.path.join(ROOT, out), 'w').write(page(path, title, desc, body, [], robots='noindex'))
    today = datetime.date.today().isoformat()
    urls = ''.join(f'<url><loc>{SITE}{p[0]}</loc><lastmod>{today}</lastmod></url>' for p in PAGES)
    open(os.path.join(ROOT, 'assets', 'area.js'), 'w').write(areamap.js_data())
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    print('built', len(PAGES), 'pages +', len(EXTRA), 'utility pages')
