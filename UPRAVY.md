# Seznam úprav ke zveřejnění

Drobné úpravy se sbírají sem a zveřejňují se **najednou** (každé zveřejnění na Netlify stojí 15 kreditů).
Po zveřejnění úpravu přesunout do části „Hotovo“ s datem.

## Čeká na zveřejnění
_(nic)_

## Zveřejněno 25. 12. 2026
- [x] **HSTS na 1 rok** (`max-age=31536000`, bez includeSubDomains) – týden po přepnutí domény bez potíží, na pokyn ČAWA; všech pět kontrol bez chyb.

## Zveřejněno 22. 12. 2026
- [x] **SEO (22. 12. 2026):** nové názvy a popisky stránek pro Google (`seo.py`): úvod, Soutěže, Kluby, Výsledky, Členství, Rozhodčí, Trenéři, Kontakty, O asociaci, Ke stažení, Novinky; všech 12 klubů (název + město); všech 12 výsledků (datum, počet kategorií a závodníků); 4 články se stejnými popisky. Žádný duplicitní popisek. Kontroly OK.
- [x] **MČR 2027 (22. 12. 2026):** nový plakát (30. ročník, 2.–3. 4. 2027, Kino Dlabačov; `posters/mcr.jpg`) a karta MČR v kalendáři (Soutěže + úvod, „Do kalendáře“, plakát v odpočtu na úvodu, obrázek pro Google). Datum na kartě zůstává 3. 4. (rozmezí 2.–3. 4. jen na plakátu, přání ČAWA). Kategorie, program a startovné doplnit po zveřejnění propozic. Na úvodu se plakáty v kartách ukazují celé (poměr A místo 3:4). – zveřejněno 22. 12. 2026 na pokyn „zveřejni“, všech pět kontrol bez chyb.
- [x] **Novinky seřazené podle data** (od nejnovější; dřív byla Silná ruka škol z 10. 12. nad Reprezentačními podmínkami z 20. 12.) – zveřejněno s denní kontrolou 22. 12. 2026 (přání ČAWA); kalendář, odpočet i tresty aktuální, všech pět kontrol bez chyb.

## Zveřejněno 21. 12. 2026
- [x] **Rozhodčí:** Ester Poláková má licenci ČR Junior (ne Senior) – oprava chybného údaje (přání ČAWA, zveřejněno při denní kontrole).

## Zveřejněno 20. 12. 2026
- [x] **Reprezentační podmínky 2026/27:** tým B = umístění do 5. místa z předchozí sezóny (oprava, zveřejněno hned).
- [x] **Vyhledávání na celém webu** (`hledat.html`, lupa v hlavičce vedle Facebooku): stránky, články, výsledky, kluby, závodníci a dokumenty ke stažení; hlavička v kompaktním rozložení až do 1440 px, aby se lupa vešla.
- [x] **Novinka „Reprezentační podmínky pro sezónu 2026/27“** (20. 12. 2026): podmínky pro juniory, seniory, masters a masters nad 60 let, členství v ČAWA a klubu do 31. 1. 2027, výjimka pro medailisty ME a MS 2026, týmy A/B/C, trenéři.
- [x] **Kalendář:** odebrán proběhlý Seminář armwrestlingu pro ženy (19. 12. 2026) – karta akce, odpočet na úvodu (teď míří na Podivín 16. 1. 2027) i data pro kalendář a Google (denní kontrola 20. 12. 2026).
- [x] **Golemova ruka 2027 – karta akce:** doplněn řádek Kategorie podle plakátu (pro „Kde budu startovat?“ po Podivínu); z Prize money odstraněno „kategorie viz plakát“. Při zaškrtnutém nováčkovi na soutěži bez Nováčků se ukáže poznámka.
- [x] **Můj první závod – „Kde budu startovat?“:** podle roku narození, váhy a zaškrtnutí „Závodím méně než rok“ ukáže všechny kategorie nejbližší soutěže i se správnou váhovou kategorií (kategorie se berou z řádku „Kategorie“ na kartě akce). U Podivína ověřeno proti plakátu.

