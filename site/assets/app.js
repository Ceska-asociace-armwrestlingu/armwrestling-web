(function(){
  const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const clubCell = c => c ? esc(c) : '<span class="ind">jednotlivec</span>';
  if (window.R && document.getElementById('resList')) {
  const list = document.getElementById('resList'), pod = document.getElementById('podium');
  // => s.replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  // = c => c ? esc(c) : '<span class="ind">jednotlivec</span>';
  let curComp = 0;
  function renderCat(ci){
    const r = R[curComp], c = r.cats[ci];
    const top = c.r.slice(0,3);
    document.getElementById('podiumSteps').innerHTML = top.map((p,k)=>`<div class="step p${k+1}"><div class="who">${esc(p[0])}<small>${p[1]?esc(p[1]):'jednotlivec'}</small></div><div class="blk">${k+1}</div></div>`).join('');
    document.getElementById('resTable').innerHTML = c.r.map((p,k)=>`<tr><td class="pos">${k+1}.</td><td>${esc(p[0])}</td><td>${clubCell(p[1])}</td></tr>`).join('');
  }
  function show(i){
    curComp = i; const r = R[i];
    [...list.querySelectorAll('button')].forEach((b,j)=>b.classList.toggle('on', j===i));
    let h = `<div class="meta">Zveřejněno ${r.d}</div><h3>${esc(r.n)}</h3>`;
    if (r.cats.length){
      const groups = [...new Set(r.cats.map(c=>c.g))];
      h += `<label class="sel"><span>Kategorie</span><select id="catSel">${groups.map(g=>`<optgroup label="${g}">${r.cats.map((c,ci)=>c.g===g?`<option value="${ci}">${g} · ${c.h} · ${c.w}</option>`:'').join('')}</optgroup>`).join('')}</select></label>
        <div class="podium" id="podiumSteps"></div>
        <div class="tbl-wrap"><table class="full"><thead><tr><th></th><th>Závodník</th><th>Klub / země</th></tr></thead><tbody id="resTable"></tbody></table></div>`;
      if (r.teams.length) h += `<div class="extra"><h4>Hodnocení klubů</h4><ul class="teams">${r.teams.map(x=>`<li><b>${x[0]}</b> ${esc(x[1])}</li>`).join('')}</ul></div>`;
      if (r.sup.length) h += `<div class="extra"><h4>ČAWA Supermatches</h4><ul class="sup">${r.sup.map(x=>{const m=x.match(/^(.*) ([0-9]:[0-9])$/);return `<li><span>${esc(m?m[1]:x)}</span><b>${m?m[2]:''}</b></li>`}).join('')}</ul></div>`;
    } else {
      h += `<div class="podium-empty">Výsledky této soutěže jsou zveřejněné v PDF.</div><div class="pdfs">${r.pdf.map(p=>`<a class="doc" href="${p[1]}" target="_blank" rel="noopener">${p[0]} <em>PDF</em></a>`).join('')}</div>`;
    }
    h += `<a class="btn btn-blue" style="margin-top:20px" href="vysledky-${r.id}.html">Kompletní výsledky soutěže →</a>`;
    pod.innerHTML = h;
    if (r.cats.length){
      const sel = document.getElementById('catSel');
      sel.addEventListener('change', ()=>renderCat(+sel.value));
      renderCat(0);
    }
  }
  R.forEach((r,i)=>{
    const li=document.createElement('li');
    li.innerHTML=`<button type="button">${esc(r.n)}<span>${r.d}</span></button>`;
    li.firstChild.addEventListener('click',()=>{show(i); if(innerWidth<1080) pod.scrollIntoView({behavior:'smooth'});});
    list.appendChild(li);
  });
  const chal=document.createElement('li');
  chal.innerHTML='<a class="chal-link" href="challenger-2026.html">ČAWA Challenger Series 2026 – pořadí →</a>';
  list.appendChild(chal);
  show(0);

  }
  const lb=document.getElementById('lb');
  if(lb){document.querySelectorAll('.poster').forEach(b=>b.addEventListener('click',()=>{lb.querySelector('img').src=b.dataset.full;lb.hidden=false;}));
  lb.addEventListener('click',()=>lb.hidden=true);
  document.addEventListener('keydown',e=>{if(e.key==='Escape')lb.hidden=true;});}

  // reveal on scroll
  const io=new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target);}}),{threshold:.15});
  document.querySelectorAll('.reveal').forEach(el=>io.observe(el));


  // ===== Nejbližší akce s odpočtem =====
  const EVENTS=[
    {n:"Seminář armwrestlingu pro ženy",p:"ČASPV, Praha 5 · 19. 12. 2026",d:"2026-12-19T10:00:00+01:00",img:1},
    {n:"Velká cena Podivína v páce",p:"Sportovní hala Podivín · 16. 1. 2027",d:"2027-01-16T09:30:00+01:00",img:3,ch:1},
    {n:"Golemova ruka 2027",p:"Orea Congress Hotel, Brno · 13. 2. 2027",d:"2027-02-13T11:30:00+01:00",img:2,ch:1},
    {n:"Visegrad GP",p:"Ajka, Maďarsko · 20. 3. 2027",d:"2027-03-20T10:00:00+01:00",img:null},
    {n:"Mistrovství České republiky",p:"Praha · 3. 4. 2027",d:"2027-04-03T10:00:00+02:00",img:null,ch:1},
    {n:"Břeclavská páka",p:"12. 6. 2027",d:"2027-06-12T10:00:00+02:00",img:null,ch:1}
  ];
  function nextEvent(){
    const now=Date.now(), ev=EVENTS.find(e=>new Date(e.d).getTime()>now);
    const box=document.getElementById('nextEv'); if(!box) return; if(!ev){box.style.display='none';return;}
    document.getElementById('neName').textContent=ev.n;
    document.getElementById('nePlace').innerHTML=ev.p+(ev.ch?' <span class="nm-ch">ČAWA Challenger Series</span>':'');
    const img=document.getElementById('neImg'), pw=img.parentElement;
    if(ev.img!==null){img.src=['assets/img/vanocni.webp','assets/img/seminar.webp','assets/img/golem.webp','assets/img/podivin.webp'][ev.img];img.alt='Plakát '+ev.n;pw.style.display='';} else pw.style.display='none';
    const diff=Math.max(0,new Date(ev.d).getTime()-now);
    document.getElementById('cdD').textContent=Math.floor(diff/864e5);
    document.getElementById('cdH').textContent=Math.floor(diff/36e5)%24;
    document.getElementById('cdM').textContent=Math.floor(diff/6e4)%60;
    const rest=EVENTS.filter(e=>new Date(e.d).getTime()>now).slice(1,3);
    const M=['led','úno','bře','dub','kvě','čvn','čvc','srp','zář','říj','lis','pro'];
    document.getElementById('neMore').innerHTML=rest.length?'<span class="nm-h">Další akce</span>'+rest.map(e=>{const d=new Date(e.d);return `<div class="nm"><div class="nm-d"><b>${d.getDate()}</b>${M[d.getMonth()]}</div><div><strong>${e.n}${e.ch?'<span class="nm-ch">Challenger</span>':''}</strong><small>${e.p.split(' · ')[0]}</small></div></div>`}).join(''):'';
  }
  nextEvent(); setInterval(nextEvent,30000);

  document.getElementById('y').textContent = new Date().getFullYear();
  document.querySelectorAll('#menu a').forEach(a => a.addEventListener('click', () => document.getElementById('menu').classList.remove('open')));
  document.querySelectorAll('.menu-toggle').forEach(b => b.addEventListener('click', () => document.getElementById('menu').classList.toggle('open')));
  document.querySelectorAll('img.rm-err').forEach(i => { if (i.complete && !i.naturalWidth) i.remove(); else i.addEventListener('error', () => i.remove()); });

  // ===== Filtr novinek =====
  const nf=document.getElementById('newsFilter');
  if(nf){
    let kind='all'; const ys=document.getElementById('newsYear');
    const apply=()=>{let n=0;document.querySelectorAll('#newsList .post').forEach(p=>{const ok=(kind==='all'||p.dataset.kind===kind)&&(ys.value==='all'||p.dataset.year===ys.value);p.hidden=!ok;if(ok)n++;});document.getElementById('newsEmpty').hidden=n>0;};
    nf.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{nf.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b));kind=b.dataset.k;apply();}));
    ys.addEventListener('change',apply);
  }
})();

