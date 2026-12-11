"""Line-art street scene, round 6: drawn to match Chase's "Playful Blue Main Street Market" reference
closely, in the reference's own frame (viewBox 0 0 2138 736, ground at y=556)."""
NAVY='#1b3d7a'; BL='#1665dc'; GLASS='#dbe9fc'; GLOW='#fff0c4'; L=3.2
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

def tree(cx, top, w):
    s=w/260
    P=lambda a,b,r:(cx+a*s,top+b*s,r*s)
    C=[P(-80,128,52),P(-48,66,56),P(14,50,58),P(72,92,52),P(86,150,46),P(4,140,58),P(-62,172,40),P(46,176,40),P(-92,175,30),P(96,180,28)]
    S=[P(-88,222,48),P(-14,232,54),P(64,226,50),P(108,196,26)]
    H=[P(-40,40,36),P(20,26,34)]
    ty=top+200*s
    trunk=(f'<path d="M{cx-13*s:.1f} 556L{cx-9*s:.1f} {ty:.1f}H{cx+9*s:.1f}L{cx+13*s:.1f} 556Z" fill="url(#sttrunk)" '
           f'stroke="{NAVY}" stroke-width="{L}" stroke-linejoin="round"/>')
    return trunk+blob(C,'url(#stleaf)','url(#stleaf2)',S)

def bush(cx, w):
    s=w/200
    P=lambda a,b,r:(cx+a*s,556+b*s,r*s)
    C=[P(-62,-36,36),P(-22,-58,42),P(30,-50,40),P(72,-24,30),P(-88,-10,22),P(90,-6,22),P(0,-22,42)]
    S=[P(-54,16,36),P(14,22,42),P(74,14,28)]
    return blob(C,'url(#stbush)','url(#stbush2)',S)

def cloud(x,y,s=1):
    k=lambda v:v*s
    d=(f'M{x} {y}H{x+k(240)}A{k(26)} {k(26)} 0 0 0 {x+k(204)} {y-k(44)}A{k(22)} {k(22)} 0 0 0 {x+k(172)} {y-k(52)}'
       f'A{k(46)} {k(46)} 0 0 0 {x+k(84)} {y-k(56)}A{k(30)} {k(30)} 0 0 0 {x+k(34)} {y-k(34)}A{k(22)} {k(22)} 0 0 0 {x} {y}Z')
    return f'<path d="{d}" fill="#ffffff" stroke="#5b9be8" stroke-width="{L}" stroke-linejoin="round"/>'

def ln(d,w=L,extra=''): return f'<path d="{d}" fill="none" stroke="{NAVY}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{extra}/>'
def sh(d,fill,w=L): return f'<path d="{d}" fill="{fill}" stroke="{NAVY}" stroke-width="{w}" stroke-linejoin="round"/>'
def glare(x1,y1,x2,y2,w=3): return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="#ffffff" stroke-width="{w}" stroke-linecap="round"/>'

