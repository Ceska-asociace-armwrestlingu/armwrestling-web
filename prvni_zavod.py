# Stránka „Můj první závod“ (prvni-zavod.html): kde budu startovat + jak závod probíhá.
# Spouští se z build_site.py (sdílený namespace: T, page, page_head, wrap_section, json, re).
# Nejbližší soutěž se bere z `const EVENTS` v šabloně, nic se tu nepíše ručně.

def _events_from_template():
    m = re.search(r'const EVENTS=\[(.*?)\];', T, re.S)
    out = []
    for o in re.findall(r'\{(.*?)\}', m.group(1) if m else ''):
        g = lambda k: (re.search(k + r':"([^"]*)"', o) or [None, ''])[1]
        out.append({'n': g('n'), 'p': g('p'), 'd': g('d'), 'ch': 'ch:1' in o})
    return out

_PZ_EVENTS = json.dumps([e for e in _events_from_template() if not re.search(r'seminář|kurz|soustředění', e['n'], re.I)], ensure_ascii=False)  # jen soutěže

_PZ_CSS = '''<style>
.pz-card{background:#fff;border:1px solid var(--line);border-radius:18px;padding:28px;box-shadow:0 18px 40px rgba(18,19,23,.06)}
.pz-form{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.pz-form label{display:block;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-bottom:8px}
.pz-form input{width:100%;height:46px;border:1px solid var(--line);border-radius:10px;padding:0 14px;font:inherit;font-size:16px;background:var(--paper)}
.pz-form input:focus{outline:2px solid var(--blue);outline-offset:1px}
.pz-seg{display:flex;background:var(--paper);border:1px solid var(--line);border-radius:10px;padding:3px;height:46px}
.pz-seg button{flex:1;border:0;background:none;border-radius:8px;font:inherit;font-weight:600;cursor:pointer;color:var(--muted)}
.pz-seg button.on{background:var(--blue);color:#fff}
.pz-err{color:var(--red);font-size:14px;min-height:20px;margin:8px 0 0}
.pz-res{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:8px}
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
@media (max-width:900px){.pz-form{grid-template-columns:repeat(2,minmax(0,1fr))}.pz-res{grid-template-columns:1fr}.pz-check{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.pz-card{padding:20px}.pz-check{grid-template-columns:1fr}.pz-next .btn{margin-left:0;width:100%;justify-content:center}.pz-steps li{grid-template-columns:40px minmax(0,1fr);padding:16px}.pz-steps li::before{width:40px;height:40px;font-size:24px}}
</style>'''

