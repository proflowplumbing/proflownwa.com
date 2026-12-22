/* ProFlow shared script: mobile menu, call bar, ZIP checker, forms, old-link redirects */
(()=>{
const $=id=>document.getElementById(id);
/* old one-page links (proflownwa.com/#careers) land on the new pages */
const old={'#services':'/residential/','#areas':'/service-areas/','#about':'/about/','#reviews':'/about/#reviews','#careers':'/careers/','#apply':'/careers/#apply','#faq':'/faq/','#contact':'/requestservice/'};
if((location.pathname==='/'||location.pathname==='/index.html')&&old[location.hash])location.replace(old[location.hash]);
/* mobile menu */
const hd=document.querySelector('header'),mb=$('menu');
const setMenu=o=>{hd.classList.toggle('open',o);mb.setAttribute('aria-expanded',o);document.body.classList.toggle('menu-open',o);
  if(o)document.documentElement.style.setProperty('--hdh',hd.getBoundingClientRect().bottom+'px');else setTimeout(()=>{if(!hd.classList.contains('open'))setSub(false)},450)};
/* Services opens in place inside the phone menu */
const msv=document.querySelector('.msv'),setSub=o=>{if(msv){msv.setAttribute('aria-expanded',o);msv.parentNode.classList.toggle('on',o)}};
if(msv)msv.addEventListener('click',()=>setSub(msv.getAttribute('aria-expanded')!=='true'));
if(mb)mb.addEventListener('click',()=>setMenu(!hd.classList.contains('open')));
document.querySelectorAll('.mlist>.msv,.mlist>a,.mnav .mcta .btn').forEach((n,i)=>{n.classList.add('mi');n.style.setProperty('--i',i)});
matchMedia('(min-width:1001px)').addEventListener('change',e=>{if(e.matches&&hd.classList.contains('open'))setMenu(false)});
/* Services dropdown: opens on hover (with a short grace period) or click; Esc / outside click closes */
const dd=document.querySelector('.dd'),ddb=dd&&dd.querySelector('.ddb');
if(dd){let t;const set=o=>{clearTimeout(t);dd.classList.toggle('open',o);ddb.setAttribute('aria-expanded',o)};
  const hover=matchMedia('(hover:hover)');
  dd.addEventListener('mouseenter',()=>{if(hover.matches)set(true)});
  dd.addEventListener('mouseleave',()=>{if(hover.matches){clearTimeout(t);t=setTimeout(()=>set(false),180)}});
  ddb.addEventListener('click',()=>set(!dd.classList.contains('open')));
  document.addEventListener('click',e=>{if(!dd.contains(e.target))set(false)});
  dd.addEventListener('focusout',e=>{if(!dd.contains(e.relatedTarget))set(false)});
  document.addEventListener('keydown',e=>{if(e.key==='Escape'&&dd.classList.contains('open')){set(false);ddb.focus()}});}
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&hd.classList.contains('open')){setMenu(false);mb.focus()}});
document.querySelectorAll('.mnav a').forEach(a=>a.addEventListener('click',()=>setMenu(false)));
/* tapping the dimmed page behind the menu closes it */
hd.addEventListener('click',e=>{if(e.target===hd&&hd.classList.contains('open'))setMenu(false)});
/* soft tile behind the main links: rests on the current page, slides to the link being pointed at */
const mn=hd.querySelector('nav[aria-label=Main]');
if(mn){const g=document.createElement('span');g.className='glide';mn.prepend(g);
  const ls=[...mn.querySelectorAll(':scope>a,.ddb')],cur=ls.find(l=>l.matches('[aria-current=page],[data-current]'));let at=null;
  const place=()=>{const t=at||cur;g.classList.toggle('on',!!t);if(t){const r=t.getBoundingClientRect();g.style.width=r.width+'px';g.style.transform=`translateX(${r.left-mn.getBoundingClientRect().left}px)`}};
  ls.forEach(l=>{const z=l.classList.contains('ddb')?l.parentNode:l;
    z.addEventListener('mouseenter',()=>{at=l;place()});z.addEventListener('mouseleave',()=>{at=null;setTimeout(()=>{if(!at)place()},120)});
    l.addEventListener('focus',()=>{at=l;place()});l.addEventListener('blur',()=>{at=null;place()})});
  place();addEventListener('resize',place);if(document.fonts)document.fonts.ready.then(place)}
