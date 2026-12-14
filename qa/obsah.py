# Kontrola obsahu: duplicitní id, chybějící obrázky, zapomenuté zástupné texty, staré odkazy, sitemap,
# výsledky (každé jméno z results.json je na stránce soutěže), cíle přesměrování. Musí vypsat „problémů 0“.
import json, re, os, glob, html
from collections import Counter
S = 'site'; pages = {os.path.basename(p): open(p, encoding='utf-8').read() for p in glob.glob(S + '/*.html')}
bad = []
for fn, h in pages.items():
    d = [i for i, c in Counter(re.findall(r'\sid="([^"]+)"', h)).items() if c > 1]
    if d: bad.append(('duplicitní id', fn, d[:3]))
    for tag in re.findall(r'<img[^>]*>', h):
        m = re.search(r'src="([^"]+)"', tag)
        if m and not m.group(1).startswith(('http', 'data:')) and not os.path.exists(S + '/' + m.group(1).split('?')[0]): bad.append(('obrázek', fn, m.group(1)))
    for pat in ['lorem', 'TODO', '[DOPLN', 'undefined', 'NaN', '{{', 'dulawa@gmail', 'armwrestling.cz/wp-content/uploads']:
        if pat in h: bad.append(('text', fn, pat))
sm = re.findall(r'<loc>https://www.armwrestling.cz/([^<]*)</loc>', open(S + '/sitemap.xml').read())
bad += [('sitemap', u) for u in sm if u and not os.path.exists(S + '/' + u)]
for r in json.load(open('results.json', encoding='utf-8')):
    h = html.unescape(pages.get(f'vysledky-{r["id"]}.html', ''))
    miss = [p[0] for c in r['cats'] for p in c['r'] if p[0].strip() and p[0] not in h]
    if miss: bad.append(('výsledky', r['id'], miss[:3]))
for l in open(S + '/_redirects').read().splitlines()[1:]:
    if l.strip() and not os.path.exists(S + '/' + l.split()[1].lstrip('/')): bad.append(('přesměrování', l))
print('KONTROLA OBSAHU:', len(pages), 'stránek, problémů', len(bad)); [print(' ', b) for b in bad[:30]]
