# Stránka „Můj první závod“ (prvni-zavod.html): kde budu startovat + jak závod probíhá.
# Startovné se tu záměrně neuvádí – určuje se pro každou soutěž v propozicích (přání ČAWA 6. 12. 2026).
# Spouští se z build_site.py (sdílený namespace: T, page, page_head, wrap_section, json, re).
# Nejbližší soutěž se bere z `const EVENTS` v šabloně, nic se tu nepíše ručně.

def _events_from_template():
    m = re.search(r'const EVENTS=\[(.*?)\];', T, re.S)
    out = []
    for o in re.findall(r'\{(.*?)\}', m.group(1) if m else ''):
        g = lambda k: (re.search(k + r':"([^"]*)"', o) or [None, ''])[1]
        out.append({'n': g('n'), 'p': g('p'), 'd': g('d'), 'ch': 'ch:1' in o})
    return out

def _cats_from_cards():
    """Kategorie z řádku „Kategorie“ na kartě akce v šabloně (název karty = n v EVENTS).
    Formát: „Ženy 60, +60 · Muži 75, 85 · Masters muži 90, +90 · Junioři U23 85, +85 · U18 75, +75 · U15 open · Juniorky U18 60, +60 · Nováčci muži 85, +85 · Nováčci ženy open“."""
    out = {}
    for art in re.findall(r'<article class="ev[^"]*">(.*?)</article>', T, re.S):
        t = re.search(r'<h3 class="t">([^<]+)</h3>', art); k = re.search(r'<li><b>Kategorie</b>([^<]+)</li>', art)
        if not (t and k): continue
        cats, jsx = [], 'm'
        for seg in [s.strip() for s in k.group(1).split('·') if s.strip()]:
            m = re.match(r'^(Nováčci muži|Nováčci ženy|Masters muži|Masters ženy|Junioři|Juniorky|Muži|Ženy)?\s*(U\d\d)?\s*(.*)$', seg)
            g, u, ws = m.group(1) or '', m.group(2), m.group(3).strip()
            if g in ('Junioři', 'Juniorky'): jsx = 'm' if g == 'Junioři' else 'z'
            if u: kind, sx, lab = 'j', (jsx if not g or g in ('Junioři', 'Juniorky') else jsx), ('Junioři ' if jsx == 'm' else 'Juniorky ') + u
            elif g.startswith('Nováčci'): kind, sx, lab = 'n', 'm' if 'muži' in g else 'z', g
            elif g.startswith('Masters'): kind, sx, lab = 'x', 'm' if 'muži' in g else 'z', g
            elif g in ('Muži', 'Ženy'): kind, sx, lab = 's', 'm' if g == 'Muži' else 'z', g
            else: continue
            w = [] if ws.lower() == 'open' else [x.strip().replace(' ', '') for x in ws.split(',') if x.strip()]
            cats.append({'k': kind, 'sx': sx, 'u': int(u[1:]) if u else 0, 'l': lab, 'w': w})
        out[t.group(1).strip()] = cats
    return out

_PZ_CATS = _cats_from_cards()
_PZ_EVENTS = json.dumps([e for e in [dict(x, c=_PZ_CATS.get(x['n'], [])) for x in _events_from_template()] if not re.search(r'seminář|kurz|soustředění', e['n'], re.I)], ensure_ascii=False)  # jen soutěže

