"""Načtení a převod příspěvků z WordPress exportu (wp-json) do nového designu."""
import json, re, html

STRUCTURED = {  # příspěvky s výsledky, které už mají vlastní strukturovanou stránku
    'vysledky-evls-armwrestling-cup-supermatches': 'evls', 'vysledky-malinskeho-burger-festivalu': 'malin',
    'vysledky-breclavske-paky-2026': 'brec26', 'vysledky-mistrovstvi-ceske-republiky-2026': 'mcr26',
    'vysledky-golemova-ruka-2026': 'golem26', 'vysledky-25-velke-ceny-podivina': 'podivin26',
    'vysledky-zivoticka-paka-cesko-vs-slovensko': 'zivotice25', 'vysledky-8-novojicinske-tlapy': 'tlapa25',
    'vysledky-breclavke-paky-2025': 'brec25'}

def tag_for(title, cats):
    t = title.lower()
    if 4 in cats and ('výsled' in t or 'results' in t or 'grand prix' in t or 'podivína' in t or 'series 2026' in t): return 'Výsledky'
    if 'doping' in t: return 'Antidoping'
    if 'kurz' in t: return 'Vzdělávání'
    if any(k in t for k in ('repre', 'nominac', 'soupisk', 'mistrovství evropy', 'mistrovství světa')): return 'Reprezentace'
    if any(k in t for k in ('příspěvk', 'konferenc')): return 'Asociace'
    if any(k in t for k in ('challenger', 'golemovy', 'judgement')): return 'Soutěže'
    if 4 in cats: return 'Výsledky'
    return 'Novinky'

def fmt_date(iso):
    y, m, d = iso[:10].split('-'); return f'{int(d)}. {int(m)}. {y}'

def strip_tags(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s))

def to_lines(h):
    h = re.sub(r'(?is)<(script|style|form)[^>]*>.*?</\1>', '', h)
    h = re.sub(r'(?i)<br\s*/?>', '\n', h)
    h = re.sub(r'(?i)</(p|div|h[1-6]|li|tr|section|article)>', '\n', h)
    return [re.sub(r'\s+', ' ', l).strip() for l in strip_tags(h).split('\n') if l.strip()]

SHORT_KEEP = {'AWK', 'TJ', 'SK', 'NJ', 'ČR', 'CZE', 'SVK', 'GER', 'POL', 'UKR', 'AUT', 'HUN', 'SRB', 'CRO', 'MON', 'WAF', 'EAF', 'GP', 'II', 'III', 'AWC', 'KDS'}
def tcase(s, club=False):
    out = []
    for i, w in enumerate(s.split()):
        core = w.strip('.,()')
        if w.isupper() and len(core) > 1:
            if club and core in SHORT_KEEP: out.append(w)
            else: out.append(w[0] + w[1:].lower())
        elif club and i > 0 and w == 'U': out.append('u')
        else: out.append(w)
    return ' '.join(out)

ENTRY = re.compile(r'^(\d{1,2})\.\s*(.+)$')
def split_entry(rest):
    rest = rest.strip().rstrip('.')
    m = re.match(r'^(.*?)\s*\(([^()]*)\)\s*$', rest)
    if m: name, club = m.group(1), m.group(2)
    elif '. ' in rest: name, club = rest.split('. ', 1)
    elif ' – ' in rest: name, club = rest.split(' – ', 1)
    elif ' - ' in rest: name, club = rest.split(' - ', 1)
    else: name, club = rest, ''
    club = club.strip().rstrip('.')
    if club.lower() in ('jednotlivec', 'individual', 'indiv', 'jednotlivci'): club = ''
    name = name.strip()
    return tcase(name, name.upper().startswith(('AWK', 'AWC', 'SK ', 'TJ '))), tcase(club, True)

def parse_results(h):
    """Vrátí bloky: ('text', řádek) a ('cat', nadpis, [(pořadí, jméno, klub)])."""
    lines = to_lines(h); blocks = []; i = 0
    while i < len(lines):
        l = lines[i]
        if not ENTRY.match(l) and i + 1 < len(lines) and ENTRY.match(lines[i + 1]):
            rows = []; i += 1
            while i < len(lines) and ENTRY.match(lines[i]):
                m = ENTRY.match(lines[i]); n, c = split_entry(m.group(2)); rows.append((m.group(1), n, c)); i += 1
            blocks.append(('cat', l, rows)); continue
        if ENTRY.match(l):  # osamocený řádek s pořadím
            m = ENTRY.match(l); n, c = split_entry(m.group(2))
            if blocks and blocks[-1][0] == 'cat': blocks[-1][2].append((m.group(1), n, c))
            else: blocks.append(('cat', '', [(m.group(1), n, c)]))
        else:
            blocks.append(('text', l))
        i += 1
    return blocks

