#!/usr/bin/env python3
"""Generátor vícestránkového webu ČAWA ze šablony cawa-template.html."""
import re, json, os, shutil, html, collections

SRC = 'cawa-template.html'
OUT = 'site'
T = open(SRC, encoding='utf-8').read()
R = json.load(open('results.json', encoding='utf-8'))

if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(f'{OUT}/assets/img')

# ---------- assets ----------
for src, dst in [('logo/cawa-logo.png', 'logo.png'), ('data/caspv.jpg', 'caspv.jpg'),
                 ('logo/stegram.png', 'stegram.png'), ('posters/vanocni.jpg', 'vanocni.jpg'),
                 ('posters/seminar.jpg', 'seminar.jpg'), ('posters/golem.jpg', 'golem.jpg'), ('posters/podivin.jpg', 'podivin.jpg'), ('posters/golem-ubytovani.jpg', 'golem-ubytovani.jpg'), ('posters/mcr.jpg', 'mcr.jpg')]:
    shutil.copy(src, f'{OUT}/assets/img/{dst}')
# dokumenty ČAWA (PDF) -> site/dokumenty/
shutil.copytree('dokumenty', f'{OUT}/dokumenty')
IMG = {'{{LOGO}}': 'assets/img/logo.png', '{{CASPV}}': 'assets/img/caspv.jpg', '{{STEGRAM}}': 'assets/img/stegram.png',
       '{{P_VANOCNI}}': 'assets/img/vanocni.jpg', '{{P_SEMINAR}}': 'assets/img/seminar.jpg', '{{P_GOLEM}}': 'assets/img/golem.jpg', '{{P_PODIVIN}}': 'assets/img/podivin.jpg', '{{P_MCR}}': 'assets/img/mcr.jpg'}
def fill(s):
    for k, v in IMG.items(): s = s.replace(k, v)
    return s

css = T[T.index('<style>') + 7:T.index('</style>')]
css += '''
  /* ===== Podstránky ===== */
  .page-head{position:relative;background:linear-gradient(160deg,#181b22,var(--ink) 60%,#0b0c0f);color:#fff;padding:64px 0 54px;overflow:hidden}
  .page-head::after{content:"";position:absolute;left:0;right:0;bottom:0;height:5px;background:linear-gradient(90deg,#fff 0 33.3%,var(--blue) 33.3% 66.6%,var(--red) 66.6%)}
  .page-head .hero-mark{width:420px;right:-60px;opacity:.05}
  .crumbs{font-size:13px;color:#a9afbe;font-weight:600;margin-bottom:12px}
  .crumbs a:hover{color:#fff}
  .crumbs span{margin:0 6px;opacity:.5}
  .page-head h1{font-size:clamp(40px,6vw,84px);line-height:.92;max-width:20ch}
  .page-head p{color:#c4c9d6;max-width:62ch;margin-top:14px;font-size:17px}
  .page-head .meta-row{display:flex;gap:10px;flex-wrap:wrap;margin-top:18px}
  .chip-d{font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;padding:6px 11px;border-radius:7px;background:rgba(255,255,255,.1)}
  .chip-d.r{background:var(--red)}.chip-d.b{background:var(--blue)}
  nav>ul>li>a.active{color:var(--blue);background:var(--blue-lt)}
  .sub a.active{background:var(--blue-lt);color:var(--blue)}
  .more-link{display:flex;justify-content:center;margin-top:32px}
  .prose{max-width:760px;overflow-wrap:anywhere}
  .prose.wp>*{max-width:100%}
  .prose p{margin-bottom:16px;font-size:17px;line-height:1.7}
  .prose h2{font-family:var(--head);text-transform:uppercase;font-size:38px;font-weight:600;margin:30px 0 12px}
  .prose ul,.prose ol{margin:0 0 18px 22px;font-size:17px;line-height:1.7}
  .prose li{margin-bottom:4px}
  .note-box{margin-top:28px;padding:18px 20px;border-radius:12px;background:var(--blue-lt);border-left:4px solid var(--blue);font-size:15px}
  .two-col{display:grid;grid-template-columns:1.4fr .9fr;gap:32px;align-items:start}
  .two-col>*{min-width:0}
  .side-card{background:#fff;border:1px solid var(--line);border-radius:16px;padding:24px;position:sticky;top:100px}
  .side-card h3{font-family:var(--head);text-transform:uppercase;font-size:28px;font-weight:600;margin-bottom:10px}
  .side-card dl{display:grid;gap:12px}
  .side-card dt{font-size:11px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}
  .side-card dd{font-weight:600}
  .side-card dd a{color:var(--blue)}
  .medals{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:28px}
  .medal-box{border-radius:14px;padding:18px;text-align:center;color:#fff}
  .medal-box b{display:block;font-family:var(--head);font-size:56px;line-height:.9;font-weight:600}
  .medal-box span{font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase}
  .mg{background:linear-gradient(135deg,#e2b13c,#b8861b)}.ms{background:linear-gradient(135deg,#b9bec9,#80868f)}.mb{background:linear-gradient(135deg,#d99b6c,#a4653a)}
  .pod-list{min-width:560px;width:100%;border-collapse:collapse;background:#fff;border:1px solid var(--line);border-radius:12px;overflow:hidden;font-size:14px}
  .pod-list th{background:var(--ink);color:#fff;text-align:left;font-size:11px;letter-spacing:.08em;text-transform:uppercase;padding:10px 12px}
  .pod-list td{padding:9px 12px;border-top:1px solid var(--line)}
  .pod-list td a{color:var(--blue);font-weight:600}
  .pl{display:inline-grid;place-items:center;width:24px;height:24px;border-radius:50%;font-weight:800;font-size:12px}
  .pl1{background:#f1c94b}.pl2{background:#d6d6d6}.pl3{background:#d99b6c}
  .tbl-scroll{overflow-x:auto;border-radius:12px}
  .cat-nav{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:28px}
  .cat-nav a{font-size:13px;font-weight:700;padding:7px 12px;border-radius:8px;background:#fff;border:1px solid var(--line)}
  .cat-nav a:hover{border-color:var(--blue);color:var(--blue)}
  .cat-group{margin-bottom:40px}
  .cat-group>h2{font-family:var(--head);text-transform:uppercase;font-size:40px;font-weight:600;margin-bottom:14px;display:flex;align-items:center;gap:14px}
  .cat-group>h2::after{content:"";flex:1;height:3px;background:var(--red);border-radius:2px}
  .cat-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}
  .cat-card{background:#fff;border:1px solid var(--line);border-radius:14px;overflow:hidden}
  .cat-card h3{background:var(--blue);color:#fff;font-size:15px;padding:10px 14px;font-weight:700}
  .cat-card.l h3{background:var(--ink)}
  .cat-card table{width:100%;border-collapse:collapse;font-size:14px}
  .cat-card td{padding:7px 14px;border-top:1px solid var(--line)}
  .cat-card tr:first-child td{border-top:0}
  .cat-card td.pos{width:40px;font-weight:800;color:var(--muted)}
  .cat-card tr:nth-child(1) td.pos{color:#b8861b}.cat-card tr:nth-child(2) td.pos{color:#80868f}.cat-card tr:nth-child(3) td.pos{color:#a4653a}
  .cat-card tr:nth-child(-n+3) td{font-weight:700}
  .cat-card td.club{display:table-cell;min-width:0;background:none;border:0;border-top:1px solid var(--line);border-radius:0;padding:7px 14px;transition:none;color:var(--muted);font-size:13px;text-align:right}
  .cat-card tr:first-child td.club{border-top:0}
  .comp-list{display:grid;gap:10px}
  .comp-row{display:grid;grid-template-columns:110px 1fr auto;gap:16px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px 20px;transition:border-color .2s,transform .2s}
  .comp-row:hover{border-color:var(--blue);transform:translateX(4px)}
  .comp-row .d{font-size:13px;color:var(--muted);font-weight:700}
  .comp-row h3{font-size:18px}
  .comp-row small{color:var(--muted);font-size:13px}
  .comp-row .go{color:var(--blue);font-weight:700}
  .news-list{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
  .news-list .post{min-height:250px}
  .news-list .post[hidden]{display:none}
  .club-cards .club{color:#fff}
  .news-filter{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:24px;align-items:center}
  .news-filter button{font:inherit;font-weight:700;font-size:14px;padding:10px 16px;border-radius:10px;border:1px solid var(--line);background:#fff;cursor:pointer}
  .news-filter button span{color:var(--muted);font-weight:600;margin-left:4px}
  .news-filter button.on{background:var(--blue);color:#fff;border-color:var(--blue)}
  .news-filter button.on span{color:#dbe3f7}
  .news-filter select{font:inherit;font-weight:600;font-size:14px;padding:10px 12px;border-radius:10px;border:1px solid var(--line);background:#fff;margin-left:auto}
  .news-empty{color:var(--muted);padding:20px 0}
  .prose.wp img{max-width:100%;height:auto;border-radius:12px;margin:10px 0}
  .prose.wp h2,.prose.wp h3,.prose.wp h4{font-family:var(--head);text-transform:uppercase;font-weight:600;margin:26px 0 10px;line-height:1}
  .prose.wp h3{font-size:30px}.prose.wp h4{font-size:24px}
  .prose.wp a{color:var(--blue);font-weight:600;text-decoration:underline}
  .prose.wp .btn{text-decoration:none;color:#fff}
  .prose.wp hr{border:0;border-top:1px solid var(--line);margin:24px 0}
  .art-tbl{border-collapse:collapse;margin:12px 0 20px;font-size:15px;min-width:320px}
  .art-tbl td,.art-tbl th{border:1px solid var(--line);padding:8px 12px;vertical-align:top}
  .art-tbl thead td,.art-tbl th{background:var(--ink);color:#fff;font-weight:700}
  .art-tbl p{margin:0;font-size:15px}
  .res-post .res-text{font-size:16px;margin:18px 0 12px;font-weight:600;max-width:760px}
  .res-post .cat-grid{margin-bottom:16px}
  @media (max-width:1080px){.two-col{grid-template-columns:1fr}.side-card{position:static}.cat-grid{grid-template-columns:1fr}.news-list{grid-template-columns:1fr 1fr}}
  @media (max-width:600px){.news-list{grid-template-columns:1fr}.comp-row{grid-template-columns:1fr;gap:4px}.medal-box b{font-size:40px}}
'''
open(f'{OUT}/assets/style.css', 'w', encoding='utf-8').write(fill(css))

