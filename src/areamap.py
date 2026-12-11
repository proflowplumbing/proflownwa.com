"""Service-area map: Benton + Washington counties, I-49 drawn as the ProFlow water line,
every served town as a dot. Outlines come from src/areamap.json (make_areamap_data.py)."""
import json, math, os

D = json.load(open(os.path.join(os.path.dirname(__file__), 'areamap.json')))
LON0, LAT0, K = D['proj']
KX = K * math.cos(math.radians(36.12))
P = lambda lat, lon: ((lon - LON0) * KX, (LAT0 - lat) * K)

# name, lat, lon, county, tier (2 = always labelled, 1 = labelled on wide screens, 0 = on hover/ZIP), label side
TOWNS = [
    ('Bella Vista', 36.4815, -94.2730, 'Benton', 2, 'r'),
    ('Pea Ridge', 36.4537, -94.1169, 'Benton', 1, 'r'),
    ('Garfield', 36.4498, -93.9724, 'Benton', 0, 'r'),
    ('Gateway', 36.4870, -93.9370, 'Benton', 0, 'r'),
    ('Sulphur Springs', 36.4850, -94.4580, 'Benton', 0, 'r'),
    ('Gravette', 36.4220, -94.4533, 'Benton', 1, 'l'),
    ('Hiwasse', 36.4330, -94.3320, 'Benton', 0, 'r'),
    ('Maysville', 36.3980, -94.5900, 'Benton', 0, 'r'),
    ('Avoca', 36.4023, -94.0666, 'Benton', 0, 'r'),
    ('Bentonville', 36.3729, -94.2088, 'Benton', 2, 'r'),
    ('Centerton', 36.3598, -94.2852, 'Benton', 0, 'l'),
    ('Decatur', 36.3359, -94.4605, 'Benton', 0, 'r'),
    ('Rogers', 36.3320, -94.1185, 'Benton', 2, 'r'),
    ('Gentry', 36.2676, -94.4847, 'Benton', 1, 'r'),
    ('Cave Springs', 36.2634, -94.2316, 'Benton', 0, 'l'),
    ('Lowell', 36.2554, -94.1308, 'Benton', 1, 'r'),
    ('Siloam Springs', 36.1881, -94.5405, 'Benton', 2, 'r'),
    ('Elm Springs', 36.2059, -94.2341, 'Washington', 0, 'l'),
    ('Springdale', 36.1867, -94.1288, 'Washington', 2, 'r'),
    ('Tontitown', 36.1778, -94.2336, 'Washington', 0, 'l'),
    ('Johnson', 36.1329, -94.1655, 'Washington', 0, 'l'),
    ('Goshen', 36.1018, -93.9915, 'Washington', 0, 'r'),
    ('Fayetteville', 36.0626, -94.1574, 'Washington', 2, 'r'),
    ('Farmington', 36.0420, -94.2471, 'Washington', 1, 'l'),
    ('Elkins', 36.0015, -94.0083, 'Washington', 0, 'r'),
    ('Greenland', 35.9942, -94.1752, 'Washington', 0, 'r'),
    ('Summers', 35.9900, -94.5000, 'Washington', 0, 'r'),
    ('Prairie Grove', 35.9759, -94.3177, 'Washington', 1, 'l'),
    ('Lincoln', 35.9495, -94.4233, 'Washington', 0, 'l'),
    ('West Fork', 35.9242, -94.1883, 'Washington', 1, 'r'),
    ('Canehill', 35.9134, -94.3966, 'Washington', 0, 'r'),
    ('Morrow', 35.8600, -94.4300, 'Washington', 0, 'r'),
    ('Evansville', 35.8020, -94.4940, 'Washington', 0, 'r'),
    ('Winslow', 35.8010, -94.1310, 'Washington', 0, 'r'),
]
HOME = 'Springdale'
# I-49, Missouri line to the Crawford County line (simplified)
I49 = [(36.4996, -94.2950), (36.4700, -94.2600), (36.4350, -94.2350), (36.4000, -94.2150), (36.3650, -94.1950),
       (36.3300, -94.1750), (36.2950, -94.1620), (36.2600, -94.1550), (36.2250, -94.1600), (36.1900, -94.1650),
       (36.1500, -94.1750), (36.1100, -94.1900), (36.0700, -94.2000), (36.0300, -94.2000), (35.9900, -94.1950),
       (35.9500, -94.1850), (35.9100, -94.1800), (35.8700, -94.1650), (35.8300, -94.1500), (35.7950, -94.1600),
       (35.7650, -94.1750), (35.7504, -94.1800)]

f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def dp(seq, tol):
    """Douglas-Peucker: drop the shoreline wiggles of Beaver Lake."""
    if len(seq) < 3: return seq
    (ax, ay), (bx, by) = seq[0], seq[-1]
    L = math.hypot(bx - ax, by - ay) or 1e-9
    dists = [abs((bx - ax) * (ay - y) - (ax - x) * (by - ay)) / L for x, y in seq[1:-1]]
    i = max(range(len(dists)), key=dists.__getitem__)
    if dists[i] <= tol: return [seq[0], seq[-1]]
    return dp(seq[:i + 2], tol)[:-1] + dp(seq[i + 1:], tol)
def ring(poly, tol):
    h = len(poly) // 2
    return dp(poly[:h + 1], tol)[:-1] + dp(poly[h:], tol)
def pts(seq): return ' '.join(f'{f(x)},{f(y)}' for x, y in seq)
def smooth(seq):
    """Catmull-Rom through the points, as cubic Beziers."""
    p = [P(*q) for q in seq]
    d = f'M{f(p[0][0])} {f(p[0][1])}'
    for i in range(len(p) - 1):
        a, b, c, e = p[max(i - 1, 0)], p[i], p[i + 1], p[min(i + 2, len(p) - 1)]
        c1 = (b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6)
        c2 = (c[0] - (e[0] - b[0]) / 6, c[1] - (e[1] - b[1]) / 6)
        d += f'C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(c[0])} {f(c[1])}'
    return d

