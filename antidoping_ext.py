# Rozšíření stránky Antidoping – importuje build_site (exec ve stejném namespace)
SANCTIONS = [
    dict(name='Kateřina Opatrná', event='Mistrovství České republiky 2026', where='Loštice', test='28. 3. 2026 · při soutěži',
         length='3 roky', start='2026-04-28', until='2029-04-28',
         until_h='28. 4. 2029', src='clanek-dopingove-kontroly-mistrovstvi-ceske-republiky-28-03-2026.html'),
]
def _sanction_card(s):
    return f'''<article class="ban" data-start="{s['start']}" data-until="{s['until']}">
  <div class="ban-top"><span class="ban-pill">Zákaz činnosti</span><span class="ban-left"><b data-days>–</b> dní do konce trestu</span></div>
  <h3>{esc(s['name'])}</h3>
  <dl class="ban-meta">
    <div><dt>Soutěž</dt><dd>{esc(s['event'])}<small>{esc(s['where'])}</small></dd></div>
    <div><dt>Kontrola</dt><dd>{esc(s['test'])}</dd></div>
    <div><dt>Trest</dt><dd>{esc(s['length'])}<small>do {esc(s['until_h'])}</small></dd></div>
  </dl>
  <div class="ban-bar" role="img" aria-label="Uplynulá část trestu"><span data-bar></span></div>
  <div class="ban-foot"><span data-pct></span><a href="{s['src']}">Veřejné oznámení ČAWA →</a></div>
</article>'''

ICON = {
 'pill': '<path d="M10.5 20.5l10-10a4.95 4.95 0 1 0-7-7l-10 10a4.95 4.95 0 1 0 7 7z"/><path d="M8.5 8.5l7 7"/>',
 'jar': '<rect x="6" y="7" width="12" height="14" rx="2"/><path d="M8 3h8v4H8z"/><path d="M9 12h6M9 16h6"/>',
 'doc': '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M9 15l2 2 4-4"/>',
 'cup': '<path d="M7 3h10l-1.5 18h-7z"/><path d="M7.6 10h8.8"/>',
 'phone': '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
 'book': '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5z"/><path d="M4 19.5V21h16"/>',
 'flag': '<path d="M4 22V4M4 4h13l-2 4 2 4H4"/>',
 'search': '<circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/>',
 'list': '<path d="M9 6h11M9 12h11M9 18h11"/><circle cx="4.5" cy="6" r="1"/><circle cx="4.5" cy="12" r="1"/><circle cx="4.5" cy="18" r="1"/>',
}
def ic(k, s=26): return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[k]}</svg>'
EXT = 'target="_blank" rel="noopener"'