_PZ_CSS = '''<style>
.pz-card{background:#fff;border:1px solid var(--line);border-radius:18px;padding:28px;box-shadow:0 18px 40px rgba(18,19,23,.06)}
.pz-form{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.pz-form label{display:block;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-bottom:8px}
.pz-form input{width:100%;height:46px;border:1px solid var(--line);border-radius:10px;padding:0 14px;font:inherit;font-size:16px;background:var(--paper)}
.pz-form input:focus{outline:2px solid var(--blue);outline-offset:1px}
.pz-seg{display:flex;background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:3px;height:46px}
.pz-seg button{flex:1;border:0;background:none;border-radius:8px;font:inherit;font-weight:600;cursor:pointer;color:var(--muted)}
.pz-seg button.on{background:var(--blue);color:#fff}
.pz-err{color:var(--red);font-size:14px;min-height:20px;margin:8px 0 0}
.pz-nov{display:flex;gap:10px;align-items:center;margin-top:14px;font-weight:600;cursor:pointer;width:max-content;max-width:100%}
.pz-nov input{width:20px;height:20px;accent-color:var(--blue);flex:none}
.pz-res-h{margin:6px 0 0;font-weight:600}
.pz-res{display:grid;grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:12px;margin-top:10px}
.pz-res div{background:var(--paper);border-radius:12px;padding:16px 18px}
.pz-res span{display:block;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.pz-res b{display:block;font-family:var(--head);font-size:34px;line-height:1.05;font-weight:600;margin-top:4px}
.pz-res small{display:block;color:var(--muted);font-size:13px}
.pz-note{color:var(--muted);font-size:14px;margin:12px 0 0}
.pz-next{display:flex;align-items:center;gap:16px;margin-top:18px;padding:16px 18px;border-radius:12px;background:var(--ink);color:#fff;flex-wrap:wrap}
.pz-next .d{font-family:var(--head);font-size:40px;line-height:.85;text-align:center;min-width:58px}.pz-next .d small{display:block;font-family:inherit;font-size:13px;letter-spacing:.08em;color:#a9afbe;margin-top:4px}
.pz-next h3{font-size:17px}.pz-next p{color:#c4c9d6;font-size:14px}.pz-next .btn{margin-left:auto}
.pz-ch{display:inline-block;margin-left:8px;font-size:11px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#16181d;background:#e2b13c;padding:3px 7px;border-radius:6px;vertical-align:2px}
.pz-steps{counter-reset:s;display:grid;gap:14px;max-width:820px}
.pz-steps li{list-style:none;display:grid;grid-template-columns:52px minmax(0,1fr);gap:18px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:20px 22px}
.pz-steps li::before{counter-increment:s;content:counter(s);width:52px;height:52px;border-radius:50%;background:var(--blue);color:#fff;display:grid;place-items:center;font-family:var(--head);font-size:30px;font-weight:600}
.pz-steps h3{font-size:19px;margin-bottom:4px}.pz-steps p{color:var(--muted)}
.pz-steps li.foul::before{background:var(--red)}
.pz-check{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;max-width:820px}
.pz-check label{display:flex;gap:10px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px 16px;font-weight:600;cursor:pointer}
.pz-check input{width:20px;height:20px;accent-color:var(--blue)}
@media (max-width:900px){.pz-form{grid-template-columns:repeat(2,minmax(0,1fr))}.pz-form>div:first-child{grid-column:1/-1}.pz-res{grid-template-columns:1fr}.pz-check{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.pz-card{padding:20px}.pz-check{grid-template-columns:1fr}.pz-next .btn{margin-left:0;width:100%;justify-content:center}.pz-steps li{grid-template-columns:40px minmax(0,1fr);padding:16px}.pz-steps li::before{width:40px;height:40px;font-size:24px}}
</style>'''

_PZ_FINDER = '''<div class="pz-card" id="kategorie">
  <div class="pz-form">
    <div><label>Pohlaví</label><div class="pz-seg" id="pzSx"><button type="button" class="on" data-v="m">Muž</button><button type="button" data-v="z">Žena</button></div></div>
    <div><label for="pzYr">Rok narození</label><input id="pzYr" type="number" inputmode="numeric" placeholder="2001" min="1930" max="2025"></div>
    <div><label for="pzWt">Váha (kg)</label><input id="pzWt" type="number" inputmode="decimal" placeholder="82" min="25" max="250"></div>
  </div>
  <label class="pz-nov"><input type="checkbox" id="pzNov"> Závodím méně než rok (nováček)</label>
  <p class="pz-err" id="pzErr" aria-live="polite"></p>
  <p class="pz-res-h" id="pzResH" hidden></p>
  <div class="pz-res" id="pzRes" hidden></div>
  <p class="pz-note" id="pzNote"></p>
  <div class="pz-next" id="pzNext" hidden></div>
  <p class="pz-note" style="font-size:13px">Věk se počítá jako rok soutěže mínus rok narození. Kategorie bereme z propozic nejbližší soutěže – pořadatel může kategorie s malým počtem závodníků sloučit.</p>
</div>'''

