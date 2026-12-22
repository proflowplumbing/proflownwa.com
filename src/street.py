"""Street scene, round 10 (clean hand-built SVG): drawn to match Chase's reference;
organic outlines (canopies, clouds, some bushes) measured from it as smooth curves (measure.py -> shapes.json).
Original note: Line-art street scene, round 6: drawn to match Chase's "Playful Blue Main Street Market" reference
closely, in the reference's own frame (viewBox 0 0 2138 736, ground at y=556)."""
NAVY='#0e2f66'; BL='#0f74e6'; GLASS='#cbe5fd'; GLOW='#fff0c4'; L=3.2
import json, os
SH=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'shapes.json')))
_n=[0]
def uid(p): _n[0]+=1; return f'st{p}{_n[0]}'

def blob(circles, base, shade, shade_circles, hi=None):
    cid=uid('c')
    o=''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r+L:.1f}" fill="{NAVY}"/>' for x,y,r in circles)
    o+=''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{base}"/>' for x,y,r in circles)
    clip=''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}"/>' for x,y,r in circles)
    o+=f'<clipPath id="{cid}">{clip}</clipPath><g clip-path="url(#{cid})">'
    if hi: o+=''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#ffffff" fill-opacity=".28"/>' for x,y,r in hi)
    o+=''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{shade}"/>' for x,y,r in shade_circles)
    return o+'</g>'

TREE=[(160,237,54),(100,258,48),(62,310,40),(80,357,36),(148,362,38),(222,358,38),(252,305,34),(218,262,42),(160,300,70)]
TREE_DARK=[(92,338,40),(160,326,46),(230,336,40),(160,400,80)]
def tree(x0,y0,x1,y1,tx,tw):
    """Canopy traced from the reference's left tree (bbox 25,180 to 285,395), scaled into this bbox; straight trunk."""
    sx=(x1-x0)/260; sy=(y1-y0)/215; sr=(sx+sy)/2
    P=lambda a,b,r:(x0+(a-25)*sx,y0+(b-180)*sy,r*sr)
    gid=uid('g')
    g=(f'<linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="0" y1="{y0}" x2="0" y2="{y1}">'
       f'<stop offset="0" stop-color="#b4d6f8"/><stop offset="1" stop-color="#a6cdf6"/></linearGradient>')
    top=y0+(390-180)*sy
    trunk=(f'<path d="M{tx-tw/2-5} 556Q{tx-tw/2} 548 {tx-tw/2} 536V{top}H{tx+tw/2}V536Q{tx+tw/2} 548 {tx+tw/2+5} 556Z" fill="#155fb0" '
           f'stroke="{NAVY}" stroke-width="{L}" stroke-linejoin="round"/>')
    return g+trunk+blob([P(*c) for c in TREE],f'url(#{gid})','#7eb8f3',[P(*c) for c in TREE_DARK])

def bush(x0,w,h,light='#8cc0f3',dark='#6aa8ec'):
    """Bush traced from the reference: three big lobes, darker bumpy lower half."""
    C=[(x0+.18*w,556-.36*h,.37*h),(x0+.48*w,556-.56*h,.44*h),(x0+.78*w,556-.38*h,.38*h),(x0+.93*w,556-.12*h,.16*h),(x0+.05*w,556-.12*h,.14*h),(x0+.5*w,556-.2*h,.3*h)]
    S=[(x0+.22*w,556+.14*h,.42*h),(x0+.55*w,556+.2*h,.46*h),(x0+.86*w,556+.16*h,.36*h)]
    return blob(C,light,dark,S)