def van(mark):
    """Cargo van facing left, in scene coordinates (front at x=752, wheels on y=556)."""
    o=[]
    body=('M772 540H797.7A46 46 0 1 1 882.3 540H1042.7A46 46 0 1 1 1127.3 540H1148Q1160 540 1160 528V360Q1160 345 1145 345'
          'H884Q868 345 859 358L820 418Q813 427 801 430L774 437Q756 442 755 458V526Q756 540 772 540Z')
    cid=uid('v')
    o.append(f'<path d="{body}" fill="#ffffff"/>')
    o.append(f'<clipPath id="{cid}"><path d="{body}"/></clipPath><g clip-path="url(#{cid})">')
    o.append(f'<path d="M740 351H1170V372H740Z" fill="{GLASS}" fill-opacity=".35"/>')
    o.append(f'<path d="M740 454H1170V464H740Z" fill="{BL}"/>')
    o.append('</g>')
    o.append(ln('M740 454H1160M740 464H1160',1.4,' stroke-opacity=".6"'))
    o.append(f'<path d="{body}" fill="none" stroke="{NAVY}" stroke-width="{L}" stroke-linejoin="round"/>')
    o.append(sh('M823 424L860 365Q863 361 868 361H872L833 424Z',GLASS,2.4))
    o.append(sh('M842 426L876 372Q880 366 887 366H896Q902 366 902 372V420Q902 426 896 426Z',GLASS))
    o.append(glare(862,414,882,382)+glare(876,416,888,398))
    o.append(ln('M912 350V535',2.2,' stroke-opacity=".7"')+ln('M1110 350V478',2.2,' stroke-opacity=".4"'))
    o.append(ln('M880 441H896',4)+ln('M928 441H944',4))
    o.append(sh('M818 428H832V446H822Q818 446 818 442Z',NAVY,2))
    o.append(sh('M757 455H778Q783 455 783 460V466Q783 471 778 471H757Z',GLOW,2.4))
    o.append(f'<rect x="748" y="502" width="44" height="20" rx="10" fill="{BL}" stroke="{NAVY}" stroke-width="{L}"/>')
    o.append(f'<rect x="1140" y="502" width="26" height="20" rx="10" fill="{BL}" stroke="{NAVY}" stroke-width="{L}"/>')
    fid=uid('pf')
    o.append(f'<filter id="{fid}" x="0" y="0" width="1" height="1"><feFlood flood-color="{NAVY}"/><feComposite in2="SourceAlpha" operator="in"/></filter>')
    o.append(f'<image href="{mark}" x="992" y="368" width="78" height="78" filter="url(#{fid})"/>')
    for cx in (840,1085):
        o.append(f'<circle cx="{cx}" cy="519" r="37" fill="{NAVY}"/><circle cx="{cx}" cy="519" r="17" fill="#eef4fd"/><circle cx="{cx}" cy="519" r="6.5" fill="{NAVY}"/>')
    return ''.join(o)

