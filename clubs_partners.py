# Mapa klubů + „Jak začít“ na stránce Kluby a stránka Partneři. Spouští se z features.py (sdílený namespace).

# přibližné souřadnice sídel klubů (lon, lat); Šumava = orientačně Klatovsko
GEO = {
 'awk-sokol-praha-liben': (14.44, 50.10), 'awk-dolni-bousov': (14.90, 50.41), 'awk-usti-nad-labem': (14.03, 50.66),
 'awk-hradec-kralove': (15.83, 50.21), 'sumavsky-medved': (13.30, 49.40), 'awk-podivin': (16.78, 48.87),
 'awk-kostice': (17.03, 48.72), 'awk-frystak': (17.68, 49.29), 'armwrestling-novy-jicin': (17.94, 49.67),
 'awk-zivotice-u-nj': (18.12, 49.52), 'awk-cesky-tesin': (18.63, 49.75), 'awk-jmk': (16.61, 49.20), 'awk-brno': (16.61, 49.20),
}
# posun značek na mapě v px, když jsou kluby ve stejném městě (při zobrazení AWK Brno: 'awk-jmk': (-24, -10), 'awk-brno': (24, -10)) (vzdálenosti se počítají z GEO bez posunu)
MAP_NUDGE = {'armwrestling-novy-jicin': (-8, -8), 'awk-zivotice-u-nj': (8, 8)}
CZ = [(12.09,50.32),(12.32,50.18),(12.55,50.40),(12.95,50.42),(13.35,50.62),(13.86,50.73),(14.31,51.05),(14.62,50.92),(14.82,50.87),(15.02,51.00),
      (15.27,50.97),(15.45,50.80),(15.86,50.67),(16.24,50.67),(16.44,50.58),(16.20,50.43),(16.42,50.31),(16.84,50.20),(16.95,50.44),(17.28,50.32),
      (17.72,50.32),(17.62,50.17),(18.04,50.06),(18.38,49.99),(18.57,49.91),(18.85,49.52),(18.55,49.48),(18.13,49.29),(17.92,49.02),(17.62,48.86),
      (17.18,48.87),(16.94,48.62),(16.53,48.80),(16.10,48.75),(15.75,48.86),(15.29,48.99),(14.99,49.00),(14.70,48.58),(14.05,48.60),(13.81,48.78),
      (13.40,48.98),(13.03,49.31),(12.64,49.53),(12.40,49.76),(12.47,49.99),(12.20,50.10)]
_S = 140
def _xy(lon, lat): return ((lon - 11.95) * 0.645 * _S + 10, (51.12 - lat) * _S + 10)
_W = round(_xy(19.0, 51.12)[0] + 10); _H = round(_xy(11.95, 48.48)[1] + 10)
CZ_PATH = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in (_xy(*p) for p in CZ)) + ' Z'

def _contact_html(c):
    bits = []
    if c['cp']: bits.append(f'<span class="mc-who">{esc(c["cp"])}</span>')
    if c['tel']: bits.append(f'<a href="tel:{c["tel"].replace(" ", "")}">{esc(c["tel"])}</a>')
    if c['email']: bits.append(f'<a href="mailto:{esc(c["email"])}">{esc(c["email"])}</a>')
    if not (c['tel'] or c['email']): bits.append('<a href="mailto:info@armwrestling.cz">info@armwrestling.cz</a>')
    return ''.join(bits)

