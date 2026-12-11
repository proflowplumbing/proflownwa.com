"""Line-art street scene, round 5 (from Chase's "Playful Blue Main Street Market" reference):
navy line, all-blue palette, fluffy two-tone trees and bushes, cargo van, curved street lamp,
market with lights, sign, awning, display windows and planters. Same frame as before: viewBox 0 340 1280 356."""
NAVY='#173f80'; BL='#0a64e6'; MID='#2f72d6'
SKY='#f7faff'; HILL1='#e6effc'; HILL2='#c8dcf8'
LEAF='#b7d3f6'; LEAF2='#8fbaf0'; BUSH='#93bdf1'; BUSH2='#6a9fe6'
GLASS='#d6e6fb'; GLOW='#fff1c9'
_n=[0]
def uid(p): _n[0]+=1; return f'st{p}{_n[0]}'

def blob(circles, base, shade, shade_circles):
    """Fluffy cloud shape: union of circles with a 2px navy rim, plus darker lobes clipped inside."""
    cid=uid('c')
    o=''.join(f'<circle cx="{x}" cy="{y}" r="{r+2}" fill="{NAVY}"/>' for x,y,r in circles)
    o+=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{base}"/>' for x,y,r in circles)
    clip=''.join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x,y,r in circles)
    o+=f'<clipPath id="{cid}">{clip}</clipPath><g clip-path="url(#{cid})">'
    o+=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{shade}"/>' for x,y,r in shade_circles)
    # soft highlight edge where the shade meets the light leaves
    return o+'</g>'

def tree(x, top, w):
    """Fluffy canopy centred on x, top of leaves near `top`, about w wide; forked trunk to the ground."""
    s=w/120
    cy=top+46*s
    trunk=(f'<path d="M{x-4*s} 576L{x-3*s} {cy+20*s}L{x-16*s} {cy+2*s}L{x-12*s} {cy-2*s}L{x} {cy+12*s}'
           f'L{x+11*s} {cy-4*s}L{x+15*s} {cy}L{x+4*s} {cy+20*s}L{x+5*s} 576Z" fill="{MID}" stroke="{NAVY}" stroke-width="2" stroke-linejoin="round"/>')
    C=[(x-34*s,cy+8*s,24*s),(x-14*s,cy-18*s,28*s),(x+16*s,cy-16*s,26*s),(x+36*s,cy+8*s,23*s),(x,cy+14*s,26*s),(x-22*s,cy+22*s,18*s),(x+22*s,cy+22*s,18*s)]
    S=[(x-38*s,cy+46*s,24*s),(x-12*s,cy+50*s,24*s),(x+14*s,cy+48*s,24*s),(x+40*s,cy+42*s,22*s)]
    return trunk+blob(C,LEAF,LEAF2,S)

def bush(x, w, h=None):
    s=w/80
    C=[(x-24*s,576-10*s,16*s),(x-6*s,576-22*s,20*s),(x+16*s,576-16*s,18*s),(x+30*s,576-6*s,12*s),(x-34*s,576-2*s,10*s)]
    C=[(a,b,r) for a,b,r in C]
    S=[(x-30*s,576+6*s,14*s),(x-8*s,576+8*s,16*s),(x+16*s,576+6*s,15*s),(x+34*s,576+6*s,12*s)]
    return f'<g>{blob(C,BUSH,BUSH2,S)}</g>'

def cloud(x,y,s=1):
    d=(f'M{x} {y}h{120*s}a{14*s} {14*s} 0 0 0-{12*s}-{24*s}a{18*s} {18*s} 0 0 0-{26*s}-{10*s}'
       f'a{26*s} {26*s} 0 0 0-{48*s}-{4*s}a{16*s} {16*s} 0 0 0-{24*s}{14*s}a{12*s} {12*s} 0 0 0-{10*s} {24*s}z')
    return f'<path d="{d}" fill="#ffffff" stroke="#5c9ae8" stroke-width="2" stroke-linejoin="round"/>'