def svg():
    allp = [p for v in D['counties'].values() for p in v]
    x0, y0 = min(p[0] for p in allp) - 24, min(p[1] for p in allp) - 40
    x1, y1 = max(p[0] for p in allp) + 24, max(p[1] for p in allp) + 16
    W, H = x1 - x0, y1 - y0
    o = [f'<svg class="amap-svg" viewBox="{f(x0)} {f(y0)} {f(W)} {f(H)}" role="img" aria-labelledby="amapt">'
         f'<title id="amapt">Map of Benton and Washington counties in Northwest Arkansas, with every town ProFlow serves along I-49</title>']
    # counties
    for name, poly in D['counties'].items():
        o.append(f'<polygon class="cty" points="{pts(ring(poly, 9))}"/>')
    # state-line labels
    bx = [p for p in D['counties']['Benton']]
    top = min(p[1] for p in bx)
    o.append(f'<text class="st" x="{f((x0 + x1) / 2)}" y="{f(top - 14)}" text-anchor="middle">MISSOURI</text>')
    lx = min(p[0] for p in allp)
    o.append(f'<text class="st" transform="translate({f(lx - 10)} {f((y0 + y1) / 2)}) rotate(-90)" text-anchor="middle">OKLAHOMA</text>')
    cx, cy = P(36.285, -93.925); o.append(f'<text class="cl" x="{f(cx)}" y="{f(cy)}" text-anchor="middle">BENTON CO.</text>')
    cx, cy = P(35.79, -93.98); o.append(f'<text class="cl" x="{f(cx)}" y="{f(cy)}" text-anchor="middle">WASHINGTON CO.</text>')
    # I-49 as the water main
    d = smooth(I49)
    o.append(f'<path class="i49c" d="{d}"/><path class="i49" id="i49" d="{d}" pathLength="1"/><path class="i49f" d="{d}"/>')
    sx, sy = P(35.875, -94.235)
    o.append(f'<g class="shd" transform="translate({f(sx - 17)} {f(sy - 17)})"><path d="M3 2Q11 -0.5 17 2.5Q23 -0.5 31 2V14Q31 27 17 33Q3 27 3 14Z" fill="#fff" stroke="#1d2026" stroke-width=".8"/>'
             '<path d="M5 4Q11 2 17 4.5Q23 2 29 4V14Q29 25.5 17 31Q5 25.5 5 14Z" fill="#0b3f91"/><path d="M5 4Q11 2 17 4.5Q23 2 29 4V11H5Z" fill="#b3202e"/>'
             '<text x="17" y="25" text-anchor="middle" font-family="Montserrat,Arial,sans-serif" font-weight="800" font-size="12.5" fill="#fff">49</text></g>')
    # service line the ZIP check draws, and the drop
    o.append('<path class="svcl" id="svcl" d="M0 0"/>')
    # towns, north to south
    order = sorted(TOWNS, key=lambda t: -t[1])
    for i, (n, la, lo, co, tier, side) in enumerate(order):
        x, y = P(la, lo)
        home = n == HOME
        cls = 'town' + (' home' if home else '') + (' t2' if tier == 2 else ' t1' if tier == 1 else '')
        r = 8 if home else 6.5 if tier == 2 else 4.8
        dx = (r + 7) * (1 if side == 'r' else -1)
        anc = 'start' if side == 'r' else 'end'
        tag = ''
        if home:
            tag = (f'<g class="hb" transform="translate({f(x + dx)} {f(y + 9)})"><rect x="0" y="0" width="86" height="20" rx="10"/>'
                   f'<circle cx="11" cy="10" r="3"/><text x="19" y="14">HOME BASE</text></g>')
        o.append(f'<g class="{cls}" data-t="{n}" data-x="{f(x)}" data-y="{f(y)}" style="--i:{i}">'
                 f'<circle class="hit-area" cx="{f(x)}" cy="{f(y)}" r="13"/>'
                 + (f'<circle class="ping" cx="{f(x)}" cy="{f(y)}" r="{r}"/>' if home else '')
                 + f'<circle class="rip" cx="{f(x)}" cy="{f(y)}" r="{r}"/><circle class="dot" cx="{f(x)}" cy="{f(y)}" r="{r}"/>'
                 f'<text x="{f(x + dx)}" y="{f(y + 5)}" text-anchor="{anc}">{n}</text>{tag}</g>')
    o.append('<g class="drop" id="drop"><path d="M0 -11C4 -5 7 -2 7 2.5A7 7 0 0 1 -7 2.5C-7 -2 -4 -5 0 -11Z"/></g>')
    o.append('</svg>')
    return ''.join(o)

def town_list():
    out = []
    for co in ('Benton', 'Washington'):
        names = sorted(t[0] for t in TOWNS if t[3] == co)
        out.append(f'<div><h3>{co} County</h3><p>{", ".join(names)}</p></div>')
    return '<div class="tlist">' + ''.join(out) + '</div>'

def js_data():
    """Towns + simplified county outlines in lat/lon, for the 'use my location' check (runs in the browser only)."""
    inv = lambda x, y: [round(LAT0 - y / K, 4), round(x / KX + LON0, 4)]
    polys = [[inv(x, y) for x, y in ring(poly, 3)] for poly in D['counties'].values()]
    towns = [[n, la, lo] for n, la, lo, *_ in TOWNS]
    return 'window.PFAREA=' + json.dumps({'towns': towns, 'polys': polys}, separators=(',', ':')) + ';\n'