_PZ_FINDER = '''<div class="pz-card" id="kategorie">
  <div class="pz-form">
    <div><label>Pohlaví</label><div class="pz-seg" id="pzSx"><button type="button" class="on" data-v="m">Muž</button><button type="button" data-v="z">Žena</button></div></div>
    <div><label for="pzYr">Rok narození</label><input id="pzYr" type="number" inputmode="numeric" placeholder="2001" min="1930" max="2025"></div>
    <div><label for="pzWt">Váha (kg)</label><input id="pzWt" type="number" inputmode="decimal" placeholder="82" min="25" max="250"></div>
    <div><label>Člen ČAWA</label><div class="pz-seg" id="pzMb"><button type="button" data-v="1">Ano</button><button type="button" class="on" data-v="0">Ne</button></div></div>
  </div>
  <p class="pz-err" id="pzErr" aria-live="polite"></p>
  <div class="pz-res" id="pzRes" hidden>
    <div><span>Věková kategorie</span><b id="pzCat">–</b><small id="pzCat2"></small></div>
    <div><span>Váhová kategorie</span><b id="pzW">–</b><small>podle propozic soutěže</small></div>
    <div><span>Startovné</span><b id="pzFee">–</b><small id="pzFee2"></small></div>
  </div>
  <p class="pz-note" id="pzNote"></p>
  <div class="pz-next" id="pzNext" hidden></div>
  <p class="pz-note" style="font-size:13px">Věk se počítá podle roku narození. Váhové kategorie i přesné startovné vždy uvádějí propozice soutěže.</p>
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

_PZ_JS = '''<script>
(function(){
const EV=''' + _PZ_EVENTS + ''';
const MON=['LED','ÚNO','BŘE','DUB','KVĚ','ČVN','ČVC','SRP','ZÁŘ','ŘÍJ','LIS','PRO'];
let sx='m',mb='0';
const $=id=>document.getElementById(id);
function seg(id,set){document.querySelectorAll('#'+id+' button').forEach(b=>b.addEventListener('click',()=>{document.querySelectorAll('#'+id+' button').forEach(x=>x.classList.remove('on'));b.classList.add('on');set(b.dataset.v);calc();}));}
seg('pzSx',v=>sx=v);seg('pzMb',v=>mb=v);
function next(){const now=Date.now();return EV.find(e=>new Date(e.d).getTime()>now);}
function calc(){
  const yv=$('pzYr').value,wv=$('pzWt').value,y=+yv,w=+wv,err=$('pzErr');
  if(!yv&&!wv){$('pzRes').hidden=true;err.textContent='';return;}
  if(!y||y<1930||y>2025){err.textContent='Zadejte rok narození, například 2001.';$('pzRes').hidden=true;return;}
  if(!w||w<25||w>250){err.textContent='Zadejte svou váhu v kilogramech.';$('pzRes').hidden=true;return;}
  err.textContent='';
  const ev=next(),season=ev?new Date(ev.d).getFullYear():new Date().getFullYear(),a=season-y;
  let c,c2='',note='',jr=a<=18;
  if(a<=15){c='U15';c2='nejmladší kategorie';note='Potřebujete písemný souhlas zákonného zástupce.';}
  else if(a<=18){c='U18';c2='junioři';note='Junior může startovat i mezi dospělými, pokud to propozice dovolí.';}
  else if(a>=40&&sx==='m'){c='Masters';c2='nebo muži';note='Masters může startovat i v kategorii mužů.';}
  else{c=sx==='m'?'Muži':'Ženy';c2='senioři';}
  $('pzCat').textContent=c;$('pzCat2').textContent=c2+' · v sezóně '+season+' vám bude '+a;
  $('pzW').textContent=(Math.round(w*10)/10).toLocaleString('cs-CZ')+' kg';
  const f=jr?(mb==='1'?[300,400]:[500,600]):(mb==='1'?[500,600]:[700,1000]);
  $('pzFee').textContent=f[0].toLocaleString('cs-CZ')+' Kč';
  $('pzFee2').textContent='jedna ruka · obě ruce '+f[1].toLocaleString('cs-CZ')+' Kč';
  $('pzNote').innerHTML=note+(mb==='0'?' <a href="clenstvi.html" style="color:var(--blue);font-weight:600">Členům ČAWA startovné vychází levněji →</a>':'');
  $('pzRes').hidden=false;
  if(ev){const d=new Date(ev.d);const nx=$('pzNext');nx.hidden=false;nx.innerHTML='';
    const dd=document.createElement('div');dd.className='d';dd.textContent=d.getDate();const sm=document.createElement('small');sm.textContent=MON[d.getMonth()];dd.appendChild(sm);
    const tx=document.createElement('div');const h=document.createElement('h3');h.textContent='Nejbližší soutěž: '+ev.n;
    if(ev.ch){const s=document.createElement('span');s.className='pz-ch';s.textContent='Challenger';h.appendChild(s);}
    const p=document.createElement('p');p.textContent=ev.p;tx.append(h,p);
    const a2=document.createElement('a');a2.className='btn btn-red';a2.href='souteze.html';a2.textContent='Propozice a podrobnosti →';
    nx.append(dd,tx,a2);}
}
$('pzYr').addEventListener('input',calc);$('pzWt').addEventListener('input',calc);calc();
})();
</script>'''

page('prvni-zavod.html', 'Můj první závod', 'souteze.html',
     page_head('Můj první závod', 'Zjistěte, kde budete startovat, a podívejte se, jak závod probíhá. Armwrestling si vyzkoušíte i bez zkušeností.', [('souteze.html', 'Soutěže'), (None, 'Můj první závod')], [('Pro nováčky', 'b')]) +
     _PZ_CSS +
     wrap_section('<div class="sec-head"><div class="sec-title"><h2>Kde budu startovat?</h2></div><p>Vyplňte rok narození a váhu.</p></div>' + _PZ_FINDER, 'on-white') +
     wrap_section('<div class="sec-head"><div class="sec-title"><h2>Jak závod probíhá</h2></div></div>' + _PZ_STEPS) +
     wrap_section('<div class="sec-head"><div class="sec-title"><h2>Co si vzít</h2></div></div>' + _PZ_CHECK +
                  '<div class="hero-actions" style="margin-top:28px"><a class="btn btn-red" href="souteze.html">Kalendář soutěží →</a><a class="btn btn-blue" href="kluby.html">Najít klub a začít trénovat</a></div>', 'on-white') +
     _PZ_JS,
     desc='Jak se přihlásit na první armwrestlingový závod: věková kategorie, startovné, vážení, průběh zápasu a co si vzít.')