def van(mark):
    """Cargo van facing left, front at x=0, ground at y=0, about 236 long and 108 tall."""
    o=[]
    F,R=50,190
    body=(f'M10 -12H{F-24.5}A24.5 24.5 0 0 1 {F+24.5} -12H{R-24.5}A24.5 24.5 0 0 1 {R+24.5} -12H228Q234 -12 234 -18V-100Q234 -106 228 -106'
          'H80Q72 -106 68 -100L44 -64Q41 -60 35 -58.5L11 -52Q3 -50 3 -42V-20Q3 -12 10 -12Z')
    o.append(f'<path d="{body}" fill="#ffffff"/>')
    cid=uid('v')
    o.append(f'<clipPath id="{cid}"><path d="{body}"/></clipPath><g clip-path="url(#{cid})">')
    o.append(f'<path d="M0 -40H236V-34H0Z" fill="{BL}"/>')
    o.append(f'<path d="M0 -40H236M0 -34H236" stroke="{NAVY}" stroke-width="1" stroke-opacity=".5"/>')
    o.append('</g>')
    o.append(f'<path d="{body}" fill="none" stroke="{NAVY}" stroke-width="2" stroke-linejoin="round"/>')
    # windows: windshield sliver and cab side window, with a glare stroke
    o.append(f'<path d="M45.5 -63L67.5 -97.5Q68.5 -99 70.5 -99H72L50.5 -63Z" fill="{GLASS}" stroke="{NAVY}" stroke-width="1.6" stroke-linejoin="round"/>')
    o.append(f'<path d="M56 -63L76 -95Q77 -97 79 -97H99Q101 -97 101 -95V-65Q101 -63 99 -63Z" fill="{GLASS}" stroke="{NAVY}" stroke-width="2" stroke-linejoin="round"/>')
    o.append('<path d="M84 -92L74 -72M92 -92L87 -82" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round"/>')
    # panel lines, handle, mirror
    o.append(f'<path d="M106 -104V-14M150 -104V-14" stroke="{NAVY}" stroke-width="1.4" stroke-opacity=".55"/>')
    o.append(f'<path d="M88 -56H97M138 -56H145" stroke="{NAVY}" stroke-width="2.4" stroke-linecap="round"/>')
    o.append(f'<path d="M50 -70H58V-62H50Z" fill="{NAVY}"/>')
    # headlight, bumpers
    o.append(f'<path d="M4 -47H15Q18 -47 18 -44V-42Q18 -39 15 -39H4Z" fill="{GLOW}" stroke="{NAVY}" stroke-width="1.6"/>')
    o.append(f'<rect x="-1" y="-22" width="22" height="9" rx="4" fill="{BL}" stroke="{NAVY}" stroke-width="1.6"/>')
    o.append(f'<rect x="224" y="-22" width="13" height="9" rx="4" fill="{BL}" stroke="{NAVY}" stroke-width="1.6"/>')
    # PF mark tinted navy
    fid=uid('pf')
    o.append(f'<filter id="{fid}" x="0" y="0" width="1" height="1"><feFlood flood-color="{NAVY}"/><feComposite in2="SourceAlpha" operator="in"/></filter>')
    o.append(f'<image href="{mark}" x="168" y="-96" width="40" height="40" filter="url(#{fid})"/>')
    for cx in (F,R):
        o.append(f'<circle cx="{cx}" cy="-17.5" r="17.5" fill="{NAVY}"/><circle cx="{cx}" cy="-17.5" r="8.5" fill="#eaf2fd"/><circle cx="{cx}" cy="-17.5" r="3" fill="{NAVY}"/>')
    return ''.join(o)