TABS = [
 ('lek', 'pill', 'Beru lék', 'Před užitím ho ověřte',
  '<p>Každý lék, i ten na předpis, si před užitím ověřte. Lékaři i lékárníkovi řekněte, že závodíte a podléháte dopingovým kontrolám.</p><ul class="do"><li>Vyhledejte lék podle názvu nebo naskenujte čárový kód v aplikaci <b>Čistý sport</b>.</li><li>Seznam léčivých přípravků označených pro doping najdete na antidoping.cz.</li><li>Když si nejste jistí, napište na <a href="mailto:leky@antidoping.cz">leky@antidoping.cz</a>.</li></ul>',
  [('https://www.antidoping.cz/zakazane-latky/lecive-pripravky-oznacene-pro-doping', 'Ověřit lék')]),
 ('doplnek', 'jar', 'Chci doplněk stravy', 'Největší riziko pro „čisté“ závodníky',
  '<p>Doplňky stravy neprocházejí kontrolou jako léky a mohou být kontaminované zakázanou látkou, aniž by to stálo na obalu. Za to, co je ve vašem těle, odpovídáte vždy vy, i když jste o látce nevěděli.</p><ul class="do"><li>Kupujte jen ověřené výrobky od důvěryhodných výrobců.</li><li>Vyhněte se přípravkům, které slibují „rychlý nárůst síly“ nebo „hormonální podporu“.</li><li>Schovejte si obal a účtenku, mohou se hodit jako důkaz.</li></ul>',
  [('https://www.antidoping.cz/zakazane-latky/doplnky-stravy', 'Doplňky stravy na antidoping.cz')]),
 ('tue', 'doc', 'Potřebuju zakázaný lék', 'Terapeutická výjimka (TUE)',
  '<p>Pokud kvůli nemoci musíte užívat lék se zakázanou látkou, požádejte o terapeutickou výjimku hned, jak to vaše situace vyžaduje. U látek zakázaných jen při soutěži podejte žádost nejméně 30 dní před soutěží.</p><ul class="do"><li>Žádost vyplňuje lékař a přikládá zdravotní dokumentaci.</li><li>Pro domácí soutěže ji vyřizuje Antidopingový výbor ČR.</li><li>Výjimka od ADV ČR platí jen v Česku. Před ME a MS si ověřte, zda ji musí uznat WAF, případně o ni požádejte přímo u WAF.</li></ul>',
  [('https://www.antidoping.cz/zakazane-latky/terapeuticke-vyjimky', 'Terapeutické výjimky (ADV ČR)'), ('https://www.waf-armwrestling.com/tue/', 'TUE u WAF')]),
 ('kontrola', 'cup', 'Přišel kontrolor', 'Jak probíhá dopingová kontrola',
  '<ol class="ad-steps"><li><b>Oznámení.</b> Kontrolor vám oznámí výběr ke kontrole. Od té chvíle jste stále pod dohledem.</li><li><b>Dostavení.</b> Na kontrolní stanoviště se dostavte co nejdříve. Vezměte si doklad totožnosti a můžete mít s sebou doprovod.</li><li><b>Výběr sady.</b> Sami si vyberete zapečetěnou sadu a zkontrolujete, že je neporušená.</li><li><b>Odběr.</b> Vzorek se rozdělí na A a B. Zapečetíte je sami.</li><li><b>Protokol.</b> Uveďte léky a doplňky, které jste v posledních dnech užili. Zkontrolujte údaje, podepište a vezměte si kopii.</li></ol><p class="warn">Odmítnutí nebo vyhýbání se kontrole je samo o sobě porušením pravidel a trestá se stejně přísně jako pozitivní nález.</p>',
  [('https://www.antidoping.cz/dopingova-kontrola/prava-a-povinnosti', 'Vaše práva a povinnosti'), ('https://www.antidoping.cz/dopingova-kontrola/prubeh', 'Průběh kontroly')]),
]
def _tabs():
    btns = ''.join(f'<button role="tab" id="adt-{k}" aria-controls="adp-{k}" aria-selected="{"true" if i == 0 else "false"}"{"" if i == 0 else " tabindex=\"-1\""}>{ic(icn, 22)}<span>{t}</span></button>' for i, (k, icn, t, *_ ) in enumerate(TABS))
    pans = ''
    for i, (k, icn, t, sub, body, lks) in enumerate(TABS):
        ls = ''.join(f'<a class="btn btn-blue" href="{u}" {EXT}>{l} ↗</a>' for u, l in lks)
        pans += f'<div class="ad-panel" role="tabpanel" id="adp-{k}" aria-labelledby="adt-{k}"{"" if i == 0 else " hidden"}><h3>{sub}</h3>{body}<div class="ad-cta">{ls}</div></div>'
    return f'<div class="ad-tabs"><div class="ad-tablist" role="tablist" aria-label="Co dělat, když…">{btns}</div><div class="ad-panels">{pans}</div></div>'

TOOLS = [
 ('phone', 'Aplikace Čistý sport', 'Ověření léků podle čárového kódu. Zdarma pro iOS i Android.', 'https://www.antidoping.cz/aplikace-cisty-sport'),
 ('list', 'Seznam zakázaných látek', 'Platná verze ke stažení, včetně seznamu na rok 2027.', 'https://www.antidoping.cz/zakazane-latky/zakazane-latky-a-metody'),
 ('book', 'E-learning ADEL', 'Online kurzy WADA v češtině pro závodníky i trenéry.', 'https://www.antidoping.cz/vzdelavani/e-learning'),
 ('search', 'Ověřit status u WAF', 'Databáze WAF: je závodník suspendován nebo v trestu?', 'https://www.waf-armwrestling.com/WAFSUSP/'),
 ('doc', 'Tresty WAF', 'Přehled sportovců potrestaných Světovou federací armwrestlingu.', 'https://www.waf-armwrestling.com/anti-doping/tested-athletes/'),
 ('flag', 'Nahlásit doping', 'Podezření můžete nahlásit Antidopingovému výboru ČR, i zcela anonymně.', 'https://www.antidoping.cz/nahlasit-doping'),
]
def _tools():
    return ''.join(f'<a class="tool" href="{u}" {EXT}><span class="tool-ic">{ic(i)}</span><b>{t} <em>↗</em></b><span>{d}</span></a>' for i, t, d, u in TOOLS)