## Zveřejněno 19. 12. 2026
- [x] **Skrytá stránka Typografie:** ukázky písma na 360 px už nepřetékají šířku (o 2 px, hlásila `qa/gfx.py`) – `.tg-fam` ve `features.py` (denní kontrola 19. 12. 2026).

## Zveřejněno 17. 12. 2026
- [x] **Výsledkové tabulky:** u klubu se zobrazoval rozbitý okraj řádku (na stránky výsledků prosakoval styl karty klubu) – opraveno na všech stránkách výsledků.
- [x] **Novinky:** zmenšená mezera nad odběrem novinek; trenér Josef Lukačík – „Šumavský Medvěd“ velkým M; z dat pro Google a kalendáře odstraněna už proběhlá Vánoční páka 2026.
- [x] **Nová kontrola `qa/rozlozeni.py`:** všech 82 stránek na 5 šířkách (mezery, oříznutí, přesahy).
- [x] **Výsledky Dobrá Voda Cup 2026** (11. 7. 2026, 49 kategorií z PDF, `tools/dobravoda26_import.py`). Zahraniční závodníci bez profilu; 11 lidí, kteří dřív měli profil a tady startovali za jiný stát (např. Tulyk Stanislav, Mazurik Leonid), profil ztratili podle pravidla.
- [x] **Výsledky Vánoční páky 2025** z fotky protokolu, bez data a místa (přání ČAWA), `tools/vanocni25_import.py`. Jména bez křestního jména bez profilu.
- [x] **Článek Challenger Series 2026:** opravený nadpis („Challenger“, + „– průběžné výsledky“, aby se nepletl se stránkou Pořadí).
- [x] **Místa konání:** MČR 2027 – Kino Dlabačov, Bělohorská 24, Praha 6; Visegrad GP – Bük, Maďarsko (kalendář, odpočet, .ics).
- [x] **Soutěže:** zmenšená mezera nad pruhem „Jdete na závod poprvé?“.
- [x] **Článek Challenger Series 2026:** odstraněn odkaz na tabulku Google; místo něj krátký text a tlačítko Pořadí 2026.
- [x] **AWK JMK:** e-mail michalovjan@gmail.com (seznam klubů, stránka klubu).
- [x] **Antidoping – kontakt:** Martin Minarovič, reprezentační trenér, mminarovic2@gmail.com (místo Jaroslava Sládka).

## Zveřejněno 16. 12. 2026
- [x] **Mobilní menu:** po rozkliknutí jde posunout až na poslední položku (výška podle viditelné části obrazovky v Safari, `100dvh`).
- [x] **Rozhodčí:** odebrán Václav Pech (není rozhodčí, převzato ze starého webu); počet rozhodčích se přepočítal sám.
- [x] **Armwrestling Nový Jičín:** e-mail jeremy6666@email.cz místo belunek@armwrestling.cz (karta klubu, stránka klubu, mapa).
- [x] **Nejbližší akce na úvodu:** štítek „Challenger“ u dalších akcí vždy na vlastním řádku pod místem (dřív se jednou zalomil, jednou ne); odpočet s českými tvary (1 den / 2 dny / 5 dní, hodina/hodiny/hodin, minuta/minuty/minut).
- [x] **Antidoping podle doporučení Českého Antidopingu (12/2026):** úvod o Českém Antidopingu, kontakt Jaroslav Sládek (viceprezident, jaroslavsladek@seznam.cz), oddíl „Antidoping v našem sportu“ (Český Antidoping, WAF, EAF), název „Český Antidoping“ místo „Antidopingový výbor ČR“; Antidoping v hlavním menu místo Závodníků (Závodníci přesunuti pod „O asociaci“).