/* the sticky call bar steps aside while a page's own call / request buttons (or a form) are on screen */
const cbar=document.querySelector('.callbar'),dup=document.querySelectorAll('main .ctas,main form:not(.zip),main .jform');
if(cbar&&dup.length&&'IntersectionObserver' in window){const on=new Set();
  /* buttons count once they're mostly in view; a form counts as soon as any of it shows */
  const io=new IntersectionObserver(es=>{es.forEach(e=>(e.target.matches('form,.jform')?e.isIntersecting:e.intersectionRatio>=.6)?on.add(e.target):on.delete(e.target));document.body.classList.toggle('ctas-in',on.size>0)},{threshold:[0,.6,1]});
  dup.forEach(d=>io.observe(d))}
/* hide the sticky call bar while someone is typing in a form */
document.addEventListener('focusin',e=>{if(e.target.matches('input,select,textarea'))document.body.classList.add('typing')});
document.addEventListener('focusout',()=>document.body.classList.remove('typing'));
/* service-area map + ZIP checker */
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches,amap=$('amap');
if(amap){
  /* the rest of the state runs off the right edge of the page: widen the svg into the page margin */
  const sv=amap.querySelector('.amap-svg'),fr=sv.dataset.frame.split(' ').map(Number);
  const fit=()=>{const cw=amap.clientWidth;if(!cw)return;const W=cw+Math.max(0,document.documentElement.clientWidth-amap.getBoundingClientRect().right);
    sv.style.width=W+'px';sv.setAttribute('viewBox',`${fr[0]} ${fr[1]} ${fr[2]*W/cw} ${fr[3]}`)};
  fit();addEventListener('resize',fit);
  /* size the "Home base" pill to its text once fonts are in (text width varies by browser) */
  const pill=()=>amap.querySelectorAll('.hb').forEach(g=>{const t=g.querySelector('text'),r=g.querySelector('rect');const w=t.getComputedTextLength();if(w)r.setAttribute('width',(+t.getAttribute('x')+w+10).toFixed(1))});
  pill();if(document.fonts)document.fonts.ready.then(pill);
  if(!calm&&'IntersectionObserver' in window){amap.classList.add('anim');const io=new IntersectionObserver(es=>{if(es.some(e=>e.isIntersecting)){amap.classList.add('in');io.disconnect()}},{threshold:.2});io.observe(amap)}
  amap.querySelectorAll('.town').forEach(t=>t.addEventListener('click',()=>{const on=!t.classList.contains('show');amap.querySelectorAll('.town.show').forEach(x=>x.classList.remove('show'));t.classList.toggle('show',on)}));
}
let run=0;
const sendDrop=name=>{if(!amap)return;const t=amap.querySelector(`.town[data-t="${name}"]`);if(!t)return;
  const id=++run,tx=+t.dataset.x,ty=+t.dataset.y,road=$('i49'),svcl=$('svcl'),drop=$('drop');
  amap.querySelectorAll('.town.hit,.town.show').forEach(x=>x.classList.remove('hit','show'));svcl.classList.remove('on');drop.classList.remove('on');
  const r=amap.getBoundingClientRect();if(r.top<0||r.bottom>innerHeight)amap.scrollIntoView({behavior:calm?'auto':'smooth',block:'center'});
  const light=()=>{t.classList.add('hit');void t.getBBox();};
  if(calm){light();return}
  /* where on I-49 the town's service line branches off */
  const L=road.getTotalLength(),N=120;let best=0,bd=1e9;
  for(let i=0;i<=N;i++){const p=road.getPointAtLength(L*i/N),d=(p.x-tx)**2+(p.y-ty)**2;if(d<bd){bd=d;best=L*i/N}}
  const end=road.getPointAtLength(best),dur=500+best/L*900,t0=performance.now();
  drop.classList.add('on');
  const step=now=>{if(id!==run)return;let k=Math.min((now-t0)/dur,1);k=k<.5?2*k*k:1-(-2*k+2)**2/2;
    const p=road.getPointAtLength(best*k);drop.setAttribute('transform',`translate(${p.x} ${p.y})`);
    if(k<1)return requestAnimationFrame(step);
    /* branch: a service line from the main to the town */
    const len=Math.hypot(tx-end.x,ty-end.y);
    svcl.setAttribute('d',`M${end.x} ${end.y}L${tx} ${ty}`);svcl.classList.add('on');
    const t1=performance.now(),d2=Math.max(250,len*3);
    const step2=now=>{if(id!==run)return;const q=Math.min((now-t1)/d2,1),e=1-(1-q)**3;
      drop.setAttribute('transform',`translate(${end.x+(tx-end.x)*e} ${end.y+(ty-end.y)*e})`);
      svcl.style.strokeDasharray=`${len*e} ${len}`;
      if(q<1)return requestAnimationFrame(step2);
      drop.classList.remove('on');svcl.style.strokeDasharray='5 5';light()};
    requestAnimationFrame(step2)};
  requestAnimationFrame(step)};