# ---------- sections from template ----------
main = T[T.index('<main id="top">') + len('<main id="top">'):T.index('</main>')]
def sec(name, nxt):
    a = main.index(f'<!-- ===== {name} ===== -->'); b = main.index(f'<!-- ===== {nxt} ===== -->') if nxt else len(main)
    return main[a:b]
S = {
 'hero': sec('HERO', 'SOUTĚŽE'), 'souteze': sec('SOUTĚŽE', 'NOVINKY'), 'novinky': sec('NOVINKY', 'VÝSLEDKY'),
 'vysledky': sec('VÝSLEDKY', 'KLUBY'), 'kluby': sec('KLUBY', 'O ASOCIACI'), 'asociace': sec('O ASOCIACI', 'KE STAŽENÍ'),
 'stazeni': sec('KE STAŽENÍ', 'ANTIDOPING'), 'antidoping': sec('ANTIDOPING', 'ČLENSTVÍ'), 'clenstvi': sec('ČLENSTVÍ', 'KONTAKTY'),
 'kontakty': sec('KONTAKTY', 'PARTNEŘI'), 'partneri': sec('PARTNEŘI', None)}

ANCH = {'#souteze': 'souteze.html', '#vysledky': 'vysledky.html', '#kluby': 'kluby.html', '#novinky': 'novinky.html',
        '#asociace': 'o-asociaci.html', '#kontakty': 'kontakty.html', '#rozhodci': 'rozhodci.html', '#treneri': 'treneri.html',
        '#antidoping': 'antidoping.html', '#ke-stazeni': 'ke-stazeni.html', '#clenstvi': 'clenstvi.html',
        '#challenger': 'souteze.html#challenger', '#prihlaska': 'clenstvi.html'}
def links(s):
    for k, v in ANCH.items(): s = s.replace(f'href="{k}"', f'href="{v}"')
    return s

# ---------- clubs ----------
CLUBS = [
 dict(slug='awk-sokol-praha-liben', name='AWK Sokol Praha Libeň', region='Praha', place='Praha – Holešovice', coaches=['Viktor Kerel', 'Lukáš Doubrava', 'Martin Kliský'], cp='Lukáš Doubrava', email='lukas.doubrava@seznam.cz', tel=None),
 dict(slug='awk-dolni-bousov', name='AWK Dolní Bousov', region='Středočeský kraj', place='Mladá Boleslav', coaches=['Martin Minarovič', 'Milan Hyršal', 'Jan Toman', 'Ivan Gregorička'], cp='Milan Hyršal', email='m.hyrsal@seznam.cz', tel='+420 777 042 034'),
 dict(slug='awk-usti-nad-labem', name='AWK Ústí nad Labem', region='Ústecký kraj', place='Ústí nad Labem', coaches=['Radek Vyleťal'], cp='Radek Vyleťal', email='svr@seznam.cz', tel=None),
 dict(slug='awk-hradec-kralove', name='AWK Hradec Králové', region='Královéhradecký kraj', place='Hradec Králové', coaches=['Petro Rapana'], cp='David Zapadlo', email='Davidzapadlo@centrum.cz', tel=None),
 dict(slug='sumavsky-medved', name='Šumavský Medvěd', region='Plzeňský kraj', place='Šumava', coaches=['Josef Lukačík'], cp='Josef Lukačík', email='pepaluk@email.cz', tel='+420 723 355 248', rname='AWK Šumavský Medvěd'),
 dict(slug='awk-podivin', name='AWK Podivín', region='Jihomoravský kraj', place='okres Břeclav', coaches=['Radek Svačina'], cp='Robin Svačina', email='robin.svacina@seznam.cz', tel='+420 724 775 370'),
 dict(slug='awk-kostice', name='AWK Kostice', region='Jihomoravský kraj', place='Kostice', coaches=['Miroslav Kamba', 'Nikol Barkóciová'], cp='Miroslav Kamba', email='kambamira@gmail.com', tel=None),
 dict(slug='awk-frystak', name='AWK Fryšták', region='Zlínský kraj', place='Fryšták', coaches=['Václav Vaculovič', 'Ester Poláková'], cp='Ester Poláková', email=None, tel='+420 722 927 639'),
 dict(slug='armwrestling-novy-jicin', name='Armwrestling Nový Jičín', region='Moravskoslezský kraj', place='Nový Jičín', coaches=['Jaromír Bělunek'], cp='Jaromír Bělunek', email='jeremy6666@email.cz', tel='+420 731 930 456'),
 dict(slug='awk-zivotice-u-nj', name='AWK Životice u NJ', region='Moravskoslezský kraj', place='Nový Jičín', coaches=['Jaroslav Sládek', 'Stanislav Číp'], cp='Stanislav Číp', email='stanislav.cip@seznam.cz', tel='+420 603 527 266'),
 dict(slug='awk-cesky-tesin', name='AWK Český Těšín', region='Moravskoslezský kraj', place='Český Těšín', coaches=[], cp='Jakub Dulawa', cprole='Předseda', email='jakub.dulawa@seznam.cz', tel='+420 792 370 041', new=True),
 dict(slug='awk-jmk', name='AWK JMK', region='Jihomoravský kraj', place='Brno', coaches=[], cp='Ján Michalov', cprole='Vedoucí', email='michalovjan@gmail.com', tel=None, new=True),
]
# kluby připravené, ale zatím skryté (na webu nejsou; pro zobrazení přesunout do CLUBS a doplnit GEO/MAP_NUDGE v clubs_partners.py)
CLUBS_HIDDEN = [
 dict(slug='awk-brno', name='AWK Brno', region='Jihomoravský kraj', place='Brno', coaches=[], cp='Peter Čeleš', cprole='Vedoucí', email=None, tel=None, new=True),
]
# počty klubů v šabloně podle CLUBS (ať se nemusí přepisovat ručně)
T = re.sub(r'<b>\d+</b><span>registrovaných klubů', f'<b>{len(CLUBS)}</b><span>registrovaných klubů', T)
T = re.sub(r'spojujeme \d+ klubů', f'spojujeme {len(CLUBS)} klubů', T)
T = re.sub(r'<h2>\d+ klubů</h2>', f'<h2>{len(CLUBS)} klubů</h2>', T)
# počty rozhodčích a trenérů se spočítají ze seznamů v šabloně
_ref = T[T.index('id="rozhodci"'):T.index('id="treneri"')]
N_REF = _ref.count('<li>') + sum(1 for b in re.findall(r'<div class="lead-p[^"]*">.*?</div>', _ref) if 'Technický ředitel' not in b)  # hlavní rozhodčí + seznam
_tr = T[T.index('id="treneri"'):]
_tr = _tr[:_tr.index('</ul>')]
N_TR = _tr.count('<li>') + _tr.count('class="lead-p')
T = re.sub(r'<b>\d+</b><span>trenérů', f'<b>{N_TR}</b><span>trenérů', T)
T = re.sub(r'<b>\d+</b><span>licencovaných rozhodčích', f'<b>{N_REF}</b><span>licencovaných rozhodčích', T)
# stejné počty i v už rozdělených sekcích šablony (S vzniká dřív než CLUBS)
def _counts(x):
    x = re.sub(r'<b>\d+</b><span>registrovaných klubů', f'<b>{len(CLUBS)}</b><span>registrovaných klubů', x)
    x = re.sub(r'spojujeme \d+ klubů', f'spojujeme {len(CLUBS)} klubů', x)
    x = re.sub(r'<h2>\d+ klubů</h2>', f'<h2>{len(CLUBS)} klubů</h2>', x)
    x = re.sub(r'<b>\d+</b><span>trenérů', f'<b>{N_TR}</b><span>trenérů', x)
    return re.sub(r'<b>\d+</b><span>licencovaných rozhodčích', f'<b>{N_REF}</b><span>licencovaných rozhodčích', x)