_PZ_STEPS = '''<ol class="pz-steps">
  <li><div><h3>Registrace</h3><p>U většiny soutěží se registrujete až na místě, v čase uvedeném v propozicích. Některé soutěže chtějí přihlášku předem – vždy se podívejte do propozic. Kdo závodí poprvé, může zvolit kategorii Nováčci.</p></div></li>
  <li><div><h3>Vážení</h3><p>Vážení probíhá před soutěží, s dokladem totožnosti. Vážíte se ve sportovním oblečení bez bot. Limit kategorie nesmíte překročit ani o desetinu kila. Do konce vážení se můžete převážit, jinak vás přeřadí do vyšší kategorie.</p></div></li>
  <li><div><h3>U stolu</h3><p>Po vyvolání máte 60 sekund na příchod ke stolu. Rozhodčí srovná úchop a odstartuje povelem „Ready… Go!“. Hraje se na dvě prohry, takže po první prohře ještě nekončíte.</p></div></li>
  <li class="foul"><div><h3>Čeho se vyvarovat</h3><p>Zvednutí lokte z podložky, předčasný start před povelem, puštění madla. Dva fauly znamenají prohraný zápas. Pokud si nejste jistí, zeptejte se rozhodčího před zápasem – rádi poradí.</p></div></li>
  <li><div><h3>Po závodě</h3><p>Výsledky zveřejňujeme na webu do tří dnů. Členové ČAWA sbírají body do Challenger Series za umístění i za samotnou účast.</p></div></li>
</ol>'''

_PZ_CHECK = '''<div class="pz-check">
  <label><input type="checkbox"> Doklad totožnosti</label>
  <label><input type="checkbox"> Tričko s krátkým rukávem nebo bez rukávů</label>
  <label><input type="checkbox"> Sportovní kalhoty (ne džíny)</label>
  <label><input type="checkbox"> Sportovní obuv</label>
  <label><input type="checkbox"> Gumička na dlouhé vlasy</label>
  <label><input type="checkbox"> Startovné a pití</label>
</div>
<p class="pz-note">Na soutěžní ruce nesmí být prsteny, náramky, obvazy ani bandáže. Závodníci do 15 let potřebují písemný souhlas zákonného zástupce.</p>'''

