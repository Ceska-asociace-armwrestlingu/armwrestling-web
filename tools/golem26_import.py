"""Import výsledků Golemova ruka 2026 z PDF (dokumenty/Golem-2026-poradi-*.pdf) do results.json.
Spuštění: python3 tools/golem26_import.py  (potřebuje pdftotext). Jednorázový skript, ponechán pro kontrolu.
Jména z PDF (VELKÁ, bez diakritiky) se párují na jména z ostatních výsledků; neznámá se převedou na „Jméno Příjmení“."""
import json, re, subprocess, unicodedata, collections, sys

COUNTRY = {'Slovakia': 'SVK', 'Austria': 'AUT', 'Ukraine': 'UKR', 'Hungary': 'HUN', 'Czechia': 'CZE', 'Moldova': 'MDA',
           'Poland': 'POL', 'Germany': 'GER', 'Latvia': 'LAT', 'Slovenia': 'SLO', 'Croatia': 'CRO', 'Georgia': 'GEO',
           'Romania': 'ROU', 'United States': 'USA'}
GROUP = [(r'Juniors U15', 'Junioři U15'), (r'Junior Girls', 'Juniorky U18'), (r'Junior Boys', 'Junioři U18'),
         (r'Youth Women', 'Juniorky U23'), (r'Youth Men', 'Junioři U23'), (r'Master', 'Masters'),
         (r'Senior Women', 'Ženy'), (r'Senior', 'Muži')]
# překlepy v PDF -> správné jméno (ověřeno proti ostatním výsledkům)
FIX = {'LIKAS MICHNA': 'Michna Lukáš', 'DAMIN ZSIBRITA': 'Zsibrita Damián', 'JOSEF LUKACIK': 'Lukačík Josef st.',
       'KANALAS TOMAS': 'Kanalaš Tomáš', 'MARTIN SLABY': 'Slabý Martin', 'MATEJ KRARKY': 'Krátký Matěj',
       'QUOC NGUYEN': 'Nguyen Quoc Cuong', 'ROBIN JENECEK': 'Janeček Robin', 'SIMON POLAK': 'Polák Šimon',
       'TIEN PHAM': 'Pham Tien Phúc',
       # jen v tomto PDF – doplněna diakritika a pořadí Příjmení Jméno (odhad, ověřit u ČAWA)
       'GRAMER STEPAN': 'Gramer Štěpán', 'JAN MICHALOV': 'Michalov Ján', 'JONATHAN NEUMANN': 'Neumann Jonathan',
       'LUKAS DORAZIL': 'Dorazil Lukáš', 'MARKETA TIELOVA': 'Tielová Markéta', 'OLEKSANDR NABOICHNKO': 'Naboichenko Oleksandr',
       'PAVEL DRABEK': 'Drábek Pavel'}

def fold(s): return ''.join(c for c in unicodedata.normalize('NFKD', s) if not unicodedata.combining(c)).lower()
def key(n): return ' '.join(sorted(fold(n).replace('-', ' ').split()))

R = json.load(open('results.json', encoding='utf-8'))
known = collections.defaultdict(collections.Counter)
for r in R:
    if r['id'] == 'golem26': continue
    for c in r['cats']:
        for p in c['r']: known[key(p[0])][re.sub(r'\s+', ' ', p[0]).strip()] += 1
# aliasy z features.py (sloučená jména)
ALIAS = eval(re.search(r'ALIAS = (\{.*?\})\n', open('features.py', encoding='utf-8').read(), re.S).group(1))
for bad, good in ALIAS.items(): known[key(bad)][good] += 100

hdr = re.compile(r'^(' + '|'.join(g for g, _ in GROUP) + r')\s+(\d+\+?)\s*(?:Kg)?\s+(Left|Right)\s*$')
row = re.compile(r'^\s*(\d+)\s+(.+?)\s+-\s+([A-Za-z ]+?)\s*$')
cats, unmatched_cz = [], set()
for fn in ('dokumenty/Golem-2026-poradi-leva.pdf', 'dokumenty/Golem-2026-poradi-prava.pdf'):
    txt = subprocess.run(['pdftotext', '-layout', fn, '-'], capture_output=True, text=True).stdout
    cur = None
    for line in txt.splitlines():
        line = line.rstrip()
        if not line.strip() or 'GOLEM' in line or line.strip() == 'Standings': continue
        m = hdr.match(line.strip())
        if m:
            g = dict(GROUP)[m.group(1)]
            w = m.group(2); w = ('+' + w[:-1] if w.endswith('+') else w) + ' kg'
            cur = dict(g=g, h='levá' if m.group(3) == 'Left' else 'pravá', w=w, o=0, r=[]); cats.append(cur); continue
        m = row.match(line)
        if not m or cur is None: sys.exit('Neznámý řádek: ' + line)
        pos, raw, ctry = int(m.group(1)), m.group(2).strip(), m.group(3).strip()
        if pos != len(cur['r']) + 1: sys.exit(f'Pořadí nesedí: {cur["g"]} {cur["w"]} {line}')
        code = COUNTRY[ctry]
        if raw in FIX: name = FIX[raw]
        elif known.get(key(raw)): name = known[key(raw)].most_common(1)[0][0]
        else:
            name = ' '.join(w.capitalize() for w in raw.split())
            if code == 'CZE': unmatched_cz.add(name)
        cur['r'].append([name, code])
g = next(r for r in R if r['id'] == 'golem26')
g['cats'] = cats
json.dump(R, open('results.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(cats), 'kategorií,', sum(len(c['r']) for c in cats), 'umístění')
print('Čeští závodníci bez shody se jménem z jiných soutěží:', sorted(unmatched_cz))