def nice_cat(h):
    """Přeloží 'JUNIOR18 MEN LEFT 75 KG' na 'Junioři U18 · muži · levá · 75 kg' (ostatní nechá)."""
    t = h.upper().replace('KG', ' KG').split()
    if not t or not any(w in t for w in ('LEFT', 'RIGHT')): return tcase(h)
    sex = 'ženy' if 'WOMEN' in t else 'muži' if 'MEN' in t else ''
    hand = 'levá' if 'LEFT' in t else 'pravá'
    t2 = []
    for w in t:
        if t2 and t2[-1] == 'JUNIOR' and w.isdigit(): t2[-1] = 'JUNIOR' + w
        else: t2.append(w)
    t = t2
    if 'SENIOR' in t and sex:
        t = [w for w in t if w != 'SENIOR']; g = ['Ženy' if sex == 'ženy' else 'Muži']; sex = ''
    else: g = []
    for w in t:
        if w == 'NOVICE': g.append('Nováčci')
        elif w.startswith('JUNIOR'): g.append('Junioři U' + w[6:] if w[6:] else 'Junioři')
        elif w == 'SENIOR': g.append('Senioři')
        elif w in ('MASTER', 'MASTERS'): g.append('Masters')
        elif w == 'GRAND': g.append('Grand')
    rest = [w for w in t if w not in ('NOVICE', 'SENIOR', 'MASTER', 'MASTERS', 'GRAND', 'MEN', 'WOMEN', 'LEFT', 'RIGHT') and not w.startswith('JUNIOR')]
    w = ' '.join(rest).replace(' KG', ' kg').replace('OPEN', 'open').replace('CLASS', '').strip()
    parts = [' '.join(g) or 'Kategorie', sex, hand, w]
    return ' · '.join(p for p in parts if p)

def render_results(blocks, esc):
    out = []; grid = []
    def flush():
        if grid: out.append('<div class="cat-grid">' + ''.join(grid) + '</div>'); grid.clear()
    for b in blocks:
        if b[0] == 'text':
            flush(); out.append(f'<p class="res-text">{esc(b[1])}</p>')
        else:
            head = nice_cat(b[1]) if b[1] else 'Pořadí'
            left = 'levá' in head
            rows = ''.join(f'<tr><td class="pos">{p}.</td><td>{esc(n)}</td><td class="club">{esc(c) if c else "jednotlivec"}</td></tr>' for p, n, c in b[2])
            grid.append(f'<div class="cat-card{" l" if left else ""}"><h3>{esc(head)}</h3><table>{rows}</table></div>')
    flush()
    return ''.join(out)

def clean_prose(h):
    h = re.sub(r'(?is)<(script|style|form|noscript)[^>]*>.*?</\1>', '', h)
    h = re.sub(r'(?is)<div[^>]*comment-respond.*$', '', h)
    # iframe (Google tabulka) -> odkaz
    h = re.sub(r'(?is)<iframe[^>]*src="([^"]+)"[^>]*>.*?</iframe>',
               r'<p><a class="btn btn-blue" href="\1" target="_blank" rel="noopener">Otevřít tabulku ↗</a></p>', h)
    # obrázky: skutečná adresa, bez lazyload atributů
    def img(m):
        tag = m.group(0)
        src = re.search(r'data-orig-src="([^"]+)"', tag) or re.search(r'\ssrc="(http[^"]+)"', tag)
        alt = re.search(r'alt="([^"]*)"', tag)
        return f'<img src="{src.group(1)}" alt="{alt.group(1) if alt else ""}" loading="lazy" onerror="this.remove()">' if src else ''
    h = re.sub(r'(?is)<img[^>]*>', img, h)
    # odkazy: ponechat jen href
    h = re.sub(r'(?is)<a\s[^>]*href="([^"]+)"[^>]*>', lambda m: f'<a href="{m.group(1)}" target="_blank" rel="noopener">' if m.group(1).startswith('http') else '<a>', h)
    # ostatní tagy bez atributů
    h = re.sub(r'(?is)<(?!a\s|img\s|/)([a-z0-9]+)\s[^>]*>', r'<\1>', h)
    h = re.sub(r'(?is)</?(span|section|article|font)>', '', h)
    h = re.sub(r'(?is)<div>', '<p>', h); h = re.sub(r'(?is)</div>', '</p>', h)
    h = re.sub(r'(?is)<h1>', '<h2>', h); h = re.sub(r'(?is)</h1>', '</h2>', h)
    h = re.sub(r'(?is)<p>\s*(&nbsp;|\s)*</p>', '', h)
    h = re.sub(r'(?is)<table>', '<div class="tbl-scroll"><table class="art-tbl">', h); h = re.sub(r'(?is)</table>', '</table></div>', h)
    return h.strip()

def load(path):
    d = json.load(open(path, encoding='utf-8'))
    posts = []
    for x in d:
        title = html.unescape(x['title']['rendered'])
        cats = x.get('categories', [])
        tag = tag_for(title, cats)
        content = x['content']['rendered']
        ex = re.sub(r'\s+', ' ', strip_tags(x['excerpt']['rendered'])).replace('[…]', '').replace('[&hellip;]', '').strip()
        if len(ex) > 150: ex = ex[:ex.rfind(' ', 0, 147)] + '…'
        p = dict(slug=x['slug'], t=title, d=fmt_date(x['date']), iso=x['date'], tag=tag, ex=ex,
                 author=('' if '@' in (x.get('yoast_head_json') or {}).get('author', '') else (x.get('yoast_head_json') or {}).get('author', '')), link=x['link'], cats=cats)
        p['res_id'] = STRUCTURED.get(x['slug'])
        blocks = parse_results(content) if 4 in cats else []
        ncat = sum(1 for b in blocks if b[0] == 'cat' and len(b[2]) >= 2)
        if p['res_id']: p['kind'] = 'structured'
        elif ncat >= 3: p['kind'] = 'results'; p['blocks'] = blocks; p['ncat'] = ncat
        else: p['kind'] = 'prose'; p['html'] = clean_prose(content)
        if p['kind'] in ('structured', 'results'):
            p['ex'] = 'Kompletní výsledky soutěže' + (f' – {p["ncat"]} kategorií.' if p.get('ncat') else '.')
        elif p['tag'] == 'Výsledky' and re.match(r'^[A-ZÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ0-9 +]{12}', p['ex']):
            p['ex'] = 'Výsledky soutěže.'
        posts.append(p)
    posts.sort(key=lambda p: p['iso'], reverse=True)
    return posts
