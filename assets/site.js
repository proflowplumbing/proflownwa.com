/* ProFlow shared script: mobile menu, call bar, ZIP checker, forms, old-link redirects */
(()=>{
const $=id=>document.getElementById(id);
/* old one-page links (proflownwa.com/#careers) land on the new pages */
const old={'#services':'/residential/','#areas':'/service-areas/','#about':'/about/','#reviews':'/about/#reviews','#careers':'/careers/','#apply':'/careers/#apply','#faq':'/request-a-quote/#faq','#contact':'/request-a-quote/'};
if((location.pathname==='/'||location.pathname==='/index.html')&&old[location.hash])location.replace(old[location.hash]);
/* mobile menu */
const hd=document.querySelector('header'),mb=$('menu');
const setMenu=o=>{hd.classList.toggle('open',o);mb.setAttribute('aria-expanded',o);document.body.classList.toggle('menu-open',o);
  if(o)document.documentElement.style.setProperty('--hdh',hd.getBoundingClientRect().bottom+'px')};
if(mb)mb.addEventListener('click',()=>setMenu(!hd.classList.contains('open')));
matchMedia('(min-width:1001px)').addEventListener('change',e=>{if(e.matches&&hd.classList.contains('open'))setMenu(false)});
/* header shrinks and gains a shadow once the page scrolls */
const onScroll=()=>hd.classList.toggle('scrolled',scrollY>8);onScroll();addEventListener('scroll',onScroll,{passive:true});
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
/* hide the sticky call bar while someone is typing in a form */
document.addEventListener('focusin',e=>{if(e.target.matches('input,select,textarea'))document.body.classList.add('typing')});
document.addEventListener('focusout',()=>document.body.classList.remove('typing'));
/* I-49 corridor line + ZIP checker */
const towns=[['Bella Vista',1,['Pea Ridge','Garfield']],['Bentonville',1,['Centerton','Gravette','Decatur','Gentry']],['Rogers',1,['Avoca','Cave Springs']],['Lowell',0,[]],['Springdale',1,['Tontitown','Elm Springs','Johnson','Siloam Springs']],['Fayetteville',1,['Goshen','Greenland','Elkins']],['Farmington',0,['Prairie Grove','Lincoln','West Fork']]];
const line=$('line'),corr=document.querySelector('.corr'),calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
if(line){line.innerHTML=towns.map(([t,big,br],i)=>`<li class="${big?'major':''}${t==='Springdale'?' home':''}" data-t="${t}" style="--i:${i}"><b>${t}</b>${t==='Springdale'?'<span class="hq">Home base</span>':''}${br.length?`<div class="br">${br.map(x=>`<span data-t="${x}">${x}</span>`).join('')}</div>`:''}</li>`).join('');
  if(!calm&&'IntersectionObserver' in window){corr.classList.add('anim');const io=new IntersectionObserver(es=>{if(es.some(e=>e.isIntersecting)){corr.classList.add('in');io.disconnect()}},{threshold:.25});io.observe(corr)}}
/* towns not on the line light up the nearest stop */
const near={Canehill:'Farmington',Evansville:'Farmington',Morrow:'Farmington',Summers:'Farmington',Winslow:'Farmington',Gateway:'Bella Vista',Hiwasse:'Bentonville',Maysville:'Bentonville','Sulphur Springs':'Bentonville'};
const sendDrop=t=>{const drop=$('drop');if(!drop)return;
  const n=document.querySelector(`#line [data-t="${t}"]`)||document.querySelector(`#line [data-t="${near[t]}"]`);if(!n)return;
  const li=n.closest('li'),light=()=>{n.classList.add('hit');li.classList.add('hit')};
  const r=li.getBoundingClientRect();if(r.top<0||r.bottom>innerHeight)li.scrollIntoView({behavior:calm?'auto':'smooth',block:'center'});
  if(calm){light();return}
  drop.classList.remove('go');drop.style.top='-14px';void drop.offsetWidth;
  drop.classList.add('go');drop.style.top=(li.offsetTop+(li.classList.contains('major')?13:10))+'px';
  setTimeout(()=>{light();drop.classList.remove('go');drop.style.opacity=''},950)};
const zips={72701:'Fayetteville',72702:'Fayetteville',72703:'Fayetteville',72704:'Fayetteville',72711:'Avoca',72712:'Bentonville',72713:'Bentonville',72716:'Bentonville',72714:'Bella Vista',72715:'Bella Vista',72717:'Canehill',72718:'Cave Springs',72719:'Centerton',72722:'Decatur',72727:'Elkins',72728:'Elm Springs',72729:'Evansville',72730:'Farmington',72732:'Garfield',72733:'Gateway',72734:'Gentry',72735:'Goshen',72736:'Gravette',72737:'Greenland',72739:'Hiwasse',72741:'Johnson',72744:'Lincoln',72745:'Lowell',72747:'Maysville',72749:'Morrow',72751:'Pea Ridge',72753:'Prairie Grove',72756:'Rogers',72757:'Rogers',72758:'Rogers',72761:'Siloam Springs',72762:'Springdale',72764:'Springdale',72765:'Springdale',72766:'Springdale',72768:'Sulphur Springs',72769:'Summers',72770:'Tontitown',72774:'West Fork',72959:'Winslow'};
const zf=$('zipf');
if(zf){const zi=$('zip'),zr=$('zipres');
zi.addEventListener('input',()=>{zi.value=zi.value.replace(/\D/g,'').slice(0,5)});
zf.addEventListener('submit',e=>{e.preventDefault();
  document.querySelectorAll('#line .hit').forEach(n=>n.classList.remove('hit'));
  const z=zi.value.trim();zr.className='zipres';
  if(!/^\d{5}$/.test(z)){zr.textContent='Enter a 5-digit ZIP code.';zr.classList.add('no');return}
  const t=zips[z];
  if(t){zr.innerHTML=`Yes! We serve ${t}. Call <a href="tel:+14798715200">479-871-5200</a> or <a href="/request-a-quote/">request a quote</a>.`;zr.classList.add('yes');
    sendDrop(t)}
  else{zr.innerHTML='That ZIP is outside our usual area, but give us a call at <a href="tel:+14798715200">479-871-5200</a> and we\'ll see what we can do.';zr.classList.add('no')}
});}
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
wire('quote','ok','err','q-name','q-phone','Preview only: nothing was sent. On the live site this goes to ProFlow (and later straight into Jobber). For now, call 479-871-5200.');
wire('apply','a-ok','a-err','a-name','a-phone','Preview only: nothing was sent. On the live site this application, resume included, is emailed to ProFlow.');
/* careers: an Apply button picks the role in the form */
const jobs=$('jobs');
if(jobs)jobs.addEventListener('click',e=>{const a=e.target.closest('[data-role]');if(a){const s=$('a-role');[...s.options].forEach(o=>{if(o.text===a.dataset.role)s.value=o.text})}});
/* quote form: ?type=commercial preselects the kind of work */
const qt=$('q-type'),want=new URLSearchParams(location.search).get('type');
if(qt&&want)[...qt.options].forEach(o=>{if(o.dataset.k===want)qt.value=o.text});
})();
