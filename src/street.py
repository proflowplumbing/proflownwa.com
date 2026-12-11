"""Line-art street scene (E3 design): house, ProFlow truck, storefront, water main."""
INK='#1c2228'; BL='#0a64e6'; PALE='#d3e4fa'; PALE2='#e9f1fc'; SUN='#ffe3a1'; LEAF='#bcd5f5'
O=(4,3)  # print offset for colour
def fill(shape,f): return shape.replace('/>',f' fill="{f}" transform="translate({O[0]} {O[1]})"/>')
def line(shape): return shape.replace('/>',' class="ln"/>')
def both(shape,f,base=False):
    s=''
    if base: s+=shape.replace('/>',' fill="#ffffff"/>')
    return s+fill(shape,f)+line(shape)
def scene():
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
        return line(f'<path d="M{x} {base}V{cy+r}"/>')+both(f'<circle cx="{x}" cy="{cy}" r="{r}"/>',LEAF,True)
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
    o.append(line('<path d="M206 506H274"/>'))
    # lamp
    o.append(line('<path d="M752 576V508"/>')+both('<path d="M740 508H764L760 498H744Z"/>',SUN,True))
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
    # pickup truck: real proportions, no rack, plain livery
    o.append('<g transform="translate(430 458)"><g class="truck">')
    body='<path d="M12 96H250Q256 96 256 90V58H164V36Q164 30 158 30H108Q102 30 99 35L83 58H16Q8 58 7 65L6 90Q6 96 12 96Z"/>'
    o.append(body.replace('/>',' fill="#ffffff"/>'))
    o.append(f'<path d="M6 84H256V88H6Z" fill="{BL}"/>')
    for cx in (50,212): o.append(f'<path d="M{cx-25} 96A25 25 0 0 1 {cx+25} 96Z" fill="#ffffff"/>')
    o.append(line(body))
    o.append(both('<path d="M90 56L102 38Q104 35 108 35H128V56Z"/>',PALE,True))
    o.append(both('<path d="M134 35H155Q159 35 159 39V56H134Z"/>',PALE,True))
    o.append(line('<path d="M131 58V94M164 58V94M86 60V94M170 64H250M250 60V94"/>').replace('class="ln"','class="ln thin"'))
    o.append(line('<path d="M120 64H126M152 64H158"/>'))
    o.append(f'<rect x="6" y="66" width="7" height="6" rx="1.5" fill="{SUN}"/>')
    o.append('<image href="/mark.png" x="97" y="61" width="20" height="20"/>')
    for cx in (50,212):
        o.append(f'<path class="ln" d="M{cx-25} 96A25 25 0 0 1 {cx+25} 96"/>')
        o.append(f'<circle cx="{cx}" cy="98" r="18" fill="{INK}"/><circle cx="{cx}" cy="98" r="10" fill="#e9eef4"/><circle cx="{cx}" cy="98" r="3" fill="{INK}"/>')
    o.append('</g></g>')
    return '\n'.join(o)
CSS='''.ln{fill:none;stroke:#1c2228;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.thin{stroke-width:1.4;stroke-opacity:.35}
@keyframes flow{to{stroke-dashoffset:-76}}
@keyframes drift{to{transform:translateX(50px)}}
.flow{animation:flow 1.8s linear infinite}
.drift{animation:drift 16s ease-in-out infinite alternate}
@media(prefers-reduced-motion:reduce){.flow,.drift{animation:none}}'''