S = {k: _counts(v) if isinstance(v, str) else v for k, v in S.items()}
for c in CLUBS: c.setdefault('rname', c['name'])

# ---------- příspěvky z WordPress exportu ----------
import posts_lib
POSTS = posts_lib.load('data/posts.json')
# články starého webu, které na nový web nepřecházejí (rozhodnutí ČAWA 11. 12. 2026); stará adresa vede na Novinky (OLD_PAGES ve features.py)
DROP_POSTS = {'pozvanka-na-volebni-konferenci-cawa-2024'}
POSTS = [p for p in POSTS if p['slug'] not in DROP_POSTS]
for p in POSTS: p['t'] = p['t'].replace('ČAWA Challanger Series 2026', 'ČAWA Challenger Series 2026 – průběžné výsledky')   # překlep v nadpisu původního článku (adresa zůstává); jiný titulek než stránka Pořadí
for _p in POSTS:
    if _p.get('html'):
        _p['html'] = re.sub(r'https://view\.officeapps\.live\.com/op/view\.aspx\?src=[^"]*dev3\.directive\.cz[^"]*', 'https://www.armwrestling.cz/wp-content/uploads/2024/09/CAWA-evidence-clenu-klubu.xlsx', _p['html'])
        _p['html'] = re.sub(r'(docs\.google\.com/forms/d/[A-Za-z0-9_-]+)/(?:edit|viewform)\?[^"]*', r'\1/viewform', _p['html'])
_tc = collections.Counter(p['t'] for p in POSTS) if False else None
# Členské příspěvky 2027 – převzato z předpisu 2026, platí stejné podmínky, posunuté termíny
import json as _json
_src = next(x for x in _json.load(open('data/posts.json', encoding='utf-8')) if x['slug'] == 'clenske-prispevky-2026')
_p26 = next(p for p in POSTS if p['slug'] == 'clenske-prispevky-2026')
_h = _src['content']['rendered'].replace('?edit_requested=true', '').replace('na rok 2026', 'na rok 2027').replace('splatnost členských příspěvků je do 31. 1. 2025', 'splatnost členských příspěvků je do 31. 1. 2027')
_h = re.sub(r'https://view\.officeapps\.live\.com/op/view\.aspx\?src=[^"]+', 'https://www.armwrestling.cz/wp-content/uploads/2024/09/CAWA-evidence-clenu-klubu.xlsx', _h)
POSTS.insert(0, dict(slug='clenske-prispevky-2027', t='Členské příspěvky 2027', d='4. 12. 2026', iso='2026-12-04T08:00:00', tag='Asociace',
    ex='Předpis pro výběr členských příspěvků na rok 2027: dospělí 2 000 Kč, junioři do 18 let 500 Kč, splatnost do 31. 1. 2027.',
    author=_p26['author'], link='', cats=[1], res_id=None, kind='prose', html=posts_lib.clean_prose(_h)))
# Reprezentační podmínky 2026/27 (ČAWA 20. 12. 2026 – text z 2025/26 + úpravy po kategoriích od reprezentačního trenéra)
_p2526 = next(p for p in POSTS if p['slug'] == 'reprezentacni-podminky-pro-sezonu-2025-26')
POSTS.insert(0, dict(slug='reprezentacni-podminky-pro-sezonu-2026-27', t='Reprezentační podmínky pro sezónu 2026/27', d='20. 12. 2026', iso='2026-12-20T19:00:00', tag='Reprezentace',
    ex='Co je potřeba pro nominaci na mistrovství Evropy a světa v sezóně 2026/27 – podmínky pro juniory, seniory a masters.',
    author=_p2526['author'], link='', cats=_p2526.get('cats', [1]), res_id=None, kind='prose',
    html='<p>Pro nominaci na mistrovství Evropy a mistrovství světa v sezóně 2026/27 je potřeba splnit tyto podmínky:</p>'
         '<p><b>Závodník musí být členem ČAWA a klubu nejpozději do 31. 1. 2027.</b></p>'
         '<h3>Junioři</h3><ol><li>Účast a medaile na Visegrad Grand Prix</li><li>Účast a medaile na MČR</li><li>Účast na reprezentačním soustředění před mistrovstvím Evropy nebo mistrovstvím světa</li></ol>'
         '<h3>Senioři</h3><ol><li>Účast a medaile ze soutěže mimo ČR</li><li>Účast a medaile z MČR</li><li>Účast na reprezentačních soustředěních před mistrovstvím Evropy a mistrovstvím světa</li></ol>'
         '<h3>Masters</h3><ol><li>Účast a medaile ze soutěže mimo ČR</li><li>Účast a medaile z MČR</li><li>Účast na reprezentačních soustředěních před mistrovstvím Evropy a mistrovstvím světa</li></ol>'
         '<h3>Masters nad 60 let</h3><ol><li>Účast na reprezentačních soustředěních před mistrovstvím Evropy a mistrovstvím světa</li><li>Nominaci schvaluje výkonný výbor a reprezentační trenér</li></ol>'
         '<p><b>Výjimku mají medailisté z mistrovství Evropy a mistrovství světa 2026.</b></p>'
         '<h3>Rozdělení do skupin</h3><ul><li><b>Tým A</b> – medailisté z předchozí sezóny</li><li><b>Tým B</b> – umístění do 5. místa z předchozí sezóny</li><li><b>Tým C</b> – bez předchozích výsledků / nováčci</li></ul>'
         '<p>Reprezentační trenér: <b>Martin Minarovič</b><br>Juniorský reprezentační trenér: <b>Jaroslav Sládek</b></p>'))
# Silná ruka škol – oznámení připravovaného projektu (stránka: silna_ruka_skol.py)
POSTS.insert(0, dict(slug='silna-ruka-skol', t='Připravujeme projekt Silná ruka škol', d='10. 12. 2026', iso='2026-12-10T18:00:00', tag='Asociace',
    ex='ČAWA a ČASPV chystají společný projekt, který přinese armwrestling do škol. Školy, které mají zájem, se mohou ozvat Jakubu Dulawovi.',
    author=_p26['author'], link='', cats=[1], res_id=None, kind='prose',
    html='<p>Česká asociace armwrestlingu a Česká asociace Sport pro všechny (ČASPV) připravují společný projekt <b>Silná ruka škol</b>. Jeho cílem je přiblížit armwrestling žákům a studentům a dát školám možnost tento sport vyzkoušet.</p>'
         '<p>Podrobnosti o projektu zveřejníme na stránce <a href="silna-ruka-skol.html">Silná ruka škol</a>.</p>'
         '<p>Školy, které mají o projekt zájem, mohou již nyní kontaktovat Jakuba Dulawu na <a href="mailto:jakub.dulawa@seznam.cz?subject=Siln%C3%A1%20ruka%20%C5%A1kol">jakub.dulawa@seznam.cz</a>.</p>'))
POSTS.sort(key=lambda p: p.get('iso') or '', reverse=True)   # novinky vždy od nejnovější (podle data článku)
for _p in POSTS:
    if _p['kind'] == 'structured':
        _r = next(r for r in R if r['id'] == _p['res_id'])
        _p['ex'] = f'Kompletní výsledky soutěže – {len(_r["cats"])} kategorií.' if _r['cats'] else 'Výsledky soutěže v PDF.'
def post_url(p):
    return f'vysledky-{p["res_id"]}.html' if p['kind'] == 'structured' else f'clanek-{p["slug"]}.html'
ORIG = 'https://www.armwrestling.cz/'

# ---------- layout ----------
NAV = [('souteze.html', 'Soutěže'), ('vysledky.html', 'Výsledky'), ('antidoping.html', 'Antidoping'), ('kluby.html', 'Kluby'), ('novinky.html', 'Novinky')]
SUB = [('o-asociaci.html', 'O asociaci'), ('zavodnici.html', 'Závodníci'), ('kontakty.html', 'Kontakty'), ('ke-stazeni.html', 'Pravidla a soutěžní řád'), ('rozhodci.html', 'Rozhodčí'),
       ('treneri.html', 'Trenéři'), ('ke-stazeni.html', 'Ke stažení'), ('clenstvi.html', 'Členství'), ('silna-ruka-skol.html', 'Silná ruka škol'), ('partneri.html', 'Partneři')]
