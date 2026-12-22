# Rozšíření webu: profily závodníků, kalendář .ics, OG náhledy, sitemap, JSON-LD, lokální písma.
# Spouští se z build_site.py přes exec() – sdílí jeho namespace (R, CH_CATS, CLUBS, page, page_head, esc, OUT, ...).
import unicodedata, glob, os, datetime as _dt
from collections import Counter, defaultdict

BASE = 'https://www.armwrestling.cz/'   # cílová adresa webu – po převodu do WordPressu upravit podle skutečných URL
TODAY = _dt.date.today().isoformat()

def _fold(s):
    s = unicodedata.normalize('NFKD', s)
    return ''.join(ch for ch in s if not unicodedata.combining(ch)).lower()
def _akey0(name):
    return ' '.join(sorted(_fold(name).replace('-', ' ').split()))
# varianty zápisu stejného jména (překlepy ve výsledcích) -> jednotný tvar
ALIAS = {'Bernát Adrian': 'Bernáth Adrián', 'Hadyak Lubomír': 'Hadjak Lubomír', 'Hergott Nikolas': 'Hergott Nicolas', 'Horytskyi Rostislav': 'Horytskyi Rostyslav',
         'Macejková Lucie': 'Macejková Lucia', 'Martynek Jakub': 'Martinek Jakub', 'Pelekh Nazari': 'Pelekh Nazarii', 'Pufer Adam': 'Puffer Adam',
         'Stechuk Maxim': 'Shtechuk Maxim', 'Šrejer Jan': 'Šrajer Jan', 'Světík Vojtěch': 'Světlík Vojtěch', 'Tavali Nicolas': 'Tavali Nikolas', 'Yarovii Vsevolod': 'Yarovyi Vsevolod',
         # potvrzeno ČAWA 7. 12. 2026
         'Juřik Mikoláš': 'Juřík Mikuláš', 'Rizunenko Max': 'Rizunenko Maksym', 'Matejčík Matyas Pavel': 'Matejčík Matyas', 'Pham Tiem': 'Pham Tien Phúc'}
ALIAS_KEY = {_akey0(v): _akey0(c) for v, c in ALIAS.items()}
DISPLAY = {_akey0(c): c for c in ALIAS.values()}
def akey(name):
    k = _akey0(name); return ALIAS_KEY.get(k, k)
COUNTRY = {'SVK': 'Slovensko', 'CZE': 'Česko', 'UKR': 'Ukrajina', 'POL': 'Polsko', 'AUT': 'Rakousko', 'GER': 'Německo', 'SRB': 'Srbsko', 'CRO': 'Chorvatsko', 'HUN': 'Maďarsko',
           'MDA': 'Moldavsko', 'LAT': 'Lotyšsko', 'SLO': 'Slovinsko', 'GEO': 'Gruzie', 'ROU': 'Rumunsko', 'USA': 'USA', 'MON': 'Mongolsko'}
def _slug(s):
    s = _fold(s); s = re.sub(r'[^a-z0-9]+', '-', s).strip('-'); return s or 'zavodnik'
def _dparse(d):
    m = re.match(r'(\d+)\.\s*(\d+)\.\s*(\d{4})', d); return f'{m.group(3)}-{int(m.group(2)):02d}-{int(m.group(1)):02d}' if m else ''

CLUB_BY_RNAME = {}
for c in CLUBS:
    for nm in {c['name'], c['rname']}: CLUB_BY_RNAME[nm] = c
def _club_lookup(n):
    if n in CLUB_BY_RNAME: return CLUB_BY_RNAME[n]
    n2 = n.replace(' u Nového Jičína', ' u NJ')
    return CLUB_BY_RNAME.get(n2)

# ---------- 1) data závodníků ----------
ATH = {}
def _get(key):
    if key not in ATH: ATH[key] = dict(names=Counter(), clubs=Counter(), res=[], ch=[])
    return ATH[key]
COMPS = []
for ci, r in enumerate(R):
    COMPS.append([r['id'], r['n'], r['d'], _dparse(r.get('sd') or r['d'])])
    for cat in r['cats']:
        lab = f"{cat['g']} · {cat['h']} ruka · {cat['w']}"
        for k, p in enumerate(cat['r']):
            nm = re.sub(r'\s+', ' ', p[0]).strip()
            if not nm or ' ' not in nm: continue   # bez křestního jména (jen příjmení z protokolu) profil nevzniká
            a = _get(akey(nm)); a['names'][nm] += 1
            if p[1] and p[1] != '—': a['clubs'][p[1]] += 1   # '—' = klub neznámý (Vánoční páka 2026)
            a['res'].append([ci, lab, k + 1])
for t, ranked, repre in CH_CATS:
    for rk, n, c, pts in ranked + repre:
        a = _get(akey(n))
        if not a['names']:
            parts = n.split(); a['names'][' '.join(parts[-1:] + parts[:-1])] += 1
        if c: a['clubs'][c] += 1
        if rk: a['ch'].append([t, rk, pts])
        else: a['rep'] = 1
# profily mají všichni závodníci z výsledků kromě těch, kteří startovali za jiný stát (kód země ≠ CZE).
# Členové klubů ČAWA, reprezentanti a závodníci Challengeru mají profil vždy. (Pravidlo ČAWA 6. 12. 2026.)
def _foreign(a): return any(re.fullmatch(r'[A-Z]{3}', c) and c != 'CZE' for c in a['clubs'])
ATH = {k: a for k, a in ATH.items() if a['ch'] or a.get('rep') or any(_club_lookup(c) for c in a['clubs']) or not _foreign(a)}

A_LIST, SLUGS, SEEN = [], {}, set()
for key, a in ATH.items():
    name = DISPLAY.get(key) or a['names'].most_common(1)[0][0]
    s = _slug(name); base = s; i = 2
    while s in SEEN: s = f'{base}-{i}'; i += 1
    SEEN.add(s); SLUGS[key] = s
    clubs, ctry = [], []
    for cn, _ in a['clubs'].most_common():
        if re.fullmatch(r'[A-Z]{3}', cn): ctry.append(COUNTRY.get(cn, cn)); continue
        cl = _club_lookup(cn)
        clubs.append([cl['name'] if cl else cn, club_url(cl['slug']) if cl else ''])
    if not clubs: clubs = [[c, ''] for c in ctry if c != 'Česko'] or [[c, ''] for c in ctry]
    med = [sum(1 for x in a['res'] if x[2] == i) for i in (1, 2, 3)]
    a['res'].sort(key=lambda x: (COMPS[x[0]][3], -x[2]), reverse=True)
    A_LIST.append(dict(s=s, n=name, c=clubs, r=a['res'], ch=a['ch'], m=med, rp=a.get('rep', 0)))
A_LIST.sort(key=lambda x: _fold(x['n']))
def aslug(name): return SLUGS.get(akey(re.sub(r'\s+', ' ', name).strip()))
N_ATH = len(A_LIST); N_RES = sum(len(a['r']) for a in A_LIST)

open(f'{OUT}/assets/athletes.js', 'w', encoding='utf-8').write(
    'window.AC=' + json.dumps(COMPS, ensure_ascii=False) + ';window.AT=' + json.dumps(A_LIST, ensure_ascii=False, separators=(',', ':')) + ';')

top = sorted(A_LIST, key=lambda a: (-a['m'][0], -a['m'][1], -a['m'][2], -len(a['r'])))[:12]
def _top_card(i, a):
    club = a['c'][0][0] if a['c'] else 'jednotlivec'
    return f'<a class="at-top" href="#{a["s"]}"><span class="at-rank">{i}</span><span class="at-nm"><b>{esc(a["n"])}</b><small>{esc(club)}</small></span><span class="at-med"><i class="g">{a["m"][0]}</i><i class="s">{a["m"][1]}</i><i class="b">{a["m"][2]}</i></span></a>'
