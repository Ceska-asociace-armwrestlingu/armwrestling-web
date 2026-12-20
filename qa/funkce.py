# Klikací kontrola funkcí webu (výsledky, závodníci, novinky, Můj první závod, odpočet, mobilní menu, antidoping). Spuštění: python3 qa/funkce.py
from playwright.sync_api import sync_playwright
import os,json,re
P=[];site=lambda f:'file://'+os.path.abspath('site/'+f)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    pg=b.new_page(viewport={'width':1360,'height':900}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    # Výsledky: projít všechny soutěže a kategorie
    pg.goto(site('vysledky.html')); pg.wait_for_timeout(500)
    n=pg.locator('#resList li').count()
    for i in range(n):
        li=pg.locator('#resList li').nth(i)
        if li.locator('a[href$=".html"]').count(): continue
        li.click(); pg.wait_for_timeout(120)
        sel=pg.locator('#podium select')
        if sel.count():
            opts=sel.locator('option').count()
            for k in range(opts):
                sel.select_option(index=k); pg.wait_for_timeout(30)
                rows=pg.locator('#podium tbody tr').count()
                if rows==0: P.append(f'výsledky: prázdná kategorie {li.inner_text()[:30]} #{k}')
        else:
            txt=pg.locator('#podium').inner_text(timeout=3000)
            if len(txt)<20: P.append('výsledky: prázdný panel '+li.inner_text()[:30])
    print('výsledky: soutěží',n)
    # Závodníci: hledání + otevření profilů (vč. Golemova ruka)
    pg.goto(site('zavodnici.html')); pg.wait_for_timeout(400)
    for q in ['Dolák Václav','Michna','Tvauri','Toman','Kloucek','Klouček','Opatrná','Michalov']:
        pg.fill('#atQ',q); pg.wait_for_timeout(150)
        c=pg.locator('#atSug li').count()
        if c==0: P.append('závodníci: nic pro '+q); continue
        pg.locator('#atSug li').first.click(); pg.wait_for_timeout(200)
        t=pg.locator('#atProfile').inner_text()
        if 'Golemova ruka 2026' not in t and q in ('Michna','Toman','Dolák Václav','Michalov'): P.append('profil bez Golemu: '+q)
        if len(t)<50: P.append('prázdný profil '+q)
    # odkaz z top karet (hash) otevře profil
    pg.goto(site('zavodnici.html#'+'tvauri-nikoloz')); pg.wait_for_timeout(400)
    if pg.locator('#atProfile').is_hidden(): P.append('profil přes #odkaz se neotevřel')
    # Novinky: filtr roků a štítků
    pg.goto(site('novinky.html')); pg.wait_for_timeout(300)
    vis=lambda: pg.evaluate("[...document.querySelectorAll('.post, .news-card, article')].filter(e=>e.offsetParent).length")
    a=vis(); opts=pg.locator('#newsYear option').all_inner_texts()
    for o in opts[1:]:
        pg.select_option('#newsYear',label=o); pg.wait_for_timeout(80)
        if vis()==0: P.append('novinky: rok '+o+' prázdný')
    print('novinky: článků',a,'roky',opts)
    # Můj první závod
    pg.goto(site('prvni-zavod.html')); pg.wait_for_timeout(300)
    cats=lambda: pg.inner_text('#pzRes').upper()
    for y,w,must,never in [('2012','40',['U15'],['MUŽI\n']),('2009','70',['U18','MUŽI'],['U23','U15']),('2000','90',['MUŽI'],['JUNIO','NOVÁČCI']),('1980','100',['MASTERS'],['JUNIO'])]:
        pg.fill('#pzYr',y); pg.fill('#pzWt',w); pg.wait_for_timeout(80); c=cats()
        for s in must:
            if s not in c: P.append(f'první závod {y}: chybí {s} ({c!r})')
        for s in never:
            if s in c: P.append(f'první závod {y}: navíc {s} ({c!r})')
    pg.click('#pzNov'); pg.fill('#pzYr','2000'); pg.wait_for_timeout(80)
    pg.locator('#pzSx button[data-v=z]').click(); pg.fill('#pzYr','1980'); pg.wait_for_timeout(80)
    if 'ŽENY' not in cats(): P.append('první závod žena 1980: '+cats())
    # Vyhledávání na webu
    import subprocess as _sp, time as _tm   # fetch() indexu nejde přes file:// – krátce lokální server
    _srv=_sp.Popen(['python3','-m','http.server','8831','-d','site'],stdout=_sp.DEVNULL,stderr=_sp.DEVNULL); _tm.sleep(1)
    try:
        for term,must in [('podivin','Podivín'),('vaculovic','Vaculovič'),('soutezni rad','Soutěžní řád')]:
            pg.goto('http://localhost:8831/hledat.html?q='+term); pg.wait_for_timeout(500)
            if must not in pg.inner_text('#hlRes'): P.append(f'hledání {term}: chybí {must}')
    finally: _srv.terminate()
    # Úvod: odpočet, mobilní menu
    pg.goto(site('index.html')); pg.wait_for_timeout(500)
    if not re.search(r'\d',pg.locator('#nextEv').inner_text()): P.append('odpočet prázdný')
    m=b.new_page(viewport={'width':390,'height':844}); m.on('pageerror',lambda e:errs.append(str(e)))
    m.goto(site('index.html')); m.wait_for_timeout(300)
    m.locator('.menu-toggle').click(); m.wait_for_timeout(300)
    if not m.locator('nav>ul').is_visible(): P.append('mobilní menu se neotevřelo')
    # Antidoping: karta trestu
    pg.goto(site('antidoping.html')); pg.wait_for_timeout(1800)
    # zveřejněné tresty: aktivní trest je v tabulce, skončený zmizí (tabulka bez odpočtu – přání ČAWA 16. 12. 2026)
    if pg.locator('tr.ban').count()==0 and pg.locator('.ban-empty:not([hidden])').count()==0: P.append('antidoping: tabulka trestů')
    # Kluby mapa
    pg.goto(site('kluby.html')); pg.wait_for_timeout(300)
    print('kluby: bodů na mapě', pg.locator('svg circle, svg .pin, .map-pin').count())
    b.close()
print('JS chyby:',errs or 'žádné'); print('INTERAKTIVNÍ KONTROLY:',P or 'OK')
