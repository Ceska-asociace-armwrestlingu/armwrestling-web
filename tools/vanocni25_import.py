# Vánoční páka 2025 – výsledky z fotky protokolu (jen příjmení, bez klubů), poslala ČAWA 17. 12. 2026.
# Celá jména z ostatních výsledků; nejistá jména a jména bez křestního jména zůstávají jen příjmením
# (bez profilu, klub '—'). Dělená místa (7.–8. …) rozepsaná postupně podle pořadí v protokolu.
# Datum ani místo se neuvádí (přání ČAWA 17. 12. 2026); 'sd' = jen interní řazení (prosinec 2025), na webu se nezobrazuje.
# Jména potvrzená ČAWA 17. 12. 2026: Zsiga Ondřej, Kanalaš Tomáš, Škoda Jakub, Dancha Mikhaylo = těžší (100 kg, open),
# Dancha Sergeii = 80 kg, Diachuk Dmytro, Dittrich Josef. Ostatní bez křestního jména (bez profilu).
# Spuštění:  python3 tools/vanocni25_import.py && python3 build_site.py
import json, re, unicodedata
from collections import Counter

R = json.load(open('results.json', encoding='utf-8'))
R = [r for r in R if r['id'] != 'vanocni25']
CATS = [
 ('Muži', 'pravá', 'open – čtverná eliminace', 0,
  'Vaculovič Václav|Osmuk Ihor|Živný František|Dancha Mikhaylo|Michna Lukáš|Pultr Tomáš|Zsiga Ondřej|Korčík Kryštof|Diachuk Dmytro|Škoda Jakub|'
  'Kanalaš Tomáš|Lukačík Josef|Dittrich Josef|Čapek Milan|Toman Jan|Ivanišin|Satorie|Kuta Samuel|Huk Matyáš|Váchal Ondřej|Zeman|'
  'Martínek|Gramer Štěpán|Paul Jiří|Libiš|Vaculík Luboš|Havlíček František|Miesbauer|Lukačík Josef st.|Imlauf Vojtěch'),
 ('Ženy', 'pravá', 'open', 1, 'Zacpalová|Opatrná Kateřina'),
 ('Ženy', 'levá', 'open', 1, 'Poláková Ester|Zacpalová|Opatrná Kateřina'),
 ('Muži', 'levá', '80 kg', 0, 'Pultr Tomáš|Mantsevych|Martínek|Diachuk Dmytro|Culka Matěj|Titov Lev|Iakushev Evgenii|Zeman|'
  'Nguyen Quoc Cuong|Kanalaš Tomáš|Korčík Kryštof|Belas Marek|Dancha Sergeii'),
 ('Muži', 'levá', '100 kg', 0, 'Osmuk Ihor|Toman Jan|Michna Lukáš|Váchal Ondřej|Dancha Mikhaylo|Paul Jiří|Huk Matyáš|Vaculík Luboš|Libiš|Škoda Jakub'),
 ('Muži', 'levá', '+100 kg', 0, 'Vaculovič Václav|Lukačík Josef|Kuta Samuel|Živný František|Lukačík Josef st.|Havlíček František|Čapek Milan'),
]
fold = lambda s: ''.join(c for c in unicodedata.normalize('NFKD', s) if not unicodedata.combining(c)).lower()
club = {}
for r in R:
    for c in r['cats']:
        for n, cl in c['r']:
            if cl and not re.fullmatch(r'[A-Z]{3}', cl) and cl != '—': club.setdefault(fold(' '.join(n.split())), Counter())[cl] += 1
def cl(n):
    if len(n.split()) < 2: return '—'          # jen příjmení – klub neznámý, bez profilu
    c = club.get(fold(n)); return c.most_common(1)[0][0] if c else '—'
cats = [{'g': g, 'h': h, 'w': w, 'o': o, 'r': [[n, cl(n)] for n in names.split('|')]} for g, h, w, o, names in CATS]
cats.sort(key=lambda x: (x['o'], x['g'], x['h'] != 'levá'))
comp = {'id': 'vanocni25', 'n': 'Vánoční páka 2025', 'd': '', 'sd': '1. 12. 2025', 'u': 'vysledky-vanocni-paka-2025', 'cats': cats, 'teams': [], 'sup': [], 'pdf': []}
# zařadit podle data (results.json je od nejnovější)
def key(r):
    d = r.get('sd') or r['d']; x = [int(v) for v in re.findall(r'\d+', d)[:3]]
    return (x[2], x[1], x[0])
out = sorted(R + [comp], key=key, reverse=True)
json.dump(out, open('results.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
for c in cats: print(c['g'], c['h'], c['w'], ' | '.join(f'{n} [{k}]' for n, k in c['r']))