_PZ_JS = '''
(function(){
const EV=''' + _PZ_EVENTS + ''';
const MON=['LED','ÚNO','BŘE','DUB','KVĚ','ČVN','ČVC','SRP','ZÁŘ','ŘÍJ','LIS','PRO'];
let sx='m';
const $=id=>document.getElementById(id);
function seg(id,set){document.querySelectorAll('#'+id+' button').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('#'+id+' button').forEach(x=>x.classList.remove('on'));b.classList.add('on');set(b.dataset.v);calc();}));}
seg('pzSx',v=>sx=v);
function next(){const now=Date.now();return EV.find(e=>new Date(e.d).getTime()>now);}
function wcls(c,w){if(!c.w.length)return'open';for(const x of c.w){if(x[0]==='+')return x+' kg';if(w<=+x)return x+' kg';}return c.w[c.w.length-1]+' kg';}
function calc(){
  const yv=$('pzYr').value,wv=$('pzWt').value,y=+yv,w=+wv,err=$('pzErr'),res=$('pzRes'),rh=$('pzResH');
  const hide=()=>{res.hidden=true;rh.hidden=true;$('pzNext').hidden=true;$('pzNote').textContent='';};
  if(!yv&&!wv){hide();err.textContent='';return;}
  if(!y||y<1930||y>2025){err.textContent='Zadejte rok narození, například 2001.';hide();return;}
  if(!w||w<25||w>250){err.textContent='Zadejte svou váhu v kilogramech.';hide();return;}
  err.textContent='';
  const ev=next(),season=ev?new Date(ev.d).getFullYear():new Date().getFullYear(),a=season-y,nov=$('pzNov').checked;
  const ju=a<=15?15:a<=18?18:a<=23?23:0;   // jen jedna juniorská kategorie
  let out=[],note='';
  const C=(ev&&ev.c)||[];
  if(C.length){
    for(const c of C){if(c.sx!==sx)continue;
      if((c.k==='j'&&c.u===ju)||(c.k==='s'&&a>=16)||(c.k==='x'&&a>=40)||(c.k==='n'&&nov&&a>=16))out.push([c.l,wcls(c,w),'jsxn'.indexOf(c.k)]);}
    out.sort((p,q)=>p[2]-q[2]);
    rh.textContent='Na soutěži '+ev.n+' můžete startovat v '+(out.length===1?'kategorii':'kategoriích')+':';
    if(!out.length)note='Pro váš věk tato soutěž kategorii nemá. Podívejte se na další soutěže v kalendáři.';
    if(nov&&a>=16&&!C.some(c=>c.k==='n'&&c.sx===sx))note='Tato soutěž nemá kategorii Nováčci – můžete startovat v kategoriích výše.';
  }else{
    const lab=ju?(sx==='m'?'Junioři U':'Juniorky U')+ju:(a>=40&&sx==='m'?'Masters':(sx==='m'?'Muži':'Ženy'));
    out.push([lab,'podle propozic']);if(a>=16&&ju)out.push([sx==='m'?'Muži':'Ženy','podle propozic']);
    rh.textContent='Věkové kategorie (váhy uvádějí propozice soutěže):';
  }
  if(a<=15)note='Potřebujete písemný souhlas zákonného zástupce.';
  res.innerHTML='';
  for(const [l,wc] of out){const d=document.createElement('div');const s=document.createElement('span');s.textContent=l;const b=document.createElement('b');b.textContent=wc;d.append(s,b);res.appendChild(d);}
  const sm=document.createElement('small');sm.style.gridColumn='1/-1';sm.textContent='V sezóně '+season+' vám bude '+a+' let · vaše váha '+(Math.round(w*10)/10).toLocaleString('cs-CZ')+' kg';
  res.appendChild(sm);
  rh.hidden=false;res.hidden=false;
  $('pzNote').textContent=note;
  if(ev){const d=new Date(ev.d);const nx=$('pzNext');nx.hidden=false;nx.innerHTML='';
    const dd=document.createElement('div');dd.className='d';dd.textContent=d.getDate();const sm=document.createElement('small');sm.textContent=MON[d.getMonth()];dd.appendChild(sm);
    const tx=document.createElement('div');const h=document.createElement('h3');h.textContent='Nejbližší soutěž: '+ev.n;
    if(ev.ch){const s=document.createElement('span');s.className='pz-ch';s.textContent='Challenger';h.appendChild(s);}
    const p=document.createElement('p');p.textContent=ev.p;tx.append(h,p);
    const a2=document.createElement('a');a2.className='btn btn-red';a2.href='souteze.html';a2.textContent='Propozice a podrobnosti →';
    nx.append(dd,tx,a2);}
}
$('pzYr').addEventListener('input',calc);$('pzWt').addEventListener('input',calc);$('pzNov').addEventListener('change',calc);calc();
})();
'''

open(f'{OUT}/assets/prvni-zavod.js', 'w', encoding='utf-8').write(_PZ_JS)
page('prvni-zavod.html', 'Můj první závod', 'souteze.html',
     page_head('Můj první závod', 'Zjistěte, kde budete startovat, a podívejte se, jak závod probíhá. Armwrestling si vyzkoušíte i bez zkušeností.', [('souteze.html', 'Soutěže'), (None, 'Můj první závod')], [('Pro nováčky', 'b')]) +
     _PZ_CSS +
     wrap_section('<div class="sec-head"><div class="sec-title"><h2>Kde budu startovat?</h2></div><p>Vyplňte rok narození a váhu.</p></div>' + _PZ_FINDER, 'on-white') +
     wrap_section('<div class="sec-head"><div class="sec-title"><h2>Jak závod probíhá</h2></div></div>' + _PZ_STEPS) +
     wrap_section('<div class="sec-head"><div class="sec-title"><h2>Co si vzít</h2></div></div>' + _PZ_CHECK +
                  '<div class="hero-actions" style="margin-top:28px"><a class="btn btn-red" href="souteze.html">Kalendář soutěží →</a><a class="btn btn-blue" href="kluby.html">Najít klub a začít trénovat</a></div>', 'on-white') +
     '<script src="assets/prvni-zavod.js"></script>',
     desc='Jak na první armwrestlingový závod: věková kategorie, registrace, vážení, průběh zápasu a co si vzít.')
