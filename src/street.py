"""Line-art street scene, round 6: drawn to match Chase's "Playful Blue Main Street Market" reference
closely, in the reference's own frame (viewBox 0 0 2138 736, ground at y=556)."""
NAVY='#0e2f66'; BL='#0f74e6'; GLASS='#cbe5fd'; GLOW='#fff0c4'; L=3.2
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
    for cx in (840,1085):
        o.append(f'<circle cx="{cx}" cy="518" r="37" fill="{NAVY}"/><circle cx="{cx}" cy="518" r="16" fill="#eef4fd"/><circle cx="{cx}" cy="518" r="6" fill="{NAVY}"/>')
    return ''.join(o)

def scene(mark='/mark.png'):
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
    o.append('<g class="drift">'+cloud(596,160)+'</g>')
    o.append('<g class="drift slow">'+cloud(1700,148)+'</g>')
    o.append(f'<path d="M-20 338C200 328 420 300 600 290C800 280 900 262 1050 260C1250 256 1400 236 1600 226C1800 216 1950 220 2160 236V560H-20Z" fill="url(#sthill1)" stroke="#ffffff" stroke-width="4"/>')
    o.append(f'<path d="M-20 396C400 380 700 390 1000 380C1400 368 1800 390 2160 402V560H-20Z" fill="url(#sthill2)" stroke="#ffffff" stroke-width="4"/>')
    # trees behind everything
    o.append(tree(25,180,285,395,146,22))
    o.append(tree(1222,150,1520,356,1395,22))
    o.append(tree(1928,190,2128,380,2042,20))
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
    o.append(blob([(321,512,11),(349,512,11),(328,498,11),(343,497,11),(335,490,9),(335,512,12)],'#8fb9f0','#6c9fe5',[(335,532,12)]))
    o.append(sh('M316 527H354L350 556H320Z','#8db8ee',2.6))
    o.append(bush(28,184,92)+bush(118,126,52,'#7fb9f0','#5d9ee8'))
    o.append(bush(592,124,102)+bush(517,126,62,'#7fb9f0','#5d9ee8'))
    # street lamp
    o.append(f'<circle cx="1290" cy="400" r="46" fill="url(#stglow)"/>')
    o.append(ln('M1340 548V400Q1340 352 1306 352Q1290 352 1290 372',6))
    o.append(sh('M1266 395Q1266 370 1290 370Q1314 370 1314 395Z',BL,2.8)+f'<circle cx="1290" cy="398" r="6" fill="{GLOW}" stroke="{NAVY}" stroke-width="2"/>')
    o.append(sh('M1330 556L1334 538H1346L1350 556Z',NAVY,2))
    o.append(bush(1364,116,78))
    # market
    o.append(sh('M1480 318H2006V556H1480Z','#ffffff'))
    o.append(f'<rect x="1468" y="306" width="550" height="18" rx="3" fill="#ffffff" stroke="{NAVY}" stroke-width="{L}"/>')
    for x in (1612,1745,1882):
        o.append(f'<circle cx="{x}" cy="322" r="26" fill="url(#stglow)"/>'+ln(f'M{x} 282V298',3)+f'<circle cx="{x}" cy="282" r="5" fill="{BL}" stroke="{NAVY}" stroke-width="2.4"/>'
                 +sh(f'M{x-24} 320Q{x-22} 306 {x-9} 300V296H{x+9}V300Q{x+22} 306 {x+24} 320Z',BL,2.8)+f'<circle cx="{x}" cy="322" r="5" fill="{GLOW}" stroke="{NAVY}" stroke-width="1.8"/>')
    o.append(f'<rect x="1544" y="341" width="406" height="40" rx="7" fill="#ffffff" stroke="{NAVY}" stroke-width="{L}"/>')
    o.append(f'<text x="1747" y="369" text-anchor="middle" font-family="Montserrat, sans-serif" font-weight="700" font-size="21" letter-spacing="4.6" fill="{NAVY}">MAIN STREET MARKET</text>')
    n=21; x0,x1=1502,1992; w=(x1-x0)/n
    stripes=''.join(f'<path d="M{x0+i*w:.1f} 412h{w:.1f}v22a{w/2:.2f} {w/2:.2f} 0 0 1-{w:.1f} 0z" fill="{BL if i%2==0 else '#ffffff'}"/>' for i in range(n))
    o.append(stripes)
    scal=''.join(f'a{w/2:.2f} {w/2:.2f} 0 0 1-{w:.1f} 0' for _ in range(n))
    o.append(ln(f'M{x1} 412V434{scal}V412'))
    o.append(sh(f'M{x0-4} 414Q{x0+2} 396 {x0+22} 396H{x1-22}Q{x1-2} 396 {x1+4} 414Z',BL))
    for x,wd,pend,(px0,pw) in ((1522,152,(1556,1617),(1536,126)),(1817,158,(1848,1890,1932),(1836,122))):
        o.append(f'<rect x="{x}" y="446" width="{wd}" height="110" fill="#f4f7fe" stroke="{NAVY}" stroke-width="{L}"/>')
        for px in pend:
            o.append(ln(f'M{px} 450V466',2,' stroke="#7fb0ee"').replace(f'stroke="{NAVY}" ','')+f'<path d="M{px-9} 476Q{px-9} 466 {px} 466Q{px+9} 466 {px+9} 476Z" fill="#a9cbf4"/>')
        o.append(glare(x+12,520,x+30,492,2.4).replace('#ffffff','#dfeafc'))
        o.append(blob([(px0+18,522,18),(px0+44,512,22),(px0+76,510,22),(px0+104,520,19),(px0+62,522,18)],'#8cc0f3','#6aa8ec',[(px0+40,552,22),(px0+88,552,22)]))
        o.append(f'<rect x="{px0}" y="530" width="{pw}" height="26" fill="#589ee6" stroke="{NAVY}" stroke-width="{L}"/>')
    o.append(f'<rect x="1705" y="450" width="86" height="106" fill="#a5d0fa" stroke="{NAVY}" stroke-width="{L}"/>'+ln('M1748 450V556')+ln('M1739 492V508M1757 492V508',3.6)+glare(1716,520,1730,490))
    o.append(bush(2008,130,72))
    # road and water main (directly under the road, as in the reference)
    o.append('<rect x="-20" y="556" width="2180" height="64" fill="#fafdfe"/><rect x="-20" y="620" width="2180" height="140" fill="#ebf6fe"/>')
    o.append(ln('M-20 556H2160'))
    for x in range(34,2138,154): o.append(f'<path d="M{x} 588H{x+64}" stroke="#7fb0ee" stroke-width="3.4" stroke-linecap="round"/>')
    o.append(f'<rect x="-20" y="620" width="2180" height="32" fill="#1869bf"/>'+ln('M-20 620H2160')+ln('M-20 652H2160'))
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
