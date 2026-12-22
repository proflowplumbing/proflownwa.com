/* PREVIEW ONLY: remembers which hero option is showing */
(()=>{const h=document.documentElement,q=new URLSearchParams(location.search),g=k=>{try{return sessionStorage.getItem('pf-'+k)}catch(e){return null}},set=(k,v)=>{h.dataset[k]=v;try{sessionStorage.setItem('pf-'+k,v)}catch(e){}};
set('hero',q.get('hero')||g('hero')||'a');if(!/^[ab]$/.test(h.dataset.hero))set('hero','a');set('edge',q.get('edge')||g('edge')||'1');
if(q.has('clean'))return;
addEventListener('DOMContentLoaded',()=>{const b=document.createElement('div');b.className='sw';const mk=(k,t,o,c)=>`<div class="${c}">${t} ${o.map(v=>`<button data-k="${k}" data-v="${v}">${v.toUpperCase()}</button>`).join('')}</div>`;
const hero=document.querySelector('.hero,.abt');if(!hero)return;
b.innerHTML=(document.querySelector('.hero')?mk('hero','Hero',['a','b'],'hs'):'')+mk('edge','Corners',['1','2','3'],'');
const paint=()=>b.querySelectorAll('button').forEach(x=>x.classList.toggle('on',h.dataset[x.dataset.k]===x.dataset.v));
b.onclick=e=>{const x=e.target.closest('button');if(!x)return;set(x.dataset.k,x.dataset.v);paint();
 if(x.dataset.k==='hero')scrollTo({top:0,behavior:'instant'})};paint();document.body.append(b)})})();