pins, items = '', ''
for i, c in enumerate(CLUBS, 1):
    x, y = _xy(*GEO[c['slug']]); dx, dy = MAP_NUDGE.get(c['slug'], (0, 0)); x += dx; y += dy
    pins += (f'<a class="pin" href="#mc-{c["slug"]}" data-c="{c["slug"]}" aria-label="{esc(c["name"])}, {esc(c["place"])}">'
             f'<circle class="pulse" cx="{x:.1f}" cy="{y:.1f}" r="12"/><circle class="dot" cx="{x:.1f}" cy="{y:.1f}" r="11.5"/>'
             f'<text x="{x:.1f}" y="{y + 4.5:.1f}">{i}</text></a>')
    items += (f'<li class="mc" id="mc-{c["slug"]}" data-c="{c["slug"]}"><span class="mc-n">{i}</span><div>'
              f'<a class="mc-name" href="{club_url(c["slug"])}">{esc(c["name"])}</a><small>{esc(c["place"])} · {esc(c["region"])}</small>'
              f'<div class="mc-ct">{_contact_html(c)}</div></div></li>')

MAP_HTML = f'''<section class="on-white map-sec"><div class="wrap">
  <div class="sec-head"><div class="sec-title"><h2>Mapa klubů</h2></div><p>Najděte klub ve svém okolí a ozvěte se přímo jeho kontaktní osobě. Kliknutím na číslo v mapě zobrazíte kontakt.</p></div>
  <div class="map-grid">
    <div class="map-box"><svg viewBox="0 0 {_W} {_H}" role="img" aria-label="Mapa České republiky s kluby ČAWA"><path class="cz" d="{CZ_PATH}"/>{pins}</svg></div>
    <ol class="map-list">{items}</ol>
  </div>
</div></section>
<section class="start-sec"><div class="wrap">
  <div class="sec-head"><div class="sec-title"><h2>Jak začít</h2></div><p>Armwrestling si může vyzkoušet každý. Nejrychlejší cesta vede přes klub ve vašem okolí.</p></div>
  <ol class="start">
    <li><b>Vyberte klub</b><span>Podívejte se na mapu a najděte klub, který to máte nejblíž.</span></li>
    <li><b>Ozvěte se klubu</b><span>Napište nebo zavolejte kontaktní osobě klubu. Domluvíte se na tréninku a na tom, co si vzít s sebou.</span></li>
    <li><b>Přijďte na trénink</b><span>Trenér vás naučí základy techniky a bezpečnosti, aby si ruka zvykala postupně.</span></li>
    <li><b>První soutěž</b><span>Pro začátečníky je kategorie nováčků, startovat v ní můžete jeden rok. Členové ČAWA platí nižší startovné.</span></li>
  </ol>
  <div class="ad-cta"><a class="btn btn-blue" href="souteze.html">Kalendář soutěží →</a><a class="btn btn-line ink" href="clenstvi.html">Výhody členství</a></div>
</div></section>'''