SUBPAGES = {p for p, _ in SUB}
def header(active):
    nav = ''.join(f'<li><a href="{h}"{" class=\"active\"" if active == h else ""}>{l}</a></li>' for h, l in NAV)
    sub = ''.join(f'<a href="{h}"{" class=\"active\"" if active == h else ""}>{l}</a>' for h, l in SUB)
    act = ' class="active"' if active in SUBPAGES else ''
    return f'''<header>
  <div class="wrap nav">
    <a href="index.html" class="brand" aria-label="ČAWA – úvod">
      <img src="assets/img/logo.png" alt="Logo ČAWA">
      <div><b>ČAWA</b><small>Česká asociace armwrestlingu</small></div>
    </a>
    <nav>
      <ul id="menu">
        {nav}
        <li class="has-sub"><a href="o-asociaci.html"{act}>O asociaci</a>
          <ul class="sub"><li><div class="sub-inner">{sub}</div></li></ul>
        </li>
      </ul>
    </nav>
    <div class="nav-right">
      <div class="fed"><a href="https://www.eaf-armwrestling.com/" target="_blank" rel="noopener" title="Evropská armwrestlingová federace">EAF</a><a href="https://www.waf-armwrestling.com/" target="_blank" rel="noopener" title="Světová armwrestlingová federace">WAF</a></div>
      <div class="soc">
        <a href="hledat.html" class="srch" aria-label="Hledat na webu" title="Hledat"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 20 20"/></svg></a>
        <a href="https://www.facebook.com/czecharmwrestling" target="_blank" rel="noopener" aria-label="ČAWA na Facebooku" title="Facebook"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M13.5 21v-7.5h2.6l.4-3h-3V8.6c0-.9.3-1.5 1.5-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4v2.2H7.8v3h2.6V21h3.1z"/></svg></a>
        <a href="https://www.instagram.com/czech_armwrestling_association/" target="_blank" rel="noopener" aria-label="ČAWA na Instagramu" title="Instagram"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="currentColor" stroke="none"/></svg></a>
      </div>
      <a href="clenstvi.html" class="btn btn-red">Přihláška</a>
      <button class="menu-toggle" aria-label="Menu" aria-controls="menu">☰</button>
    </div>
  </div>
</header>'''
FOOTER = links(fill(T[T.index('<footer>'):T.index('</footer>') + 9]))
FOOTER = FOOTER.replace('href="#top"', 'href="#"')
PARTNERS = links(fill(S['partneri']))

def page_head(title, lead='', crumbs=(), chips=()):
    cr = '<a href="index.html">Úvod</a>' + ''.join(f'<span>/</span>' + (f'<a href="{h}">{l}</a>' if h else l) for h, l in crumbs)
    ch = ''.join(f'<span class="chip-d {c}">{t}</span>' for t, c in chips)
    return f'''<div class="page-head"><div class="hero-mark"><img src="assets/img/logo.png" alt=""></div><div class="wrap">
  <div class="crumbs">{cr}</div><h1>{title}</h1>{f"<p>{lead}</p>" if lead else ""}{f'<div class="meta-row">{ch}</div>' if ch else ""}
</div></div>'''

def page(fn, title, active, body, desc='Česká asociace armwrestlingu – soutěže, výsledky, kluby a členství.', results=False):
    js = '<script src="assets/results.js"></script>\n' if results else ''
    doc = f'''<!DOCTYPE html>
<html lang="cs">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} – ČAWA</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="icon" href="assets/img/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Teko:wght@400;500;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
{header(active)}
<main id="top">
{body}
{PARTNERS}
</main>
{FOOTER}
{js}<script src="assets/app.js"></script>
</body>
</html>'''
    open(f'{OUT}/{fn}', 'w', encoding='utf-8').write(doc)

esc = html.escape

# ---------- shared JS ----------
script = T[T.index('<script>') + 8:T.index('</script>')]
# results browser -> guarded, links to local detail pages
rs_a = script.index('  const list = document.getElementById'); rs_b = script.index("  const lb=document.getElementById('lb');")
results_js = script[rs_a:rs_b]
results_js = results_js.replace("h += `<a class=\"btn btn-blue\" style=\"margin-top:20px\" href=\"https://www.armwrestling.cz/${r.u}/\" target=\"_blank\" rel=\"noopener\">Výsledky na armwrestling.cz →</a>`;",
                                "h += `<a class=\"btn btn-blue\" style=\"margin-top:20px\" href=\"vysledky-${r.id}.html\">Kompletní výsledky soutěže →</a>`;")
assert 'vysledky-${r.id}.html' in results_js
rest = script[rs_b:]
rest = rest.replace("const lb=document.getElementById('lb');\n  document.querySelectorAll", "const lb=document.getElementById('lb');\n  if(lb){document.querySelectorAll")
rest = rest.replace("document.addEventListener('keydown',e=>{if(e.key==='Escape')lb.hidden=true;});", "document.addEventListener('keydown',e=>{if(e.key==='Escape')lb.hidden=true;});}")
rest = rest.replace("img.src=document.querySelectorAll('.poster img')[ev.img].src;", "img.src=['assets/img/vanocni.jpg','assets/img/seminar.jpg','assets/img/golem.jpg','assets/img/podivin.jpg','assets/img/mcr.jpg'][ev.img];")
rest = rest.replace("    const box=document.getElementById('nextEv'); if(!ev){box.style.display='none';return;}", "    const box=document.getElementById('nextEv'); if(!box) return; if(!ev){box.style.display='none';return;}")
app = '''(function(){
  const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  const clubCell = c => c ? esc(c) : '<span class="ind">jednotlivec</span>';
  if (window.R && document.getElementById('resList')) {
''' + results_js.replace('  const esc = s', '  //').replace('  const clubCell', '  //') + '''  }
''' + rest + '''
  // ===== Filtr novinek =====
  const nf=document.getElementById('newsFilter');
  if(nf){
    let kind='all'; const ys=document.getElementById('newsYear');
    const apply=()=>{let n=0;document.querySelectorAll('#newsList .post').forEach(p=>{const ok=(kind==='all'||p.dataset.kind===kind)&&(ys.value==='all'||p.dataset.year===ys.value);p.hidden=!ok;if(ok)n++;});document.getElementById('newsEmpty').hidden=n>0;};
    nf.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{nf.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b));kind=b.dataset.k;apply();}));
    ys.addEventListener('change',apply);
  }
})();
'''
open(f'{OUT}/assets/app.js', 'w', encoding='utf-8').write(app)
open(f'{OUT}/assets/results.js', 'w', encoding='utf-8').write('window.R=' + json.dumps(R, ensure_ascii=False) + ';var R=window.R;')

# ---------- helpers for content ----------
def wrap_section(inner, cls=''):
    return f'<section class="{cls}"><div class="wrap">{inner}</div></section>'
def comp_url(cid): return f'vysledky-{cid}.html'
def art_url(slug): return f'clanek-{slug}.html'
def club_url(slug): return f'klub-{slug}.html'

def news_cards(arts, feat=True):
    out = []
    for i, a in enumerate(arts):
        pill = 'pill r' if a['tag'] == 'Antidoping' else 'pill'
        cls = 'post feat' if (feat and i == 0) else 'post'
        kind = 'vysledky' if a['tag'] == 'Výsledky' else 'zpravy'
        out.append(f'<a class="{cls}" data-kind="{kind}" data-year="{a["iso"][:4]}" href="{post_url(a)}"><span class="{pill}">{a["tag"]}</span><time>{a["d"]}{" · " + esc(a["author"]) if a["author"] else ""}</time><h3>{esc(a["t"])}</h3><p>{esc(a["ex"])}</p></a>')
    return ''.join(out)

# ---------- 1) ÚVOD ----------
home_cal = S['souteze']
home_cal = home_cal[:home_cal.index('<h3 class="t season-h">')] + '<div class="more-link"><a class="btn btn-blue" href="souteze.html">Celý kalendář a Challenger Series →</a></div>\n    </div>\n  </section>\n'
home_cal += S['souteze'][S['souteze'].index('<div class="lightbox"'):]
home_news = f'''<section id="novinky" class="on-white"><div class="wrap">
  <div class="sec-head"><div class="sec-title"><h2>Novinky</h2></div><p>To nejnovější z české armwrestlingové scény.</p></div>
  <div class="news">{news_cards(POSTS[:5])}</div>
  <div class="more-link"><a class="btn btn-blue" href="novinky.html">Všechny novinky →</a></div>
</div></section>'''
cl = S['clenstvi']
exec(open('novinky_odber.py', encoding='utf-8').read().split('page(\'dekujeme-odber.html\'')[0])
home_member = cl[:cl.index('<div class="calc-wrap">')] + '<div class="more-link"><a class="btn btn-red" href="clenstvi.html">Výhody členství a přihláška →</a></div>\n    </div>\n  </section>\n'
page('index.html', 'Česká asociace armwrestlingu', 'index.html',
     links(fill(S['hero'] + home_cal + wrap_section('<a class="pz-promo srs-promo" href="silna-ruka-skol.html"><b>Silná ruka škol</b><span>Připravujeme s ČASPV projekt armwrestlingu pro školy. Máte zájem? →</span></a>', 'srs-home') + home_news + wrap_section(NL_FORM, 'nl-home') + home_member)))

