"""Service-area map: Benton + Washington counties, I-49 drawn as the ProFlow water line,
every served town as a dot. Outlines come from src/areamap.json (make_areamap_data.py)."""
import json, math, os

D = json.load(open(os.path.join(os.path.dirname(__file__), 'areamap.json')))
LON0, LAT0, K = D['proj']
KX = K * math.cos(math.radians(36.12))
P = lambda lat, lon: ((lon - LON0) * KX, (LAT0 - lat) * K)

# name, lat, lon, county, tier (2 = always labelled, 1 = labelled on wide screens, 0 = on hover/ZIP), label side
# positions: GeoNames / OpenStreetMap place nodes (Hiwasse: GNIS)
TOWNS = [
    ('Bella Vista', 36.4807, -94.2713, 'Benton', 2, 'r'),
    ('Pea Ridge', 36.4540, -94.1152, 'Benton', 1, 'lb'),
    ('Garfield', 36.4484, -93.9741, 'Benton', 0, 'r'),
    ('Gateway', 36.4903, -93.9319, 'Benton', 0, 'r'),
    ('Sulphur Springs', 36.4834, -94.4586, 'Benton', 0, 'r'),
    ('Gravette', 36.4220, -94.4536, 'Benton', 1, 'l'),
    ('Hiwasse', 36.4337, -94.3327, 'Benton', 0, 'r'),
    ('Maysville', 36.4037, -94.6019, 'Benton', 0, 'r'),
    ('Avoca', 36.4020, -94.0708, 'Benton', 0, 'r'),
    ('Bentonville', 36.3728, -94.2088, 'Benton', 2, 'la'),
    ('Centerton', 36.3598, -94.2852, 'Benton', 0, 'l'),
    ('Decatur', 36.3359, -94.4608, 'Benton', 0, 'r'),
    ('Rogers', 36.3320, -94.1185, 'Benton', 2, 'r'),
    ('Gentry', 36.2676, -94.4847, 'Benton', 1, 'r'),
    ('Cave Springs', 36.2634, -94.2319, 'Benton', 0, 'l'),
    ('Lowell', 36.2553, -94.1308, 'Benton', 1, 'r'),
    ('Siloam Springs', 36.1881, -94.5405, 'Benton', 2, 'r'),
    ('Elm Springs', 36.2062, -94.2344, 'Washington', 0, 'l'),
    ('Springdale', 36.1867, -94.1288, 'Washington', 2, 'r'),
    ('Tontitown', 36.1779, -94.2335, 'Washington', 0, 'l'),
    ('Johnson', 36.1329, -94.1655, 'Washington', 0, 'r'),
    ('Goshen', 36.1012, -93.9913, 'Washington', 0, 'r'),
    ('Fayetteville', 36.0626, -94.1574, 'Washington', 2, 'r'),
    ('Farmington', 36.0420, -94.2472, 'Washington', 1, 'l'),
    ('Elkins', 36.0015, -94.0083, 'Washington', 0, 'r'),
    ('Greenland', 35.9943, -94.1752, 'Washington', 0, 'r'),
    ('Summers', 35.9812, -94.4916, 'Washington', 0, 'r'),
    ('Prairie Grove', 35.9759, -94.3177, 'Washington', 1, 'ca'),
    ('Lincoln', 35.9495, -94.4236, 'Washington', 0, 'l'),
    ('West Fork', 35.9243, -94.1885, 'Washington', 1, 'r'),
    ('Canehill', 35.9087, -94.3966, 'Washington', 0, 'r'),
    ('Morrow', 35.8584, -94.4374, 'Washington', 0, 'r'),
    ('Evansville', 35.7954, -94.4969, 'Washington', 0, 'r'),
    ('Winslow', 35.8001, -94.1326, 'Washington', 0, 'r'),
]
HOME = 'Springdale'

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
def smooth(p):
    """Catmull-Rom through projected points, as cubic Beziers."""
    d = f'M{f(p[0][0])} {f(p[0][1])}'
    for i in range(len(p) - 1):
        a, b, c, e = p[max(i - 1, 0)], p[i], p[i + 1], p[min(i + 2, len(p) - 1)]
        c1 = (b[0] + (c[0] - a[0]) / 6, b[1] + (c[1] - a[1]) / 6)
        c2 = (c[0] - (e[0] - b[0]) / 6, c[1] - (e[1] - b[1]) / 6)
        d += f'C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(c[0])} {f(c[1])}'
    return d

def path(seq):
    return 'M' + 'L'.join(f'{f(x)} {f(y)}' for x, y in seq)

# the frame that holds the two served counties; the svg is wider than this (the state runs off to the right)
_all = [p for v in D['counties'].values() for p in v]
FX0, FY0 = min(p[0] for p in _all) - 46, min(p[1] for p in _all) - 44
FX1, FY1 = max(p[0] for p in _all) + 30, max(p[1] for p in _all) + 22
FW, FH = FX1 - FX0, FY1 - FY0