(function(){
  // Aktuální tresty: odpočet, průběh, automatické skrytí po skončení
  const bans=document.querySelectorAll('.ban'); if(bans.length){
    const day=864e5, now=new Date(); let live=0;
    bans.forEach(b=>{
      const s=new Date(b.dataset.start+'T00:00:00'), u=new Date(b.dataset.until+'T23:59:59');
      if(now>u){b.remove();return;} live++;
      const left=Math.max(0,Math.ceil((u-now)/day)), pct=Math.min(100,Math.max(0,Math.round((now-s)/(u-s)*100)));
      b.querySelector('[data-days]').textContent=left.toLocaleString('cs-CZ');
      b.querySelector('[data-pct]').textContent='Uplynulo '+pct+' % trestu';
      const bar=b.querySelector('[data-bar]'); requestAnimationFrame(()=>requestAnimationFrame(()=>bar.style.width=pct+'%'));
    });
    if(!live){const e=document.querySelector('.ban-empty'); if(e) e.hidden=false;}
  }
  // Záložky „Co dělat, když…“
  const tl=document.querySelector('.ad-tablist'); if(tl){
    const tabs=[...tl.querySelectorAll('[role=tab]')];
    const sel=t=>{tabs.forEach(x=>{const on=x===t;x.setAttribute('aria-selected',on);x.tabIndex=on?0:-1;document.getElementById(x.getAttribute('aria-controls')).hidden=!on;});};
    tabs.forEach((t,i)=>{t.addEventListener('click',()=>sel(t));t.addEventListener('keydown',e=>{const d={ArrowDown:1,ArrowRight:1,ArrowUp:-1,ArrowLeft:-1}[e.key];if(d){e.preventDefault();const n=tabs[(i+d+tabs.length)%tabs.length];sel(n);n.focus();}});});
  }
})();