MAP_CSS = '''
  /* ===== Mapa klubů ===== */
  .map-grid{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:28px;align-items:start}
  .map-box{position:sticky;top:96px;background:var(--paper);border-radius:20px;padding:18px}
  .map-box svg{display:block;width:100%;height:auto}
  .map-box .cz{fill:#fff;stroke:var(--blue);stroke-width:2.5;stroke-linejoin:round}
  .pin{cursor:pointer;outline:none}
  .pin .dot{fill:var(--red);stroke:#fff;stroke-width:3;transition:fill .2s}
  .pin .pulse{fill:var(--red);opacity:.35;transform-box:fill-box;transform-origin:center;animation:pinPulse 2.4s ease-out infinite}
  .pin text{fill:#fff;font-family:var(--body,inherit);font-size:13px;font-weight:800;text-anchor:middle;pointer-events:none}
  .pin:hover .dot,.pin:focus-visible .dot,.pin.on .dot{fill:var(--blue)}
  .pin:focus-visible .dot{stroke:var(--ink)}
  @keyframes pinPulse{0%{transform:scale(1);opacity:.4}80%,100%{transform:scale(2.1);opacity:0}}
  .map-list{list-style:none;display:grid;gap:8px}
  .mc{display:grid;grid-template-columns:34px 1fr;gap:12px;padding:12px 14px;border:1px solid var(--line);border-radius:14px;background:#fff;scroll-margin-top:100px;transition:border-color .2s,box-shadow .2s,background .2s}
  .mc.on{border-color:var(--blue);box-shadow:0 0 0 3px var(--blue-lt);background:#fbfcff}
  .mc-n{width:30px;height:30px;border-radius:50%;background:var(--red);color:#fff;font-weight:800;font-size:14px;display:grid;place-items:center}
  .mc.on .mc-n{background:var(--blue)}
  .mc-name{font-weight:800;color:var(--ink)}.mc-name:hover{color:var(--blue)}
  .mc small{display:block;font-size:13px;color:var(--muted)}
  .mc-ct{display:flex;flex-wrap:wrap;gap:4px 14px;margin-top:6px;font-size:14px}
  .mc-ct a{color:var(--blue);font-weight:700;overflow-wrap:anywhere}
  .mc-who{font-weight:600}
  .start-sec{background:var(--paper)}
  .start{list-style:none;counter-reset:st;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
  .start li{counter-increment:st;background:#fff;border:1px solid var(--line);border-radius:16px;padding:22px;display:grid;gap:6px;align-content:start}
  .start li::before{content:counter(st);width:44px;height:44px;border-radius:12px;background:var(--red);color:#fff;font-family:var(--head);font-size:28px;display:grid;place-items:center;padding-top:4px;margin-bottom:6px}
  .start b{font-size:17px}.start span{font-size:14px;color:var(--muted)}
  @media (max-width:980px){.map-grid{grid-template-columns:1fr}.map-box{position:static}.start{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:600px){.start{grid-template-columns:1fr}.map-box{padding:8px}.pin .dot{r:17px}.pin .pulse{r:17px}.pin text{font-size:18px;transform:translateY(1.5px)}}
  @media (prefers-reduced-motion:reduce){.pin .pulse{animation:none;opacity:0}}
'''
MAP_JS = '''
(function(){
  const pins=document.querySelectorAll('.pin'); if(!pins.length) return;
  const set=(s,scroll)=>{document.querySelectorAll('.pin,.mc').forEach(e=>e.classList.toggle('on',e.dataset.c===s));
    const li=document.getElementById('mc-'+s); if(scroll&&li&&matchMedia('(max-width:980px)').matches) li.scrollIntoView({behavior:'smooth',block:'center'});};
  pins.forEach(p=>{p.addEventListener('click',e=>{e.preventDefault();set(p.dataset.c,true);});p.addEventListener('mouseenter',()=>set(p.dataset.c,false));});
  document.querySelectorAll('.mc').forEach(li=>li.addEventListener('mouseenter',()=>set(li.dataset.c,false)));
})();
'''