## Před vypnutím starého hostingu (soubory ze starého WordPressu)
Stáhnout do `dokumenty/` (PDF, xlsx) nebo `assets/img/` (obrázky) a přepsat odkazy:
- [x] Stanovy ČAWA 2024 (`2024/10/CAWA-STANOVY-2024.pdf`) – Ke stažení
- [x] Evidence členů klubu (převzato 4. 12., `OLD_FILES` ve `features.py`) (`2024/09/CAWA-evidence-clenu-klubu.xlsx`) – Ke stažení + články Členské příspěvky 2025/2026/2027
- [x] Informace pro pořadatele soutěže (`2026/03/…`) – Ke stažení
- [x] Pravidla pro pořádání MČR (`2026/03/…`) – Ke stažení
- [x] Koncepce vzdělávání trenérů – nahrazena novou verzí (`2024/09/cawa-koncepce-treneri.pdf`) – Ke stažení + Trenéři
- [x] Pořadí Golemova ruka 2026 levá/pravá (`2026/02/Standings-*-2026-done.pdf`) – výsledky Golem 2026
- [x] Pozvánka na konferenci 2024 – celý článek z webu vyřazen (11. 12.)
- [x] 4 fotky z ME 2025 – z článku odstraněny (11. 12.)
- [x] Logo Jihomoravského kraje – nahrazeno textovým odkazem (11. 12.)

## Netlify Forms (hotovo)
- [x] **Netlify → Forms → Enable form detection** – zapnuto 16. 12. 2026, poté nové zveřejnění (formulář má pole „zdroj“: úvod / novinky).
- [x] **Netlify → Forms → Form notifications → Email notification** na info@armwrestling.cz – nastaveno 16. 12. 2026.
- [x] Zkušební přihláška ověřena 16. 12. 2026 (stránka Děkujeme, Submissions i e-mail fungují).
- Staré odběratele z WordPressu **neexportujeme** (rozhodnutí ČAWA 16. 12. 2026).

## Přepnutí domény na Netlify (technický postup)
**Hotovo 18. 12. 2026:** web běží na https://www.armwrestling.cz (A `@` → 75.2.60.5, CNAME `www` → armwrestling-web.netlify.app, certifikát vystaven, hlavní adresa www, produkce veřejná, náhledy soukromé). HSTS `max-age=86400` zveřejněno 18. 12. večer. Search Console hotovo, HSTS na 31536000 zveřejněno 25. 12. Wildcard `*` (A 185.247.28.133, starý hosting) smazán v Subregu 26. 12. 2026, web ověřen. Zbývá: ČAWA požádá DIRECTIVE o zrušení starého webhostingu.
1. Netlify → Domain management: přidat `www.armwrestling.cz` (hlavní) a `armwrestling.cz`.
2. Subreg DNS: `@` A → `75.2.60.5`; `www` smazat A, přidat CNAME → `armwrestling-web.netlify.app`.
3. **SPF, DMARC, MX, DKIM a ověřovací záznamy Googlu při přepnutí neměnit** (web na Netlify poštu neposílá). Případnou úpravu SPF/DMARC řešit až samostatně později, po dohodě.
4. **MX, DKIM (`google._domainkey`), google-site-verification beze změny.** Wildcard `*` zatím nechat.
5. Ověřit certifikát (https bez www i s www), přesměrování starých adres, zkušební e-mail tam a zpět.
6. Den po přepnutí: HSTS do `_headers` s `max-age=86400`; po týdnu bez potíží `max-age=31536000`.
7. Po týdnu: vypnout starý hosting (DIRECTIVE), smazat wildcard `*`.