def cloud(x,y,s=1):
    k=lambda v:v*s
    d=(f'M{x} {y}H{x+k(240)}A{k(26)} {k(26)} 0 0 0 {x+k(204)} {y-k(44)}A{k(22)} {k(22)} 0 0 0 {x+k(172)} {y-k(52)}'
       f'A{k(46)} {k(46)} 0 0 0 {x+k(84)} {y-k(56)}A{k(30)} {k(30)} 0 0 0 {x+k(34)} {y-k(34)}A{k(22)} {k(22)} 0 0 0 {x} {y}Z')
    return f'<path d="{d}" fill="#ffffff" stroke="#5ca8fa" stroke-width="{L}" stroke-linejoin="round"/>'

def ln(d,w=L,extra=''): return f'<path d="{d}" fill="none" stroke="{NAVY}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{extra}/>'
def sh(d,fill,w=L): return f'<path d="{d}" fill="{fill}" stroke="{NAVY}" stroke-width="{w}" stroke-linejoin="round"/>'
def glare(x1,y1,x2,y2,w=3): return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="#ffffff" stroke-width="{w}" stroke-linecap="round"/>'

def van(mark):
    """Cargo van traced from the reference (front at x=752, wheels on the ground at y=556)."""
    o=[]
    body=('M768 520H795.1A45 45 0 1 1 884.9 520H1040.1A45 45 0 1 1 1129.9 520H1146Q1158 520 1158 508V359Q1158 345 1144 345'
          'H872Q861 345 855 353L807 424Q802 431 793 433L767 440Q753 444 753 459V506Q753 520 768 520Z')
    cid=uid('v')
    o.append(f'<path d="{body}" fill="#ffffff"/>')
    o.append(f'<clipPath id="{cid}"><path d="{body}"/></clipPath><g clip-path="url(#{cid})"><path d="M740 455H1170V466H740Z" fill="{BL}"/></g>')
    o.append(ln('M754 455H1157M754 466H1157',1.6,' stroke-opacity=".7"'))
    o.append(f'<path d="{body}" fill="none" stroke="{NAVY}" stroke-width="{L}" stroke-linejoin="round"/>')
    # windshield strip and cab window
    o.append(sh('M809 428L858 355Q861 351 866 351H869L819 428Z',GLASS,2.4))
    o.append(sh('M836 427V416L858 376Q860 372 865 372H893Q898 372 898 377V422Q898 427 893 427Z',GLASS))
    o.append(glare(852,416,872,384)+glare(866,418,880,396))
    o.append(ln('M910 349V518',2.4,' stroke-opacity=".75"'))
    o.append(ln('M879 441H893',4))
    o.append(f'<rect x="834" y="404" width="11" height="26" rx="3" fill="{NAVY}"/>')
    o.append(sh('M753 466H764Q769 466 769 471V482Q769 487 764 487H753Z',GLOW,2.2))
    o.append(f'<rect x="750" y="503" width="33" height="20" rx="8" fill="{BL}" stroke="{NAVY}" stroke-width="{L}"/>')
    o.append(f'<rect x="1137" y="503" width="25" height="20" rx="8" fill="{BL}" stroke="{NAVY}" stroke-width="{L}"/>')
    fid=uid('pf')
    o.append(f'<filter id="{fid}" x="0" y="0" width="1" height="1"><feFlood flood-color="{NAVY}"/><feComposite in2="SourceAlpha" operator="in"/></filter>')
    o.append(f'<image href="{mark}" x="996" y="370" width="82" height="66" preserveAspectRatio="xMidYMid meet" filter="url(#{fid})"/>')
    import math
    for cx in (840,1085):   # hub with five lug nuts so the spin reads
        lugs=''.join(f'<circle cx="{cx+10.5*math.cos(math.radians(a)):.1f}" cy="{518+10.5*math.sin(math.radians(a)):.1f}" r="2.2" fill="{NAVY}"/>' for a in range(-90,270,72))
        o.append(f'<circle cx="{cx}" cy="518" r="37" fill="{NAVY}"/><g class="wheel"><circle cx="{cx}" cy="518" r="16" fill="#eef4fd"/>{lugs}<circle cx="{cx}" cy="518" r="5" fill="{NAVY}"/></g>')
    return ''.join(o)