# ---------- Partneři ----------
OFFER = [
 ('Logo na webu', 'Logo s odkazem na všech stránkách webu armwrestling.cz a na stránce partnerů.'),
 ('Prezentace na soutěžích', 'Banner nebo stánek na soutěžích ČAWA, zmínka moderátora a předávání cen.'),
 ('Sociální sítě', 'Představení partnera a označení v příspěvcích na Facebooku a Instagramu ČAWA.'),
 ('Partner soutěže', 'Spojení značky s konkrétní soutěží, kategorií nebo celou ČAWA Challenger Series.'),
 ('Podpora reprezentace', 'Pomoc s výjezdy na mistrovství Evropy a světa a logo na reprezentačním oblečení.'),
 ('Ceny pro závodníky', 'Věcné ceny, poukazy nebo finanční odměny pro vítěze, se zmínkou o dárci.'),
]
N_ALL = len({akey(p[0]) for r in R for cat in r['cats'] for p in cat['r'] if p[0].strip()})
PARTNER_BODY = f'''<section class="on-white"><div class="wrap">
  <div class="pt-stats">
    <div><b>{len(CLUBS)}</b><span>klubů po celé ČR</span></div>
    <div><b>{N_ALL // 50 * 50}+</b><span>závodníků na soutěžích 2025–2026</span></div>
    <div><b>{len(EV_FULL)}</b><span>akcí v kalendáři 2027</span></div>
    <div><b>ME a MS</b><span>česká reprezentace v EAF a WAF</span></div>
  </div>
  <a class="pz-promo srs-promo" style="margin-top:28px" href="silna-ruka-skol.html"><b>S ČASPV chystáme Silnou ruku škol</b><span>Společný projekt armwrestlingu pro školy →</span></a>
  <div class="sec-head" style="margin-top:56px"><div class="sec-title"><h2>Možnosti spolupráce</h2></div><p>Spolupráci připravíme na míru. Můžeme začít jednou soutěží nebo se domluvit na podpoře celé sezóny.</p></div>
  <div class="pt-grid">{"".join(f'<div class="pt-card"><span class="pt-i">{i + 1:02d}</span><b>{t}</b><span>{d}</span></div>' for i, (t, d) in enumerate(OFFER))}</div>
</div></section>
<section class="pt-cta-sec"><div class="wrap pt-cta">
  <div><h2>Pojďme se domluvit</h2><p>Napište nám, co vás zajímá. Ozveme se a probereme, co dává smysl pro vás i pro armwrestling.</p></div>
  <a class="btn pt-btn" href="mailto:info@armwrestling.cz?subject=Partnerstv%C3%AD%20s%20%C4%8CAWA">info@armwrestling.cz →</a>
</div></section>'''
PT_CSS = '''
  /* ===== Partneři ===== */
  .pt-stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
  .pt-stats div{background:var(--ink);color:#fff;border-radius:16px;padding:22px;border-top:5px solid var(--red)}
  .pt-stats div:nth-child(even){border-top-color:var(--blue)}
  .pt-stats b{display:block;font-family:var(--head);font-size:52px;line-height:1;font-weight:600}
  .pt-stats span{font-size:14px;color:#c4c9d6}
  .pt-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
  .pt-card{display:grid;gap:6px;align-content:start;padding:24px;border:1px solid var(--line);border-radius:16px;background:#fff;transition:transform .2s,border-color .2s,box-shadow .2s}
  .pt-card:hover{transform:translateY(-3px);border-color:var(--blue);box-shadow:0 14px 30px rgba(18,19,23,.08)}
  .pt-i{font-family:var(--head);font-size:30px;font-weight:600;color:var(--red)}
  .pt-card b{font-size:18px}.pt-card span:last-child{font-size:15px;color:var(--muted)}
  .pt-cta-sec{background:linear-gradient(120deg,var(--blue-dk),var(--blue));color:#fff}
  .pt-cta{display:flex;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap}
  .pt-cta h2{font-family:var(--head);font-size:clamp(40px,5vw,64px);line-height:.95;font-weight:600;text-transform:uppercase}
  .pt-cta p{color:#dfe5f5;max-width:52ch;margin-top:8px}
  .pt-btn{background:#fff;color:var(--blue);font-size:18px;padding:16px 26px}
  .pt-btn:hover{background:var(--blue-lt)}
  .p-cta{display:inline-block;margin-top:22px;font-size:14px;font-weight:700;color:#fff;border-bottom:1px solid currentColor;opacity:.85}
  .p-cta:hover{opacity:1}
  @media (max-width:980px){.pt-stats{grid-template-columns:repeat(2,minmax(0,1fr))}.pt-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:600px){.pt-stats,.pt-grid{grid-template-columns:1fr}}
'''

with open(f'{OUT}/assets/style.css', 'a', encoding='utf-8') as f: f.write(MAP_CSS + PT_CSS)
with open(f'{OUT}/assets/app.js', 'a', encoding='utf-8') as f: f.write(MAP_JS)