## Hotovo
- 16. 12. 2026: Ochrana osobních údajů (údaje z evidence, odběr novinek); odběr novinek e-mailem (Netlify Forms); vlastní stránka 404; Challenger – řádek o Nejlepším klubu roku a „Pravidla série“ na novém webu; Antidoping – zveřejněné tresty decentně (tabulka na konci stránky).
- 16. 12. 2026: AWK Brno skryt (přání ČAWA) – je v `CLUBS_HIDDEN` v `build_site.py`, na webu zase 12 klubů.
- 14. 12. 2026 (večer): mapa klubů – značky AWK JMK a AWK Brno (stejné město) a Nový Jičín/Životice se už nepřekrývají (`MAP_NUDGE`).
- 14. 12. 2026 (večer): odkazy na Google Mapy u míst konání; „Najděte svůj nejbližší klub“ na stránce Členství; nový klub AWK Brno (vedoucí Peter Čeleš) – 13 klubů; oprava: počty klubů/trenérů/rozhodčích se teď přepočítají i v úvodním textu.
- 14. 12. 2026 (odpoledne): Členství bez pevných částek startovného (mění se podle soutěže, odkaz na kalendář); archiv výsledků doplněn o soutěže bez článku (Vánoční páka 2026).
- 14. 12. 2026: výsledky Vánoční páky 2026 (395 profilů, karta akce z kalendáře odebrána); poslední odkazy na soubory starého WordPressu odstraněny, článek s pozvánkou na konferenci 2024 vyřazen; bezpečnostní hlavičky včetně CSP (HSTS až po přepnutí domény).
- 11. 12. 2026: opravy jmen z kontroly webu (rozhodčí Radek Vyleťal; Challenger: Lubomír Hadjak, Vojtěch Světlík). Anton Mykhailyk a Valerii Kobychev zůstávají bez profilu (startovali i za Ukrajinu) – potvrzeno ČAWA.
- 10. 12. 2026: Golemova ruka 2027 (nový plakát, vážení, program, startovné, ubytování; odpočet na so 13. 2. 11:30) a anglická stránka Golem's Hand; karty soutěží bez černého pruhu pod plakátem; z tabulek převzatých článků vyřazeny prázdné sloupce; Silná ruka škol (stránka, menu, úvod, Partneři, novinka); e-mail J. Dulawy sjednocen na seznam.cz; Ochrana osobních údajů (text schválila ČAWA); přesměrování starých adres WordPressu (`_redirects`, projeví se po přepnutí domény).
- 7. 12. 2026 (4): z převzatého článku „Dopingové kontroly – MČR 28. 3. 2026“ odstraněny nalezené látky (zůstala délka trestu); odstraněny i z `data/posts.json`. Pravidlo ve `features.py` vyřadí tabulku „Nalezené látky“ z každého převzatého článku.
- 7. 12. 2026 (3): sloučení 4 duplicitních profilů závodníků (379 profilů).
- 7. 12. 2026 (2): krátké popisy stránek doplněny z titulku, obrázky pro sdílení už nevedou na starý WordPress, nová klikací kontrola `qa/funkce.py`.
- 7. 12. 2026: OPRAVA prázdné stránky Výsledky (soubor results.js se při sestavení vyprázdnil – chyba z 6. 12.), nové funkční kontroly v `qa/gfx.py`; hlavička na iPhonech 402–620 px, pojistky Safari; Můj první závod bez startovného; Golemova ruka 2026 z PDF; profily pro všechny kromě zahraničních (383); trenéři podle klubů.
- 6. 12. 2026 (3): nová stránka Můj první závod (`prvni-zavod.html`), odkazy z úvodu a ze Soutěží.
- 6. 12. 2026 (2): oprava „10 klubů“ v úvodních číslech; počty klubů, rozhodčích a trenérů se nově počítají automaticky.
- 6. 12. 2026: soutěžní řád 2027 (pravidla zápasu = WAF, starý PDF 2024 zrušen), koncepce trenérů 2027, technický ředitel Jakub Dulawa ve vedení (Číp jen DR), nové kluby AWK Český Těšín a AWK JMK (12 klubů), převzaté dokumenty ze starého webu (Stanovy, Evidence členů, Informace pro pořadatele, Pravidla MČR, pořadí Golem 2026), Břeclavská páka 12. 6. 2027, MČR 2027 v Challengeru, štítky kalendáře na mobilu.
- 4. 12. 2026 (2): klidnější karta antidopingového trestu, Pravidla WAF 2026 a nová Koncepce vzdělávání rozhodčích (2027) v `dokumenty/`, technický ředitel Jakub Dulawa, 7 nových rozhodčích (23 celkem).
- 4. 12. 2026: jednotná typografie, nové karty soutěží, EAF/WAF a sociální sítě v liště, obrázky WebP.