def organic(key, light, dark, rim=None, w=L, hi=False):
    """Measured outline with flat light fill, darker lower shading clipped inside, navy rim."""
    v=SH[key]; outer=v['outer'][0]; cid=uid('o')
    o=f'<path d="{outer}" fill="{light}"/>'
    if v['dark']:
        o+=f'<clipPath id="{cid}"><path d="{outer}"/></clipPath><g clip-path="url(#{cid})">'+''.join(f'<path d="{d}" fill="{dark}"/>' for d in v['dark'])+'</g>'
    if hi:
        o+=(f'<clipPath id="{cid}h"><path d="{outer}"/></clipPath><g clip-path="url(#{cid}h)"><path d="{outer}" transform="translate(5 6)" '
            f'fill="none" stroke="#ffffff" stroke-opacity=".45" stroke-width="4" stroke-linejoin="round"/></g>')
    return o+f'<path d="{outer}" fill="none" stroke="{rim or NAVY}" stroke-width="{w}" stroke-linejoin="round"/>'

def ctree(key, tx, tw, top):
    """Tree, drawn like the bushes: straight trunk, canopy made only of true circles (outline circles
    fitted to the reference's bumps by measure_street.py, plus inner circles that fill the middle and
    never reach the rim). Navy circles at r+L/2 under light circles at r-L/2 give one clean rim around
    the union; the darker lower half is circles too, clipped inside; a thin highlight sits on each
    outline circle's upper-left where that circle is the outer edge."""
    import math
    trunk=(f'<path d="M{tx-tw/2-5} 556Q{tx-tw/2} 548 {tx-tw/2} 536V{top}H{tx+tw/2}V536Q{tx+tw/2} 548 {tx+tw/2+5} 556Z" fill="#155fb0" '
           f'stroke="{NAVY}" stroke-width="{L}" stroke-linejoin="round"/>')
    C=SH[key]['lobes']['c']; I=SH[key]['lobes']['in']; D=SH[key]['dlobes']['c']
    dbody=SH[key]['dlobes']['body'][0]   # under the dark bumps, down past the canopy (clipped by it)
    light,dark='#acd1f7','#82b7f1'
    # every circle (rim and inner) gets the navy disc at r+L/2 and the light disc at r-L/2, so the only
    # navy left showing is a band of width L around the outside of the whole union: the outline can never
    # sit under a fill, even where an inner circle reaches the edge (e.g. low on the canopy).
    A=C+I
    o=trunk+''.join(f'<circle cx="{x}" cy="{y}" r="{r+L/2}" fill="{NAVY}"/>' for x,y,r in A)
    o+=''.join(f'<circle cx="{x}" cy="{y}" r="{r-L/2}" fill="{light}"/>' for x,y,r in A)
    cid=uid('t')
    o+=(f'<clipPath id="{cid}">'+''.join(f'<circle cx="{x}" cy="{y}" r="{r-L/2}"/>' for x,y,r in A)
        +f'</clipPath><g clip-path="url(#{cid})">')
    o+=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{dark}"/>' for x,y,r in D)+f'<path d="{dbody}" fill="{dark}"/>'
    for x,y,r in C:   # highlight only where this circle is the outer edge, above the dark half
        a=math.radians(233); px,py=x+(r+2)*math.cos(a),y+(r+2)*math.sin(a)
        if any((px-u)**2+(py-v)**2<w*w for u,v,w in C+I+D if (u,v,w)!=(x,y,r)): continue
        rr=r-6.5; a0,a1=math.radians(205),math.radians(262)
        o+=(f'<path d="M{x+rr*math.cos(a0):.1f} {y+rr*math.sin(a0):.1f}A{rr} {rr} 0 0 1 {x+rr*math.cos(a1):.1f} {y+rr*math.sin(a1):.1f}" '
            f'fill="none" stroke="#ffffff" stroke-opacity=".5" stroke-width="3.2" stroke-linecap="round"/>')
    return o+'</g>'

