# Názvy a popisky stránek pro vyhledávače (SEO) – ČAWA 22. 12. 2026 podle dat z Google Search Console
# (lidé hledají „armwrestling“, „armwrestling soutěže 2026“, „armwrestling praha“, „armwrestling kluby“).
# Spouští se z features.py; _seo(fn) vrací (titulek nebo None, popisek nebo None). Titulek je celý obsah <title>.
# Popisky výsledků a klubů se tvoří automaticky z results.json a CLUBS – nové soutěže/kluby je dostanou samy.
import datetime as _seo_dt

_SEO_CITY = {'awk-sokol-praha-liben': 'Praha', 'awk-dolni-bousov': 'Mladá Boleslav', 'awk-usti-nad-labem': 'Ústí nad Labem',
             'awk-hradec-kralove': 'Hradec Králové', 'sumavsky-medved': 'Šumava', 'awk-podivin': 'Podivín', 'awk-kostice': 'Kostice',
             'awk-frystak': 'Fryšták', 'armwrestling-novy-jicin': 'Nový Jičín', 'awk-zivotice-u-nj': 'Nový Jičín',
             'awk-cesky-tesin': 'Český Těšín', 'awk-jmk': 'Brno'}

def _seo_events():
    """Nadcházející soutěže z const EVENTS v šabloně: [(název, 'd. m.'), …]."""
    T = open('cawa-template.html', encoding='utf-8').read()
    today = _seo_dt.date.today().isoformat()
    out = []
    for n, p, d in re.findall(r'\{n:"([^"]+)",p:"([^"]+)",d:"([^"]+)"', T):
        if d[:10] >= today:
            y, m, dd = d[:10].split('-'); out.append((n, f'{int(dd)}. {int(m)}.', y))
    return out

def _seo_cities():
    seen = []
    for c in CLUBS:
        x = _SEO_CITY.get(c['slug'], c['place'])
        if x not in seen: seen.append(x)
    return seen

_SEO_EV = _seo_events()
_SEO_YEAR = _SEO_EV[0][2] if _SEO_EV else str(_seo_dt.date.today().year)
_SEO_PAGES = {
    'index.html': ('Armwrestling v ČR – Česká asociace armwrestlingu (ČAWA)',
                   f'Armwrestling v České republice: kalendář soutěží {_SEO_YEAR}, výsledky, profily závodníků a {len(CLUBS)} klubů po celé ČR. '
                   'Oficiální web České asociace armwrestlingu, člena WAF a EAF.'),
    'souteze.html': (f'Kalendář soutěží v armwrestlingu {_SEO_YEAR} – ČAWA',
                     f'Soutěže v armwrestlingu {_SEO_YEAR}: ' + ', '.join(f'{n} ({d})' for n, d, _ in _SEO_EV[:5]) +
                     '. Termíny, místa, kategorie a přihlášky.'),
    'kluby.html': ('Armwrestlingové kluby v ČR – kde trénovat | ČAWA',
                   f'{len(CLUBS)} armwrestlingových klubů po celé ČR: ' + ', '.join(_seo_cities()[:8]) +
                   ' a další. Mapa, trenéři a kontakty – najděte klub a začněte trénovat.'),
    'vysledky.html': ('Výsledky soutěží v armwrestlingu – ČAWA',
                      'Výsledky soutěží České asociace armwrestlingu: mistrovství ČR, Velká cena Podivína, Golemova ruka, Břeclavská páka a další. '
                      'Kategorie, pravá i levá ruka, profily závodníků.'),
    'novinky.html': (None, 'Novinky České asociace armwrestlingu: výsledky soutěží, reprezentace, antidoping, členství a pozvánky na závody.'),
    'clenstvi.html': ('Členství v ČAWA – jak se stát členem', 'Jak se stát členem České asociace armwrestlingu: přihláška, členský příspěvek, výhody členství. Najděte svůj nejbližší klub.'),
    'kontakty.html': (None, 'Kontakty na vedení České asociace armwrestlingu (ČAWA), e-mail info@armwrestling.cz a kontakty na kluby.'),
    'o-asociaci.html': (None, 'Česká asociace armwrestlingu (ČAWA): vedení, poslání a členství ve Světové (WAF) a Evropské (EAF) federaci armwrestlingu.'),
    'rozhodci.html': ('Rozhodčí armwrestlingu – ČAWA', 'Licencovaní rozhodčí armwrestlingu v ČR: hlavní rozhodčí a rozhodčí s licencí ČR, EAF a WAF.'),
    'treneri.html': ('Trenéři armwrestlingu – ČAWA', 'Trenéři armwrestlingu v klubech České asociace armwrestlingu a reprezentační trenéři.'),
    'ke-stazeni.html': (None, 'Dokumenty ke stažení: soutěžní řád, stanovy ČAWA, pravidla WAF, evidence členů klubu a informace pro pořadatele soutěží.'),
}

def _seo(fn, title='', desc=''):
    if fn in _SEO_PAGES: return _SEO_PAGES[fn]
    if fn.startswith('klub-'):
        c = next((c for c in CLUBS if f'klub-{c["slug"]}.html' == fn), None)
        if not c: return (None, None)
        city = _SEO_CITY.get(c['slug'], c['place'])
        t = f'{c["name"]} – armwrestling {city} | ČAWA'
        coach = f'Trenéři: {", ".join(c["coaches"])}. ' if c['coaches'] else ''
        return (t, f'{c["name"]} – armwrestlingový klub ({c["place"]}, {c["region"]}). {coach}Kontakt, kde trénovat a výsledky závodníků klubu.')
    if fn.startswith('vysledky-'):
        r = next((r for r in R if fn == f'vysledky-{r["id"]}.html'), None)
        if not r: return (None, None)
        k = len(r['cats']); n_ath = len({a[0] for c in r['cats'] for a in c['r']})
        when = f' ({r["d"]})' if r['d'] else ''
        kat = f'{k} kategorií, {n_ath} závodníků' if k else 'výsledky v PDF'
        return (f'Výsledky: {r["n"]} – armwrestling | ČAWA', f'Výsledky soutěže v armwrestlingu {r["n"]}{when}: {kat}. Pořadí v kategoriích, pravá i levá ruka, kluby a profily závodníků.')
    if fn.startswith('clanek-') and desc.startswith(('Kompletní výsledky', 'Na základě usnesení')):
        t0 = title.split(' – ')[0].strip()   # stejné popisky u více článků -> přidat název článku
        d = f'{t0}: ' + (desc.replace('Kompletní výsledky soutěže', 'kompletní výsledky soutěže v armwrestlingu') if desc.startswith('Kompletní') else desc)
        return (None, d if len(d) <= 200 else d[:197].rsplit(' ', 1)[0] + '…')
    return (None, None)