# ---------- „Najděte svůj nejbližší klub“ (stránka Členství, #nearClub) – kraj -> 3 nejbližší kluby vzdušnou čarou ----------
KRAJE = [('Hlavní město Praha', 14.42, 50.08), ('Středočeský kraj', 14.70, 49.95), ('Jihočeský kraj', 14.47, 48.97), ('Plzeňský kraj', 13.38, 49.74),
         ('Karlovarský kraj', 12.87, 50.23), ('Ústecký kraj', 14.03, 50.66), ('Liberecký kraj', 15.06, 50.77), ('Královéhradecký kraj', 15.83, 50.21),
         ('Pardubický kraj', 15.78, 50.04), ('Kraj Vysočina', 15.59, 49.40), ('Jihomoravský kraj', 16.61, 49.20), ('Olomoucký kraj', 17.25, 49.59),
         ('Zlínský kraj', 17.67, 49.22), ('Moravskoslezský kraj', 18.29, 49.82)]
_nc = [dict(n=c['name'], p=c.get('place') or c['region'], u=f"klub-{c['slug']}.html", x=GEO[c['slug']][0], y=GEO[c['slug']][1]) for c in CLUBS if c['slug'] in GEO]
NC_JS = '\n(function(){var s=document.getElementById("ncKraj"),L=document.getElementById("ncList");if(!s||!L)return;' \
        f'var K={json.dumps(KRAJE, ensure_ascii=False)},C={json.dumps(_nc, ensure_ascii=False)};' + \
        'K.forEach(function(k,i){var o=document.createElement("option");o.value=i;o.textContent=k[0];s.appendChild(o)});' \
        'function d(a,b,c,e){var r=Math.PI/180,x=(c-a)*r*Math.cos((b+e)/2*r),y=(e-b)*r;return Math.sqrt(x*x+y*y)*6371}' \
        'function esc(t){var q=document.createElement("span");q.textContent=t;return q.innerHTML}' \
        's.addEventListener("change",function(){if(s.value===""){L.innerHTML="";return}var k=K[+s.value];' \
        'var r=C.map(function(c){return [d(k[1],k[2],c.x,c.y),c]}).sort(function(a,b){return a[0]-b[0]}).slice(0,3);' \
        'L.innerHTML=r.map(function(z){var km=Math.round(z[0]/5)*5;return \'<div class="nc-card"><b>\'+esc(z[1].n)+\'</b><span>\'+esc(z[1].p)+\'</span><span class="km">\'+(km<10?"do 10 km":"cca "+km+" km")+\'</span><a href="\'+z[1].u+\'">Kontakt na klub →</a></div>\'}).join("")});})();\n'
with open(f'{OUT}/assets/app.js', 'a', encoding='utf-8') as f: f.write(NC_JS)
page('kluby.html', 'Kluby', 'kluby.html',
     page_head('Kluby', f'{len(CLUBS)} klubů po celé republice. Najděte klub ve svém okolí, ozvěte se mu a přijďte na trénink.', [(None, 'Kluby')], [(f'{len(CLUBS)} klubů', 'b')]) +
     MAP_HTML + f'<section class="on-blue"><div class="wrap"><div class="sec-head"><div class="sec-title"><h2>Všechny kluby</h2></div><p>Trenéři a kontakty. Kliknutím na klub zobrazíte jeho stránku s výsledky.</p></div><div class="clubs club-cards">{"".join(club_card_fn(c) for c in CLUBS)}</div></div></section>',
     desc='Kluby ČAWA na mapě České republiky s kontakty a postupem, jak začít s armwrestlingem.')
page('partneri.html', 'Staňte se partnerem', 'partneri.html',
     page_head('Staňte se partnerem', 'Podpořte český armwrestling. Silný sport s rostoucí komunitou, domácí soutěže a reprezentace na mistrovství Evropy a světa.', [('o-asociaci.html', 'O asociaci'), (None, 'Partneři')]) + PARTNER_BODY,
     desc='Možnosti partnerství s Českou asociací armwrestlingu: soutěže, reprezentace, web a sociální sítě.')