def lobes(C, light='#8fc0f3', dark='#6aa6ea', base=556):
    """Bush from round lobes (as in the reference): navy rim around the union, flat light fill,
    one continuous darker band along the bottom with a bumpy top, thin highlight on each lobe's top."""
    import math
    cid=uid('b')
    o=''.join(f'<circle cx="{x}" cy="{y}" r="{r+L/2}" fill="{NAVY}"/>' for x,y,r in C)
    S=sorted(C)
    body=f'M{S[0][0]} {base+6}'+''.join(f'L{x} {y}' for x,y,r in S)+f'L{S[-1][0]} {base+6}Z'
    o+=f'<path d="{body}" fill="{NAVY}" stroke="{NAVY}" stroke-width="{L}"/>'
    o+=''.join(f'<circle cx="{x}" cy="{y}" r="{r-L/2}" fill="{light}"/>' for x,y,r in C)
    o+=f'<path d="{body}" fill="{light}"/>'
    clip=''.join(f'<circle cx="{x}" cy="{y}" r="{r-L/2}"/>' for x,y,r in C)+f'<path d="{body}"/>'
    top=min(y-r for x,y,r in C); h=base-top
    xs=[x-r for x,y,r in C]+[x+r for x,y,r in C]; x0,x1=min(xs),max(xs)
    n=max(2,round((x1-x0)/(h*.7))); R=(x1-x0)/n*.62
    o+=f'<clipPath id="{cid}">{clip}</clipPath><g clip-path="url(#{cid})">'
    o+=''.join(f'<circle cx="{x0+(i+.5)*(x1-x0)/n:.1f}" cy="{base-h*.42+R:.1f}" r="{R:.1f}" fill="{dark}"/>' for i in range(n))
    o+=f'<rect x="{x0}" y="{base-h*.42+R:.1f}" width="{x1-x0}" height="{h}" fill="{dark}"/>'
    for x,y,r in C:
        rr=r-6.5; a0,a1=math.radians(205),math.radians(262)
        o+=(f'<path d="M{x+rr*math.cos(a0):.1f} {y+rr*math.sin(a0):.1f}A{rr} {rr} 0 0 1 {x+rr*math.cos(a1):.1f} {y+rr*math.sin(a1):.1f}" '
            f'fill="none" stroke="#ffffff" stroke-opacity=".5" stroke-width="3.2" stroke-linecap="round"/>')
    return o+'</g>'

def plant():
    o=lobes([(335,497,13),(321,508,10),(349,508,10),(315,518,7),(355,518,7),(335,512,13)],'#6aa8ec','#6aa8ec',base=528)
    for d in ('M335 520C329 510 329 496 335 488C341 496 341 510 335 520Z','M333 522C325 520 317 513 316 505C324 506 331 512 333 522Z','M337 522C345 520 353 513 354 505C346 506 339 512 337 522Z'):
        o+=f'<path d="{d}" fill="#a9cff7"/>'
    o+=sh('M314 529H357V536H314Z','#8fc3f6',2.6)+sh('M318 536H353L349 556H322Z','#8fc3f6',2.6)
    o+=f'<path d="M323 540L325 552" stroke="#ffffff" stroke-opacity=".6" stroke-width="3" stroke-linecap="round"/>'
    return o