# ---------- 2) SOUTĚŽE ----------
sz = S['souteze'].replace('<div class="sec-title"><h2>Kalendář</h2></div>', '<div class="sec-title"><h2>Nejbližší akce</h2></div>')
past = ''.join(f'<a class="comp-row" href="{comp_url(r["id"])}"><span class="d">{r["d"]}</span><div><h3>{esc(r["n"])}</h3><small>{len(r["cats"])} kategorií</small></div><span class="go">Výsledky →</span></a>' if r['cats'] else
               f'<a class="comp-row" href="{comp_url(r["id"])}"><span class="d">{r["d"]}</span><div><h3>{esc(r["n"])}</h3><small>Výsledky v PDF</small></div><span class="go">Výsledky →</span></a>' for r in R)
page('souteze.html', 'Soutěže', 'souteze.html',
     page_head('Soutěže a kalendář', 'Nejbližší akce, termíny sezóny 2027 a pravidla ČAWA Challenger Series.', [(None, 'Soutěže')]) +
     links(fill(sz)) +
     wrap_section('<a class="pz-promo" href="prvni-zavod.html"><b>Jdete na závod poprvé?</b><span>Zjistěte svou kategorii a podívejte se, jak závod probíhá →</span></a>', 'pz-sec') +
     wrap_section(f'<div class="sec-head"><div class="sec-title"><h2>Proběhlé soutěže</h2></div><p>Výsledky soutěží sezóny 2025 a 2026.</p></div><div class="comp-list">{past}</div><div class="more-link"><a class="btn btn-blue" href="vysledky.html#archiv">Archiv výsledků od roku 2021 →</a></div>', 'on-white'))

# ---------- 3) VÝSLEDKY ----------
for r in R: r.setdefault('id', r['id'])
vy = S['vysledky'].replace('<p>Vyberte soutěž a kategorii – zobrazí se kompletní pořadí včetně hodnocení klubů. <a class="link" href="https://www.armwrestling.cz/vysledky/" target="_blank" rel="noopener">Archiv výsledků →</a></p>',
                           '<p>Vyberte soutěž a kategorii. Kompletní výsledky všech kategorií najdete na stránce každé soutěže.</p>')
VYS_PLACEHOLDER = True

GROUP_ORDER = ['Muži', 'Ženy']
def comp_page(r):
    chips = [(r['d'], 'r')] if r['d'] else []
    if r['cats']:
        chips.append((f'{len(r["cats"])} kategorií', 'b'))
        groups = []
        for c in r['cats']:
            if c['g'] not in groups: groups.append(c['g'])
        nav = ''.join(f'<a href="#g{i}">{esc(g)}</a>' for i, g in enumerate(groups))
        extra = ''
        if r['teams']: nav += '<a href="#kluby-poradi">Hodnocení klubů</a>'
        if r['sup']: nav += '<a href="#supermatches">Supermatches</a>'
        body = f'<div class="cat-nav">{nav}</div>'
        for i, g in enumerate(groups):
            cards = ''
            for c in [c for c in r['cats'] if c['g'] == g]:
                rows = ''.join(f'<tr><td class="pos">{k+1}.</td><td>{esc(p[0])}</td><td class="club">{esc(p[1]) if p[1] else "jednotlivec"}</td></tr>' for k, p in enumerate(c['r']))
                cards += f'<div class="cat-card{" l" if c["h"]=="levá" else ""}"><h3>{esc(g)} · {c["h"]} ruka · {c["w"]}</h3><table>{rows}</table></div>'
            body += f'<div class="cat-group" id="g{i}"><h2>{esc(g)}</h2><div class="cat-grid">{cards}</div></div>'
        if r['teams']:
            body += '<div class="cat-group" id="kluby-poradi"><h2>Hodnocení klubů</h2><ul class="teams" style="font-size:16px;gap:8px">' + ''.join(f'<li><b>{t[0]}</b> {esc(t[1])}</li>' for t in r['teams']) + '</ul></div>'
        if r['sup']:
            sup = ''
            for x in r['sup']:
                m = re.match(r'^(.*) ([0-9]:[0-9])$', x)
                sup += f'<li><span>{esc(m.group(1) if m else x)}</span><b>{m.group(2) if m else ""}</b></li>'
            body += f'<div class="cat-group" id="supermatches"><h2>ČAWA Supermatches</h2><ul class="sup" style="max-width:640px">{sup}</ul></div>'
        if r.get('pdf'):
            body += '<div class="cat-group"><h2>Původní výsledky</h2><div class="pdfs" style="max-width:520px">' + ''.join(f'<a class="doc" href="{p[1]}" target="_blank" rel="noopener">{p[0]} <em>PDF</em></a>' for p in r['pdf']) + '</div></div>'
    else:
        body = '<p style="margin-bottom:16px">Výsledky této soutěže jsou zveřejněné v PDF souborech.</p><div class="pdfs" style="max-width:520px">' + ''.join(f'<a class="doc" href="{p[1]}" target="_blank" rel="noopener">{p[0]} <em>PDF</em></a>' for p in r['pdf']) + '</div>'
    page(comp_url(r['id']), r['n'], 'vysledky.html',
         page_head(esc(r['n']), ('Výsledky zveřejněné ' + r['d'] + '.') if r['d'] else 'Kompletní výsledky soutěže.', [('vysledky.html', 'Výsledky'), (None, esc(r['n']))], chips) +
         wrap_section(body))
for r in R: comp_page(r)

# ---------- 4) KLUBY ----------
def club_card(c):
    contact = ''
    if c['cp']:
        bits = []
        if c['tel']: bits.append(c['tel'])
        if c['email']: bits.append(c['email'])
        contact = f'<div class="contact-c"><b style="display:block;font-size:11px;letter-spacing:.1em;text-transform:uppercase;opacity:.7">Kontakt · {c["cp"]}</b>{"<br>".join(bits)}</div>'
    lab = 'Trenéři' if len(c['coaches']) > 1 else 'Trenér'
    return f'<a class="club" href="{club_url(c["slug"])}"><span class="reg">{c["place"]} · {c["region"]}</span><h3>{c["name"]}</h3><div class="coach">{f'<b>{lab}</b>' + ", ".join(c["coaches"]) if c["coaches"] else ('<b>Nový klub</b>' if c.get('new') else '')}{contact}</div></a>'
page('kluby.html', 'Kluby', 'kluby.html',
     page_head('Kluby', f'{len(CLUBS)} klubů po celé republice. Vyberte klub a podívejte se na trenéry, kontakt a výsledky jeho závodníků.', [(None, 'Kluby')], [(f'{len(CLUBS)} klubů', 'b')]) +
     f'<section class="on-blue"><div class="wrap"><div class="clubs club-cards">{"".join(club_card(c) for c in CLUBS)}</div></div></section>')
club_card_fn = club_card