ATH_BODY = f'''<section class="on-white at-sec"><div class="wrap">
  <div class="at-search">
    <label for="atQ" class="at-lbl">Najděte závodníka</label>
    <div class="at-box"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/></svg>
    <input id="atQ" type="search" autocomplete="off" placeholder="Jméno nebo příjmení, např. Kerel" aria-controls="atSug" aria-autocomplete="list" aria-expanded="false" role="combobox">
    <ul id="atSug" class="at-sug" role="listbox" hidden></ul></div>
    <p class="at-hint">Profily mají všichni závodníci z výsledků kromě těch, kteří startovali za jiný stát. Vznikají automaticky ze zpracovaných výsledků soutěží 2025–2026. Chybí vám výsledek? Napište na <a href="mailto:info@armwrestling.cz">info@armwrestling.cz</a>.</p>
  </div>
  <div id="atProfile" class="at-profile" hidden></div>
  <div id="atHome">
    <div class="sec-head"><div class="sec-title"><h2>Nejúspěšnější</h2></div><p>Nejvíce vítězství v soutěžích 2025–2026. Klikněte na jméno a zobrazí se celý profil.</p></div>
    <div class="at-tops">{"".join(_top_card(i + 1, a) for i, a in enumerate(top))}</div>
  </div>
</div></section>'''

AT_CSS = '''
  nav>ul>li>a{white-space:nowrap}

  /* ===== Karty soutěží: úvod (kompaktní) a stránka Soutěže (široké) ===== */
  .upcoming.compact{grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;align-items:stretch}
  .upcoming.compact .ev{display:flex;flex-direction:column}
  .upcoming.compact .poster{aspect-ratio:210/297;width:100%}   /* poměr A: celý plakát (Podivín, MČR) */
  .upcoming.compact .poster img{object-fit:cover;object-position:top}
  .upcoming.compact .ev-body{display:flex;flex-direction:column;padding:18px 18px 16px}
  .upcoming.compact .ev-date b{font-size:36px}
  .upcoming.compact .ev h3.t{font-size:28px;margin:6px 0 4px;hyphens:manual}
  .upcoming.compact .ev-place{margin-bottom:10px}
  .upcoming.compact .cal-add{margin-top:auto;padding-top:12px;justify-content:space-between;gap:8px;flex-wrap:nowrap}
  .upcoming.compact .cal-btn{padding:8px 11px;font-size:13px;white-space:nowrap;gap:6px}
  .upcoming.compact .ev-more{font-size:13px;white-space:nowrap}
  .ch-mini{align-self:flex-start;margin:8px 0 2px;font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#16181d;background:#e2b13c;padding:4px 8px;border-radius:6px}
  .ev-more{font-size:14px;font-weight:700;color:var(--blue);order:-1}
  .ev-more:hover{text-decoration:underline}
  .upcoming.wide{grid-template-columns:1fr;gap:22px}
  .upcoming.wide .ev{display:grid;grid-template-columns:300px minmax(0,1fr);align-items:start}
  .upcoming.wide .poster{aspect-ratio:auto;height:auto;align-self:stretch;background:#fff;display:flex;align-items:flex-start;padding:18px 0 18px 18px}
  .upcoming.wide .poster img{width:100%;height:auto;object-fit:contain;object-position:top;border-radius:10px;box-shadow:0 10px 28px rgba(18,19,23,.18)}
  .upcoming.wide .ev-body{border-top:0;border-left:5px solid var(--blue);align-self:stretch;padding:26px 30px}
  .upcoming.wide .ev:nth-child(odd) .ev-body{border-left-color:var(--red)}
  .upcoming.wide .ev.gold .ev-body{border-left-color:#d4a531}
  .upcoming.wide .facts{grid-template-columns:repeat(2,minmax(0,1fr));column-gap:28px}
  .upcoming.wide .ch-badge{max-width:460px}
  .ev{scroll-margin-top:96px}
  @media (max-width:1199px){.upcoming.compact{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:1080px){.upcoming.wide .ev{grid-template-columns:240px minmax(0,1fr)}.upcoming.wide .facts{grid-template-columns:1fr}}
  @media (max-width:640px){.upcoming.compact{grid-template-columns:1fr}.upcoming.compact .poster{aspect-ratio:4/3}.upcoming.wide .ev{grid-template-columns:1fr}.upcoming.wide .poster{aspect-ratio:4/3;padding:0}.upcoming.wide .poster img{height:100%;object-fit:cover;border-radius:0;box-shadow:none}.upcoming.wide .ev-body{border-left:0;border-top:5px solid var(--blue)}.upcoming.wide .ev:nth-child(odd) .ev-body{border-top-color:var(--red)}}
  /* ===== Sociální sítě v hlavičce ===== */
  .nav-right{display:flex;align-items:center;gap:12px}
  .soc{display:flex;gap:6px}
  .soc a{width:36px;height:36px;border-radius:50%;display:grid;place-items:center;color:var(--ink);background:var(--paper);border:1px solid var(--line);transition:background .2s,color .2s,border-color .2s,transform .2s}
  .soc a:hover{transform:translateY(-2px);color:#fff}
  .soc a.srch:hover{background:var(--blue);border-color:var(--blue)}
  .soc a[aria-label*="Facebook"]:hover{background:#1877f2;border-color:#1877f2}
  .soc a[aria-label*="Instagram"]:hover{background:linear-gradient(45deg,#f58529,#dd2a7b 55%,#8134af);border-color:#dd2a7b}
  .soc a:focus-visible{outline:3px solid var(--blue);outline-offset:2px}
  .fed{display:flex;gap:6px}
  .fed a{height:36px;padding:0 10px;border-radius:999px;display:grid;place-items:center;font-family:var(--head);font-size:19px;font-weight:600;letter-spacing:.04em;padding-top:3px;color:var(--blue);background:var(--blue-lt);border:1px solid transparent;transition:background .2s,color .2s,transform .2s}
  .fed a:hover{background:var(--blue);color:#fff;transform:translateY(-2px)}
  .fed a:focus-visible{outline:3px solid var(--blue);outline-offset:2px}
  .kicker a{color:inherit;border-bottom:1px solid currentColor}
  .kicker a:hover{color:#fff}
  @media (min-width:1081px) and (max-width:1199px){.fed{display:none}}
  @media (max-width:560px){.fed{display:none}}
  @media (min-width:1081px) and (max-width:1440px){.nav{gap:10px}nav>ul{gap:0}nav>ul>li>a{padding:8px 7px;font-size:19px}.nav-right{gap:8px}.nav-right .btn{padding:10px 14px}.brand small{font-size:10px}}
  @media (max-width:1080px){.nav-right .btn-red{display:none}.nav-right{gap:8px}}
  @media (max-width:400px){.soc a{width:32px;height:32px}}@media (max-width:620px){.brand small{display:none}}

  /* ===== Závodníci ===== */
  .at-search{position:relative;max-width:760px;margin:0 auto 40px}
  .at-lbl{display:block;font-family:var(--head);font-size:30px;line-height:1;font-weight:600;text-transform:uppercase;margin-bottom:10px}
  .at-box{position:relative;display:flex;align-items:center;gap:12px;background:#fff;border:2px solid var(--ink);border-radius:14px;padding:0 18px;color:var(--muted);transition:border-color .2s,box-shadow .2s}
  .at-box:focus-within{border-color:var(--blue);box-shadow:0 0 0 4px var(--blue-lt)}
  .at-box input{flex:1;border:0;outline:0;font:inherit;font-size:18px;padding:16px 0;background:transparent;color:var(--ink);min-width:0}
  .at-sug{position:absolute;z-index:20;left:-2px;right:-2px;top:calc(100% + 6px);list-style:none;background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:0 18px 40px rgba(18,19,23,.14);max-height:380px;overflow:auto;padding:6px}
  .at-sug li{display:flex;justify-content:space-between;gap:12px;padding:10px 12px;border-radius:10px;cursor:pointer}
  .at-sug li small{color:var(--muted);font-size:13px;text-align:right}
  .at-sug li[aria-selected="true"],.at-sug li:hover{background:var(--blue-lt)}
  .at-sug .none{color:var(--muted);cursor:default}
  .at-hint{margin-top:12px;font-size:14px;color:var(--muted)}
  .at-hint a{color:var(--blue);font-weight:700}
  .at-tops{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
  .at-top{display:grid;grid-template-columns:36px 1fr auto;align-items:center;gap:12px;padding:14px 16px;border:1px solid var(--line);border-radius:14px;background:#fff;color:var(--ink);transition:transform .2s,border-color .2s,box-shadow .2s}
  .at-top:hover{transform:translateY(-2px);border-color:var(--blue);box-shadow:0 10px 24px rgba(18,19,23,.07)}
  .at-rank{font-family:var(--head);font-size:30px;font-weight:600;color:var(--blue);text-align:center;padding-top:3px}
  .at-nm{min-width:0}.at-nm b{display:block;overflow-wrap:anywhere}.at-nm small{display:block;font-size:13px;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .at-med{display:flex;gap:4px}
  .at-med i{font-style:normal;width:28px;height:28px;border-radius:50%;display:grid;place-items:center;font-size:13px;font-weight:800;color:#fff}
  .at-med .g,.apl.p1{background:#d6a52b}.at-med .s,.apl.p2{background:#9aa1ab}.at-med .b,.apl.p3{background:#b06f3f}
  .at-profile{animation:adIn .35s ease}
  .at-card{background:var(--ink);color:#fff;border-radius:20px;padding:30px;position:relative;overflow:hidden}
  .at-card::before{content:"";position:absolute;left:0;right:0;top:0;height:6px;background:linear-gradient(90deg,#fff 0 33.3%,var(--blue) 33.3% 66.6%,var(--red) 66.6%)}
  .at-back{display:inline-flex;gap:6px;font-size:14px;font-weight:700;color:#c4c9d6;margin-bottom:14px;background:none;border:0;cursor:pointer;font-family:inherit;padding:0}
  .at-back:hover{color:#fff}
  .at-card h2{font-family:var(--head);font-size:clamp(40px,6vw,72px);line-height:.95;font-weight:600;text-transform:uppercase;overflow-wrap:anywhere}
  .at-clubs{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0 22px}
  .at-clubs a,.at-clubs span{font-size:13px;font-weight:700;padding:6px 12px;border-radius:999px;background:rgba(255,255,255,.1);color:#fff}
  .at-clubs a:hover{background:var(--blue)}
  .at-clubs .at-rep{background:var(--red)}
  .at-stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
  .at-stat{background:rgba(255,255,255,.07);border-radius:14px;padding:14px 16px}
  .at-stat b{display:block;font-family:var(--head);font-size:44px;line-height:1;font-weight:600}
  .at-stat span{font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#a9b0c0}
  .at-stat.g b{color:#e9bd4c}.at-stat.s b{color:#c9ced6}.at-stat.b b{color:#d08a57}
  .at-ch{margin-top:16px;display:flex;flex-wrap:wrap;gap:10px}
  .at-ch a{display:flex;align-items:center;gap:10px;padding:10px 14px;border-radius:12px;background:linear-gradient(90deg,rgba(226,177,60,.25),rgba(226,177,60,.08));color:#fff;font-size:14px}
  .at-ch a b{color:#e2b13c}
  .at-share{position:absolute;top:26px;right:26px;display:inline-flex;align-items:center;gap:8px;font:inherit;font-size:14px;font-weight:700;color:#fff;background:rgba(255,255,255,.1);border:0;border-radius:999px;padding:9px 14px;cursor:pointer}
  .at-share:hover{background:var(--blue)}
  .at-res{margin-top:22px}
  .at-res h3{font-family:var(--head);font-size:34px;font-weight:600;text-transform:uppercase;margin-bottom:10px}
  .at-tbl{width:100%;border-collapse:collapse;background:#fff;border:1px solid var(--line);border-radius:14px;overflow:hidden;font-size:15px;min-width:560px}
  .at-tbl th{text-align:left;font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);padding:12px 16px;border-bottom:1px solid var(--line)}
  .at-tbl td{padding:10px 16px;border-top:1px solid var(--line);vertical-align:middle}
  .at-tbl td a{color:var(--blue);font-weight:700}
  .at-tbl td small{display:block;color:var(--muted);font-size:12px}
  .apl{display:inline-grid;place-items:center;min-width:32px;height:32px;padding:0 6px;border-radius:10px;background:var(--paper);font-weight:800;font-size:14px;color:var(--ink)}
  .apl.p1,.apl.p2,.apl.p3{color:#fff}
  a.ath{color:inherit;border-bottom:1px dotted currentColor}
  a.ath:hover{color:var(--blue);border-bottom-style:solid}
  @media (max-width:980px){.at-tops{grid-template-columns:repeat(2,minmax(0,1fr))}.at-stats{grid-template-columns:repeat(2,minmax(0,1fr))}}
  @media (max-width:600px){.at-sec .sec-title h2{font-size:46px;overflow-wrap:break-word;hyphens:auto}.at-tops{grid-template-columns:1fr}.at-card{padding:22px}.at-share{position:static;margin-bottom:12px}}
'''
AT_JS = r'''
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
'''

