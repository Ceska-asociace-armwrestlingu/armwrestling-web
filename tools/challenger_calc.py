# Výpočet ČAWA Challenger Series z results.json podle pravidel v CLAUDE.md. Zatím jen kontrola proti xlsx.
import json, re, sys, unicodedata, openpyxl
from collections import defaultdict, Counter
R = {r['id']: r for r in json.load(open('results.json', encoding='utf-8'))}
COMPS = ['podivin26', 'golem26', 'mcr26', 'brec26', 'malin', 'evls']   # malin = Šumperk; chybí Dobrá Voda Cup
PTS = {1: 10, 2: 7, 3: 5, 4: 3, 5: 2, 6: 1}
def series(g):
    if g.startswith('Nováč'): return None
    if g == 'Muži': return 'Senioři'
    if g == 'Ženy': return 'Seniorky'
    if g == 'Masters': return 'Masters'
    if g.startswith('Juniorky'): return 'Juniorky'
    if g in ('Junioři U15', 'Junioři U12'): return 'Junioři U15'
    if g == 'Junioři U18': return 'Junioři U18'
    if g in ('Junioři U21', 'Junioři U23'): return 'Junioři U23'
    return None
fold = lambda s: ''.join(c for c in unicodedata.normalize('NFKD', ' '.join(s.split())) if not unicodedata.combining(c)).lower()
pts = defaultdict(lambda: defaultdict(int)); det = defaultdict(list)
for cid in COMPS:
    r = R[cid]; seen = set()
    for c in r['cats']:
        s = series(c['g'])
        if not s: continue
        for i, (n, cl) in enumerate(c['r']):
            k = fold(n)
            if (k, s) not in seen: seen.add((k, s)); pts[s][k] += 5
            pts[s][k] += PTS.get(i + 1, 0); det[(s, k)].append(f'{cid}:{c["h"][0]}{i+1}')
def standings(table, medals):
    '''Pořadí série: stejné body = stejné místo (1, 2, 2, 4 …). Jen u 1.–3. místa rozhodují medaile ze soutěží
    (víc 1., pak 2., pak 3. míst); při úplné shodě i tam sdílejí.'''
    full = lambda k: (table[k], *medals.get(k, (0, 0, 0)))
    order = sorted(table, key=full, reverse=True); out = []
    for i, k in enumerate(order):
        if out:
            pr, pk, _ = out[-1]
            same = full(k) == full(pk) if pr <= 3 else table[k] == table[pk]
            if same: out.append((pr, k, table[k])); continue
        out.append((i + 1, k, table[k]))
    return out
wb = openpyxl.load_workbook('data/Cawa_Challenger_Series.xlsx', data_only=True)
ok = bad = 0
for ws in wb.worksheets:
    if ws.title == 'Kluby': continue
    for row in list(ws.iter_rows(values_only=True))[1:]:
        if not row[1] or not str(row[1]).strip() or row[3] is None: continue
        first_last = ' '.join(str(row[1]).split()); p = first_last.split(); k = fold(' '.join(p[1:] + p[:1]))
        got = pts[ws.title].get(k)
        if got is None:  # zkusit pořadí jak je
            got = pts[ws.title].get(fold(first_last))
        if got == row[3]: ok += 1
        else: bad += 1; print(f'{ws.title:12} {first_last:28} xlsx {row[3]:>3}  výpočet {got}  rozdíl {row[3]-(got or 0):>3}  {det.get((ws.title,k),"")}')
print('sedí', ok, 'nesedí', bad)
