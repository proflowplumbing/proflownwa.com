/* PREVIEW ONLY: remembers which review spot is showing */
(()=>{const h=document.documentElement,q=new URLSearchParams(location.search),K='pf-rev';let v=q.get('review');try{v=v||sessionStorage.getItem(K)}catch(e){}
const set=x=>{h.dataset.rev=x;try{sessionStorage.setItem(K,x)}catch(e){}};set(/^[123]$/.test(v)?v:'1');
if(q.has('clean'))return;
addEventListener('DOMContentLoaded',()=>{if(!document.querySelector('.hq'))return;const b=document.createElement('div');b.className='sw';b.innerHTML='Review '+[1,2,3].map(n=>`<button data-v="${n}">${n}</button>`).join('');
const paint=()=>b.querySelectorAll('button').forEach(x=>x.classList.toggle('on',h.dataset.rev===x.dataset.v));
b.onclick=e=>{const x=e.target.closest('button');if(x){set(x.dataset.v);paint();scrollTo({top:0,behavior:'instant'})}};paint();document.body.append(b)})})();