def scene(mark='/mark.png'):
    _n[0]=0
    o=[]
    o.append(f'<defs><linearGradient id="sth1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{HILL1}"/><stop offset="1" stop-color="#f3f7fe"/></linearGradient>'
             f'<linearGradient id="sth2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{HILL2}"/><stop offset="1" stop-color="#e9f1fc"/></linearGradient>'
             f'<radialGradient id="stglow"><stop offset="0" stop-color="#ffe7a3" stop-opacity=".9"/><stop offset="1" stop-color="#ffe7a3" stop-opacity="0"/></radialGradient></defs>')
    o.append(f'<rect x="-10" y="330" width="1300" height="260" fill="{SKY}"/>')
    o.append('<g class="drift">'+cloud(330,396,.9)+'</g>')
    o.append('<g class="drift slow">'+cloud(1010,384,.85)+'</g>')
    # hills: soft gradients, a thin white rim, no outline
    o.append('<path d="M-10 470C160 448 300 456 420 438C560 418 640 404 760 410C900 418 980 396 1100 392C1180 390 1240 400 1290 410V580H-10Z" fill="url(#sth1)" stroke="#ffffff" stroke-width="2"/>')
    o.append('<path d="M-10 512C180 494 360 506 560 488C760 470 940 478 1120 462C1200 455 1250 458 1290 462V580H-10Z" fill="url(#sth2)" stroke="#ffffff" stroke-width="2"/>')
    # trees behind the buildings
    o.append(tree(78,414,118))
    o.append(tree(838,398,132))
    o.append(tree(1232,420,104))
    # house
    o.append(f'<rect x="294" y="412" width="22" height="44" fill="#ffffff" stroke="{NAVY}" stroke-width="2"/><rect x="290" y="406" width="30" height="8" rx="1.5" fill="#ffffff" stroke="{NAVY}" stroke-width="2"/>')
    o.append(f'<rect x="130" y="482" width="226" height="94" fill="#ffffff" stroke="{NAVY}" stroke-width="2"/>')
    for x in range(146,356,16): o.append(f'<path d="M{x} 486V576" stroke="{NAVY}" stroke-opacity=".12" stroke-width="1.2"/>')
    o.append(f'<path d="M116 484L243 402L370 484Z" fill="{BL}" stroke="{NAVY}" stroke-width="2" stroke-linejoin="round"/>')
    o.append(f'<path d="M134 478L243 408" stroke="#ffffff" stroke-opacity=".35" stroke-width="2" stroke-linecap="round"/>')
    o.append(f'<circle cx="243" cy="452" r="14" fill="#ffffff" stroke="{NAVY}" stroke-width="2"/><circle cx="243" cy="452" r="9.5" fill="{GLASS}" stroke="{NAVY}" stroke-width="1.4"/><path d="M243 442.5V461.5M233.5 452H252.5" stroke="{NAVY}" stroke-width="1.4"/>')
    for x in (150,294):
        o.append(f'<rect x="{x}" y="500" width="42" height="44" rx="2" fill="{GLASS}" stroke="{NAVY}" stroke-width="2"/><path d="M{x+21} 500V544M{x} 522H{x+42}" stroke="{NAVY}" stroke-width="2"/><path d="M{x+6} 518L{x+15} 506M{x+27} 540L{x+36} 528" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/>')
    o.append(f'<circle cx="243" cy="514" r="16" fill="url(#stglow)"/><path d="M234 512Q234 503 243 503Q252 503 252 512Z" fill="{BL}" stroke="{NAVY}" stroke-width="1.6"/><path d="M243 498V503" stroke="{NAVY}" stroke-width="1.6"/>')
    o.append(f'<path d="M226 576V538A17 17 0 0 1 260 538V576Z" fill="{BL}" stroke="{NAVY}" stroke-width="2"/><circle cx="253" cy="558" r="1.8" fill="#ffffff"/>')
    for d in ('M203 561C196 556 193 548 196 541C202 546 205 553 203 561Z','M203 561C210 556 213 548 210 541C204 546 201 553 203 561Z','M203 561C200 552 200 543 203 536C206 543 206 552 203 561Z'):
        o.append(f'<path d="{d}" fill="{BUSH2}" stroke="{NAVY}" stroke-width="1.5" stroke-linejoin="round"/>')
    o.append(f'<path d="M196 576L193 560H213L210 576Z" fill="{BL}" stroke="{NAVY}" stroke-width="1.6" stroke-linejoin="round"/>')
    o.append(bush(66,96))
    o.append(bush(392,92))
    # street lamp: curved arm, hood, warm glow
    o.append(f'<circle cx="772" cy="482" r="22" fill="url(#stglow)"/>')
    o.append(f'<path d="M800 574V482Q800 462 784 462Q772 462 772 470" fill="none" stroke="{NAVY}" stroke-width="3.5" stroke-linecap="round"/>')
    o.append(f'<path d="M760 480Q760 469 772 469Q784 469 784 480Z" fill="{BL}" stroke="{NAVY}" stroke-width="1.8" stroke-linejoin="round"/><circle cx="772" cy="482" r="3" fill="{GLOW}" stroke="{NAVY}" stroke-width="1.2"/>')
    o.append(f'<path d="M794 576L796 566H804L806 576Z" fill="{NAVY}"/>')
    # market
    o.append(f'<rect x="892" y="478" width="306" height="98" fill="#ffffff" stroke="{NAVY}" stroke-width="2"/>')
    o.append(f'<rect x="884" y="468" width="322" height="11" rx="2" fill="#ffffff" stroke="{NAVY}" stroke-width="2"/>')
    for x in (966,1046,1126):
        o.append(f'<circle cx="{x}" cy="466" r="12" fill="url(#stglow)"/><path d="M{x} 468V458" stroke="{NAVY}" stroke-width="2"/><path d="M{x-11} 460Q{x-11} 447 {x} 447Q{x+11} 447 {x+11} 460Z" fill="{BL}" stroke="{NAVY}" stroke-width="1.8" stroke-linejoin="round"/><path d="M{x} 443V447" stroke="{NAVY}" stroke-width="1.8"/><circle cx="{x}" cy="461" r="2.6" fill="{GLOW}" stroke="{NAVY}" stroke-width="1.1"/>')
    o.append(f'<rect x="930" y="486" width="230" height="22" rx="4" fill="#ffffff" stroke="{NAVY}" stroke-width="2"/>')
    o.append(f'<text x="1045" y="501.5" text-anchor="middle" font-family="Montserrat, sans-serif" font-weight="700" font-size="10.5" letter-spacing="2.4" fill="{NAVY}">MAIN STREET MARKET</text>')
    # awning: rounded top bar, stripes, scallops
    n=12; w=(1190-900)/n
    aw=''.join(f'<path d="M{900+i*w:.1f} 520h{w/2:.1f}v14a{w/4:.2f} {w/4:.2f} 0 0 1-{w/2:.1f} 0z" fill="{BL}"/>' for i in range(n))
    o.append(f'<path d="M900 520H1190V534H900Z" fill="#ffffff"/>'+aw)
    scal=''.join(f'a{w/4:.2f} {w/4:.2f} 0 0 1-{w/2:.1f} 0' for _ in range(2*n))
    o.append(f'<path d="M1190 520V534{scal}V520" fill="none" stroke="{NAVY}" stroke-width="2" stroke-linejoin="round"/><path d="M896 520Q896 513 903 513H1187Q1194 513 1194 520Z" fill="{BL}" stroke="{NAVY}" stroke-width="2" stroke-linejoin="round"/>')
    # display windows with pendant lights and planters
    for x in (908,1088):
        o.append(f'<rect x="{x}" y="546" width="94" height="30" fill="{GLASS}" stroke="{NAVY}" stroke-width="2"/>')
        for k in range(4):
            px=x+14+k*22
            o.append(f'<path d="M{px} 546V553" stroke="{NAVY}" stroke-width="1.2"/><path d="M{px-4} 557Q{px-4} 553 {px} 553Q{px+4} 553 {px+4} 557Z" fill="#ffffff" stroke="{NAVY}" stroke-width="1.2"/>')
        o.append(blob([(x+10,567,5),(x+20,564.5,6),(x+31,566,5.5),(x+42,564,6),(x+53,566,5.5),(x+64,564.5,6),(x+75,566,5.5),(x+85,567,5)],BUSH,BUSH2,[(x+28,573,6),(x+60,573,6)]))
        o.append(f'<rect x="{x-2}" y="568" width="98" height="8" fill="{BL}" stroke="{NAVY}" stroke-width="2"/>')
    o.append(f'<rect x="1022" y="542" width="46" height="34" fill="{GLASS}" stroke="{NAVY}" stroke-width="2"/><path d="M1045 542V576" stroke="{NAVY}" stroke-width="2"/><path d="M1040 558V564M1050 558V564" stroke="{NAVY}" stroke-width="2" stroke-linecap="round"/><path d="M1028 566L1036 550" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/>')
    o.append(bush(862,78))
    o.append(bush(1240,84))
    # road, water main, service lines
    o.append(f'<rect x="-10" y="576" width="1300" height="28" fill="#fbfcff"/><rect x="-10" y="604" width="1300" height="110" fill="#eef4fc"/>')
    o.append(f'<path d="M-10 576H1290" stroke="{NAVY}" stroke-width="2"/>')
    for x in range(20,1280,90): o.append(f'<path d="M{x} 590H{x+40}" stroke="#7fb0ee" stroke-width="2" stroke-linecap="round"/>')
    o.append(f'<path d="M-10 604H1290" stroke="{NAVY}" stroke-opacity=".25" stroke-width="1.4"/>')
    for x in (238,1040): o.append(f'<rect x="{x}" y="604" width="10" height="38" fill="{BL}" stroke="{NAVY}" stroke-width="2"/>')
    o.append(f'<rect x="-10" y="640" width="1300" height="16" rx="8" fill="{BL}" stroke="{NAVY}" stroke-width="2"/>')
    o.append('<path class="flow" d="M-10 648H1290" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round" stroke-dasharray="12 26"/>')
    # van, with two speed lines behind it
    o.append(f'<path d="M700 540H736M708 550H726" stroke="{NAVY}" stroke-width="2" stroke-linecap="round" stroke-opacity=".55"/>')
    o.append(f'<g transform="translate(452 576)"><g class="truck">{van(mark)}</g></g>')
    return '\n'.join(o)

CSS='''@keyframes flow{to{stroke-dashoffset:-76}}
@keyframes drift{to{transform:translateX(40px)}}
.flow{animation:flow 1.8s linear infinite}
.drift{animation:drift 16s ease-in-out infinite alternate}
.drift.slow{animation-duration:22s}
@media(prefers-reduced-motion:reduce){.flow,.drift{animation:none}}'''