for c in CLUBS:
    pods = []; medals = [0, 0, 0]; teams = []
    for r in R:
        for cat in r['cats']:
            for k, p in enumerate(cat['r'][:3]):
                if p[1] == c['rname']:
                    medals[k] += 1
                    pods.append((r, cat, k + 1, p[0]))
        for t in r['teams']:
            if t[1] == c['rname']: teams.append((r, t[0]))
    rows = ''.join(f'<tr><td><span class="pl pl{pl}">{pl}</span></td><td>{esc(name)}</td><td>{esc(cat["g"])} · {cat["h"]} · {cat["w"]}</td><td><a href="{comp_url(r["id"])}">{esc(r["n"])}</a></td></tr>' for r, cat, pl, name in pods)
    team_rows = ''.join(f'<tr><td><b>{rank}</b></td><td><a href="{comp_url(r["id"])}">{esc(r["n"])}</a></td><td>{r["d"]}</td></tr>' for r, rank in teams)
    main_col = f'''<div class="medals"><div class="medal-box mg"><b>{medals[0]}</b><span>1. místa</span></div><div class="medal-box ms"><b>{medals[1]}</b><span>2. místa</span></div><div class="medal-box mb"><b>{medals[2]}</b><span>3. místa</span></div></div>
      <p style="color:var(--muted);font-size:14px;margin:-12px 0 24px">Umístění závodníků klubu na stupních vítězů v soutěžích ČAWA 2025–2026.</p>'''
    if c.get('new') and not sum(medals):
        main_col = '<h2 class="t" style="font-size:36px;margin-bottom:12px">Nový klub ČAWA</h2><p>Klub se právě zakládá. Chcete trénovat? Ozvěte se přímo klubu – kontakt najdete vedle.</p>'
    if team_rows:
        main_col += f'<h2 class="t" style="font-size:36px;margin-bottom:12px">Hodnocení klubů</h2><div class="tbl-scroll" style="margin-bottom:28px"><table class="pod-list"><thead><tr><th>Místo</th><th>Soutěž</th><th>Zveřejněno</th></tr></thead><tbody>{team_rows}</tbody></table></div>'
    if rows:
        main_col += f'<h2 class="t" style="font-size:36px;margin-bottom:12px">Stupně vítězů</h2><div class="tbl-scroll"><table class="pod-list"><thead><tr><th></th><th>Závodník</th><th>Kategorie</th><th>Soutěž</th></tr></thead><tbody>{rows}</tbody></table></div>'
    elif not c.get('new'):
        main_col += '<p>Ve zpracovaných výsledcích zatím klub nemá umístění na stupních vítězů.</p>'
    dl = f'<dt>Místo</dt><dd>{c["place"]}, {c["region"]}</dd>' + (f'<dt>{"Trenéři" if len(c["coaches"])>1 else "Trenér"}</dt><dd>{"<br>".join(c["coaches"])}</dd>' if c["coaches"] else '')
    if c['cp']: dl += f'<dt>{c.get("cprole", "Kontaktní osoba")}</dt><dd>{c["cp"]}</dd>'
    if c['tel']: dl += f'<dt>Telefon</dt><dd><a href="tel:{c["tel"].replace(" ","")}">{c["tel"]}</a></dd>'
    if c['email']: dl += f'<dt>E-mail</dt><dd><a href="mailto:{c["email"]}">{c["email"]}</a></dd>'
    if not c['cp'] or not (c['tel'] or c['email']): dl += '<dt>Kontakt</dt><dd><a href="mailto:info@armwrestling.cz">info@armwrestling.cz</a></dd>'
    side = f'<aside class="side-card"><h3>Kontakt na klub</h3><dl>{dl}</dl><a class="btn btn-red" style="margin-top:18px" href="clenstvi.html">Chci začít trénovat →</a></aside>'
    page(club_url(c['slug']), c['name'], 'kluby.html',
         page_head(c['name'], f'{c["place"]} · {c["region"]}', [('kluby.html', 'Kluby'), (None, c['name'])], [('Nový klub', 'b')] if c.get('new') and not sum(medals) else [(f'{sum(medals)}× na stupních vítězů', 'r')]) +
         wrap_section(f'<div class="two-col"><div>{main_col}</div>{side}</div>'))

# ---------- 5) NOVINKY ----------
years = sorted({p['iso'][:4] for p in POSTS}, reverse=True)
filt = ('<div class="news-filter" id="newsFilter">'
        '<button class="on" data-k="all">Vše <span>' + str(len(POSTS)) + '</span></button>'
        '<button data-k="zpravy">Zprávy <span>' + str(sum(p['tag'] != 'Výsledky' for p in POSTS)) + '</span></button>'
        '<button data-k="vysledky">Výsledky <span>' + str(sum(p['tag'] == 'Výsledky' for p in POSTS)) + '</span></button>'
        '<select id="newsYear" aria-label="Rok"><option value="all">Všechny roky</option>' + ''.join(f'<option>{y}</option>' for y in years) + '</select></div>')
page('novinky.html', 'Novinky', 'novinky.html',
     page_head('Novinky', f'Všech {len(POSTS)} zpráv a výsledků od roku {years[-1]}.', [(None, 'Novinky')]) +
     wrap_section(f'{filt}<div class="news-list" id="newsList">{news_cards(POSTS, feat=False)}</div><p class="news-empty" id="newsEmpty" hidden>V tomto výběru nejsou žádné příspěvky.</p>') + wrap_section(NL_FORM_NEWS, 'pz-sec'))

for i, p in enumerate(POSTS):
    if p['kind'] == 'structured': continue
    if p['kind'] == 'results':
        body = posts_lib.render_results(p['blocks'], esc)
        inner = f'<div class="res-post">{body}</div>'
        chips = [(p['d'], 'r'), (p['tag'], 'b'), (f'{p["ncat"]} kategorií', '')]
    else:
        inner = f'<article class="prose wp">{p["html"]}</article>'
        chips = [(p['d'], 'r'), (p['tag'], 'b')]
    if p['author']: chips.append((esc(p['author']), ''))
    others = [x for x in POSTS if x is not p][:0]
    idx = POSTS.index(p); near = POSTS[max(0, idx-1):idx] + POSTS[idx+1:idx+3]
    near = [x for x in POSTS[idx+1:] ][:3] or POSTS[:3]
    more = f'<h2 class="t" style="font-size:40px;margin:56px 0 18px">Další novinky</h2><div class="news-list">{news_cards(near, feat=False)}</div>'
    _dup = sum(1 for x in POSTS if x['t'] == p['t']) > 1
    page(f'clanek-{p["slug"]}.html', p['t'] + (f' {p["iso"][:4]}' if _dup else ''), 'novinky.html',
         page_head(esc(p['t']), '', [('novinky.html', 'Novinky'), (None, p['tag'])], chips) +
         wrap_section(inner + more, 'on-white'), desc=p['ex'] or p['t'])

# archiv výsledků (pro stránku Výsledky)
RES_ARCHIVE = [p for p in POSTS if p['tag'] == 'Výsledky']

# soutěže z results.json, ke kterým není článek (např. Vánoční páka 2026), se do archivu přidají odkazem na stránku výsledků
_post_slugs = {p['slug'] for p in POSTS}
def _dkey(d):
    m = re.match(r'(\d+)\.\s*(\d+)\.\s*(\d{4})', d); return (int(m.group(3)), int(m.group(2)), int(m.group(1))) if m else (0, 0, 0)
_arch = [(_dkey(p['d']), f'<a class="comp-row" href="{post_url(p)}"><span class="d">{p["d"]}</span><div><h3>{esc(p["t"])}</h3><small>{"Kompletní výsledky v tabulkách" if p["kind"] in ("structured","results") else "Výsledky a informace"}</small></div><span class="go">Otevřít →</span></a>') for p in RES_ARCHIVE]
_arch += [(_dkey(r.get('sd') or r['d']), f'<a class="comp-row" href="{comp_url(r["id"])}"><span class="d">{r["d"]}</span><div><h3>{esc(r["n"])}</h3><small>Kompletní výsledky v tabulkách</small></div><span class="go">Otevřít →</span></a>') for r in R if r.get('u') not in _post_slugs and r['cats']]
_arch.sort(key=lambda x: x[0], reverse=True)
RES_ARCHIVE = _arch
arch_rows = ''.join(h for _, h in _arch)
page('vysledky.html', 'Výsledky', 'vysledky.html',
     page_head('Výsledky', 'Kompletní pořadí soutěží ČAWA včetně hodnocení klubů a supermatchů.', [(None, 'Výsledky')]) + links(fill(vy)) +
     wrap_section(f'<div class="sec-head" id="archiv"><div class="sec-title"><h2>Archiv výsledků</h2></div><p>Všech {len(RES_ARCHIVE)} soutěží od roku 2021.</p></div><div class="comp-list">{arch_rows}</div>', 'on-white'), results=True)

# ---------- 6) O ASOCIACI a podstránky ----------
aso = S['asociace']
about = aso[:aso.index('<div class="staff">')] + '    </div>\n  </section>\n'
about = about.replace('<div class="sec-title"><h2>O asociaci</h2></div>', '<div class="sec-title"><h2>Kdo jsme</h2></div>')
staff = aso[aso.index('<div class="staff">'):]
ref_card = staff[staff.index('<div class="staff-card" id="rozhodci">'):staff.index('<div class="staff-card" id="treneri">')]
coach_card = staff[staff.index('<div class="staff-card" id="treneri">'):]
coach_card = coach_card[:coach_card.rindex('</div>', 0, coach_card.rindex('</div>', 0, coach_card.index('</section>')))]
page('o-asociaci.html', 'O asociaci', 'o-asociaci.html',
     page_head('O asociaci', 'Česká asociace armwrestlingu zastřešuje závodní i amatérský armwrestling v České republice.', [(None, 'O asociaci')], [('Člen EAF', 'b'), ('Člen WAF', 'r')]) +
     links(fill(about)) +
     wrap_section('<div class="perks">' +
        ''.join(f'<a class="perk {c} reveal" href="{h}"><h3 class="t">{t}</h3><p>{d}</p></a>' for c, h, t, d in [
            ('p-red', 'rozhodci.html', 'Rozhodčí', f'{N_REF} licencovaných rozhodčích s hodnostmi WAF, EAF a ČR.'),
            ('p-blue', 'treneri.html', 'Trenéři', f'{N_TR} trenérů v klubech po celé republice včetně reprezentačních.'),
            ('p-ink', 'antidoping.html', 'Antidoping', 'Čistý sport, pravidla WADA a dopingové kontroly.'),
            ('p-blue2', 'ke-stazeni.html', 'Ke stažení', 'Pravidla, stanovy a dokumenty pro kluby, rozhodčí a trenéry.')]) +
        '</div>', 'on-white'))