AD_BODY = (
 f'''<section class="on-white ad-bans"><div class="wrap">
  <div class="sec-head"><div class="sec-title"><h2>Aktuální tresty</h2></div><p>Sportovci, kterým ČAWA zveřejnila zákaz činnosti. Po dobu trestu nesmějí startovat na žádné soutěži ani se jí účastnit v jiné roli, například jako trenér nebo rozhodčí.</p></div>
  <div class="ban-list">{''.join(_sanction_card(s) for s in SANCTIONS)}</div>
  <p class="ban-empty" hidden>Momentálně není zveřejněn žádný aktivní trest.</p>
  <p class="ban-note">Údaje zveřejňujeme podle Světového antidopingového kodexu po dobu trvání trestu. Po jeho skončení záznam ze seznamu automaticky zmizí. Tresty uložené jinými federacemi ověříte v databázi WAF.</p>
  <div class="ad-cta"><a class="btn btn-line ink" href="https://www.waf-armwrestling.com/WAFSUSP/" {EXT}>Ověřit závodníka u WAF ↗</a></div>
</div></section>
<section class="ad-what"><div class="wrap">
  <div class="sec-head"><div class="sec-title"><h2>Co dělat, když…</h2></div><p>Nejčastější situace, ve kterých se závodníci dostanou do problému. Většině se dá předejít.</p></div>
  {_tabs()}
</div></section>
<section class="ad-2027"><div class="wrap">
  <div class="y27"><span class="y27-tag">Od 1. 1. 2027</span><h2>Nová pravidla</h2><p>Od nového roku platí nový Světový antidopingový kodex 2027 a nový Seznam zakázaných látek a metod.</p></div>
  <div class="y27-grid">
    <div><b>Nový Kodex 2027</b><span>Nahrazuje Kodex 2021. Platí pro všechny soutěže ČAWA, ME i MS.</span></div>
    <div><b>Tresty 2 / 3 / 4 roky</b><span>Délka trestu se nově odstupňuje podle míry úmyslu a toho, jak se látka do těla dostala.</span></div>
    <div><b>Nový seznam látek</b><span>Lék, který byl v pořádku loni, může být letos zakázaný. Ověřte si ho znovu.</span></div>
  </div>
</div></section>
<section class="on-white"><div class="wrap">
  <div class="sec-head"><div class="sec-title"><h2>Nástroje a odkazy</h2></div><p>Všechno, co potřebujete k ověření léků, vzdělávání i nahlášení podezření.</p></div>
  <div class="tools">{_tools()}</div>
</div></section>''')

