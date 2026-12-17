# Dobrá Voda Cup 2026 (11. 7. 2026, Dobrá Voda, SK) – výsledky z PDF scorekeepingu, poslala ČAWA 17. 12. 2026.
# PDF: data/dv26/dobra-voda-cup-2026.pdf (48 kategorií) a data/dv26/dobra-voda-cup-2026-open.pdf (open kategorie).
# Čeští závodníci (CZE) dostanou klub z ostatních soutěží, jinak 'CZE'. Zahraniční = kód země (bez profilu).
# Spuštění:  python3 tools/dobravoda26_import.py && python3 build_site.py
import json, re, subprocess, unicodedata
from collections import Counter

PDF, PDF_OPEN = 'data/dv26/dobra-voda-cup-2026.pdf', 'data/dv26/dobra-voda-cup-2026-open.pdf'
GROUP = {'NOVICE MEN': ('Nováčci', 4), 'JUNIOR18 MEN': ('Junioři U18', 2), 'JUNIOR21 MEN': ('Junioři U21', 2),
         'SENIOR MEN': ('Muži', 0), 'MASTER MEN': ('Masters', 3), 'JUNIOR18 WOMEN': ('Juniorky U18', 2),
         'JUNIOR21 WOMEN': ('Juniorky U21', 2), 'SENIOR WOMEN': ('Ženy', 1)}
CC = {'IT': 'ITA', 'DE': 'GER', 'UK': 'GBR', 'PL': 'POL', 'BGR': 'BUL'}
# sjednocení s tvary jmen v ostatních výsledcích
FIX = {'Roll Vladimir': 'Roll Vladimír', 'Rapana Petr': 'Rapana Petro', 'Mester- Bikinár Martin': 'Mester Martin',
       'Klouček Štepan': 'Klouček Štěpán', 'Teliyatnik Olexander': 'Teliyatnik Oleksandr',
       'Hlúbik Junior Samuel': 'Hlúbik Samuel ml.', 'Fokas - Greek Yeti Dmitris': 'Fokas Dmitris'}
FIX_CAT = {('Masters', 'Lukačík Josef'): 'Lukačík Josef st.'}   # masters +100 kg = Josef st.

fold = lambda s: ''.join(c for c in unicodedata.normalize('NFKD', s) if not unicodedata.combining(c)).lower()
def title(s):
    cap = lambda w: '-'.join(p[:1].upper() + p[1:].lower() for p in w.split('-'))
    return ' '.join(cap(w) for w in s.split())
def name(raw):
    sur, _, first = raw.partition(',')
    n = f'{title(sur.strip())} {title(first.strip())}'.strip()
    return FIX.get(n, n)

R = json.load(open('results.json', encoding='utf-8'))
R = [r for r in R if r['id'] != 'dobravoda26']
club = {}
for r in R:
    for c in r['cats']:
        for n, cl in c['r']:
            if cl and not re.fullmatch(r'[A-Z]{3}', cl) and cl != '—': club.setdefault(fold(n), Counter())[cl] += 1
def cl(n, cc):
    cc = CC.get(cc, cc)
    if cc != 'CZE': return cc
    c = club.get(fold(n)); return c.most_common(1)[0][0] if c else 'CZE'

cats = []
txt = subprocess.run(['pdftotext', '-layout', PDF, '-'], capture_output=True, text=True).stdout
for page in txt.split('\f'):
    m = re.search(r'^(NOVICE|JUNIOR18|JUNIOR21|SENIOR|MASTER) (MEN|WOMEN) (LEFT|RIGHT) (\+?\d+) KG', page, re.M)
    if not m: continue
    g, o = GROUP[f'{m.group(1)} {m.group(2)}']
    rows = []
    for ln in page.splitlines():
        mm = re.match(r'\s*\d+\s+\d{4}\s+(.+?)\s{2,}([A-Z]{2,3})\s+\d+\s*$', ln)
        if mm:
            n = name(mm.group(1)); n = FIX_CAT.get((g, n), n)
            rows.append([n, cl(n, mm.group(2))])
    cats.append({'g': g, 'h': 'levá' if m.group(3) == 'LEFT' else 'pravá', 'w': m.group(4) + ' kg', 'o': o, 'r': rows})
# open kategorie (protokol bez zemí – doplněno podle hlavní soutěže)
OPEN_CC = {'Teliyatnik Oleksandr': 'UKR', 'Kaučík Samuel': 'SVK', 'Roman Edo': 'SVK', 'Vaculovič Václav': 'CZE',
           'Gregorička Ivan': 'SVK', 'Fokas Dmitris': 'GRE', 'Hatzilouka Andreas': 'CYP', 'Lampreht Matej': 'SLO'}
OPEN_FIX = {'Teliyatnik Oleksandr': 'Teliyatnik Oleksandr', 'Eduart Roman': 'Roman Edo', 'Foukas Dimitri': 'Fokas Dmitris',
            'Hadjiloukas Andreas': 'Hatzilouka Andreas'}
txt = subprocess.run(['pdftotext', '-layout', PDF_OPEN, '-'], capture_output=True, text=True).stdout
rows = []
for ln in txt.splitlines():
    mm = re.match(r'\s*\d+\s+\d{4}\s+(.+?)\s{2,}JJJ\s+\d+\s*$', ln)
    if mm:
        n = name(mm.group(1)); n = OPEN_FIX.get(n, n)
        rows.append([n, cl(n, OPEN_CC.get(n, '—')) if n in OPEN_CC else '—'])
cats.append({'g': 'Muži', 'h': 'pravá', 'w': 'open (Open Dobrá Voda)', 'o': 0, 'r': rows})
cats.sort(key=lambda x: (x['o'], x['g'], x['h'] != 'levá'))
comp = {'id': 'dobravoda26', 'n': 'Dobrá Voda Cup 2026', 'd': '11. 7. 2026', 'u': 'vysledky-dobra-voda-cup-2026',
        'cats': cats, 'teams': [], 'sup': [], 'pdf': []}
def key(r):
    d = r.get('sd') or r['d']; x = [int(v) for v in re.findall(r'\d+', d)[:3]]
    return (x[2], x[1], x[0]) if len(x) == 3 else (x[0], 12, 31)
out = sorted(R + [comp], key=key, reverse=True)
json.dump(out, open('results.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(cats), 'kategorií')
for c in cats: print(c['g'], c['h'], c['w'], ' | '.join(f'{n} [{k}]' for n, k in c['r']))