# ---------- 2) kalendář (.ics) ----------
EV_FULL = [  # název, start ISO, konec ISO, místo, popis, slug
 ('Velká cena Podivína v páce', '2027-01-16T09:30:00+01:00', '2027-01-16T18:00:00+01:00', 'Sportovní hala Podivín', 'ČAWA Challenger Series. Registrace a vážení 9:30–11:30, finále 16:30–18:00.', 'podivin-2027'),
 ('Golemova ruka 2027', '2027-02-13T11:30:00+01:00', '2027-02-13T19:00:00+01:00', 'Orea Congress Hotel, Křižanovského 458, Brno', "26. Golem's Hand, presented by King of the Table. ČAWA Challenger Series. Vážení pá 12. 2. 17–20 a so 13. 2. 8–10, start 11:30, finále seniorů 17:00.", 'golemova-ruka-2027'),
 ('Visegrad GP', '2027-03-20T10:00:00+01:00', '2027-03-20T18:00:00+01:00', 'Bük, Maďarsko', 'Mezinárodní soutěž.', 'visegrad-gp-2027'),
 ('Mistrovství České republiky v armwrestlingu', '2027-04-03T10:00:00+02:00', '2027-04-03T18:00:00+02:00', 'Kino Dlabačov, Bělohorská 24, Praha 6', 'Mistrovství ČR 2027. ČAWA Challenger Series.', 'mcr-2027'),
 ('Břeclavská páka', '2027-06-12T10:00:00+02:00', '2027-06-12T18:00:00+02:00', 'Břeclav', 'ČAWA Challenger Series.', 'breclavska-paka-2027'),
]
def _ics_dt(iso):
    d = _dt.datetime.fromisoformat(iso).astimezone(_dt.timezone.utc); return d.strftime('%Y%m%dT%H%M%SZ')
