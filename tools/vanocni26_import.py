# Vánoční páka 12. 12. 2026 (Kněžice) – výsledky z protokolu bez klubů.
# Celá jména z protokolu ČAWA (13. 12. 2026). Klub = nejčastější klub z ostatních soutěží, jinak '—' (klub neznámý).
# Dělená místa (5.–6.) jsou rozepsaná postupně podle pořadí v protokolu (přání ČAWA).
import json, re, unicodedata
from collections import Counter
R = json.load(open('results.json', encoding='utf-8'))
R = [r for r in R if r['id'] != 'vanocni26']
# celá jména podle protokolu s křestními jmény (13. 12. 2026); překlepy sjednocené s ostatními výsledky:
# Lukačík Josef (100 kg) a Lukačík Josef st. (masters, +100 kg) jsou dva lidé – potvrzeno ČAWA 13. 12. 2026.
# „Natáie“ -> Natálie, „Osmuk Igor“ -> Osmuk Ihor, „Kellych“ -> Kellykh. Dancha Sergeii (80 kg) a Dancha Mikhaylo (100 kg, open) jsou dva lidé.
CATS = [
 ('Ženy','levá','open',1,'Nováková Natálie|Buršíková Klára|Rehnová Nicol'),
 ('Ženy','pravá','open',1,'Nováková Natálie|Sedláčková Veronika|Rehnová Nicol|Buršíková Klára'),
 ('Muži','levá','80 kg',0,'Martínek Robin|Pultr Tomáš|Dolák Václav|Hudák Tomáš|Dancha Sergeii|Titov Lev|Hrynchak Siarhei|Hannych Arsenii|Kellykh Kyryll|Zygmunt Mykola|Birner Adam'),
 ('Muži','levá','100 kg',0,'Dancha Mikhaylo|Lukačík Josef|Michna Lukáš|Toman Jan|Kliský Martin|Kozák Jakub|Shatanov Arlan|Nechanický Vojtěch|Pospíšil Albert|Zikmund Miroslav|Strachvic Albert|Růžek Vojtěch'),
 ('Muži','levá','+100 kg',0,'Vaculovič Václav|Osmuk Ihor|Paul Jiří|Pelekh Yurii|Havlíček František|Kuta Samuel|Pelekh Nazarii|Tesař Jan|Zahálka Tomáš'),
 ('Muži','pravá','80 kg',0,'Pultr Tomáš|Hudák Tomáš|Martínek Robin|Dancha Sergeii|Titov Lev|Dolák Václav|Hannych Arsenii|Kellykh Kyryll|Birner Adam|Zygmunt Mykola'),
 ('Muži','pravá','100 kg',0,'Kozák Jakub|Dancha Mikhaylo|Toman Jan|Michna Lukáš|Pospíšil Albert|Strachvic Albert|Shatanov Arlan|Kliský Martin|Nechanický Vojtěch|Zikmund Miroslav|Růžek Vojtěch'),
 ('Muži','pravá','+100 kg',0,'Vaculovič Václav|Osmuk Ihor|Paul Jiří|Imlauf Vojtěch|Pelekh Yurii|Kuta Samuel|Kubánek Jan|Pelekh Nazarii|Lukačík Josef st.'),
 ('Muži','pravá','open – čtverná eliminace',0,'Vaculovič Václav|Osmuk Ihor|Kozák Jakub|Dancha Mikhaylo|Toman Jan|Paul Jiří|Pultr Tomáš|Hudák Tomáš|Martínek Robin'),
]
fold = lambda s: ''.join(c for c in unicodedata.normalize('NFKD', s) if not unicodedata.combining(c)).lower()
club = {}
for r in R:
    for c in r['cats']:
        for n, cl in c['r']:
            if cl and not re.fullmatch(r'[A-Z]{3}', cl): club.setdefault(fold(' '.join(n.split())), Counter())[cl] += 1
COUNTRY = {'Kozák Jakub': 'SVK'}   # jinde startuje jen za Slovensko
def cl(n):
    if n in COUNTRY: return COUNTRY[n]
    c = club.get(fold(n)); return c.most_common(1)[0][0] if c else '—'
cats = [{'g': g, 'h': h, 'w': w, 'o': o, 'r': [[n, cl(n)] for n in names.split('|')]} for g, h, w, o, names in CATS]
cats.sort(key=lambda x: (x['o'], x['g'], x['h'] != 'levá'))
comp = {'id': 'vanocni26', 'n': 'Vánoční páka 2026', 'd': '12. 12. 2026', 'u': 'vysledky-vanocni-paka-2026', 'cats': cats, 'teams': [], 'sup': [], 'pdf': []}
json.dump([comp] + R, open('results.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
for c in cats: print(c['g'], c['h'], c['w'], ' | '.join(f'{n} [{k}]' for n, k in c['r']))