ref_docs = '<div class="dl-col" style="margin-top:24px"><h4>Dokumenty pro rozhodčí</h4><a class="doc" href="dokumenty/Koncepce-vzdelavani-rozhodcich-CAWA-2027.pdf" target="_blank" rel="noopener">Koncepce vzdělávání rozhodčích <em>PDF</em></a><a class="doc" href="dokumenty/Soutezni-rad-CAWA-2027.pdf" target="_blank" rel="noopener">Soutěžní řád ČAWA (od 1. 1. 2027) <em>PDF</em></a><a class="doc" href="dokumenty/2026_WAF_Rules.pdf" target="_blank" rel="noopener">Pravidla WAF 2026 (anglicky) <em>PDF</em></a></div>'
page('rozhodci.html', 'Rozhodčí', 'rozhodci.html',
     page_head('Rozhodčí', 'Licencovaní rozhodčí soutěží ČAWA a jejich hodnosti WAF, EAF a ČR.', [('o-asociaci.html', 'O asociaci'), (None, 'Rozhodčí')], [(f'{N_REF} rozhodčích', 'b')]) +
     wrap_section(f'<div class="two-col"><div>{ref_card}</div><aside class="side-card"><h3>Chcete rozhodovat?</h3><p style="font-size:15px;color:var(--muted);margin-bottom:12px">Rozhodčím ČAWA se může stát plnoletá osoba registrovaná v ČAWA. Kurzy pořádá asociace, obvykle v rámci Mistrovství ČR.</p><dl><dt>Hlavní rozhodčí</dt><dd>Ivan Gregorička</dd></dl>{ref_docs}</aside></div>'))
page('treneri.html', 'Trenéři', 'treneri.html',
     page_head('Trenéři', 'Trenéři ČAWA v klubech po celé republice. Cílem je alespoň jeden trenér v každém klubu.', [('o-asociaci.html', 'O asociaci'), (None, 'Trenéři')], [(f'{N_TR} trenérů', 'b')]) +
     wrap_section(f'<div class="two-col"><div>{coach_card}</div><aside class="side-card"><h3>Reprezentace</h3><dl><dt>Reprezentační trenér</dt><dd>Martin Minarovič</dd><dt>Trenér juniorské reprezentace</dt><dd>Jaroslav Sládek</dd></dl><div class="dl-col" style="margin-top:24px"><h4>Pro trenéry</h4><a class="doc" href="https://www.armwrestling.cz/wp-content/uploads/2024/09/cawa-koncepce-treneri.pdf" target="_blank" rel="noopener">Koncepce vzdělávání trenérů <em>PDF</em></a></div></aside></div>'))
exec(open('antidoping_ext.py', encoding='utf-8').read())
exec(open('prvni_zavod.py', encoding='utf-8').read())
exec(open('golems_hand.py', encoding='utf-8').read())
exec(open('silna_ruka_skol.py', encoding='utf-8').read())
exec(open('ochrana_udaju.py', encoding='utf-8').read())
exec(open('novinky_odber.py', encoding='utf-8').read())
exec(open('stranka_404.py', encoding='utf-8').read())
exec(open('hledani.py', encoding='utf-8').read())
with open(f'{OUT}/assets/style.css', 'a', encoding='utf-8') as f: f.write(AD_CSS)
with open(f'{OUT}/assets/app.js', 'a', encoding='utf-8') as f: f.write(AD_JS)
page('antidoping.html', 'Antidoping', 'antidoping.html',
     page_head('Antidoping', 'Čistý sport je základ. Co musí vědět každý závodník.', [('o-asociaci.html', 'O asociaci'), (None, 'Antidoping')], [('Světový antidopingový kodex 2027', 'b')]) +
     links(fill(S['antidoping'])) + AD_BODY,
     desc='Antidoping v ČAWA: aktuální tresty, ověření léků, terapeutické výjimky, průběh dopingové kontroly a nová pravidla od roku 2027.')
page('ke-stazeni.html', 'Ke stažení', 'ke-stazeni.html',
     page_head('Pravidla a dokumenty', 'Pravidla a soutěžní řád, stanovy a dokumenty pro členy, kluby, rozhodčí a trenéry.', [('o-asociaci.html', 'O asociaci'), (None, 'Ke stažení')]) +
     links(fill(S['stazeni'])))
kon = S['kontakty'].replace('style="padding-top:0" ', '')
board = aso[aso.index('<div class="board">'):aso.index('<div class="staff">')]
board = board[:board.rindex('</div>')]
page('kontakty.html', 'Kontakty', 'kontakty.html',
     page_head('Kontakty', 'Ozvěte se nám. Na kluby najdete kontakty na stránkách jednotlivých klubů.', [('o-asociaci.html', 'O asociaci'), (None, 'Kontakty')]) +
     links(fill(kon)) +
     wrap_section(f'<div class="sec-head"><div class="sec-title"><h2>Vedení asociace</h2></div></div><div style="max-width:720px">{board}</div>'))
page('clenstvi.html', 'Členství', 'clenstvi.html',
     page_head('Členství v ČAWA', 'Nižší startovné, šance na šampionský pás a cesta do reprezentace.', [('o-asociaci.html', 'O asociaci'), (None, 'Členství')]) +
     links(fill(S['clenstvi'])))


# ---------- 7) ČAWA CHALLENGER SERIES 2026 ----------
import openpyxl
def _norm(s):
    s = re.sub(r'\s+', ' ', str(s or '')).strip()
    return s.replace('Jíčín', 'Jičín').replace('Šumavský medvěd', 'Šumavský Medvěd')
def _rank(v):
    if v is None or str(v).strip() == '': return None
    if isinstance(v, float): v = int(v)
    v = str(v).strip()
    return v if v.endswith('.') else v + '.'
# opravy překlepů ve jménech podle ALIAS z features.py (Challenger má pořadí Jméno Příjmení)
import unicodedata
_fs = open('features.py', encoding='utf-8').read(); exec(_fs[_fs.index('def _fold'):_fs.index('COUNTRY =')])
def _ch_name(n):
    k = _akey0(n)
    if k not in ALIAS_KEY: return n
    p = DISPLAY[ALIAS_KEY[k]].split(); return ' '.join(p[1:] + p[:1])
wb = openpyxl.load_workbook('data/Cawa_Challenger_Series.xlsx', data_only=True)
CH = []
for ws in wb.worksheets:
    ranked, repre = [], []
    for row in ws.iter_rows(min_row=2, values_only=True):
        r, name, club, pts = (list(row) + [None] * 4)[:4]
        if ws.title == 'Kluby': r, name, pts, club = row[0], row[1], row[2], ''
        if not name or str(name).startswith('Červená'): continue
        try: pts = int(round(float(pts)))
        except (TypeError, ValueError): continue
        club = _norm(club); club = '' if club.lower() == 'jednotlivec' else club
        (ranked if _rank(r) else repre).append((_rank(r), _ch_name(_norm(name)), club, pts))
    CH.append((ws.title, ranked, repre))
CH_CATS = [c for c in CH if c[0] != 'Kluby']; CH_CLUBS = next(c for c in CH if c[0] == 'Kluby')[1]

def ch_table(ranked):
    rows = ''
    for r, n, c, p in ranked:
        top = r.split('.')[0] if r else ''
        cls = f' class="t{top}"' if top in ('1', '2', '3') else ''
        rows += f'<tr{cls}><td class="pos">{r}</td><td><b>{esc(n)}</b>{"<small>" + esc(c) + "</small>" if c else "<small>jednotlivec</small>"}</td><td class="pts">{p}</td></tr>'
    return f'<table class="ch-tbl"><thead><tr><th>Pořadí</th><th>Závodník</th><th>Body</th></tr></thead><tbody>{rows}</tbody></table>'

