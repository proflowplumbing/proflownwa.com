"""Run: pip install vtracer pillow; python3 src/trace_street.py  (writes assets/street.svg).
Vectorise Chase's reference street image (exact look) and add our animations on top.
Base: the image with clouds and the pipe's dashes painted out, traced with vtracer.
Overlays: sign re-traced at 4x for crisp letters, clouds traced separately (drift), animated water dashes."""
import re, vtracer
from PIL import Image, ImageFilter
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC=os.path.join(ROOT,'src','street-reference.png')
im=Image.open(SRC).convert('RGB'); W,H=im.size
CLOUDS=((585,60,850,172),(1688,48,1952,160))
def paths(svg): return re.findall(r'<path [^>]*/>', svg)
def smooth(img,S):
    # trace at S x size from a softened upscale so curves come out smooth instead of pixel-stepped
    return img.resize((img.width*S,img.height*S),Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.47*S))
def trace(img, **kw):
    kw.setdefault('corner_threshold',75); kw.setdefault('length_threshold',6.0)
    cfg=vtracer.Config(splice_threshold=45,path_precision=1,**kw)
    import io; b=io.BytesIO(); img.save(b,'PNG'); return cfg.convert_bytes(b.getvalue(),'png')
# base
base=im.copy(); px=base.load()
for y in range(629,647):
    c=px[500,y]
    for x in range(W): px[x,y]=c
for (x0,y0,x1,y1) in CLOUDS:
    for y in range(y0,y1):
        c=px[x0-25,y]
        for x in range(x0,x1): px[x,y]=c
out=[]
out.append('<g transform="scale(.33333)">'+''.join(paths(trace(smooth(base,3),filter_speckle=30,color_precision=7,layer_difference=9,simplify=1.2)))+'</g>')
# sign, 4x
sx0,sy0,sx1,sy1=1540,336,1956,388
crop=smooth(im.crop((sx0,sy0,sx1,sy1)),4)
out.append(f'<g transform="translate({sx0} {sy0}) scale(.25)">'+''.join(paths(trace(crop,filter_speckle=24,color_precision=6,layer_difference=24)))+'</g>')
# clouds, 2x, background dropped
for i,(x0,y0,x1,y1) in enumerate(CLOUDS):
    crop=smooth(im.crop((x0,y0,x1,y1)),3)
    ps=paths(trace(crop,filter_speckle=30,color_precision=5,layer_difference=24))[1:]
    out.append(f'<g class="drift{" slow" if i else ""}"><g transform="translate({x0} {y0}) scale(.33333)">'+''.join(ps)+'</g></g>')
# moving water: dashes measured from the image (27 long, every 68.6, on y 637.5)
out.append('<path class="flow" d="M-8.6 637.5H2160" fill="none" stroke="#f2f6fc" stroke-width="7" stroke-linecap="butt" stroke-dasharray="27 41.6"/>')
CSS=('@keyframes flow{to{stroke-dashoffset:-68.6}}@keyframes drift{to{transform:translateX(60px)}}'
     '.flow{animation:flow 1.6s linear infinite}.drift{animation:drift 16s ease-in-out infinite alternate}.drift.slow{animation-duration:22s}'
     '@media(prefers-reduced-motion:reduce){.flow,.drift{animation:none}}')
svg=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
     'aria-label="Illustrated street: a house and Main Street Market with the ProFlow van driving between them, and a blue water main under the road">'
     f'<style>{CSS}</style>'+''.join(out)+'</svg>')
svg=re.sub(r'\s+',' ',svg)
open(os.path.join(ROOT,'assets','street.svg'),'w').write(svg)
print(len(svg))
