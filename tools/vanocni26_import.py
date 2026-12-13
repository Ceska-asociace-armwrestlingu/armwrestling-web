# Vánoční páka 12. 12. 2026 (Kněžice) – výsledky z protokolu bez křestních jmen a klubů.
# Jména doplněná podle ostatních výsledků a potvrzená ČAWA 13. 12. 2026; kde křestní jméno chybí, zůstává jen příjmení
# (takový závodník nedostane profil). Klub = nejčastější klub z ostatních soutěží, jinak '—' (klub neznámý).
# Dělená místa (5.–6.) jsou rozepsaná postupně podle pořadí v protokolu (přání ČAWA).
import json, re, unicodedata
from collections import Counter
R = json.load(open('results.json', encoding='utf-8'))
R = [r for r in R if r['id'] != 'vanocni26']
NAME = {
 'Nováková':'Nováková Natálie','Buršíková':'Buršíková Klára','Rehnová':'Rehnová Nicol','Sedláčková':'Sedláčková',
 'Martínek':'Martínek Robin','Pultr':'Pultr Tomáš','Dolák':'Dolák Václav','Hudák':'Hudák Tomáš','Dancha':'Dancha Mikhailo',
 'Titov':'Titov Lev','Hrynchak':'Hrynchak','Hannych':'Hannych','Kellych':'Kellykh','Kellykh':'Kellykh','Zygmunt':'Zygmunt','Birner':'Birner',
 'Lukačík':'Lukačík Josef st.','Michna':'Michna Lukáš','Toman':'Toman Jan','Toman Honza':'Toman Jan','Kliský':'Kliský Martin','Kozák':'Kozák Jakub',
 'Shatanov':'Shatanov','Nechanický':'Nechanický','Pospíšil':'Pospíšil Albert','Zikmund':'Zikmund Miroslav','Strachvic':'Strachvic Albert',
 'Růžek':'Růžek Vojtěch','Vaculovič':'Vaculovič Václav','Osmuk':'Osmuk Ihor','Paul':'Paul Jiří','Pelekh Yurii':'Pelekh Yurii',
 'Pelekh Naharii':'Pelekh Nazarii','Pelekh Nazarii':'Pelekh Nazarii','Havlíček':'Havlíček František','Kuta':'Kuta Samuel',
 'Tesař':'Tesař','Zahálka':'Zahálka','Imlauf':'Imlauf Vojtěch','Kubánek':'Kubánek',
}
CATS = [
 ('Ženy','levá','open',1,'Nováková Buršíková Rehnová'),
 ('Ženy','pravá','open',1,'Nováková Sedláčková Rehnová Buršíková'),
 ('Muži','levá','80 kg',0,'Martínek Pultr Dolák Hudák Dancha Titov Hrynchak Hannych Kellych Zygmunt Birner'),
 ('Muži','levá','100 kg',0,'Dancha Lukačík Michna Toman Kliský Kozák Shatanov Nechanický Pospíšil Zikmund Strachvic Růžek'),
 ('Muži','levá','+100 kg',0,'Vaculovič Osmuk Paul Pelekh_Yurii Havlíček Kuta Pelekh_Naharii Tesař Zahálka'),
 ('Muži','pravá','80 kg',0,'Pultr Hudák Martínek Dancha Titov Dolák Hannych Kellykh Birner Zygmunt'),
 ('Muži','pravá','100 kg',0,'Kozák Dancha Toman Michna Pospíšil Strachvic Shatanov Kliský Nechanický Zikmund Růžek'),
 ('Muži','pravá','+100 kg',0,'Vaculovič Osmuk Paul Imlauf Pelekh_Yurii Kuta Kubánek Pelekh_Nazarii Lukačík'),
 ('Muži','pravá','open – čtverná eliminace',0,'Vaculovič Osmuk Kozák Dancha Toman_Honza Paul Pultr Hudák Martínek'),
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
cats = [{'g': g, 'h': h, 'w': w, 'o': o, 'r': [[NAME[x.replace('_', ' ')], cl(NAME[x.replace('_', ' ')])] for x in names.split()]} for g, h, w, o, names in CATS]
cats.sort(key=lambda x: (x['o'], x['g'], x['h'] != 'levá'))
comp = {'id': 'vanocni26', 'n': 'Vánoční páka 2026', 'd': '12. 12. 2026', 'u': 'vysledky-vanocni-paka-2026', 'cats': cats, 'teams': [], 'sup': [], 'pdf': []}
json.dump([comp] + R, open('results.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
for c in cats: print(c['g'], c['h'], c['w'], ' | '.join(f'{n} [{k}]' for n, k in c['r']))