winners = ''.join(f'<div class="ch-win"><span class="cat">{esc(t)}</span><b>{esc(r[0][1])}</b><small>{esc(r[0][2]) or "jednotlivec"} · {r[0][3]} b.</small></div>' for t, r, _ in CH_CATS if r)
tabs = ''.join(f'<a href="#ch-{i}">{esc(t)}</a>' for i, (t, _, _) in enumerate(CH_CATS)) + '<a href="#ch-kluby">Kluby</a>'
cards = ''
for i, (t, ranked, repre) in enumerate(CH_CATS):
    body = ch_table(ranked) if ranked else '<p class="ch-empty">V této kategorii zatím nikdo mimo reprezentaci nebodoval.</p>'
    if repre:
        body += '<div class="ch-repre"><h4>Reprezentanti ČR – mimo pořadí</h4><ul>' + ''.join(f'<li>{esc(n)} <small>{esc(c) or "jednotlivec"} · {p} b.</small></li>' for _, n, c, p in repre) + '</ul></div>'
    cards += f'<div class="ch-card" id="ch-{i}"><h3>{esc(t)}</h3>{body}</div>'
club_rows = ''.join(f'<tr class="{"t" + r.split(".")[0] if r.split(".")[0] in ("1","2","3") else ""}"><td class="pos">{r}</td><td><b>{esc(n)}</b></td><td class="pts">{p}</td></tr>' for r, n, c, p in CH_CLUBS)
club_card = f'<div class="ch-card ch-clubs" id="ch-kluby"><h3>Nejlepší klub roku</h3><table class="ch-tbl"><thead><tr><th>Pořadí</th><th>Klub</th><th>Body</th></tr></thead><tbody>{club_rows}</tbody></table></div>'
n_ranked = sum(len(r) for _, r, _ in CH_CATS)
ch_html = f'''<section class="on-white"><div class="wrap">
  <div class="sec-head"><div class="sec-title"><h2>Vedoucí kategorií</h2></div><p>Na konci roku získají celkoví vítězové kategorií šampionský pás.</p></div>
  <div class="ch-wins">{winners}</div>
</div></section>
<section><div class="wrap">
  <div class="cat-nav">{tabs}</div>
  <div class="ch-grid">{cards}{club_card}</div>
  <p class="ch-note">Body: 5 za účast na každé soutěži série a 10, 7, 5, 3, 2, 1 za 1.–6. místo. Do pořadí se počítají jen členové ČAWA. Reprezentanti ČR jsou uvedeni zvlášť a do pořadí se nepočítají. <a class="link" href="souteze.html#challenger">Pravidla série →</a></p>
</div></section>'''
CH_CSS = '''
  .ch-wins{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}
  .ch-win{position:relative;background:linear-gradient(135deg,#16181d,#2b2f38);color:#fff;border-radius:14px;padding:18px 18px 16px;box-shadow:inset 0 0 0 1px rgba(226,177,60,.5);overflow:hidden}
  .ch-win::after{content:"★";position:absolute;right:12px;top:8px;font-size:28px;color:#e2b13c;opacity:.9}
  .ch-win .cat{font-size:11px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#e2b13c}
  .ch-win b{display:block;overflow-wrap:break-word;padding-right:22px;font-family:var(--head);font-size:clamp(22px,2vw,28px);line-height:1;font-weight:600;text-transform:uppercase;margin:6px 0 4px}
  .ch-win small{font-size:13px;color:#c4c9d6}
  .ch-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;align-items:start}
  .ch-card{background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden;scroll-margin-top:90px}
  .ch-card h3{background:var(--blue);color:#fff;font-family:var(--head);text-transform:uppercase;font-size:28px;font-weight:600;padding:10px 18px 6px}
  .ch-clubs h3{background:var(--red)}
  .ch-tbl{width:100%;border-collapse:collapse;font-size:15px}
  .ch-tbl th{text-align:left;font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);padding:10px 18px;border-bottom:1px solid var(--line)}
  .ch-tbl th:last-child,.ch-tbl td.pts{text-align:right}
  .ch-tbl td{padding:9px 18px;border-top:1px solid var(--line);vertical-align:middle}
  .ch-tbl td small{display:block;font-size:12px;color:var(--muted)}
  .ch-tbl td.pos{width:82px;font-weight:800;color:var(--muted);white-space:nowrap}
  .ch-tbl td.pts{font-family:var(--head);font-size:26px;font-weight:600;color:var(--blue)}
  .ch-tbl tr.t1{background:linear-gradient(90deg,rgba(226,177,60,.22),transparent)}
  .ch-tbl tr.t1 td.pos{color:#b8861b}.ch-tbl tr.t2 td.pos{color:#80868f}.ch-tbl tr.t3 td.pos{color:#a4653a}
  .ch-repre{padding:12px 18px 16px;background:var(--paper);border-top:1px solid var(--line)}
  .ch-repre h4{font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--red);margin-bottom:6px}
  .ch-repre ul{list-style:none;display:grid;gap:3px;font-size:14px}
  .ch-repre small{color:var(--muted)}
  .ch-empty{padding:16px 18px;color:var(--muted)}
  .ch-note{margin-top:24px;font-size:14px;color:var(--muted);max-width:80ch}
  .ch-cta{display:flex;gap:12px;flex-wrap:wrap;margin-top:18px}
  @media (max-width:900px){.ch-grid{grid-template-columns:1fr}}
'''
with open(f'{OUT}/assets/style.css', 'a', encoding='utf-8') as f: f.write(CH_CSS)
page('challenger-2026.html', 'ČAWA Challenger Series 2026', 'souteze.html',
     page_head('ČAWA Challenger Series 2026', f'Celoroční bodované pořadí domácích soutěží. Boduje {n_ranked} závodníků v {len(CH_CATS)} kategoriích a {len(CH_CLUBS)} klubů.', [('souteze.html', 'Soutěže'), (None, 'Challenger Series 2026')], [('Pořadí 2026', 'r'), ('Šampionské pásy', 'b')]) + ch_html,
     desc='Pořadí ČAWA Challenger Series 2026 podle kategorií a nejlepší klub roku.')

# odkazy na pořadí z ostatních stránek
def patch(fn, old, new, count=1):
    pth = f'{OUT}/{fn}'; s = open(pth, encoding='utf-8').read()
    if old in s: s = s.replace(old, new, count); open(pth, 'w', encoding='utf-8').write(s); return True
    return False
cta = '<a class="btn btn-red" href="challenger-2026.html">Pořadí 2026 →</a>'
patch('souteze.html', '<a class="btn btn-red" href="https://www.armwrestling.cz/cawa-challenger-series/" target="_blank" rel="noopener" style="margin-top:16px">Pravidla série →</a>',
      '<a class="btn btn-red" href="challenger-2026.html" style="margin-top:16px">Pořadí 2026 →</a>')
patch('clanek-cawa-challanger-series-2026.html', '<article class="prose wp"><p><p><a href="https://docs.google.com/spreadsheets/d/e/2PACX-1vSea4atxuQ7EtFDKexhPJoonidntCC-bZVQCvJ5ZTA4MaIArb8fEYGR2Uvlm61yWtZ8pyQcScjngH5R/pubhtml" target="_blank" rel="noopener">Otevřít tabulku ↗</a></p></p></article>',
      f'<article class="prose wp"><p>Pořadí ČAWA Challenger Series 2026 ve všech kategoriích a v hodnocení klubů najdete na stránce Pořadí 2026. Pravidla bodování popisuje článek <a href="clanek-cawa-challenger-series.html">ČAWA Challenger Series</a>.</p></article><div class="ch-cta">{cta}</div>')
patch('clanek-cawa-challenger-series.html', '<article class="prose wp">', f'<div class="ch-cta" style="margin-bottom:24px">{cta}</div><article class="prose wp">')
# klub: umístění v hodnocení klubů
for c in CLUBS:
    hit = next(((r, p) for r, n, _, p in CH_CLUBS if n == c['rname'] or n == c['name'] or n.replace(' u Nového Jičína', ' u NJ') == c['name']), None)
    if hit:
        patch(club_url(c['slug']), '<div class="medals">', f'<a class="ch-badge" href="challenger-2026.html#ch-kluby" style="margin:0 0 18px"><span class="cb-star">★</span><span><b>ČAWA Challenger Series 2026</b>{hit[0]} místo v hodnocení klubů · {hit[1]} bodů</span></a><div class="medals">')
print('challenger page ok', n_ranked)


# odstranit zdvojené nadpisy (stejné jako v záhlaví stránky)
patch('vysledky.html', '<div class="sec-title"><h2>Výsledky</h2></div>', '')
patch('antidoping.html', '<div class="sec-head"><div class="sec-title"><h2>Antidoping</h2></div></div>', '')
patch('kontakty.html', '<div class="sec-head"><div class="sec-title"><h2>Kontakty</h2></div></div>', '')
exec(open('features.py', encoding='utf-8').read())
print('pages:', len([f for f in os.listdir(OUT) if f.endswith('.html')]))
