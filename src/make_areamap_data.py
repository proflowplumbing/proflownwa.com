"""One-off: build src/areamap.json for the service-area map.
County outlines: Census cb_2016 1:500k (bundled in the plotly-geo package).
I-49: southbound carriageway from OpenStreetMap (Overpass, Dec 2026), simplified ~25-45 m, lat 36.86 (Missouri) to 35.49, in src/i49_osm.txt.
Run: pip install plotly-geo pyshp && python3 src/make_areamap_data.py"""
import json, math, os, shapefile, _plotly_geo
HERE = os.path.dirname(__file__)
SHP = os.path.join(os.path.dirname(_plotly_geo.__file__), 'package_data', 'cb_2016_us_county_500k.shp')
LON0, LAT0, K = -94.66, 36.53, 700
KX = K * math.cos(math.radians(36.12))
def proj(lon, lat): return [round((lon - LON0) * KX, 1), round((LAT0 - lat) * K, 1)]
SERVED = {('05', '007'): 'Benton', ('05', '143'): 'Washington'}
STATE = {'05': 'AR', '29': 'MO', '40': 'OK'}
served, around = {}, []
for sr in shapefile.Reader(SHP).iterShapeRecords():
    st, co, name = sr.record[0], sr.record[1], sr.record[5]
    if st not in STATE: continue
    x0, y0, x1, y1 = sr.shape.bbox
    if x1 < -95.3 or x0 > -91.0 or y1 < 35.2 or y0 > 37.1: continue
    pts, parts = sr.shape.points, list(sr.shape.parts) + [len(sr.shape.points)]
    rings = [[proj(*p) for p in pts[parts[i]:parts[i + 1]]] for i in range(len(parts) - 1)]
    if (st, co) in SERVED: served[SERVED[(st, co)]] = rings[0]
    else: around.append({'st': STATE[st], 'rings': rings})
i49 = [proj(float(b), float(a)) for a, b in (p.split(',') for p in open(os.path.join(HERE, 'i49_osm.txt')).read().split())]
json.dump({'proj': [LON0, LAT0, K], 'counties': served, 'around': around, 'i49': i49},
          open(os.path.join(HERE, 'areamap.json'), 'w'), separators=(',', ':'))
print({k: len(v) for k, v in served.items()}, len(around), 'neighbours', len(i49), 'I-49 points')