def mcloud(key,cls):
    """Cloud from true circles (bumps fitted to the reference by measure_street.py) cut by one flat base line.
    Blue discs at r+L/2 under white discs at r-L/2 leave one even outline around the union; a polygon through
    the circle centres fills the bottom without touching the valleys between bumps."""
    lb=SH[key]['lobes']; C=sorted(lb['c']+lb['in'],key=lambda c:c[0]); yb=lb['base'][1]
    blue='#5ca8fa'; h=L/2
    poly=f'{C[0][0]},{yb+h} '+' '.join(f'{x},{y}' for x,y,r in C)+f' {C[-1][0]},{yb+h}'
    cb,cw=uid('cb'),uid('cw')
    o=(f'<clipPath id="{cb}"><rect x="0" y="0" width="2138" height="{yb+h}"/></clipPath>'
       f'<clipPath id="{cw}"><rect x="0" y="0" width="2138" height="{yb-h}"/></clipPath>')
    o+=f'<g clip-path="url(#{cb})">'+''.join(f'<circle cx="{x}" cy="{y}" r="{r+h}" fill="{blue}"/>' for x,y,r in C)+f'<polygon points="{poly}" fill="{blue}"/></g>'
    o+=f'<g clip-path="url(#{cw})">'+''.join(f'<circle cx="{x}" cy="{y}" r="{r-h}" fill="#ffffff"/>' for x,y,r in C)+f'<polygon points="{poly}" fill="#ffffff"/></g>'
    return f'<g class="{cls}">{o}</g>'