const zips={72701:'Fayetteville',72702:'Fayetteville',72703:'Fayetteville',72704:'Fayetteville',72711:'Avoca',72712:'Bentonville',72713:'Bentonville',72716:'Bentonville',72714:'Bella Vista',72715:'Bella Vista',72717:'Canehill',72718:'Cave Springs',72719:'Centerton',72722:'Decatur',72727:'Elkins',72728:'Elm Springs',72729:'Evansville',72730:'Farmington',72732:'Garfield',72733:'Gateway',72734:'Gentry',72735:'Goshen',72736:'Gravette',72737:'Greenland',72739:'Hiwasse',72741:'Johnson',72744:'Lincoln',72745:'Lowell',72747:'Maysville',72749:'Morrow',72751:'Pea Ridge',72753:'Prairie Grove',72756:'Rogers',72757:'Rogers',72758:'Rogers',72761:'Siloam Springs',72762:'Springdale',72764:'Springdale',72765:'Springdale',72766:'Springdale',72768:'Sulphur Springs',72769:'Summers',72770:'Tontitown',72774:'West Fork',72959:'Winslow'};
const zf=$('zipf');
if(zf){const zi=$('zip'),zr=$('zipres');
zi.addEventListener('input',()=>{zi.value=zi.value.replace(/\D/g,'').slice(0,5)});
zf.addEventListener('submit',e=>{e.preventDefault();
  
  const z=zi.value.trim();zr.className='zipres';
  if(!/^\d{5}$/.test(z)){zr.textContent='Enter a 5-digit ZIP code.';zr.classList.add('no');return}
  const t=zips[z];
  if(t){zr.innerHTML=`Yes! We serve ${t}. Call <a href="tel:+14798715200">479.871.5200</a> or <a href="/requestservice/">request service</a>.`;zr.classList.add('yes');
    sendDrop(t)}
  else{zr.innerHTML='That ZIP is outside our usual area, but give us a call at <a href="tel:+14798715200">479.871.5200</a> and we\'ll see what we can do.';zr.classList.add('no')}
});
/* use my location: checked in the browser against the county outlines, nothing is sent anywhere */
const lb=$('locb');
if(lb&&!('geolocation' in navigator))lb.hidden=true;
if(lb)lb.addEventListener('click',()=>{const A=window.PFAREA;if(!A)return;
  zr.className='zipres';zr.textContent='Finding your location…';lb.setAttribute('aria-busy','true');
  navigator.geolocation.getCurrentPosition(pos=>{lb.removeAttribute('aria-busy');
    const la=pos.coords.latitude,lo=pos.coords.longitude;
    const inside=A.polys.some(P=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const[yi,xi]=P[i],[yj,xj]=P[j];if((yi>la)!=(yj>la)&&lo<(xj-xi)*(la-yi)/(yj-yi)+xi)c=!c}return c});
    const kx=Math.cos(la*Math.PI/180);let best=null,bd=1e9;
    for(const[n,a,o]of A.towns){const d=(a-la)**2+((o-lo)*kx)**2;if(d<bd){bd=d;best=n}}
    const miles=Math.sqrt(bd)*69;
    if(inside){zr.innerHTML=`Yes! You're near ${best}, and we serve your area. Call <a href="tel:+14798715200">479.871.5200</a> or <a href="/requestservice/">request service</a>.`;zr.classList.add('yes');sendDrop(best)}
    else if(miles<15){zr.innerHTML=`You're just outside our usual area, near ${best}. Give us a call at <a href="tel:+14798715200">479.871.5200</a> and we'll see what we can do.`;zr.classList.add('no')}
    else{zr.innerHTML='Looks like you\'re outside Northwest Arkansas right now. Enter the ZIP code of the property instead.';zr.classList.add('no')}
  },()=>{lb.removeAttribute('aria-busy');zr.textContent='We couldn\'t get your location. Enter your ZIP code instead.';zr.classList.add('no')},{enableHighAccuracy:false,timeout:10000,maximumAge:300000})});
}
/* content eases in as it scrolls into view; siblings follow one after another */
if(!calm&&'IntersectionObserver' in window){
  const sel='.head,.howto h2,.svc2>.sc,.facts li,.steps.n .step,.quotes figure,.pull,.count>div,.split>div,.jobs .job,.faqh,.faql details,.towns>*,.ctain>*,.revin>*,.why,form.apply,.tease>*,.about>div,.rq-more';
  const els=[...document.querySelectorAll(sel)].filter(e=>!e.closest('.hero,header,.mnav'));
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const t=e.target;io.unobserve(t);t.classList.add('in');
    /* hand the element back to its own hover transitions once it has settled */
    setTimeout(()=>t.classList.remove('rv','in'),1900+(+t.style.getPropertyValue('--d')||0)*80)}),{rootMargin:'0px 0px -6% 0px',threshold:.12});
  const seen=new Map();
  els.forEach(e=>{const k=e.parentElement,n=seen.get(k)||0;seen.set(k,n+1);e.style.setProperty('--d',Math.min(n,5));e.classList.add('rv');io.observe(e)});
}
/* forms: required fields; on a local preview nothing is sent */
const live=/(proflownwa\.com|netlify\.app)$/.test(location.hostname);
const wire=(id,okId,errId,nId,pId,msg)=>{const f=$(id);if(!f)return;const ok=$(okId),err=$(errId);
  f.addEventListener('submit',e=>{
    const n=$(nId).value.trim(),ph=$(pId).value.trim();
    if(!n||!ph){e.preventDefault();err.classList.add('on');ok.classList.remove('on');return}
    err.classList.remove('on');
    if(live)return;
    e.preventDefault();ok.textContent=msg;ok.classList.add('on');
  });};
