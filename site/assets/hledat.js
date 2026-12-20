(()=>{
const $=id=>document.getElementById(id),q=$('hlQ'),info=$('hlInfo'),res=$('hlRes');
const fold=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
let IX=null;
fetch('assets/hledani.json').then(r=>r.json()).then(d=>{IX=d.map(e=>({t:e[0],u:e[1],k:e[2],x:e[3]||'',ft:fold(e[0]),fx:fold(e[3]||'')}));run();})
  .catch(()=>{info.textContent='Vyhledávání se nepodařilo načíst. Zkuste stránku obnovit.';});
const esc=s=>s.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function hi(s,terms){let o=esc(s);for(const t of terms){if(t.length<2)continue;const f=fold(o);let out='',i=0,p;while((p=f.indexOf(t,i))>-1){out+=o.slice(i,p)+'<mark>'+o.slice(p,p+t.length)+'</mark>';i=p+t.length;}o=out+o.slice(i);}return o;}
function snip(e,terms){if(!e.x)return'';const p=Math.max(0,...terms.map(t=>e.fx.indexOf(t)).filter(i=>i>-1).slice(0,1),0);let a=Math.max(0,p-70);if(a){const sp=e.x.indexOf(' ',a);if(sp>-1&&sp<p)a=sp+1;}let z=Math.min(e.x.length,a+200);if(z<e.x.length){const sp=e.x.lastIndexOf(' ',z);if(sp>p)z=sp;}return(a?'…':'')+e.x.slice(a,z)+(z<e.x.length?'…':'');}
function run(){
  const v=q.value.trim(),terms=fold(v).split(/\s+/).filter(Boolean);
  const url=v?'?q='+encodeURIComponent(v):location.pathname;history.replaceState(null,'',url);
  res.innerHTML='';
  if(!terms.length){info.textContent='Napište, co hledáte – stačí část slova.';return;}
  if(!IX){info.textContent='Načítám…';return;}
  const hits=[];
  for(const e of IX){let s=0,ok=true;for(const t of terms){const a=e.ft.indexOf(t),b=e.fx.indexOf(t);if(a<0&&b<0){ok=false;break;}s+=a>-1?(a===0||e.ft[a-1]===' '?12:8):2;}
    if(ok)hits.push([s+(e.k==='Stránka'?1:0),e]);}
  hits.sort((x,y)=>y[0]-x[0]);
  info.textContent=hits.length?('Nalezeno: '+hits.length+(hits.length>40?' (zobrazeno 40 nejlepších)':'')):'Nic jsme nenašli. Zkuste jiné nebo kratší slovo.';
  for(const [,e] of hits.slice(0,40)){const a=document.createElement('a');a.href=e.u;
    a.innerHTML='<span class="k">'+esc(e.k)+'</span><b>'+hi(e.t,terms)+'</b>'+(e.x?'<small>'+hi(snip(e,terms),terms)+'</small>':'');res.appendChild(a);}
}
const p=new URLSearchParams(location.search).get('q');if(p)q.value=p;
let tm;q.addEventListener('input',()=>{clearTimeout(tm);tm=setTimeout(run,120);});
document.querySelector('.hl-form').addEventListener('submit',ev=>{ev.preventDefault();run();});
q.focus();run();
})();