"""Line-art street scene (E3 design): house, ProFlow van, storefront, water main."""
INK='#1c2228'; BL='#0a64e6'; PALE='#d3e4fa'; PALE2='#e9f1fc'; SUN='#ffe3a1'; LEAF='#bcd5f5'
O=(3,2.25)  # print offset for colour, the same on every shape
def fill(shape,f): return shape.replace('/>',f' fill="{f}" transform="translate({O[0]} {O[1]})"/>')
def line(shape): return shape.replace('/>',' class="ln"/>')
def both(shape,f,base=False):
    s=''
    if base: s+=shape.replace('/>',' fill="#ffffff"/>')
    return s+fill(shape,f)+line(shape)
def truck(kind="R", mark="/mark.png"):
    """ProFlow truck, side view facing left, ground at y=116.
    Drawn to real full-size crew-cab proportions (about 42 units per metre):
    5.9 m long, 2 m tall, 3.7 m wheelbase, 0.8 m wheels on 20 in rims."""
    o=[]
    TIRE,RIM='#1c2228','#c3ccd6'
    def arch(x0,x1): return f"L{x0} 97L{x0+2} 80Q{x0+3} 76 {x0+7} 76H{x1-7}Q{x1-3} 76 {x1-2} 80L{x1} 97"
    body=('<path d="M10 97'+arch(20,68)+'H176'+arch(176,224)+
          'H250Q255 97 255 92V59H172L170 37Q169 33 165 33H113Q108 33 105 36L84 57L12 60Q6 60.5 5 64L4 90Q4 97 10 97Z"/>')
    o.append(body.replace('/>',' fill="#ffffff"/>'))
    o.append(line(body))
    for w in ('<path d="M92 55L106 38Q108 36 111 36H131V55Z"/>','<path d="M136 36H162Q165 36 165.5 39L167 55H136Z"/>'):
        o.append(w.replace('/>',f' fill="{PALE}"/>')+line(w))
    o.append(line('<path d="M88 58V95M133.5 55V95M171 59V95M250 61V95"/>').replace('class="ln"','class="ln thin"'))
    o.append(f'<path d="M5 62.5H18L17 65.5H4.8Z" fill="{SUN}"/>')
    o.append(f'<rect x="250.5" y="62" width="3.5" height="10" rx="1" fill="#c8453b"/>')
    o.append(f'<rect x="1.5" y="85" width="19" height="9" rx="2" fill="#4a5462"/><rect x="244" y="87" width="13" height="7" rx="2" fill="#4a5462"/>')
    o.append(f'<rect x="85" y="49" width="8" height="6" rx="1.5" fill="#4a5462"/>')
    o.append(f'<path d="M122 63H128M156 63H162" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    o.append(f'<image href="{mark}" x="99" y="64" width="20" height="20"/>')
    for cx in (44,200):
        o.append(f'<circle cx="{cx}" cy="98.5" r="17.5" fill="{TIRE}"/><circle cx="{cx}" cy="98.5" r="11.5" fill="{RIM}" stroke="{INK}" stroke-width="1.2"/><circle cx="{cx}" cy="98.5" r="6.5" fill="none" stroke="{INK}" stroke-opacity=".45" stroke-width="1"/><circle cx="{cx}" cy="98.5" r="2.6" fill="{INK}"/>')
    return ''.join(o)

def van(mark="/mark.png"):
    """ProFlow step van, side view facing left, ground at y=116 (proportions from Chase's reference):
    short sloped nose, tall flat-roofed box, about 195 long and 120 tall."""
    o=[]
    TIRE,RIM='#1c2228','#c3ccd6'
    F,R=38.6,163.9
    body=(f'<path d="M4 94.5H{F-20.5}A21 21 0 0 1 {F+20.5} 94.5H{R-20.5}A21 21 0 0 1 {R+20.5} 94.5'
          'H190Q194.5 94.5 194.5 90V2Q194.5 -4 188.5 -4H46Q42 -4 41 0L27 43L3.5 55Q0 57 0 61V90Q0 94.5 4 94.5Z"/>')
    o.append(fill(body,LEAF))  # light blue print offset, like the sign and windows
    o.append(body.replace('/>',' fill="#ffffff"/>'))
    o.append(f'<path d="M0.6 60H194V64.5H0.6Z" fill="{BL}"/>')
    o.append(line(body))
    for w in ('<path d="M29.5 41L40.6 4Q41.2 2.5 42.8 2.5H44.5L34.5 41Z"/>','<path d="M39 41L47 11.5Q47.6 9.5 49.6 9.5H60Q61.5 9.5 61.5 11V41Z"/>'):
        o.append(both(w,PALE,True))
    o.append(line('<path d="M66 -3.5V93M34 46V93M66 3H194"/>').replace('class="ln"','class="ln thin"'))
    o.append(f'<path d="M53 51H59" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    o.append(fill('<circle cx="7.5" cy="70" r="3.4"/>',SUN)+f'<circle cx="7.5" cy="70" r="3.4" fill="none" stroke="{INK}" stroke-width="1.2"/>')
    o.append(f'<rect x="-2.5" y="85" width="16" height="9" rx="2" fill="#4a5462"/><rect x="186" y="87.5" width="11" height="7" rx="2" fill="#4a5462"/>')
    # PF mark with the same offset print colour as the rest of the scene (light blue copy nudged down-right, like the market sign)
    o.append(f'<filter id="pfblue" x="0" y="0" width="1" height="1"><feFlood flood-color="{PALE}"/><feComposite in2="SourceAlpha" operator="in"/></filter>')
    o.append(f'<image href="{mark}" x="{112+O[0]}" y="{14+O[1]}" width="34" height="34" filter="url(#pfblue)"/>')
    o.append(f'<image href="{mark}" x="112" y="14" width="34" height="34"/>')
    for cx in (F,R):
        o.append(f'<circle cx="{cx}" cy="98.8" r="17.2" fill="{TIRE}"/><circle cx="{cx}" cy="98.8" r="10" fill="{RIM}" stroke="{INK}" stroke-width="1.2"/><circle cx="{cx}" cy="98.8" r="2.6" fill="{INK}"/>')
    return ''.join(o)

def scene(kind="V"):
    o=[]
    sun='<circle cx="1120" cy="150" r="48"/>'
    o.append(both(sun,SUN))
    cl='<path d="M820 132h112a20 20 0 0 0-22-26 28 28 0 0 0-50-10 22 22 0 0 0-36 12 14 14 0 0 0-4 24z"/>'
    o.append('<g class="drift">'+line(cl)+'</g>')
    o.append(both('<path d="M-10 446C200 416 420 424 640 398C860 370 1040 348 1290 362V586H-10Z"/>',PALE2,True))
    o.append(both('<path d="M-10 500C220 478 440 498 700 468C920 442 1100 456 1290 436V586H-10Z"/>',PALE,True))
    def tree(x,base,r,h):
        # original round canopy; the trunk now runs up to meet the bottom of the leaves
        cy=base-h-r
        c=f'<circle cx="{x}" cy="{cy}" r="{r}"/>'
        # colour first, then the trunk, then the outline, so the trunk meets the leaves above the offset colour
        return c.replace('/>',' fill="#ffffff"/>')+fill(c,LEAF)+line(f'<path d="M{x} {base}V{cy+r}"/>')+line(c)
    for t in ((58,496,22,18),(792,458,22,16),(1168,447,24,18),(1212,446,14,14)): o.append(tree(*t))
    # street + ground
    o.append('<rect x="-10" y="576" width="1300" height="130" fill="#ffffff"/>')
    o.append(line('<path d="M-10 576H1290"/>')+line('<path d="M-10 604H1290"/>'))
    o.append('<rect x="-10" y="605" width="1300" height="100" fill="#f3f6fa"/>')
    for x in range(20,1280,90): o.append(line(f'<path d="M{x} 590H{x+38}"/>').replace('class="ln"','class="ln thin"'))
    # water main + service lines
    for x in (236,970): o.append(f'<rect x="{x}" y="604" width="10" height="38" fill="{BL}"/>'+line(f'<rect x="{x}" y="604" width="10" height="38"/>'))
    o.append(f'<rect x="-10" y="640" width="1300" height="16" rx="8" fill="{BL}"/>'+line('<rect x="-10" y="640" width="1300" height="16" rx="8"/>'))
    o.append('<path class="flow" d="M-10 648H1290" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round" stroke-dasharray="12 26"/>')
    # farmhouse
    o.append(both('<rect x="140" y="486" width="200" height="90"/>','#ffffff',True))
    for x in range(156,340,14): o.append(f'<path d="M{x} 492V576" stroke="{INK}" stroke-opacity=".18" stroke-width="1.2"/>')
    o.append(both('<rect x="298" y="418" width="20" height="44"/>','#ffffff',True))
    o.append(both('<path d="M124 490L240 410L356 490Z"/>',BL,True))
    o.append(both('<circle cx="240" cy="458" r="11"/>',PALE,True))
    for x in (160,284):
        o.append(both(f'<rect x="{x}" y="508" width="36" height="38" rx="2"/>',PALE,True))
        o.append(line(f'<path d="M{x+18} 508V546M{x} 527H{x+36}"/>'))
    o.append(f'<path d="M222 576V540A18 18 0 0 1 258 540V576Z" fill="{BL}"/>'+line('<path d="M222 576V540A18 18 0 0 1 258 540V576Z"/>'))
    # lamp
    shade='<path d="M740 508H764L760 498H744Z"/>'
    o.append(shade.replace('/>',' fill="#ffffff"/>')+fill(shade,SUN)+line('<path d="M752 576V508"/>')+line(shade))
    # storefront
    o.append(both('<rect x="846" y="470" width="260" height="106"/>','#ffffff',True))
    o.append(line('<path d="M838 470H1114"/>')+line('<path d="M842 462H1110V470H842Z"/>'))
    o.append(both('<rect x="882" y="480" width="188" height="22" rx="3"/>',PALE,True))
    o.append(f'<text x="976" y="495.5" text-anchor="middle" font-family="Montserrat, sans-serif" font-weight="700" font-size="10.5" letter-spacing="2.4" fill="{INK}">MAIN STREET MARKET</text>')
    aw=''.join(f'<path d="M{862+i*24} 512h12v20a6 6 0 0 1-12 0z" fill="{BL}"/>' for i in range(10))
    o.append('<path d="M862 512H1090V532H862Z" fill="#ffffff"/>'+aw)
    scal=''.join(f'a6 6 0 0 1-12 0' for _ in range(19))
    o.append(f'<path class="ln" d="M862 512H1090V532{scal}V512"/>')
    for x in (864,1010):
        o.append(both(f'<rect x="{x}" y="544" width="78" height="32"/>',PALE,True))
    o.append(both('<rect x="956" y="540" width="40" height="36"/>',PALE,True)+line('<path d="M976 540V576M970 560H972M980 560H982"/>'))
    if kind=='V': o.append('<g transform="translate(461 458)"><g class="truck">'+van()+'</g></g>')
    else: o.append('<g transform="translate(430 458)"><g class="truck">'+truck(kind)+'</g></g>')
    return '\n'.join(o)
CSS='''.ln{fill:none;stroke:#1c2228;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.thin{stroke-width:1.4;stroke-opacity:.35}
@keyframes flow{to{stroke-dashoffset:-76}}
@keyframes drift{to{transform:translateX(50px)}}
.flow{animation:flow 1.8s linear infinite}
.drift{animation:drift 16s ease-in-out infinite alternate}
@media(prefers-reduced-motion:reduce){.flow,.drift{animation:none}}'''