(function(){
  if(!window.AT||!document.getElementById('atQ')) return;
  const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const fold=s=>s.normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
  const idx=AT.map(a=>({a,k:fold(a.n)}));
  const bySlug=Object.fromEntries(AT.map(a=>[a.s,a]));
  const q=document.getElementById('atQ'), sug=document.getElementById('atSug'), prof=document.getElementById('atProfile'), home=document.getElementById('atHome');
  let items=[], cur=-1;
  const close=()=>{sug.hidden=true;q.setAttribute('aria-expanded','false');cur=-1;};
  function search(){
    const t=fold(q.value.trim()); if(t.length<2){close();return;}
    const words=t.split(/\s+/);
    items=idx.filter(x=>words.every(w=>x.k.split(' ').some(p=>p.startsWith(w)))).slice(0,12).map(x=>x.a);
    sug.innerHTML=items.length?items.map((a,i)=>`<li role="option" id="ats${i}" data-s="${a.s}" aria-selected="false"><b>${esc(a.n)}</b><small>${esc(a.c[0]?a.c[0][0]:'jednotlivec')} · ${a.r.length} ${a.r.length===1?'start':a.r.length<5?'starty':'startů'}</small></li>`).join(''):'<li class="none">Nikoho jsme nenašli. Zkuste jen příjmení.</li>';
    sug.hidden=false;q.setAttribute('aria-expanded','true');cur=-1;
  }
  function mark(i){[...sug.querySelectorAll('[role=option]')].forEach((li,j)=>li.setAttribute('aria-selected',j===i));cur=i;if(i>=0)q.setAttribute('aria-activedescendant','ats'+i);}
  q.addEventListener('input',search);
  q.addEventListener('keydown',e=>{
    if(sug.hidden) return; const n=items.length;
    if(e.key==='ArrowDown'){e.preventDefault();mark((cur+1)%n);}
    else if(e.key==='ArrowUp'){e.preventDefault();mark((cur-1+n)%n);}
    else if(e.key==='Enter'){e.preventDefault();const a=items[cur>=0?cur:0];if(a)location.hash=a.s;}
    else if(e.key==='Escape') close();
  });
  sug.addEventListener('click',e=>{const li=e.target.closest('[data-s]');if(li)location.hash=li.dataset.s;});
  document.addEventListener('click',e=>{if(!e.target.closest('.at-search'))close();});
  const plW=n=>n===1?'start':n<5?'starty':'startů';
  function show(){
    const s=decodeURIComponent(location.hash.slice(1)), a=bySlug[s];
    if(!a){prof.hidden=true;home.hidden=false;document.title='Závodníci – ČAWA';return;}
    close(); q.value='';
    const clubs=a.c.length?a.c.map(c=>c[1]?`<a href="${c[1]}">${esc(c[0])}</a>`:`<span>${esc(c[0])}</span>`).join(''):'<span>jednotlivec</span>';
    const ch=a.ch.length?`<div class="at-ch">${a.ch.map(c=>`<a href="challenger-2026.html"><span>★ Challenger 2026 · ${esc(c[0])}</span><b>${esc(c[1])} · ${c[2]} b.</b></a>`).join('')}</div>`:'';
    const rows=a.r.map(r=>{const c=AC[r[0]];return `<tr><td><span class="apl${r[2]<=3?' p'+r[2]:''}">${r[2]}.</span></td><td><a href="vysledky-${c[0]}.html">${esc(c[1])}</a><small>${esc(c[2])}</small></td><td>${esc(r[1])}</td></tr>`}).join('');
    prof.innerHTML=`<div class="at-card"><button class="at-back" type="button">← Všichni závodníci</button><button class="at-share" type="button">Sdílet profil</button>
      <h2>${esc(a.n)}</h2><div class="at-clubs">${a.rp?'<span class="at-rep">Reprezentace ČR</span>':''}${clubs}</div>
      <div class="at-stats"><div class="at-stat"><b>${a.r.length}</b><span>${plW(a.r.length)}</span></div><div class="at-stat g"><b>${a.m[0]}</b><span>1. místa</span></div><div class="at-stat s"><b>${a.m[1]}</b><span>2. místa</span></div><div class="at-stat b"><b>${a.m[2]}</b><span>3. místa</span></div></div>${ch}</div>
      ${rows?`<div class="at-res"><h3>Výsledky</h3><div class="tbl-scroll"><table class="at-tbl"><thead><tr><th>Místo</th><th>Soutěž</th><th>Kategorie</th></tr></thead><tbody>${rows}</tbody></table></div></div>`:'<p class="at-hint" style="margin-top:18px">Ve zpracovaných výsledcích zatím nejsou jednotlivé starty, jen body v Challenger Series.</p>'}`;
    prof.hidden=false; home.hidden=true; document.title=a.n+' – Závodníci – ČAWA';
    prof.querySelector('.at-back').onclick=()=>{history.pushState('',document.title,location.pathname);show();};
    const sb=prof.querySelector('.at-share');
    sb.onclick=async()=>{const url=location.href;try{if(navigator.share){await navigator.share({title:a.n+' – ČAWA',url});return;}await navigator.clipboard.writeText(url);sb.textContent='Odkaz zkopírován ✓';}catch(e){}};
    window.scrollTo({top:Math.max(0,document.querySelector('.at-sec').offsetTop-80),behavior:'smooth'});
  }
  window.addEventListener('hashchange',show); show();
})();

