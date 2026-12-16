# Vlastní stránka „Stránka nenalezena“ (404.html) – Netlify ji ukáže u každé neexistující adresy.
# <base href="/">: stránka se zobrazuje i na vnořených adresách (např. /neco/jineho/), odkazy a styly musí vést od kořene webu.
page('404.html', 'Stránka nenalezena', None,
     page_head('Tahle stránka neexistuje', 'Odkaz je možná starý nebo je v adrese překlep. Zkuste některou z hlavních stránek.', [(None, 'Stránka nenalezena')]) +
     wrap_section('<div class="nf-links">'
                  '<a class="btn btn-red" href="index.html">Úvodní stránka</a>'
                  '<a class="btn btn-blue" href="souteze.html">Soutěže</a>'
                  '<a class="btn btn-blue" href="vysledky.html">Výsledky</a>'
                  '<a class="btn btn-blue" href="novinky.html">Novinky</a>'
                  '<a class="btn btn-line" href="kluby.html">Kluby</a></div>'
                  '<style>.nf-links{display:flex;flex-wrap:wrap;gap:12px}</style>'),
     desc='Stránka nenalezena – Česká asociace armwrestlingu.')
_t = open(f'{OUT}/404.html', encoding='utf-8').read()
_t = _t.replace('<head>', '<head>\n<base href="/">', 1).replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"', 1)
open(f'{OUT}/404.html', 'w', encoding='utf-8').write(_t)