def _ics_esc(s): return s.replace('\\', '\\\\').replace(';', '\\;').replace(',', '\\,').replace('\n', '\\n')
def _ics_fold(line):
    b = line.encode('utf-8'); out = []
    while len(b) > 74:
        cut = 74
        while (b[cut] & 0xC0) == 0x80: cut -= 1
        out.append(b[:cut].decode()); b = b' ' + b[cut:]
    out.append(b.decode()); return '\r\n'.join(out)
def _vevent(e):
    n, s, en, loc, desc, sl = e
    L = ['BEGIN:VEVENT', f'UID:{sl}@armwrestling.cz', f'DTSTAMP:{_dt.datetime.now(_dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")}', f'DTSTART:{_ics_dt(s)}', f'DTEND:{_ics_dt(en)}',
         f'SUMMARY:{_ics_esc(n)}', f'LOCATION:{_ics_esc(loc)}', f'DESCRIPTION:{_ics_esc(desc + " Čas konce je orientační. Více na " + BASE + "souteze.html")}',
         f'URL:{BASE}souteze.html', 'END:VEVENT']
    return L
def _cal(events, name):
    L = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//CAWA//Souteze//CS', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH', f'X-WR-CALNAME:{_ics_esc(name)}', 'X-WR-TIMEZONE:Europe/Prague']
    for e in events: L += _vevent(e)
    L.append('END:VCALENDAR'); return '\r\n'.join(_ics_fold(x) for x in L) + '\r\n'
os.makedirs(f'{OUT}/assets/kalendar', exist_ok=True)
for e in EV_FULL:
    open(f'{OUT}/assets/kalendar/{e[5]}.ics', 'w', encoding='utf-8', newline='').write(_cal([e], e[0]))
open(f'{OUT}/assets/kalendar/souteze-cawa.ics', 'w', encoding='utf-8', newline='').write(_cal(EV_FULL, 'Soutěže ČAWA'))
def _gcal(e):
    from urllib.parse import quote
    return ('https://calendar.google.com/calendar/render?action=TEMPLATE&text=' + quote(e[0]) + '&dates=' + _ics_dt(e[1]) + '/' + _ics_dt(e[2]) +
            '&location=' + quote(e[3]) + '&details=' + quote(e[4]))
CAL_IC = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M12 13v5M9.5 15.5h5"/></svg>'
def cal_btns(e):
    return (f'<div class="cal-add"><a class="cal-btn" href="assets/kalendar/{e[5]}.ics" download>{CAL_IC}Přidat do kalendáře</a>'
            f'<a class="cal-g" href="{esc(_gcal(e))}" target="_blank" rel="noopener">Google Kalendář ↗</a></div>')
CAL_CSS = '''
  .cal-add{display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin-top:16px}
  .cal-btn{display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:700;padding:9px 14px;border-radius:10px;background:var(--blue);color:#fff;transition:background .2s}
  .cal-btn:hover{background:var(--blue-dk)}
  .cal-g{font-size:13px;font-weight:700;color:var(--blue);border-bottom:1px solid currentColor}
  .ev.gold .cal-g{color:inherit}
  .cal-season{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;margin-top:24px;padding:18px 22px;border-radius:14px;background:var(--blue-lt)}
  .cal-season p{font-weight:600}
  .tl-cal{display:inline-flex;margin-top:6px;font-size:12px;font-weight:700;color:var(--blue);gap:5px;align-items:center}
'''