AD_CSS = '''
  /* ===== Antidoping ===== */
  .ad-bans .sec-head p{max-width:60ch}
  .ban-list{display:grid;gap:18px}
  .ban{position:relative;background:var(--ink);color:#fff;border-radius:18px;padding:26px 28px 22px;overflow:hidden;border-left:8px solid var(--red)}
  .ban::after{content:"";position:absolute;right:-60px;top:-60px;width:220px;height:220px;border-radius:50%;background:radial-gradient(circle,rgba(204,34,41,.35),transparent 70%);pointer-events:none}
  .ban-top{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}
  .ban-pill{background:var(--red);font-size:11px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:6px 10px;border-radius:999px}
  .ban-left{font-size:14px;color:#c4c9d6}.ban-left b{font-family:var(--head);font-size:34px;font-weight:600;color:#fff;margin-right:4px;vertical-align:-4px}
  .ban h3{font-family:var(--head);font-size:clamp(36px,4.4vw,54px);line-height:1;font-weight:600;text-transform:uppercase;margin:14px 0 18px}
  .ban-meta{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;border-top:1px solid rgba(255,255,255,.12);padding-top:16px}
  .ban-meta dt{font-size:11px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#8d94a5;margin-bottom:4px}
  .ban-meta dd{font-weight:600;overflow-wrap:anywhere}.ban-meta small{display:block;font-weight:400;color:#c4c9d6;font-size:13px}
  .ban-meta ul{list-style:none;display:grid;gap:2px}
  .ban-bar{height:8px;border-radius:99px;background:rgba(255,255,255,.12);margin-top:22px;overflow:hidden}
  .ban-bar span{display:block;height:100%;width:0;background:linear-gradient(90deg,var(--red),#ff5a5f);border-radius:inherit;transition:width 1.6s cubic-bezier(.2,.7,.2,1)}
  .ban-foot{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-top:10px;font-size:13px;color:#c4c9d6}
  .ban-foot a{color:#fff;font-weight:700;border-bottom:1px solid currentColor}
  .ban-empty{padding:22px;border:1px dashed var(--line);border-radius:14px;color:var(--muted)}
  .ban-note{margin-top:18px;font-size:14px;color:var(--muted);max-width:80ch}
  .ad-cta{display:flex;gap:12px;flex-wrap:wrap;margin-top:18px}
  .btn-line.ink{color:var(--ink)}
  .ad-what{background:var(--paper)}
  .ad-tabs{display:grid;grid-template-columns:280px 1fr;gap:20px;align-items:start}
  .ad-tablist{display:grid;gap:10px}
  .ad-tablist button{display:flex;align-items:center;gap:12px;text-align:left;font:inherit;font-weight:700;font-size:16px;padding:16px 18px;border-radius:14px;border:1px solid var(--line);background:#fff;color:var(--ink);cursor:pointer;transition:background .2s,color .2s,transform .2s}
  .ad-tablist button:hover{transform:translateX(3px)}
  .ad-tablist button svg{color:var(--blue);flex:none}
  .ad-tablist button[aria-selected="true"]{background:var(--blue);border-color:var(--blue);color:#fff}
  .ad-tablist button[aria-selected="true"] svg{color:#fff}
  .ad-tablist button:focus-visible{outline:3px solid var(--red);outline-offset:2px}
  .ad-panel{background:#fff;border:1px solid var(--line);border-radius:16px;padding:28px;animation:adIn .35s ease}
  @keyframes adIn{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
  .ad-panel h3{font-family:var(--head);font-size:32px;line-height:1;font-weight:600;text-transform:uppercase;color:var(--blue);margin-bottom:12px}
  .ad-panel p{color:var(--ink-2);max-width:70ch}
  .ad-panel a:not(.btn){color:var(--blue);font-weight:700;border-bottom:1px solid currentColor}
  .ad-panel .do{list-style:none;display:grid;gap:8px;margin-top:14px}
  .ad-panel .do li{position:relative;padding-left:28px}
  .ad-panel .do li::before{content:"";position:absolute;left:0;top:4px;width:16px;height:16px;border-radius:50%;background:var(--blue-lt) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%232b50aa' stroke-width='4'%3E%3Cpath d='M5 12l5 5 9-10'/%3E%3C/svg%3E") center/10px no-repeat}
  .ad-panel .ad-steps{list-style:none;counter-reset:s;display:grid;gap:10px}
  .ad-panel .ad-steps li{display:block;counter-increment:s;position:relative;padding-left:44px;min-height:32px}
  .ad-panel .ad-steps li::before{content:counter(s);position:absolute;left:0;top:-2px;width:32px;height:32px;border-radius:8px;background:var(--red);color:#fff;font-family:var(--head);font-size:22px;display:grid;place-items:center;padding-top:3px}
  .ad-panel .warn{margin-top:16px;padding:12px 16px;border-radius:12px;background:#fdecec;color:var(--red-dk);font-weight:600;font-size:15px}
  .ad-2027{background:linear-gradient(120deg,var(--blue-dk),var(--blue));color:#fff}
  .ad-2027 .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.6fr);gap:32px;align-items:center}
  .y27-tag{display:inline-block;background:var(--red);font-size:11px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;padding:6px 10px;border-radius:999px}
  .y27 h2{font-family:var(--head);font-size:clamp(40px,5vw,64px);line-height:.95;font-weight:600;text-transform:uppercase;margin:12px 0 10px}
  .y27 p{color:#dfe5f5}
  .y27-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
  .y27-grid div{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.18);border-radius:14px;padding:18px}
  .y27-grid b{display:block;font-family:var(--head);font-size:23px;line-height:1;font-weight:600;text-transform:uppercase;margin-bottom:8px}
  .y27-grid span{font-size:14px;color:#dfe5f5}
  .tools{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
  .tool{display:grid;gap:6px;padding:22px;border:1px solid var(--line);border-radius:16px;background:#fff;color:var(--ink);transition:transform .2s,box-shadow .2s,border-color .2s}
  .tool:hover{transform:translateY(-3px);box-shadow:0 14px 30px rgba(18,19,23,.08);border-color:var(--blue)}
  .tool-ic{width:48px;height:48px;border-radius:12px;background:var(--blue-lt);color:var(--blue);display:grid;place-items:center;margin-bottom:6px}
  .tool b{font-size:17px}.tool b em{font-style:normal;color:var(--blue)}
  .tool span:last-child{font-size:14px;color:var(--muted)}
  @media (max-width:980px){.ban-meta{grid-template-columns:repeat(2,minmax(0,1fr))}.ad-tabs{grid-template-columns:1fr}.ad-tablist{grid-template-columns:repeat(2,minmax(0,1fr))}.ad-2027 .wrap{grid-template-columns:1fr}.tools{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:600px){.ban{padding:22px 20px}.ban-meta{grid-template-columns:1fr}.ad-tablist{grid-template-columns:1fr}.y27-grid{grid-template-columns:1fr}.tools{grid-template-columns:1fr}.ad-panel{padding:22px}}
  @media (prefers-reduced-motion:reduce){.ban-bar span,.ad-panel,.tool,.ad-tablist button{transition:none;animation:none}}
'''

AD_JS = '''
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
'''
