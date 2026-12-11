"""One-off: project Benton + Washington county outlines (Census cb_2016 500k, from the
plotly-geo package) into map coordinates and save src/areamap.json.
Run: pip install plotly-geo pyshp && python3 src/make_areamap_data.py"""
import json, math, os, shapefile, _plotly_geo
SHP = os.path.join(os.path.dirname(_plotly_geo.__file__), 'package_data', 'cb_2016_us_county_500k.shp')
LON0, LAT0, K = -94.66, 36.53, 700
KX = K * math.cos(math.radians(36.12))
def proj(lon, lat): return [round((lon - LON0) * KX, 1), round((LAT0 - lat) * K, 1)]
out = {}
for sr in shapefile.Reader(SHP).iterShapeRecords():
    st, co, name = sr.record[0], sr.record[1], sr.record[5]
    if st == '05' and co in ('007', '143'):
        out[name] = [proj(*p) for p in sr.shape.points]
json.dump({'proj': [LON0, LAT0, K], 'counties': out}, open(os.path.join(os.path.dirname(__file__), 'areamap.json'), 'w'))
print({k: len(v) for k, v in out.items()})