def svg():
    o = [f'<svg class="amap-svg" viewBox="{f(FX0)} {f(FY0)} {f(FW)} {f(FH)}" data-frame="{f(FX0)} {f(FY0)} {f(FW)} {f(FH)}" '
         f'preserveAspectRatio="xMinYMin meet" role="img" aria-labelledby="amapt">'
         f'<title id="amapt">Map of Benton and Washington counties in Northwest Arkansas, with every town ProFlow serves along I-49</title>']
    # neighbouring counties in Arkansas, Missouri and Oklahoma
    for c in D['around']:
        o.append(f'<path class="nb nb-{c["st"].lower()}" d="{"".join(path(ring(r, 1.2)) + "Z" for r in c["rings"])}"/>')
    for name, poly in D['counties'].items():
        o.append(f'<path class="cty" d="{path(ring(poly, .8))}Z"/>')
    # state labels
    def lab(cls, la, lo, text, rot=0):
        x, y = P(la, lo)
        t = f' transform="rotate({rot} {f(x)} {f(y)})"' if rot else ''
        return f'<text class="{cls}" x="{f(x)}" y="{f(y)}" text-anchor="middle"{t}>{text}</text>'
    o.append(lab('st', 36.535, -94.05, 'MISSOURI'))
    o.append(lab('st', 35.98, -94.632, 'OKLAHOMA', -90))
    o.append(lab('cl', 36.285, -93.925, 'BENTON CO.'))
    o.append(lab('cl', 35.775, -93.99, 'WASHINGTON CO.'))
    # I-49 as the water main (OpenStreetMap geometry)
    d = smooth(dp(D['i49'], 3.2))
    o.append(f'<path class="i49c" d="{d}"/><path class="i49" id="i49" d="{d}" pathLength="1"/><path class="i49f" d="{d}"/>')
    sx, sy = P(36.1096, -94.2423)   # just west of I-49, between Siloam Springs and Farmington (Chase)
    o.append('<path class="svcl" id="svcl" d="M0 0"/>')
    # towns, north to south
    order = sorted(TOWNS, key=lambda t: -t[1])
    for i, (n, la, lo, co, tier, side) in enumerate(order):
        x, y = P(la, lo)
        home = n == HOME
        cls = 'town' + (' home' if home else '') + (' t2' if tier == 2 else ' t1' if tier == 1 else '')
        r = 8 if home else 6.5 if tier == 2 else 4.8
        right = side.startswith('r')
        dx = 0 if side[0] == 'c' else (r + 7) * (1 if right else -1)
        dy = {'a': -9 if side[0] != 'c' else -(r + 7), 'b': 13 if side[0] != 'c' else r + 16}.get(side[1:], 5)
        anc = 'middle' if side[0] == 'c' else 'start' if right else 'end'
        tag = ''
        if home:
            tag = (f'<g class="hb" transform="translate({f(x + dx)} {f(y + 9)})"><rect x="0" y="0" width="86" height="20" rx="10"/>'
                   f'<circle cx="11" cy="10" r="3"/><text x="19" y="14">HOME BASE</text></g>')
        o.append(f'<g class="{cls}" data-t="{n}" data-x="{f(x)}" data-y="{f(y)}" style="--i:{i}">'
                 f'<circle class="hit-area" cx="{f(x)}" cy="{f(y)}" r="13"/>'
                 + (f'<circle class="ping" cx="{f(x)}" cy="{f(y)}" r="{r}"/>' if home else '')
                 + f'<circle class="rip" cx="{f(x)}" cy="{f(y)}" r="{r}"/><circle class="dot" cx="{f(x)}" cy="{f(y)}" r="{r}"/>'
                 f'<text x="{f(x + dx)}" y="{f(y + dy)}" text-anchor="{anc}">{n}</text>{tag}</g>')
    # Interstate shield: our outline, real proportions inside (thin red band, white rule, blue field)
    inner = 'M5 4Q11 2 17 4.5Q23 2 29 4V14Q29 25.5 17 31Q5 25.5 5 14Z'
    o.append(f'<g class="shd" transform="translate({f(sx - 17)} {f(sy - 17)})"><clipPath id="shclip"><path d="{inner}"/></clipPath>'
             '<path d="M3 2Q11 -0.5 17 2.5Q23 -0.5 31 2V14Q31 27 17 33Q3 27 3 14Z" fill="#fff" stroke="#1d2026" stroke-width=".7"/>'
             '<g clip-path="url(#shclip)"><rect x="0" y="0" width="34" height="34" fill="#003f87"/><rect x="0" y="0" width="34" height="8.6" fill="#af1e2d"/>'
             '<rect x="0" y="8.6" width="34" height="1.1" fill="#fff"/></g>'
             '<text x="17" y="23.2" text-anchor="middle" font-family="Montserrat,Arial,sans-serif" font-weight="700" font-size="13" fill="#fff">49</text></g>')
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
    polys = [[inv(x, y) for x, y in ring(poly, 1.5)] for poly in D['counties'].values()]
    towns = [[n, la, lo] for n, la, lo, *_ in TOWNS]
    return 'window.PFAREA=' + json.dumps({'towns': towns, 'polys': polys}, separators=(',', ':')) + ';\n'