def scene(mark='/mark.png', trees=True):
    _n[0]=0
    o=[]
    o.append('<defs>'
      '<linearGradient id="stsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#eef5fe"/></linearGradient>'
      '<linearGradient id="sthill1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c6e2fd"/><stop offset="1" stop-color="#d6eafe"/></linearGradient>'
      '<linearGradient id="sthill2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b8dcfe"/><stop offset="1" stop-color="#c6e3fe"/></linearGradient>'
      '<linearGradient id="stleaf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9defa"/><stop offset="1" stop-color="#8fbbf0"/></linearGradient>'
      '<linearGradient id="stleaf2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fb0ec"/><stop offset="1" stop-color="#5d96e2"/></linearGradient>'
      '<linearGradient id="stbush" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a6c9f4"/><stop offset="1" stop-color="#6ea3e8"/></linearGradient>'
      '<linearGradient id="stbush2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5d96e2"/><stop offset="1" stop-color="#3f7fd8"/></linearGradient>'
      '<linearGradient id="sttrunk" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2a6ad0"/><stop offset="1" stop-color="#4f8fe6"/></linearGradient>'
      '<linearGradient id="stroof" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a7cec"/><stop offset="1" stop-color="#1471e2"/></linearGradient>'
      '<radialGradient id="stglow"><stop offset="0" stop-color="#ffe49a" stop-opacity=".95"/><stop offset="1" stop-color="#ffe49a" stop-opacity="0"/></radialGradient>'
      '</defs>')
    o.append('<rect x="-20" y="-20" width="2180" height="600" fill="url(#stsky)"/>')
    o.append(mcloud('cloud1','drift'))
    o.append(mcloud('cloud2','drift slow'))
    o.append(f'<path d="M-20 352C120 330 300 250 400 232C450 236 500 290 545 302C580 290 640 272 700 271C780 274 840 292 885 290C960 284 1060 250 1140 243C1240 246 1400 244 1500 234C1600 228 1700 214 1765 212C1880 214 1960 230 2160 252V560H-20Z" fill="url(#sthill1)" stroke="#ffffff" stroke-width="4"/>')
    o.append(f'<path d="M-20 345C150 350 400 360 640 371C760 386 900 400 1000 395C1100 380 1200 356 1300 344C1450 352 1650 366 1800 378C1950 390 2050 398 2160 404V560H-20Z" fill="url(#sthill2)" stroke="#ffffff" stroke-width="4"/>')
    # trees behind everything
    if trees: o.append(ctree('treeL',146,22,370))
    if trees: o.append(ctree('treeM',1395,22,330))
    if trees: o.append(ctree('treeR',2042,20,360))
    # house
    o.append(sh('M502 214H546V320H502Z','#ffffff')+sh('M494 206H554V222H494Z','#ffffff'))
    o.append(sh('M212 356H597V556H212Z','#ffffff'))
    for x in range(238,597,26): o.append(ln(f'M{x} 362V556',1.6,' stroke-opacity=".12"'))
    o.append(sh('M196 358L404 205L612 358Z','url(#stroof)'))
    o.append(ln('M226 344L404 214',3,' stroke="#ffffff" stroke-opacity=".35"').replace(f'stroke="{NAVY}" ',''))
    o.append(f'<circle cx="404" cy="292" r="26" fill="#ffffff" stroke="{NAVY}" stroke-width="{L}"/>'+ln('M404 268V316M380 292H428',2.4,' stroke="#9cc2f2"').replace(f'stroke="{NAVY}" ',''))
    for x in (250,484):
        o.append(f'<rect x="{x}" y="398" width="72" height="86" rx="3" fill="{GLASS}" stroke="{NAVY}" stroke-width="{L}"/>'+ln(f'M{x+36} 398V484M{x} 441H{x+72}',L))
        o.append(glare(x+10,432,x+26,408)+glare(x+46,476,x+62,452))
    o.append(f'<circle cx="404" cy="414" r="30" fill="url(#stglow)"/>'+ln('M404 380V392',2.6)+sh('M387 407Q387 391 404 391Q421 391 421 407Z',BL,2.6)+f'<circle cx="404" cy="410" r="4.5" fill="{GLOW}" stroke="{NAVY}" stroke-width="1.8"/>')
    o.append(sh('M370 556V464A35 35 0 0 1 440 464V556Z',BL))
    o.append(f'<circle cx="427" cy="506" r="3.6" fill="#ffffff"/>')
    o.append(plant())
    o.append(lobes([(52,546,27),(84,512,29),(130,496,31),(176,501,29),(120,535,32)]))
    o.append(lobes([(140,548,22),(178,535,27),(220,545,24)],'#86bbf2','#5d9de8'))
    if trees: o.append(lobes([(624,485,32),(665,506,28),(693,537,24),(640,522,30)]))
    if trees: o.append(lobes([(543,540,24),(583,528,30),(635,545,22)],'#86bbf2','#5d9de8'))
    # street lamp
    o.append(f'<circle cx="1290" cy="400" r="46" fill="url(#stglow)"/>')
    o.append(ln('M1340 548V400Q1340 352 1306 352Q1290 352 1290 372',6))
    o.append(sh('M1266 395Q1266 370 1290 370Q1314 370 1314 395Z',BL,2.8)+f'<circle cx="1290" cy="398" r="6" fill="{GLOW}" stroke="{NAVY}" stroke-width="2"/>')
    o.append(sh('M1330 556L1334 538H1346L1350 556Z',NAVY,2))
    o.append(lobes([(1394,533,26),(1442,515,33)]))
    # market
    o.append(sh('M1480 318H2006V556H1480Z','#ffffff'))
    o.append(f'<rect x="1468" y="306" width="550" height="18" rx="3" fill="#ffffff" stroke="{NAVY}" stroke-width="{L}"/>')
    for x in (1612,1745,1882):
        o.append(f'<circle cx="{x}" cy="322" r="26" fill="url(#stglow)"/>'+ln(f'M{x} 282V298',3)+f'<circle cx="{x}" cy="282" r="5" fill="{BL}" stroke="{NAVY}" stroke-width="2.4"/>'
                 +sh(f'M{x-24} 320Q{x-22} 306 {x-9} 300V296H{x+9}V300Q{x+22} 306 {x+24} 320Z',BL,2.8)+f'<circle cx="{x}" cy="322" r="5" fill="{GLOW}" stroke="{NAVY}" stroke-width="1.8"/>')
    # awning (no sign; raised a little into the space the sign left)
    n=21; x0,x1=1502,1992; w=(x1-x0)/n; ay=-26
    stripes=''.join(f'<path d="M{x0+i*w:.1f} {412+ay}h{w:.1f}v22a{w/2:.2f} {w/2:.2f} 0 0 1-{w:.1f} 0z" fill="{BL if i%2==0 else '#ffffff'}"/>' for i in range(n))
    o.append(stripes)
    scal=''.join(f'a{w/2:.2f} {w/2:.2f} 0 0 1-{w:.1f} 0' for _ in range(n))
    o.append(ln(f'M{x1} {412+ay}V{434+ay}{scal}V{412+ay}'))
    o.append(sh(f'M{x0-4} {414+ay}Q{x0+2} {396+ay} {x0+22} {396+ay}H{x1-22}Q{x1-2} {396+ay} {x1+4} {414+ay}Z',BL))
    for x,wd,pend,(px0,pw) in ((1522,152,(1556,1617),(1536,126)),(1817,158,(1848,1890,1932),(1836,122))):
        o.append(f'<rect x="{x}" y="446" width="{wd}" height="110" fill="#f4f7fe" stroke="{NAVY}" stroke-width="{L}"/>')
        for px in pend:
            o.append(ln(f'M{px} 450V466',2,' stroke="#7fb0ee"').replace(f'stroke="{NAVY}" ','')+f'<path d="M{px-9} 476Q{px-9} 466 {px} 466Q{px+9} 466 {px+9} 476Z" fill="#a9cbf4"/>')
        o.append(glare(x+12,520,x+30,492,2.4).replace('#ffffff','#dfeafc'))
        o.append(blob([(px0+18,522,18),(px0+44,512,22),(px0+76,510,22),(px0+104,520,19),(px0+62,522,18)],'#8cc0f3','#6aa8ec',[(px0+40,552,22),(px0+88,552,22)]))
        o.append(f'<rect x="{px0}" y="530" width="{pw}" height="26" fill="#589ee6" stroke="{NAVY}" stroke-width="{L}"/>')
    o.append(f'<rect x="1705" y="450" width="86" height="106" fill="#a5d0fa" stroke="{NAVY}" stroke-width="{L}"/>'+ln('M1748 450V556')+ln('M1739 492V508M1757 492V508',3.6)+glare(1716,520,1730,490))
    o.append(lobes([(2042,520,30),(2090,530,22),(2115,545,15)]))
    # road and water main (directly under the road, as in the reference)
    o.append('<rect x="-20" y="556" width="2180" height="64" fill="#fafdfe"/><rect x="-20" y="620" width="2180" height="140" fill="#ebf6fe"/>')
    o.append(ln('M-20 556H2160'))
    for x in range(34,2138,154): o.append(f'<path d="M{x} 588H{x+64}" stroke="#7fb0ee" stroke-width="3.4" stroke-linecap="round"/>')
    o.append(f'<rect x="-20" y="620" width="2180" height="32" fill="#1869bf"/>'+ln('M-20 620H2160')+ln('M-20 652H2160'))
    o.append('<path class="flow" d="M-8.6 637.5H2160" fill="none" stroke="#f2f6fc" stroke-width="7" stroke-linecap="butt" stroke-dasharray="27 41.6"/>')
    # van with speed lines
    o.append(f'<g class="truck"><g class="speed">'+ln('M1184 470H1240',3.2,' stroke-opacity=".6"')+ln('M1184 488H1256',3.2,' stroke-opacity=".6"')+ln('M1192 506H1228',3.2,' stroke-opacity=".6"')+f'</g>{van(mark)}</g>')
    return '\n'.join(o)

CSS='''@keyframes flow{to{stroke-dashoffset:-68.6}}
@keyframes drift{to{transform:translateX(60px)}}
.flow{animation:flow 1.8s linear infinite}
.drift{animation:drift 16s ease-in-out infinite alternate}
.drift.slow{animation-duration:22s}
@media(prefers-reduced-motion:reduce){.flow,.drift{animation:none}}'''