wire('apply','a-ok','a-err','a-name','a-phone','Preview only: nothing was sent. On the live site this application, resume included, is emailed to ProFlow.');
/* careers: an Apply button picks the role in the form */
const jobs=$('jobs');
if(jobs)jobs.addEventListener('click',e=>{const a=e.target.closest('[data-role]');if(a){const s=$('a-role');[...s.options].forEach(o=>{if(o.text===a.dataset.role)s.value=o.text})}});
/* request page: if Jobber's form never shows up, offer the other ways to reach us */
const jf=document.querySelector('.jform');
if(jf){
  const slot=jf.querySelector('.jslot');
  /* 'ready' lets go of the loading height once their form has sized itself, so the card doesn't collapse and jump */
  new MutationObserver(()=>{const f=jf.querySelector('iframe');if(f)f.title='Request service form';if(parseInt(slot.style.height)>300&&!jf.classList.contains('ready')){jf.classList.add('ready');setTimeout(()=>jf.classList.add('grow'),400)}}).observe(slot,{childList:true,attributes:true,attributeFilter:['style']});
  /* each new page of the form starts at its top, not wherever Next was tapped */
  addEventListener('message',e=>{if(e.origin!=='https://clienthub.getjobber.com'||e.data!=='scrolltop')return;
    const y=jf.getBoundingClientRect().top;if(y<0)scrollTo({top:scrollY+y-84,behavior:calm?'auto':'smooth'})});
  setTimeout(()=>jf.classList.add('miss'),9000); /* only shows while the form isn't 'ready' */
  /* the FAQ used to live on this page: send old #faq links to the FAQ page */
  if(location.hash==='#faq')location.replace('/faq/')}
/* FAQ page: highlight the topic you're reading */
const fnav=document.querySelector('.faqnav');
if(fnav){const links=[...fnav.querySelectorAll('a')],groups=links.map(a=>document.querySelector(a.getAttribute('href')));
  const spy=()=>{let cur=groups[0];groups.forEach(g=>{if(g&&g.getBoundingClientRect().top<innerHeight*.35)cur=g});links.forEach((a,i)=>a.classList.toggle('on',groups[i]===cur))};
  addEventListener('scroll',spy,{passive:true});spy()}
})();
