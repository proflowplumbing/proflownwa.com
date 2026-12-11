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
    o.append(line('<path d="M66 -3.5V93M34 46V74M66 3H194"/>').replace('class="ln"','class="ln thin"'))
    o.append(f'<path d="M53 51H59" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    o.append(fill('<circle cx="7.5" cy="70" r="3.4"/>',SUN)+f'<circle cx="7.5" cy="70" r="3.4" fill="none" stroke="{INK}" stroke-width="1.2"/>')
    o.append(f'<rect x="-2.5" y="85" width="16" height="9" rx="2" fill="#4a5462"/><rect x="186" y="87.5" width="11" height="7" rx="2" fill="#4a5462"/>')
    # PF mark with the same offset print colour as the rest of the scene (light blue copy nudged down-right, like the market sign)
    o.append(f'<filter id="pfblue" x="0" y="0" width="1" height="1"><feFlood flood-color="{PALE}"/><feComposite in2="SourceAlpha" operator="in"/></filter>')
    o.append(f'<image href="{mark}" x="{112+O[0]}" y="{14+O[1]}" width="34" height="34" filter="url(#pfblue)"/>')
    o.append(f'<image href="{mark}" x="112" y="14" width="34" height="34"/>')
    for cx in (F,R):
        o.append(fill(f'<circle cx="{cx}" cy="98.8" r="17.2"/>',LEAF))
        o.append(f'<circle cx="{cx}" cy="98.8" r="17.2" fill="{TIRE}"/><circle cx="{cx}" cy="98.8" r="10" fill="{RIM}" stroke="{INK}" stroke-width="1.2"/><circle cx="{cx}" cy="98.8" r="2.6" fill="{INK}"/>')
    return ''.join(o)

def tech():
    """A ProFlow tech walking left toward the house with a toolbox. Feet at y=0, about 56 tall.
    Built from the scene's own parts: 2px ink outline, flat fill, light offset print colour.
    No facial features on purpose."""
    o=[]
    PANTS='#4a5462'
    def limb(d,col,w):
        # an outlined thick stroke: offset colour, ink outline, then the fill colour inside
        return (f'<path d="{d}" stroke="{LEAF}" stroke-width="{w+4}" stroke-linecap="round" stroke-linejoin="round" fill="none" transform="translate({O[0]} {O[1]})"/>'
                f'<path d="{d}" stroke="{INK}" stroke-width="{w+4}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
                f'<path d="{d}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')
    def solid(shape,col):
        return fill(shape,LEAF)+shape.replace('/>',f' fill="{col}"/>')+line(shape)
    # far arm swings forward, behind the body
    o.append(limb('M-2 -37L-9 -27',BL,4.5))
    # legs mid-stride
    o.append(limb('M2.5 -22L6.5 -4',PANTS,5.5))
    o.append(limb('M-2.5 -22L-8 -4',PANTS,5.5))
    # boots
    o.append(solid('<path d="M-14 0V-1.5Q-14 -5 -10.5 -5H-5.5V0Z"/>',INK))
    o.append(solid('<path d="M2.5 0V-1.5Q2.5 -5 6 -5H10V0Z"/>',INK))
    # shirt
    o.append(solid('<path d="M-6 -42H6Q8.5 -42 8.5 -39.5V-21H-8.5V-39.5Q-8.5 -42 -6 -42Z"/>',BL))
    # head and cap
    o.append(solid('<circle cx="-0.5" cy="-49.5" r="6.2"/>','#ffffff'))
    cap='<path d="M-6.7 -50.2A6.2 6.2 0 0 1 5.7 -50.2Z"/>'
    o.append(cap.replace('/>',f' fill="{BL}"/>')+line(cap))
    o.append(f'<path d="M-6.7 -50.2H-11" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    # near arm down at the side, carrying the toolbox
    o.append(limb('M3.5 -38L5 -24',BL,4.5))
    o.append(line('<path d="M1.5 -19.5V-22.5Q1.5 -24.5 3.5 -24.5H8Q10 -24.5 10 -22.5V-19.5"/>'))
    o.append(solid('<rect x="-1.5" y="-19.5" width="14" height="10" rx="1.5"/>',SUN))
    o.append(line('<path d="M-1.5 -15.5H12.5"/>').replace('class="ln"','class="ln thin"'))
    return ''.join(o)

def toon():
    """Mock only: a ProFlow tech drawn in the big-head cartoon style of Chase's reference sheet
    (oversized cap and head, big eyes, skinny limbs, chunky sneakers), kept to the scene's palette,
    2px line and light offset. Standing and waving, wrench in the other hand. Feet at y=0, about 76 tall."""
    o=[]
    PANTS='#4a5462'; SKIN='#f4c7a1'; STEEL='#c3ccd6'
    def limb(d,col,w,off=True):
        r=''
        if off: r+=f'<path d="{d}" stroke="{LEAF}" stroke-width="{w+4}" stroke-linecap="round" stroke-linejoin="round" fill="none" transform="translate({O[0]} {O[1]})"/>'
        return r+(f'<path d="{d}" stroke="{INK}" stroke-width="{w+4}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
                  f'<path d="{d}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')
    def solid(shape,col,off=True):
        return (fill(shape,LEAF) if off else '')+shape.replace('/>',f' fill="{col}"/>')+line(shape)
    # hanging arm with a wrench
    o.append(limb('M-11 -40L-14 -28',SKIN,3.2))
    o.append(limb('M-14.5 -27L-16.5 -15',STEEL,2.2,False))
    o.append(solid('<path d="M-19.5 -15.5A3.6 3.6 0 1 0 -13.5 -13.8L-15.6 -14.8L-16.3 -12.5Z"/>',STEEL,False))
    o.append(solid('<circle cx="-14.3" cy="-27" r="2.7"/>',SKIN,False))
    # legs and sneakers
    o.append(limb('M-4.5 -27L-5.5 -6',PANTS,5.5))
    o.append(limb('M4.5 -27L6.5 -6',PANTS,5.5))
    o.append(solid('<path d="M-13 0H-1V-2.5Q-1 -6.5 -4.5 -6.5H-8.5Q-13 -6.5 -13 -2Z"/>','#ffffff'))
    o.append(solid('<path d="M2.5 0H15Q15 -5.5 10.5 -6.5H6Q2.5 -6.5 2.5 -2.5Z"/>','#ffffff'))
    o.append(f'<path d="M-12.5 -1.5H-1.5M3 -1.5H14.5" stroke="{BL}" stroke-width="1.6"/>')
    # shirt
    o.append(solid('<path d="M-8 -46H8Q11.5 -46 12 -42.5L12.8 -25H-12.8L-12 -42.5Q-11.5 -46 -8 -46Z"/>',BL))
    o.append(line('<path d="M-12.6 -30H12.6"/>').replace('class="ln"','class="ln thin"'))
    # waving arm: short sleeve, bent elbow, open hand
    o.append(limb('M11 -42L18.5 -47L20 -58',SKIN,3.2))
    o.append(solid('<path d="M9 -45.5L13.5 -48.5L16 -44L11.5 -41Z"/>',BL,False))
    o.append(solid('<ellipse cx="16.9" cy="-59.4" rx="1.6" ry="2.6" transform="rotate(-35 16.9 -59.4)"/>',SKIN,False))
    o.append(solid('<ellipse cx="20.4" cy="-61.6" rx="3.5" ry="4.6" transform="rotate(10 20.4 -61.6)"/>',SKIN,False))
    o.append(f'<path d="M19.6 -65.2V-62.6M21.8 -64.9L21.4 -62.4" stroke="{INK}" stroke-width="1" stroke-linecap="round"/>')
    o.append(f'<path d="M24 -65L26 -66.6M25.4 -61.6H28" stroke="{INK}" stroke-width="1.3" stroke-linecap="round"/>')
    # big head: ear, face, hair, oversized cap
    o.append(solid('<circle cx="10.3" cy="-57" r="2.9"/>',SKIN,False))
    o.append(solid('<ellipse cx="-0.5" cy="-58" rx="12" ry="12.5"/>',SKIN))
    o.append(f'<path d="M5 -67Q12.5 -66.5 12.2 -58.5L9.6 -61.2L8.4 -57.8Q7.5 -63 5 -67Z" fill="{INK}"/>')
    o.append(f'<path d="M-11.6 -61.5Q-11 -66 -8 -66.5L-7.6 -62.6L-5.2 -65.6L-3.8 -62.8L-2 -65.8Z" fill="{INK}"/>')
    cap='<path d="M-13.5 -63.5Q-13 -77 0 -77Q13 -77 13.5 -63.5Z"/>'
    o.append(solid(cap,BL))
    o.append(solid('<path d="M-13.5 -63.5Q-22 -64 -25.5 -60.5Q-18 -58.3 -10 -61.2Z"/>',BL,False))
    o.append(line('<path d="M-2 -76.6Q-5 -70 -4 -63.5"/>').replace('class="ln"','class="ln thin"'))
    o.append(solid('<circle cx="0" cy="-77.2" r="1.4"/>',BL,False))
    # face: big eyes, brows, nose, open smile
    for ex in (-6.5,1.5):
        o.append(f'<ellipse cx="{ex}" cy="-56.6" rx="2.7" ry="3.4" fill="#ffffff" stroke="{INK}" stroke-width="1.3"/><circle cx="{ex-0.7}" cy="-56.1" r="1.5" fill="{INK}"/>')
    o.append(f'<path d="M-9 -61.4Q-6.6 -62.9 -4.2 -61.7M-0.8 -61.7Q1.6 -62.9 4 -61.4" stroke="{INK}" stroke-width="1.4" stroke-linecap="round" fill="none"/>')
    o.append(f'<path d="M-2.6 -54Q-4 -52.6 -2.3 -52.1" stroke="{INK}" stroke-width="1.2" stroke-linecap="round" fill="none"/>')
    o.append(f'<path d="M-7 -50.6Q-2.6 -50.2 1.6 -51Q0.6 -46.6 -3 -46.6Q-6.2 -46.8 -7 -50.6Z" fill="{INK}"/><path d="M-4.8 -47.4Q-3 -48.8 -0.8 -47.6Q-2.4 -46.7 -3.2 -46.7Q-4.4 -46.7 -4.8 -47.4Z" fill="#e8838a"/>')
    return ''.join(o)

def scene(kind="V",people=False):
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
    if people=='toon': o.append('<g transform="translate(424 576)">'+toon()+'</g>')
    elif people: o.append('<g transform="translate(418 576) scale(1.12)">'+tech()+'</g>')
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
