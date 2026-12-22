/* PREVIEW ONLY: nav bar switcher (A, D and three ways to make the buttons stand out) */
(()=>{
const root=document.documentElement,hd=document.querySelector('header'),nav=hd.querySelector('nav[aria-label=Main]'),wide=matchMedia('(min-width:1001px)');
const names={a:'A',d:'D',e:'E: Black',h:'E2: Light blue',f:'F',g:'G'};
const sw=document.createElement('div');sw.className='navsw';sw.setAttribute('role','group');sw.setAttribute('aria-label','Compare nav bars');
for(const k in names){const b=document.createElement('button');b.type='button';b.textContent=names[k];b.dataset.k=k;b.onclick=()=>set(k);sw.append(b)}
document.body.append(sw);
const glide=document.createElement('span');glide.className='glide';nav.prepend(glide);
const rail=document.createElement('span');rail.className='rail';rail.innerHTML='<i></i>';hd.append(rail);
const cta=hd.querySelector('.hd>.btn'),links=[...nav.querySelectorAll(':scope>a,.ddb')];
const cur=links.find(l=>l.matches('[aria-current=page],[data-current]'))||(location.pathname.startsWith('/requestservice')?cta:null);
let at=null;
const place=()=>{
  const t=at||cur,n=nav.getBoundingClientRect();
  if(t&&t!==cta){const r=t.getBoundingClientRect();glide.style.width=r.width+'px';glide.style.transform=`translateX(${r.left-n.left}px)`;glide.classList.add('on')}else glide.classList.remove('on');
  /* the line runs to the middle of the current link; on the home page it stops under the logo; on phones it follows the scroll */
  let x;if(wide.matches){const r=(t||hd.querySelector('.brand img')).getBoundingClientRect();x=r.left+r.width/2}
  else{const b=hd.querySelector('.brand img').getBoundingClientRect(),s=b.left+b.width/2,max=root.scrollHeight-innerHeight;x=s+(innerWidth-s)*(max>0?Math.min(1,scrollY/max):0)}
  rail.style.setProperty('--x',x+'px')};
[...links,cta].forEach(l=>{const z=l.classList.contains('ddb')?l.parentNode:l;
  z.addEventListener('mouseenter',()=>{at=l;place()});l.addEventListener('focus',()=>{at=l;place()});
  z.addEventListener('mouseleave',()=>{at=null;setTimeout(()=>{if(!at)place()},120)});l.addEventListener('blur',()=>{at=null;place()})});
addEventListener('resize',place);addEventListener('scroll',()=>{if(!wide.matches)place()},{passive:true});
hd.addEventListener('transitionend',e=>{if(e.target!==glide&&!rail.contains(e.target))place()});
if(document.fonts)document.fonts.ready.then(place);
/* a card menu on phones closes when the dimmed page is tapped */
document.addEventListener('click',e=>{if('adefgh'.includes(root.dataset.nav||'-')&&hd.classList.contains('open')&&e.target===hd)document.getElementById('menu').click()});
function set(k){if(k)root.dataset.nav=k;else delete root.dataset.nav;try{localStorage.setItem('navidea',k)}catch(e){}
  sw.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.k===k));place()}
/* ?nav=a (or d, e, h, f, g; h is E2) opens a page on that version */
const q=new URLSearchParams(location.search).get('nav');
const now=q!==null&&q in names?q:root.dataset.nav;set(now in names?now:'e');
})();