(function(){
  const pins=document.querySelectorAll('.pin'); if(!pins.length) return;
  const set=(s,scroll)=>{document.querySelectorAll('.pin,.mc').forEach(e=>e.classList.toggle('on',e.dataset.c===s));
    const li=document.getElementById('mc-'+s); if(scroll&&li&&matchMedia('(max-width:980px)').matches) li.scrollIntoView({behavior:'smooth',block:'center'});};
  pins.forEach(p=>{p.addEventListener('click',e=>{e.preventDefault();set(p.dataset.c,true);});p.addEventListener('mouseenter',()=>set(p.dataset.c,false));});
  document.querySelectorAll('.mc').forEach(li=>li.addEventListener('mouseenter',()=>set(li.dataset.c,false)));
})();

(function(){var s=document.getElementById("ncKraj"),L=document.getElementById("ncList");if(!s||!L)return;var K=[["Hlavní město Praha", 14.42, 50.08], ["Středočeský kraj", 14.7, 49.95], ["Jihočeský kraj", 14.47, 48.97], ["Plzeňský kraj", 13.38, 49.74], ["Karlovarský kraj", 12.87, 50.23], ["Ústecký kraj", 14.03, 50.66], ["Liberecký kraj", 15.06, 50.77], ["Královéhradecký kraj", 15.83, 50.21], ["Pardubický kraj", 15.78, 50.04], ["Kraj Vysočina", 15.59, 49.4], ["Jihomoravský kraj", 16.61, 49.2], ["Olomoucký kraj", 17.25, 49.59], ["Zlínský kraj", 17.67, 49.22], ["Moravskoslezský kraj", 18.29, 49.82]],C=[{"n": "AWK Sokol Praha Libeň", "p": "Praha – Holešovice", "u": "klub-awk-sokol-praha-liben.html", "x": 14.44, "y": 50.1}, {"n": "AWK Dolní Bousov", "p": "Mladá Boleslav", "u": "klub-awk-dolni-bousov.html", "x": 14.9, "y": 50.41}, {"n": "AWK Ústí nad Labem", "p": "Ústí nad Labem", "u": "klub-awk-usti-nad-labem.html", "x": 14.03, "y": 50.66}, {"n": "AWK Hradec Králové", "p": "Hradec Králové", "u": "klub-awk-hradec-kralove.html", "x": 15.83, "y": 50.21}, {"n": "Šumavský Medvěd", "p": "Šumava", "u": "klub-sumavsky-medved.html", "x": 13.3, "y": 49.4}, {"n": "AWK Podivín", "p": "okres Břeclav", "u": "klub-awk-podivin.html", "x": 16.78, "y": 48.87}, {"n": "AWK Kostice", "p": "Kostice", "u": "klub-awk-kostice.html", "x": 17.03, "y": 48.72}, {"n": "AWK Fryšták", "p": "Fryšták", "u": "klub-awk-frystak.html", "x": 17.68, "y": 49.29}, {"n": "Armwrestling Nový Jičín", "p": "Nový Jičín", "u": "klub-armwrestling-novy-jicin.html", "x": 17.94, "y": 49.67}, {"n": "AWK Životice u NJ", "p": "Nový Jičín", "u": "klub-awk-zivotice-u-nj.html", "x": 18.12, "y": 49.52}, {"n": "AWK Český Těšín", "p": "Český Těšín", "u": "klub-awk-cesky-tesin.html", "x": 18.63, "y": 49.75}, {"n": "AWK JMK", "p": "Brno", "u": "klub-awk-jmk.html", "x": 16.61, "y": 49.2}, {"n": "AWK Brno", "p": "Brno", "u": "klub-awk-brno.html", "x": 16.66, "y": 49.16}];K.forEach(function(k,i){var o=document.createElement("option");o.value=i;o.textContent=k[0];s.appendChild(o)});function d(a,b,c,e){var r=Math.PI/180,x=(c-a)*r*Math.cos((b+e)/2*r),y=(e-b)*r;return Math.sqrt(x*x+y*y)*6371}function esc(t){var q=document.createElement("span");q.textContent=t;return q.innerHTML}s.addEventListener("change",function(){if(s.value===""){L.innerHTML="";return}var k=K[+s.value];var r=C.map(function(c){return [d(k[1],k[2],c.x,c.y),c]}).sort(function(a,b){return a[0]-b[0]}).slice(0,3);L.innerHTML=r.map(function(z){var km=Math.round(z[0]/5)*5;return '<div class="nc-card"><b>'+esc(z[1].n)+'</b><span>'+esc(z[1].p)+'</span><span class="km">'+(km<10?"do 10 km":"cca "+km+" km")+'</span><a href="'+z[1].u+'">Kontakt na klub →</a></div>'}).join("")});})();