def scene(mark='/mark.png'):
    _n[0]=0
    o=[]
    o.append('<defs>'
      '<linearGradient id="stsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#eef5fe"/></linearGradient>'
      '<linearGradient id="sthill1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d6e6fb"/><stop offset="1" stop-color="#eef5fe"/></linearGradient>'
      '<linearGradient id="sthill2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bcd6f7"/><stop offset="1" stop-color="#e3eefc"/></linearGradient>'
      '<linearGradient id="stleaf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9defa"/><stop offset="1" stop-color="#8fbbf0"/></linearGradient>'
      '<linearGradient id="stleaf2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fb0ec"/><stop offset="1" stop-color="#5d96e2"/></linearGradient>'
      '<linearGradient id="stbush" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a6c9f4"/><stop offset="1" stop-color="#6ea3e8"/></linearGradient>'
      '<linearGradient id="stbush2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5d96e2"/><stop offset="1" stop-color="#3f7fd8"/></linearGradient>'
      '<linearGradient id="sttrunk" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2a6ad0"/><stop offset="1" stop-color="#4f8fe6"/></linearGradient>'
      '<linearGradient id="stroof" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a78ea"/><stop offset="1" stop-color="#1159cf"/></linearGradient>'
      '<radialGradient id="stglow"><stop offset="0" stop-color="#ffe49a" stop-opacity=".95"/><stop offset="1" stop-color="#ffe49a" stop-opacity="0"/></radialGradient>'
      '</defs>')
    o.append('<rect x="-20" y="-20" width="2180" height="600" fill="url(#stsky)"/>')
    o.append('<g class="drift">'+cloud(596,160)+'</g>')
    o.append('<g class="drift slow">'+cloud(1700,148)+'</g>')
    o.append(f'<path d="M-20 392C260 366 520 308 820 298C1080 290 1240 252 1520 242C1760 234 1960 206 2160 222V560H-20Z" fill="url(#sthill1)" stroke="#ffffff" stroke-width="4"/>')
    o.append(f'<path d="M-20 436C380 414 700 362 1010 358C1300 354 1500 300 1800 300C1960 300 2060 318 2160 332V560H-20Z" fill="url(#sthill2)" stroke="#ffffff" stroke-width="4"/>')
    # trees behind everything
    o.append(tree(155,178,262))
    o.append(tree(1372,150,300))
    o.append(tree(2030,190,210))
    # house
    o.append(sh('M502 214H546V320H502Z','#ffffff')+sh('M494 206H554V222H494Z','#ffffff'))
    o.append(sh('M212 356H597V556H212Z','#ffffff'))
    for x in range(238,597,26): o.append(ln(f'M{x} 362V556',1.6,' stroke-opacity=".12"'))
    o.append(sh('M196 358L404 205L612 358Z','url(#stroof)'))
    o.append(ln('M226 344L404 214',3,' stroke="#ffffff" stroke-opacity=".35"').replace(f'stroke="{NAVY}" ',''))
    o.append(f'<circle cx="404" cy="292" r="27" fill="#ffffff" stroke="{NAVY}" stroke-width="{L}"/><circle cx="404" cy="292" r="19" fill="{GLASS}" stroke="{NAVY}" stroke-width="2.6"/>'+ln('M404 273V311M385 292H423',2.6))
    for x in (250,484):
        o.append(f'<rect x="{x}" y="398" width="72" height="86" rx="3" fill="{GLASS}" stroke="{NAVY}" stroke-width="{L}"/>'+ln(f'M{x+36} 398V484M{x} 441H{x+72}',L))
        o.append(glare(x+10,432,x+26,408)+glare(x+46,476,x+62,452))
    o.append(f'<circle cx="404" cy="414" r="30" fill="url(#stglow)"/>'+ln('M404 380V392',2.6)+sh('M387 407Q387 391 404 391Q421 391 421 407Z',BL,2.6)+f'<circle cx="404" cy="410" r="4.5" fill="{GLOW}" stroke="{NAVY}" stroke-width="1.8"/>')
    o.append(sh('M370 556V464A35 35 0 0 1 440 464V556Z',BL))
    o.append(f'<circle cx="427" cy="506" r="3.6" fill="#ffffff"/>')
    for d in ('M335 528C320 520 312 504 318 490C330 498 338 512 335 528Z','M335 528C350 520 358 504 352 490C340 498 332 512 335 528Z','M335 528C329 512 329 496 335 482C341 496 341 512 335 528Z'):
        o.append(sh(d,'#5d96e2',2.4))
    o.append(sh('M318 528H352L347 556H323Z',BL,2.6))
    o.append(bush(80,170)+bush(170,150))
    o.append(bush(560,170)+bush(640,150))
    # street lamp
    o.append(f'<circle cx="1290" cy="400" r="46" fill="url(#stglow)"/>')
    o.append(ln('M1340 548V400Q1340 352 1306 352Q1290 352 1290 372',6))
    o.append(sh('M1266 395Q1266 370 1290 370Q1314 370 1314 395Z',BL,2.8)+f'<circle cx="1290" cy="398" r="6" fill="{GLOW}" stroke="{NAVY}" stroke-width="2"/>')
    o.append(sh('M1330 556L1334 538H1346L1350 556Z',NAVY,2))
    o.append(bush(1420,130))
    # market
    o.append(sh('M1480 318H2006V556H1480Z','#ffffff'))
    o.append(f'<rect x="1468" y="306" width="550" height="18" rx="3" fill="#ffffff" stroke="{NAVY}" stroke-width="{L}"/>')
    for x in (1612,1745,1882):
        o.append(f'<circle cx="{x}" cy="318" r="24" fill="url(#stglow)"/>'+ln(f'M{x} 278V292',2.8)+sh(f'M{x-21} 316Q{x-21} 292 {x} 292Q{x+21} 292 {x+21} 316Z',BL,2.8)+f'<circle cx="{x}" cy="317" r="4.5" fill="{GLOW}" stroke="{NAVY}" stroke-width="1.8"/>')
    o.append(f'<rect x="1544" y="341" width="406" height="40" rx="7" fill="#ffffff" stroke="{NAVY}" stroke-width="{L}"/>')
    o.append(f'<text x="1747" y="369" text-anchor="middle" font-family="Montserrat, sans-serif" font-weight="700" font-size="21" letter-spacing="4.6" fill="{NAVY}">MAIN STREET MARKET</text>')
    n=12; x0,x1=1506,1990; w=(x1-x0)/n
    aw=''.join(f'<path d="M{x0+i*w:.1f} 414h{w/2:.1f}v20a{w/4:.2f} {w/4:.2f} 0 0 1-{w/2:.1f} 0z" fill="{BL}"/>' for i in range(n))
    o.append(f'<path d="M{x0} 414H{x1}V434H{x0}Z" fill="#ffffff"/>'+aw)
    scal=''.join(f'a{w/4:.2f} {w/4:.2f} 0 0 1-{w/2:.1f} 0' for _ in range(2*n))
    o.append(ln(f'M{x1} 414V434{scal}V414'))
    o.append(sh(f'M{x0-6} 414Q{x0-6} 398 {x0+10} 398H{x1-10}Q{x1+6} 398 {x1+6} 414Z',BL))
    for x,wd in ((1522,170),(1808,160)):
        o.append(f'<rect x="{x}" y="452" width="{wd}" height="104" fill="{GLASS}" stroke="{NAVY}" stroke-width="{L}"/>')
        for k in range(4):
            px=x+wd*(k+.5)/4
            o.append(ln(f'M{px:.1f} 452V470',1.8)+sh(f'M{px-8:.1f} 478Q{px-8:.1f} 470 {px:.1f} 470Q{px+8:.1f} 470 {px+8:.1f} 478Z','#ffffff',1.8))
        o.append(glare(x+14,516,x+34,484))
        o.append(blob([(x+20+k*(wd-40)/6,514+(k%2)*5,17) for k in range(7)],'url(#stbush)','url(#stbush2)',[(x+wd*.3,546,24),(x+wd*.7,546,24)]))
        o.append(f'<rect x="{x+6}" y="528" width="{wd-12}" height="28" fill="{BL}" stroke="{NAVY}" stroke-width="{L}"/>')
    o.append(f'<rect x="1704" y="452" width="88" height="104" fill="{GLASS}" stroke="{NAVY}" stroke-width="{L}"/>'+ln('M1748 452V556')+ln('M1738 494V512M1758 494V512',3.6)+glare(1716,520,1730,490))
    o.append(bush(2078,150))
    # road and water main (directly under the road, as in the reference)
    o.append('<rect x="-20" y="556" width="2180" height="64" fill="#f6f8fd"/><rect x="-20" y="620" width="2180" height="140" fill="#eef4fd"/>')
    o.append(ln('M-20 556H2160'))
    for x in range(34,2138,154): o.append(f'<path d="M{x} 588H{x+64}" stroke="#7fb0ee" stroke-width="3.4" stroke-linecap="round"/>')
    o.append(f'<rect x="-20" y="620" width="2180" height="32" fill="{BL}"/>'+ln('M-20 620H2160')+ln('M-20 652H2160'))
    o.append('<path class="flow" d="M-20 636H2160" fill="none" stroke="#ffffff" stroke-width="4.5" stroke-linecap="round" stroke-dasharray="22 30"/>')
    # van with speed lines
    o.append(ln('M1184 488H1256',3.2,' stroke-opacity=".6"')+ln('M1192 506H1228',3.2,' stroke-opacity=".6"'))
    o.append(f'<g class="truck">{van(mark)}</g>')
    return '\n'.join(o)

CSS='''@keyframes flow{to{stroke-dashoffset:-104}}
@keyframes drift{to{transform:translateX(60px)}}
.flow{animation:flow 1.8s linear infinite}
.drift{animation:drift 16s ease-in-out infinite alternate}
.drift.slow{animation-duration:22s}
@media(prefers-reduced-motion:reduce){.flow,.drift{animation:none}}'''