# ---------- 3) sdílecí obrázek ----------
def _og_image():
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1200, 630
    im = Image.new('RGB', (W, H), (18, 19, 23)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, H], fill=(28, 58, 128))
    for i, col in enumerate([(255, 255, 255), (43, 80, 170), (204, 34, 41)]):
        d.rectangle([i * W // 3, H - 16, (i + 1) * W // 3, H], fill=col)
    lg = Image.open(f'{OUT}/assets/img/logo.png').convert('RGBA'); lg.thumbnail((300, 300))
    circ = Image.new('RGBA', (330, 330), (0, 0, 0, 0)); ImageDraw.Draw(circ).ellipse([0, 0, 329, 329], fill=(255, 255, 255, 255))
    circ.alpha_composite(lg, ((330 - lg.width) // 2, (330 - lg.height) // 2))
    im.paste(circ, (90, (H - 16 - 330) // 2), circ)
    fb = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; fr = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
    f1 = ImageFont.truetype(fb, 92); f2 = ImageFont.truetype(fb, 40); f3 = ImageFont.truetype(fr, 30)
    x = 480
    d.text((x, 170), 'ČAWA', font=f1, fill=(255, 255, 255))
    d.text((x, 290), 'ČESKÁ ASOCIACE', font=f2, fill=(255, 255, 255))
    d.text((x, 340), 'ARMWRESTLINGU', font=f2, fill=(255, 255, 255))
    d.rectangle([x, 410, x + 90, 416], fill=(204, 34, 41))
    d.text((x, 440), 'Soutěže · výsledky · kluby', font=f3, fill=(214, 222, 240))
    im.save(f'{OUT}/assets/img/sdileni.jpg', quality=88)
_og_image()

# ---------- 4) písmo Inter lokálně ----------
def _fonts():
    from fontTools import subset
    os.makedirs(f'{OUT}/assets/fonts', exist_ok=True)
    uni = 'U+0000-00FF,U+0100-017F,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2190-2199,U+2212,U+2215,U+2605,U+2713,U+2197'
    faces = ''
    for w, f in [(400, 'Regular'), (600, 'SemiBold'), (700, 'Bold')]:
        src = f'/usr/share/fonts/opentype/inter/Inter-{f}.otf'
        dst = f'{OUT}/assets/fonts/inter-{w}.woff'
        opts = subset.Options(); opts.flavor = 'woff'; opts.layout_features = ['kern', 'liga', 'calt', 'tnum']; opts.desubroutinize = True
        fnt = subset.load_font(src, opts); sub = subset.Subsetter(opts); sub.populate(unicodes=subset.parse_unicodes(uni)); sub.subset(fnt); subset.save_font(fnt, dst, opts)
        faces += f'@font-face{{font-family:"Inter";font-style:normal;font-weight:{w};font-display:swap;src:url(fonts/inter-{w}.woff) format("woff")}}\n'
    for w, f in [(500, 'Medium'), (600, 'SemiBold')]:
        src = f'fonts_src/Teko-{f}.ttf'; dst = f'{OUT}/assets/fonts/teko-{w}.woff'
        opts = subset.Options(); opts.flavor = 'woff'; opts.layout_features = ['kern', 'liga']
        fnt = subset.load_font(src, opts); sub = subset.Subsetter(opts); sub.populate(unicodes=subset.parse_unicodes(uni)); sub.subset(fnt); subset.save_font(fnt, dst, opts)
        faces += f'@font-face{{font-family:"Teko";font-style:normal;font-weight:{w};font-display:swap;src:url(fonts/teko-{w}.woff) format("woff")}}\n'
    import shutil; shutil.copy('fonts_src/OFL.txt', f'{OUT}/assets/fonts/OFL-Teko.txt')
    return faces
FONT_FACES = _fonts()

# ---------- 5) stránka Závodníci ----------
with open(f'{OUT}/assets/style.css', 'r+', encoding='utf-8') as f:
    css_all = f.read(); f.seek(0); f.write(FONT_FACES + css_all + AT_CSS + CAL_CSS); f.truncate()
with open(f'{OUT}/assets/app.js', 'a', encoding='utf-8') as f: f.write(AT_JS)
page('zavodnici.html', 'Závodníci', 'zavodnici.html',
     page_head('Závodníci', f'Profily {N_ATH} závodníků ze soutěží 2025–2026: starty, umístění, medaile a body v Challenger Series.', [(None, 'Závodníci')], [(f'{N_ATH} závodníků', 'b'), (f'{N_RES} výsledků', 'r')]) + ATH_BODY,
     desc='Vyhledejte závodníka a podívejte se na jeho výsledky, medaile a body v ČAWA Challenger Series.')
_zp = open(f'{OUT}/zavodnici.html', encoding='utf-8').read().replace('<script src="assets/app.js">', '<script src="assets/athletes.js"></script>\n<script src="assets/app.js">')
open(f'{OUT}/zavodnici.html', 'w', encoding='utf-8').write(_zp)

exec(open('clubs_partners.py', encoding='utf-8').read())
exec(open('seo.py', encoding='utf-8').read())   # názvy a popisky pro vyhledávače

# ---------- 5b) obrázky ve formátu WebP (menší přenos dat) ----------
def _webp():
    from PIL import Image
    saved = 0
    for name, q in [('vanocni.jpg', 65), ('seminar.jpg', 65), ('golem.jpg', 65), ('podivin.jpg', 65), ('mcr.jpg', 65), ('logo.png', 88)]:
        src = f'{OUT}/assets/img/{name}'; dst = src.rsplit('.', 1)[0] + '.webp'
        im = Image.open(src)
        im.save(dst, 'WEBP', quality=q, method=6)
        saved += os.path.getsize(src) - os.path.getsize(dst)
    return saved
WEBP_SAVED = _webp()
WEBP_RE = re.compile(r'((?:src|data-full)=")assets/img/(vanocni|seminar|golem|podivin|mcr|logo)\.(?:jpg|png)"')
with open(f'{OUT}/assets/app.js', encoding='utf-8') as f: _a = f.read()
_a = re.sub(r"assets/img/(vanocni|seminar|golem|podivin|mcr)\.jpg", r"assets/img/\1.webp", _a)
open(f'{OUT}/assets/app.js', 'w', encoding='utf-8').write(_a)



# ---------- 5d) typografický průvodce (skrytá stránka) ----------
def _tg_row(name, spec, sample, style):
    return f'<div class="tg-row"><div class="tg-meta"><b>{name}</b><span>{spec}</span></div><div class="tg-sample" style="{style}">{sample}</div></div>'
TEKO_ROWS = [
 ('Display', 'Teko 600 · clamp 64–140 px', 'Česká asociace', 'font-family:var(--head);font-weight:600;text-transform:uppercase;font-size:clamp(56px,8vw,112px);line-height:.9'),
 ('H1', 'Teko 600 · clamp 40–84 px', 'Nadpis stránky', 'font-family:var(--head);font-weight:600;text-transform:uppercase;font-size:clamp(40px,6vw,84px);line-height:.92'),
 ('H2', 'Teko 600 · clamp 44–72 px', 'Nadpis sekce', 'font-family:var(--head);font-weight:600;text-transform:uppercase;font-size:clamp(44px,6vw,72px);line-height:.95'),
 ('XL', 'Teko 600 · 56 px', '1 000 bodů', 'font-family:var(--head);font-weight:600;font-size:56px;line-height:1'),
 ('L', 'Teko 600 · 48 px', '16. 1.', 'font-family:var(--head);font-weight:600;font-size:48px;line-height:1;color:var(--red)'),
 ('M', 'Teko 600 · 40 px', 'Nadpis bloku', 'font-family:var(--head);font-weight:600;text-transform:uppercase;font-size:40px;line-height:1'),
 ('S', 'Teko 600 · 32 px', 'Nadpis karty', 'font-family:var(--head);font-weight:600;text-transform:uppercase;font-size:32px;line-height:1'),
 ('XS', 'Teko 600 · 28 px', 'AWK Sokol Praha Libeň', 'font-family:var(--head);font-weight:600;text-transform:uppercase;font-size:28px;line-height:1'),
 ('2XS', 'Teko 600 · 24 px', '92 b.', 'font-family:var(--head);font-weight:600;font-size:24px;line-height:1;color:var(--blue)'),
 ('Menu', 'Teko 500 · 21 px', 'Soutěže · Výsledky · Kluby', 'font-family:var(--head);font-weight:500;text-transform:uppercase;font-size:21px;letter-spacing:.02em'),
]
INTER_ROWS = [
 ('Lead', 'Inter 400 · 18–20 px', 'Pořádáme soutěže, sestavujeme reprezentaci a spojujeme kluby po celé republice.', 'font-size:20px;line-height:1.5'),
 ('Text', 'Inter 400 · 16 px · řádkování 1,6', 'Každý závodník odpovídá za to, co se dostane do jeho těla. Dopingové kontroly probíhají i na našich soutěžích.', 'font-size:16px;line-height:1.6'),
 ('Zvýraznění', 'Inter 700 · 16 px', 'Uzávěrka přihlášek je 31. 1. 2027.', 'font-size:16px;font-weight:700'),
 ('UI', 'Inter 700 · 15 px', 'Přidat do kalendáře', 'font-size:15px;font-weight:700'),
 ('Malý text', 'Inter 400 · 14 px', 'Sportovní hala Podivín (region Břeclav)', 'font-size:14px'),
 ('Meta', 'Inter 600 · 13 px', '22. 5. 2026 · Viktor Kerel', 'font-size:13px;font-weight:600;color:var(--muted)'),
 ('Popisek', 'Inter 400 · 12 px', 'do 28. 4. 2029', 'font-size:12px;color:var(--muted)'),
 ('Štítek', 'Inter 700 · 11 px · VELKÁ · 0,1 em', 'Kategorie', 'font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.1em;color:var(--muted)'),
]
TG_CSS = """
  .tg-fam{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;margin-bottom:48px}
  .tg-fam>div{border:1px solid var(--line);border-radius:16px;padding:26px;background:#fff}
  .tg-fam .big{font-size:88px;line-height:.9;display:block;margin:8px 0}
  .tg-fam p{color:var(--muted);font-size:14px}
  .tg-h{font-family:var(--head);font-weight:600;text-transform:uppercase;font-size:40px;margin:36px 0 10px}
  .tg-row{display:grid;grid-template-columns:200px minmax(0,1fr);gap:24px;align-items:baseline;padding:18px 0;border-top:1px solid var(--line)}
  .tg-meta b{display:block;font-size:15px}
  .tg-meta span{font-size:12px;color:var(--muted)}
  .tg-sample{overflow-wrap:anywhere}
  .tg-rules{display:grid;gap:8px;margin-top:12px;padding-left:20px}
  @media (max-width:700px){.tg-fam{grid-template-columns:minmax(0,1fr)}.tg-row{grid-template-columns:1fr;gap:6px}}
  @media (max-width:420px){.tg-fam>div{padding:20px}.tg-fam .big{font-size:60px!important}}
  body{font-synthesis:none}
"""
TG_BODY = (f'<section class="on-white"><div class="wrap">'
 '<div class="tg-fam">'
 '<div><span class="tg-meta"><b>Teko</b><span>nadpisy · čísla · data · menu</span></span><span class="big" style="font-family:var(--head);font-weight:600">AaBbČč 123</span><p>SemiBold 600 pro nadpisy a čísla, Medium 500 pro menu. Podle logomanuálu ČAWA. Vždy velkými písmeny.</p></div>'
 '<div><span class="tg-meta"><b>Inter</b><span>text · popisky · tlačítka · tabulky</span></span><span class="big" style="font-weight:700;font-size:72px">AaBbČč 123</span><p>Regular 400 pro text, SemiBold 600 pro meta údaje, Bold 700 pro tlačítka a zvýraznění.</p></div>'
 '</div>'
 '<h2 class="tg-h">Teko – nadpisy a čísla</h2>' + ''.join(_tg_row(*r) for r in TEKO_ROWS) +
 '<h2 class="tg-h">Inter – text</h2>' + ''.join(_tg_row(*r) for r in INTER_ROWS) +
 '<h2 class="tg-h">Pravidla</h2><ol class="tg-rules"><li>Jen dvě písma: Teko a Inter.</li><li>Teko nikdy pro delší text, jen nadpisy, čísla, data a menu, vždy velkými písmeny.</li><li>Inter nikdy pro velké nadpisy.</li><li>Řezy jen Teko 500/600 a Inter 400/600/700.</li><li>Velikosti jen ze škály výše.</li></ol>'
 '</div></section>')
with open(f'{OUT}/assets/style.css', 'a', encoding='utf-8') as f: f.write(TG_CSS)
page('typografie.html', 'Typografie', 'typografie.html',
     page_head('Typografie', 'Písma a velikosti textu webu ČAWA. Interní průvodce pro úpravy webu.', [(None, 'Typografie')], [('Teko', 'b'), ('Inter', 'r')]) + TG_BODY,
     desc='Typografický průvodce webu ČAWA.')
_tp = open(f'{OUT}/typografie.html', encoding='utf-8').read().replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"', 1)
open(f'{OUT}/typografie.html', 'w', encoding='utf-8').write(_tp)

# ---------- 5c) typografie: sjednocení písma podle TYPOGRAFIE.md ----------
TEKO_SCALE = [(22, None), (26, 24), (30, 28), (35, 32), (43, 40), (50, 48), (60, 56)]   # (horní mez, cílová velikost); None = beze změny (menu)
def _teko_px(px):
    for top, tgt in TEKO_SCALE:
        if px <= top: return tgt or px
    return px
def _normalize_css(css):
    def rule(m):
        sel, d = m.group(1), m.group(2)
        teko = 'var(--head)' in d or 'Teko' in d
        if teko:
            d = d.replace('font-weight:700', 'font-weight:600').replace('font-weight:400', 'font-weight:500')
            d = re.sub(r'font-size:(\d+(?:\.\d+)?)px', lambda x: f'font-size:{_teko_px(float(x.group(1))):g}px', d)
        else:
            d = d.replace('font-weight:800', 'font-weight:700').replace('font-weight:500', 'font-weight:600')
            if 'uppercase' in d:
                d = re.sub(r'font-size:(10|13)px', lambda x: 'font-size:11px' if x.group(1) == '10' else 'font-size:12px', d)
            else:
                d = d.replace('font-size:17px', 'font-size:16px')
        return sel + '{' + d + '}'
    return re.sub(r'([^{}@]+)\{([^{}]*)\}', rule, css)
_css_path = f'{OUT}/assets/style.css'
_c = open(_css_path, encoding='utf-8').read()
open(_css_path, 'w', encoding='utf-8').write(_normalize_css(_c))

# ---------- 6) post-processing všech stránek ----------
def _alink(name_html):
    nm = html.unescape(name_html); s = aslug(nm)
    return f'<a class="ath" href="zavodnici.html#{s}">{name_html}</a>' if s else name_html

EV_LD = []
for e in EV_FULL:
    ld = {'@type': 'SportsEvent', 'name': e[0], 'startDate': e[1], 'endDate': e[2], 'eventStatus': 'https://schema.org/EventScheduled',
          'eventAttendanceMode': 'https://schema.org/OfflineEventAttendanceMode', 'sport': 'Armwrestling', 'description': e[4],
          'location': {'@type': 'Place', 'name': e[3].split(',')[0], 'address': e[3]},
          'organizer': {'@type': 'SportsOrganization', 'name': 'Česká asociace armwrestlingu', 'url': BASE}, 'url': BASE + 'souteze.html'}
    EV_LD.append(ld)
POSTER = {'vanocni-paka-2026': 'vanocni.jpg', 'seminar-zeny-2026': 'seminar.jpg', 'podivin-2027': 'podivin.jpg', 'golemova-ruka-2027': 'golem.jpg', 'mcr-2027': 'mcr.jpg'}
for ld, e in zip(EV_LD, EV_FULL):
    if e[5] in POSTER: ld['image'] = BASE + 'assets/img/' + POSTER[e[5]]
ORG_LD = {'@context': 'https://schema.org', '@type': 'SportsOrganization', 'name': 'Česká asociace armwrestlingu', 'alternateName': 'ČAWA', 'url': BASE,
          'logo': BASE + 'assets/img/logo.png', 'email': 'info@armwrestling.cz', 'sport': 'Armwrestling',
          'address': {'@type': 'PostalAddress', 'streetAddress': 'Ohradské náměstí 1628/7', 'addressLocality': 'Praha', 'postalCode': '155 00', 'addressCountry': 'CZ'},
          'sameAs': ['https://www.facebook.com/czecharmwrestling', 'https://www.instagram.com/czech_armwrestling_association/']}
def _ld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace('</', '<\\/') + '</script>'

PAGE_IMG = {'souteze.html': 'assets/img/podivin.jpg'}
# soubory převzaté ze starého WordPressu: stará adresa -> soubor v dokumenty/ (přidávat sem)
OLD_FILES = {
    '2024/09/CAWA-evidence-clenu-klubu.xlsx': 'dokumenty/CAWA-evidence-clenu-klubu.xlsx',
    '2024/10/CAWA-STANOVY-2024.pdf': 'dokumenty/CAWA-STANOVY-2024.pdf',
    '2026/03/Informace-pro-poradatele-souteze-v-Armwrestlingu.pdf': 'dokumenty/Informace-pro-poradatele-souteze-v-Armwrestlingu.pdf',
    '2026/03/Pravidla-pro-poradani-Mistrovstvi-ceske-republiky-v-Armwrestlingu.pdf': 'dokumenty/Pravidla-pro-poradani-MCR-v-Armwrestlingu.pdf',
    '2026/02/Standings-LEFT-2026-done.pdf': 'dokumenty/Golem-2026-poradi-leva.pdf',
    '2026/02/Standings-RIGHT-2026-done.pdf': 'dokumenty/Golem-2026-poradi-prava.pdf',
    '2024/09/cawa-koncepce-treneri.pdf': 'dokumenty/Koncepce-vzdelavani-treneru-CAWA-2027.pdf',
}
# soubory starého WordPressu, které na nový web nepřecházejí (rozhodnutí ČAWA 11. 12. 2026): odkaz/obrázek se odstraní
_WP = r'https?://(?:www\.)?armwrestling\.cz/wp-content/uploads/'
# odkaz na Google Mapy u místa konání (karty akcí, časová osa, anglická stránka Golem's Hand) – jen odkaz, nic se nevkládá
from urllib.parse import quote as _q
def _gmap(place): return 'https://www.google.com/maps/search/?api=1&amp;query=' + _q(re.sub(r'\s*\(.*?\)', '', place))
def _maps(h):
    h = re.sub(r'<p class="ev-place">📍 ([^<]+)</p>',
               lambda m: f'<p class="ev-place">📍 <a href="{_gmap(m.group(1))}" target="_blank" rel="noopener">{m.group(1)}</a> <span class="map-go">Mapa ↗</span></p>', h)
    h = re.sub(r'(<ol class="timeline">.*?</ol>)', lambda o: re.sub(r'<p>([^<]+)</p>', lambda m: m.group(0) if m.group(1).strip() in ('Praha',) else
               f'<p><a href="{_gmap(m.group(1))}" target="_blank" rel="noopener">{m.group(1)}</a></p>', o.group(1)), h, flags=re.S)
    return h
def _old_drop(h):
    h = re.sub(r'<p><a href="' + _WP + r'2024/04/Pozva[^"]*\.pdf"[^>]*>[^<]*</a></p>', '', h)              # pozvánka 2024 – text je v článku
    h = re.sub(r'<img src="' + _WP + r'2025/06/Obrazek-WhatsApp-[^"]*"[^>]*>', '', h)                         # fotky z ME 2025
    h = re.sub(r'<img src="' + _WP + r'2022/06/Logotyp_jihomoravsky_kraj[^"]*"[^>]*>', 'Jihomoravský kraj', h)  # logo kraje -> text odkazu
    return h
def _old_files(h):
    h = _old_drop(h)
    for old, new in OLD_FILES.items():
        h = re.sub(r'https?://(?:www\.)?armwrestling\.cz/wp-content/uploads/' + re.escape(old), new, h)
    return h
# totéž v assets/results.js
_rj = f'{OUT}/assets/results.js'
if os.path.exists(_rj):
    _t = open(_rj, encoding='utf-8').read()   # nejdřív načíst, pak zapsat (open(...,'w') soubor hned vyprázdní)
    open(_rj, 'w', encoding='utf-8').write(_old_files(_t))
SITEMAP = []
for path in sorted(glob.glob(f'{OUT}/*.html')):
    fn = os.path.basename(path); h = open(path, encoding='utf-8').read()
    h = _maps(_old_files(h))
    if fn == 'golems-hand.html':   # anglická stránka
        h = h.replace('<html lang="cs">', '<html lang="en">', 1)
    # antidoping: nalezené látky se nezveřejňují (přání ČAWA) – z převzatých článků vyřadit, ponechat délku trestu
    def _no_subst(m):
        t = m.group(0); d = re.search(r'Délka trestu.*?<tbody>.*?<td>.*?</td>\s*<td>.*?</td>\s*<td>.*?</td>\s*<td>(.*?)</td>', t, re.S)
        return f'<p><strong>Délka trestu:</strong> {d.group(1).strip()}</p>' if d else ''
    h = re.sub(r'<div class="tbl-scroll"><table class="art-tbl">(?:(?!</table>).)*Nalezené látky.*?</table></div>', _no_subst, h, flags=re.S)
    # převzaté tabulky: vyhodit sloupce, které jsou v celé tabulce prázdné
    def _drop_empty_cols(m):
        t = m.group(0); rows = re.findall(r'<tr>(.*?)</tr>', t, re.S)
        cells = [re.findall(r'<t[dh][^>]*>.*?</t[dh]>', r, re.S) for r in rows]
        if not cells or len({len(c) for c in cells}) != 1: return t
        empty = [all(not re.sub(r'<[^>]+>|&nbsp;|\s', '', row[i]) for row in cells) for i in range(len(cells[0]))]
        if not any(empty) or all(empty): return t
        for r, c in zip(rows, cells):
            t = t.replace(r, '\n' + '\n'.join(x for x, e in zip(c, empty) if not e) + '\n', 1)
        return t
    h = re.sub(r'<table class="art-tbl">.*?</table>', _drop_empty_cols, h, flags=re.S)
    # písma: Inter lokálně, z Googlu jen Teko
    h = re.sub(r'<link rel="preconnect" href="https://fonts\.(googleapis|gstatic)\.com"[^>]*>\n?', '', h)
    h = re.sub(r'<link href="https://fonts\.googleapis\.com/css2[^"]*" rel="stylesheet">\n?', '', h)
    # obrázky na stránce ve WebP (meta/OG zůstávají JPG/PNG)
    h = WEBP_RE.sub(lambda m: m.group(1) + 'assets/img/' + m.group(2) + '.webp"', h)
    # patička: odkaz na Závodníky
    fi = h.find('<footer')
    if fi > 0 and 'href="zavodnici.html">Závodníci' not in h[fi:]:
        h = h[:fi] + h[fi:].replace('<a href="vysledky.html">Výsledky</a>', '<a href="vysledky.html">Výsledky</a></li><li><a href="zavodnici.html">Závodníci</a>', 1)
    # partneři: výzva v pásu partnerů + patička
    if 'class="p-cta"' not in h:
        h = h.replace('<div class="plist">', '<div class="plist">', 1)
        h = re.sub(r'(<div class="partners">\s*<div class="wrap">.*?</div>)(\s*</div>\s*</div>)', lambda m: m.group(1) + '<a class="p-cta" href="partneri.html">Staňte se partnerem →</a>' + m.group(2), h, count=1, flags=re.S)
    fi = h.find('<footer')
    if fi > 0 and 'href="partneri.html">Partneři' not in h[fi:]:
        h = h[:fi] + h[fi:].replace('<a href="antidoping.html">Antidoping</a></li>', '<a href="antidoping.html">Antidoping</a></li><li><a href="partneri.html">Partneři</a></li>', 1)
    # odkazy na profily
    if fn.startswith('vysledky-'):
        h = re.sub(r'(<td class="pos">\d+\.</td><td>)([^<]+)(</td>)', lambda m: m.group(1) + _alink(m.group(2)) + m.group(3), h)
    if fn.startswith('klub-'):
        h = re.sub(r'(<td><span class="pl pl\d">\d</span></td><td>)([^<]+)(</td>)', lambda m: m.group(1) + _alink(m.group(2)) + m.group(3), h)
    if fn == 'challenger-2026.html':
        h = re.sub(r'(<td><b>)([^<]+)(</b>)', lambda m: m.group(1) + _alink(m.group(2)) + m.group(3), h)
    # kalendář u nejbližších akcí
    if fn in ('souteze.html', 'index.html'):
        def _ev(m):
            block = m.group(0); t = re.search(r'<h3 class="t">([^<]+)</h3>', block)
            e = next((x for x in EV_FULL if t and (html.unescape(t.group(1)) == x[0] or x[0].startswith(html.unescape(t.group(1)) + ' v '))), None)
            return re.sub(r'</ul>(\s*</div>\s*</article>)$', '</ul>' + cal_btns(e) + r'\1', block, count=1) if e and 'cal-add' not in block else block
        h = re.sub(r'<article class="ev[^"]*">.*?</article>', _ev, h, flags=re.S)
        # kotvy pro odkazy „Podrobnosti“
        def _evid(m):
            block = m.group(0); t = re.search(r'<h3 class="t">([^<]+)</h3>', block)
            e = next((x for x in EV_FULL if t and (html.unescape(t.group(1)) == x[0] or x[0].startswith(html.unescape(t.group(1)) + ' v '))), None)
            return block.replace('<article class="ev', f'<article id="ev-{e[5]}" class="ev', 1) if e and 'id="ev-' not in block else block
        h = re.sub(r'<article class="ev[^"]*">.*?</article>', _evid, h, flags=re.S)
        if fn == 'souteze.html':
            h = h.replace('<div class="upcoming">', '<div class="upcoming wide">', 1)
        if fn == 'index.html' and 'upcoming compact' not in h:
            h = h.replace('<div class="upcoming">', '<div class="upcoming compact">', 1)
            def _compact(m):
                block = m.group(0)
                eid = re.search(r'id="ev-([^"]+)"', block)
                block = re.sub(r'<ul class="facts">.*?</ul>', '', block, flags=re.S)
                block = re.sub(r'<a class="ch-badge"[^>]*>.*?</a>', '<a class="ch-mini" href="souteze.html#challenger">★ Challenger Series</a>', block, flags=re.S)
                block = re.sub(r'<a class="cal-g"[^>]*>.*?</a>', '', block, flags=re.S)
                more = f'<a class="ev-more" href="souteze.html#ev-{eid.group(1)}">Podrobnosti →</a>' if eid else ''
                block = block.replace('<div class="cal-add">', '<div class="cal-add">' + more, 1)
                block = block.replace('</svg>Přidat do kalendáře</a>', '</svg>Do kalendáře</a>', 1)
                return block
            h = re.sub(r'<article id="ev-[^"]+" class="ev[^"]*">.*?</article>', _compact, h, flags=re.S)
        if fn == 'souteze.html' and 'cal-season' not in h:
            h = h.replace('</ol>', '</ol><div class="cal-season"><p>Celou sezónu ČAWA si přidejte do kalendáře v mobilu jedním kliknutím.</p><a class="cal-btn" href="assets/kalendar/souteze-cawa.ics" download>' + CAL_IC + 'Všechny soutěže (.ics)</a></div>', 1)
    _st, _sd = _seo(fn, html.unescape(re.search(r'<title>(.*?)</title>', h, re.S).group(1)), html.unescape(re.search(r'<meta name="description" content="([^"]*)"', h).group(1)))   # seo.py
    if _st: h = re.sub(r'<title>.*?</title>', lambda m: f'<title>{esc(_st)}</title>', h, count=1, flags=re.S)
    if _sd: h = re.sub(r'<meta name="description" content="[^"]*"', lambda m: f'<meta name="description" content="{esc(_sd)}"', h, count=1)
    # meta: OG, Twitter, canonical, JSON-LD
    title = html.unescape(re.search(r'<title>(.*?)</title>', h).group(1))
    desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', h).group(1))
    if len(desc) < 40:   # příliš krátký popis (např. „Výsledky soutěže.“) -> doplnit z titulku
        desc = f'{title.split(" – ")[0]} – Česká asociace armwrestlingu (ČAWA).'
        h = re.sub(r'<meta name="description" content="[^"]*"', f'<meta name="description" content="{esc(desc)}"', h, count=1)
    # obrázky ze starého WordPressu se pro sdílení nepoužívají (po vypnutí starého hostingu by zmizely)
    img = PAGE_IMG.get(fn) or 'assets/img/sdileni.jpg'
    img_abs = img if img.startswith('http') else BASE + img
    url = BASE if fn == 'index.html' else BASE + fn
    og = (f'<link rel="canonical" href="{url}">\n<meta property="og:type" content="{"article" if fn.startswith("clanek-") else "website"}">\n'
          f'<meta property="og:site_name" content="ČAWA – Česká asociace armwrestlingu">\n<meta property="og:locale" content="{"en_GB" if fn == "golems-hand.html" else "cs_CZ"}">\n'
          f'<meta property="og:title" content="{esc(title)}">\n<meta property="og:description" content="{esc(desc)}">\n'
          f'<meta property="og:url" content="{url}">\n<meta property="og:image" content="{img_abs}">\n'
          f'<meta name="twitter:card" content="summary_large_image">\n<meta name="theme-color" content="#2b50aa">\n')
    if fn == 'index.html': og += _ld(ORG_LD) + '\n'
    if fn in ('index.html', 'souteze.html'): og += _ld({'@context': 'https://schema.org', '@graph': EV_LD}) + '\n'
    if 'property="og:title"' not in h:
        h = h.replace('<link rel="icon"', og + '<link rel="icon"', 1)
    open(path, 'w', encoding='utf-8').write(h)
    if fn in ('typografie.html', 'dekujeme-odber.html', '404.html', 'hledat.html'): continue
    pri = '1.0' if fn == 'index.html' else '0.8' if not fn.startswith(('clanek-', 'vysledky-', 'klub-')) else '0.6'
    SITEMAP.append(f'  <url><loc>{url}</loc><lastmod>{TODAY}</lastmod><priority>{pri}</priority></url>')
# ---------- přesměrování starých adres WordPressu (soubor _redirects pro Netlify) ----------
# Staré adresy z wp-sitemap starého webu (stránky, kategorie, události, články). Po přepnutí domény
# vedou odkazy z Googlu a Facebooku na odpovídající stránky nového webu (301 = trvale přesunuto).
OLD_PAGES = {
    '/o-asociaci/pravidla-a-soutezni-rad-cawa/': 'ke-stazeni.html', '/o-asociaci/ke-stazeni/': 'ke-stazeni.html',
    '/o-asociaci/rozhodci/': 'rozhodci.html', '/o-asociaci/treneri/': 'treneri.html', '/o-asociaci/': 'o-asociaci.html',
    '/kluby/': 'kluby.html', '/prihlaska/': 'clenstvi.html', '/souteze/': 'souteze.html', '/vysledky/': 'vysledky.html',
    '/blog/': 'novinky.html', '/novinky/': 'novinky.html', '/uredni-deska/': 'novinky.html', '/kontakty/': 'kontakty.html',
    '/ochrana-osobnich-udaju/': 'ochrana-osobnich-udaju.html', '/clenske-prispevky-2026-cloned/': 'clanek-clenske-prispevky-2027.html',
    '/udalost/*': 'souteze.html', '/category/*': 'novinky.html', '/tag/*': 'novinky.html', '/author/*': 'novinky.html',
    '/feed/*': 'novinky.html', '/pozvanka-na-volebni-konferenci-cawa-2024/': 'novinky.html',
}
_rd = [(old, new) for old, new in OLD_PAGES.items()]
_wp = {x['slug'] for x in json.load(open('data/posts.json', encoding='utf-8'))}
_rd += [(f'/{p["slug"]}/', post_url(p)) for p in POSTS if p['slug'] in _wp]
_rd += [(f'/wp-content/uploads/{old}', new) for old, new in OLD_FILES.items()]
for old, new in _rd:
    assert os.path.exists(f'{OUT}/{new}'), f'přesměrování {old} -> {new}: cíl neexistuje'
open(f'{OUT}/_redirects', 'w', encoding='utf-8').write('# Staré adresy WordPressu -> nový web (generuje features.py)\n' +
    ''.join(f'{old:<75} /{new}  301\n' for old, new in _rd))
# ---------- bezpečnostní hlavičky pro Netlify (soubor _headers) ----------
# Zákaz vkládání webu do cizích stránek, neprozrazovat přesnou adresu při odchodu na jiný web, bez kamery/mikrofonu/polohy.
# HSTS (jen https): doména přepnuta 18. 12. 2026 – zatím max-age 1 den, po týdnu bez potíží zvýšit na 31536000 (bez includeSubDomains).
# CSP: jen vlastní skripty (žádné inline <script> ani onclick – vše v assets/*.js), výjimky pro vložená videa YouTube a Google Mapy (ČAWA 11. 12. 2026).
_CSP = ("default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data: https://www.armwrestling.cz; font-src 'self'; "
        "connect-src 'self'; media-src 'self'; frame-src https://www.youtube.com https://www.youtube-nocookie.com https://www.google.com https://maps.google.com; "
        "frame-ancestors 'none'; object-src 'none'; base-uri 'self'; form-action 'self'")
open(f'{OUT}/_headers', 'w', encoding='utf-8').write(
    '/*\n'
    '  Strict-Transport-Security: max-age=86400\n'
    '  X-Frame-Options: DENY\n'
    '  X-Content-Type-Options: nosniff\n'
    '  Referrer-Policy: strict-origin-when-cross-origin\n'
    '  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()\n'
    f'  Content-Security-Policy: {_CSP}\n')
open(f'{OUT}/sitemap.xml', 'w', encoding='utf-8').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + '\n'.join(SITEMAP) + '\n</urlset>\n')
open(f'{OUT}/robots.txt', 'w', encoding='utf-8').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
N_HL = _hl_index()   # index vyhledávání (hledani.py) z hotových stránek
print('webp úspora KB:', WEBP_SAVED // 1024); print('features ok:', N_ATH, 'závodníků,', N_RES, 'výsledků,', len(SITEMAP), 'stránek v sitemap')
