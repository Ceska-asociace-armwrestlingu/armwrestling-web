# Web ČAWA (armwrestling.cz): zdroje a návod

Tento soubor je určený pro Clauda (nebo webaře), který bude web upravovat v novém chatu. **Přečti ho celý, než cokoli změníš.**

## Co to je
Statický web České asociace armwrestlingu (ČAWA). Bez WordPressu a bez databáze. Všechny stránky vygeneruje Python ze šablony a dat do složky `site/`. Obsah složky `site/` je hotový web, který se nahrává na hosting (plán: Netlify, doména armwrestling.cz u Subreg.cz, e-mail Google Workspace – **MX záznam na Google nikdy neměnit**).

## Sestavení
```
pip install openpyxl fonttools pillow      # jednorázově
python3 build_site.py                       # vytvoří site/ (70 stránek)
python3 qa/audit.py                         # odkazy, kotvy, titulky
python3 qa/gfx.py                           # přetečení a chyby JS na 1360/1024/768/440/402/390/360 px + naplnění skriptů (Playwright + Chrome)
python3 qa/funkce.py                        # proklikání funkcí: výsledky všech soutěží, hledání závodníků, filtry, Můj první závod, menu
python3 qa/obsah.py                         # obsah: duplicitní id, obrázky, zástupné texty, sitemap, výsledky, přesměrování
python3 qa/rozlozeni.py                     # všechny stránky na 5 šířkách: prázdné mezery navíc, oříznutý obsah, text trčící z rámečku
```
Po každé změně spusť build a **všech pět kontrol – vždy, i před každým zveřejněním** (přání ČAWA 14. 12. 2026). Po každé nové věci od ČAWA projít pečlivě celý web (přání ČAWA 17. 12. 2026): kromě kontrol i počty (kluby, rozhodčí, trenéři, závodníci, novinky), kontakty a lidi (vedení, trenéři v klubech, rozhodčí), data akcí a dny v týdnu. Výsledek musí být bez chyb (jediné povolené hlášení: „nenačtený obrázek null“ = skrytý lightbox).

## Soubory
| Soubor | Co obsahuje |
|---|---|
| `cawa-template.html` | Hlavní šablona: všechny sekce, CSS (`<style>`), JS, kalendář akcí (`const EVENTS`), texty o asociaci, rozhodčí, trenéři, členství, startovné, antidoping (úvod), kontakty, partneři, patička. Sekce jsou označené `<!-- ===== NÁZEV ===== -->`. |
| `build_site.py` | Generátor: data klubů (`CLUBS`), menu (`NAV`, `SUB`), stránky, články, výsledky, Challenger (z xlsx), stránky klubů. Na konci spouští `features.py`. |
| `posts_lib.py` | Načtení a čištění článků z exportu WordPressu (`data/posts.json`), převod výsledků na tabulky. |
| `antidoping_ext.py` | Rozšíření stránky Antidoping: **aktuální tresty (`SANCTIONS`)**, záložky „Co dělat, když…“, novinky Kodexu 2027, nástroje. |
| `features.py` | Profily závodníků, kalendář .ics (`EV_FULL`), OG/sdílení, JSON-LD, sitemap, lokální písma, převod plakátů a loga do WebP (na stránkách se používá WebP, pro sdílení zůstává JPG/PNG). Na konci post-processing všech stránek. |
| `prvni_zavod.py` | Stránka „Můj první závod“ (kategorie, průběh závodu, co si vzít). Nejbližší soutěž bere z `const EVENTS`, její kategorie z řádku `<li><b>Kategorie</b>…` na kartě akce (formát jako u Podivína: „Ženy 60, +60 · Muži … · Masters muži … · Junioři U23 … · U18 … · U15 open · Juniorky U18 … · Nováčci muži … · Nováčci ženy open“). Pravidla (ČAWA 19. 12. 2026): věk = rok soutěže − rok narození; jen jedna juniorská kategorie (≤15 U15, 16–18 U18, 19–23 U23); Muži/Ženy od 16 let; Masters od 40; Nováčci jen při zaškrtnutí „závodím méně než rok“ (od 16 let). Karta bez řádku Kategorie → jen věková kategorie „podle propozic“. Startovné neuvádí. |
| `golems_hand.py` | Anglická stránka Golem's Hand (`golems-hand.html`, `lang="en"`). Česká verze = karta Golemovy ruky v šabloně – při změně upravit obojí. |
| `silna_ruka_skol.py` | Stránka projektu Silná ruka škol (ČAWA × ČASPV, `silna-ruka-skol.html`). Projekt se připravuje – nevymýšlet termíny ani formát. Kontakt `SRS_MAIL` (Jakub Dulawa). Odkazy: menu, úvod (`srs-promo`), Partneři, novinka v `build_site.py`. |
| `ochrana_udaju.py` | Stránka Ochrana osobních údajů (odkaz jen v patičce). Web nemá cookies ani analytiku – při jejich přidání upravit text. |
| `novinky_odber.py` | Odběr novinek e-mailem (`NL_FORM` – úvod a Novinky), Netlify Forms (`data-netlify`, honeypot), děkovná stránka `dekujeme-odber.html` (noindex, mimo sitemap). Rozesílání je ruční. |
| `seo.py` | Názvy (`<title>`) a popisky pro Google: ruční u hlavních stránek (`_SEO_PAGES`), u klubů a výsledků se tvoří samy z `CLUBS` a `results.json`, kalendář bere nejbližší soutěže z `const EVENTS`. Spouští se z `features.py`. Popisek ~120–200 znaků, bez duplicit (hlídá `qa/audit.py` u titulků). |
| `hledani.py` | Vyhledávání na celém webu (`hledat.html`, lupa v hlavičce; přání ČAWA 20. 12. 2026). Index `assets/hledani.json` se staví na konci `features.py` (`_hl_index()`) z hotových stránek: stránky, články, výsledky, kluby, závodníci, dokumenty z `dokumenty/`. JS `assets/hledat.js`. noindex, mimo sitemap. Hlavička s lupou: kompaktní rozložení platí do 1440 px (features.py). |
| `stranka_404.py` | Vlastní stránka „Stránka nenalezena“ (`404.html`, `<base href="/">` kvůli vnořeným adresám, noindex, mimo sitemap). |
| `clubs_partners.py` | Mapa klubů (`GEO` souřadnice), „Jak začít“, stránka Partneři (`OFFER`). |
| `results.json` | Strukturované výsledky soutěží (generuje `build_results.py` z `results_data.txt`). |
| `data/posts.json` | Export článků z původního WordPressu (wp-json). |
| `data/Cawa_Challenger_Series.xlsx` | Pořadí Challenger Series 2026. Červeně podbarvené / bez pořadí = reprezentanti (mimo bodování). |
| `logo/`, `posters/`, `data/caspv.jpg` | Obrázky. |
| `fonts_src/` | Teko (OFL). Inter se bere ze systému `/usr/share/fonts/opentype/inter/` – pokud chybí, nainstalovat `fonts-inter`. |

## Jak udělat běžné změny
- **Denní kontrola** (naplánovaná úloha, každý den 6:35): jasné opravy (proběhlé akce, chyby z kontrol, zastaralé údaje) **zveřejní sama** spolu s celou frontou, ale jen když projdou všechny kontroly; když není co opravit, nezveřejňuje (přání ČAWA 19. 12. 2026). Ostatní změny se zveřejňují na pokyn „zveřejni“.
- **Nejdřív se podívej do `UPRAVY.md`** – seznam úprav, které čekají na zveřejnění. Zveřejňuj je spolu s novou změnou, ať se šetří kredity Netlify (15 kreditů za zveřejnění). Změny mimo složku `site/` zveřejnění nespouštějí.
- **Nový článek / novinka:** přidat záznam do seznamu článků v `build_site.py` (vzor: článek „Členské příspěvky 2027“, který se vkládá jako kopie článku 2026 s úpravami). Text v HTML, štítek (Výsledky, Reprezentace, Antidoping, Vzdělávání…), datum, autor. Objeví se v Novinkách, na úvodní stránce a dostane vlastní stránku `clanek-<slug>.html`.
- **Nová soutěž v kalendáři:** upravit `const EVENTS` v šabloně (odpočet na úvodní stránce), kartu v sekci SOUTĚŽE (`<article class="ev">`) a `EV_FULL` ve `features.py` (soubory .ics a data pro Google). Plakát do `posters/` a do seznamu kopírovaných obrázků na začátku `build_site.py`.
- **Výsledky bez křestních jmen/klubů (fotka protokolu):** vzor `tools/vanocni26_import.py` – mapa příjmení → celé jméno, klub z ostatních soutěží, jinak `'—'` (klub neznámý, nepočítá se do profilu). Jméno bez křestního jména profil nedostane.
- **Výsledky bez data:** pole `d` prázdné, interní řazení v `sd` (např. Vánoční páka 2025 – datum ani místo se neuvádí, přání ČAWA).
- **Výsledky ze scorekeepingu (PDF „Oficiální výsledky“):** vzor `tools/dobravoda26_import.py` (kategorie z nadpisu stránky, země → kód, Češi dostanou klub z ostatních soutěží).
- **Výsledky z PDF:** vzor `tools/golem26_import.py` (Golemova ruka 2026 – párování jmen z PDF na jména z ostatních výsledků, opravy v `FIX`).
- **Nové výsledky:** doplnit do `results_data.txt` a spustit `build_results.py`, nebo přidat záznam přímo do `results.json` (formát: `{"id","n","d","u","cats":[{"g","h","w","o","r":[[jméno, klub],…]}],"teams":[],"sup":[]}`). Pořadí v `r` = umístění.
- **Challenger:** nahradit `data/Cawa_Challenger_Series.xlsx` novou verzí (stejná struktura listů).
- **Antidoping:** obsah podle doporučení Českého Antidopingu (odkazovat na antidoping.cz, nekopírovat dokumenty). Kontakt pro antidoping v ČAWA: Martin Minarovič (reprezentační trenér, mminarovic2@gmail.com) (šablona, `ad-contact`). Organizace v našem sportu: `ad-orgs` v `antidoping_ext.py`. Používat název „Český Antidoping“. Antidoping je v hlavním menu (`NAV`), Závodníci pod „O asociaci“ (`SUB`) – při přidání položky do `NAV` hlídat šířku hlavičky na 1360 px.
- **Antidoping – nový trest:** přidat do `SANCTIONS` v `antidoping_ext.py` (jméno, soutěž, místo, datum kontroly, délka, start, until, odkaz na oznámení). **Nezveřejňovat nalezené látky** (přání ČAWA). Tresty jsou decentně – malá tabulka „Zveřejněné tresty“ na konci stránky Antidoping, bez odpočtu (přání ČAWA 16. 12. 2026). Řádek po skončení trestu automaticky zmizí.
- **Místo konání a mapa:** text v `<p class="ev-place">📍 …</p>` (karta akce) a `<p>` v časové ose se automaticky prolinkuje na Google Mapy (`_maps` ve `features.py`); text v závorce se do hledání nedává. Obecné místo („Praha“) se neprolinkuje.
- **Kluby:** `CLUBS` v `build_site.py` (kontakty) a `GEO` v `clubs_partners.py` (poloha na mapě i pro „Najděte svůj nejbližší klub“ na stránce Členství – `KRAJE`, `NC_JS`). Bez sdílení polohy prohlížeče (Permissions-Policy ji zakazuje). Připravené, ale skryté kluby jsou v `CLUBS_HIDDEN` (AWK Brno, vedoucí Peter Čeleš – skryt na přání ČAWA 16. 12. 2026).

## Počty na webu
Počty klubů, rozhodčích a trenérů se **nepíšou ručně** – `build_site.py` je spočítá z `CLUBS` a ze seznamů rozhodčích/trenérů v šabloně (`N_REF`, `N_TR`). Stačí přidat/odebrat záznam.

## Rozhodnutí, která už padla (neměnit bez souhlasu)
- Barvy: modrá `#2b50aa`, červená `#cc2229`, tmavá `#121317`. Písma Teko (nadpisy) a Inter (text), obě lokálně – **žádné Google Fonts**. Velikosti a řezy podle **`TYPOGRAFIE.md`** (živá ukázka: skrytá stránka `typografie.html`, není v menu ani v sitemap).
- Karty soutěží: na úvodu kompaktní (4 vedle sebe, odkaz „Podrobnosti“ na `souteze.html#ev-…`), na stránce Soutěže široké s plakátem vlevo.
- Startovné: na webu **žádné pevné částky** – mění se podle soutěže, uvádějí je propozice a karta akce v kalendáři (rozhodnutí ČAWA 14. 12. 2026). Na stránce Členství je jen obecně „člen platí nižší startovné“. Kategorie 18–23 se nezmiňuje. Bez kalkulačky.
- Rozhodčí: pořadí Kerel, Roll, …; barvy hodností EAF modře, WAF černě, ČR červeně.
- Profily závodníků mají všichni závodníci z výsledků **kromě těch, kteří startovali za jiný stát** (kód země ≠ CZE). Pravidlo „člen klubu / reprezentant“ platí jen pro body v Challengeru. Sloučená jména (překlepy) jsou v `ALIAS` ve `features.py` – potvrzeno ČAWA.
- AWK Kostice: kontakt Miroslav Kamba, kambamira@gmail.com. Šumavský Medvěd na mapě u Klatov.
- Partneři: ČASPV a Stegram (s odkazy). Kontakt pro nové partnery info@armwrestling.cz.
- Síň slávy se nedělá (málo podkladů). Anglická verze Golem's Hand je stránka `golems-hand.html` (od 8. 12. 2026).
- Bezpečnostní hlavičky: `site/_headers` (generuje `features.py`) – zákaz vkládání do cizích stránek, Referrer-Policy, Permissions-Policy. **HSTS** od 18. 12. 2026 s `max-age=86400`; po týdnu bez potíží zvýšit na `31536000` (bez includeSubDomains). **Content-Security-Policy**: povolené jen vlastní skripty – žádné inline `<script>` ani `onclick`/`onerror` (JS patří do `assets/*.js`). Vložená videa YouTube a Google Mapy jsou povolené; jinou vloženou službu (Facebook, Instagram, Spotify…) přidat do `_CSP` ve `features.py`.
- Staré adresy WordPressu přesměrovává `site/_redirects` (generuje `features.py`, `OLD_PAGES` + články z `data/posts.json` + `OLD_FILES`). Nový článek tam nepatří.
- Na soubory starého WordPressu (`wp-content/uploads`) už web neodkazuje: potřebné jsou převzaté v `dokumenty/` (`OLD_FILES`), zbytek se odstraňuje (`_old_drop` ve `features.py`, rozhodnutí ČAWA 11. 12. 2026). Celá záloha starého webu je u ČAWA na Google Drive – **databázi ani celé uploads do repozitáře nedávat**.
- Přihláška: Google formulář `1g4cJFmDgt9_-HbyvmnZS6aHxR_wQclXs4dMNeIcVH1E` (musí mít zapnuté „Přijímat odpovědi“).

## Pravidla ČAWA Challenger Series (potvrzeno ČAWA 14. 12. 2026)
Podrobná pravidla výpočtu jsou **jen pro nás** – na webu je jen tabulka bodů, text o členech/reprezentantech a řádek o Nejlepším klubu roku (přání ČAWA 16. 12. 2026).
- Bodují jen **členové ČAWA**, státní reprezentanti ne. Reprezentace se nominuje až kolem dubna/května – **do nominace se počítají všichni členové** (i budoucí reprezentanti), teprve po nominaci se reprezentanti vyřadí z pořadí **včetně bodů získaných před nominací** (vedou se zvlášť jako „mimo pořadí“) – potvrzeno ČAWA 18. 12. 2026. Text na webu („Reprezentanti ČR se do bodování nezapočítávají“) zůstává beze změny. Kategorie série: Senioři, Seniorky, Masters (muži), Junioři U15, U18, U23, Juniorky. **Nováčci se nepočítají.**
- Za každou kategorii série, ve které závodník na soutěži startuje: **5 bodů za účast** (jednou za soutěž, ne za ruku) + body za umístění **za každou ruku zvlášť**: 1. 10, 2. 7, 3. 5, 4. 3, 5. 2, 6. 1. Junior startující i mezi seniory sbírá body do obou sérií (včetně 5 za účast v každé).
- Kluby: body za týmové pořadí soutěže (10, 7, 5, 3, 2, 1), bez bodů za účast. Vítěz = Nejlepší klub roku.
- Shoda bodů: závodníci se stejnými body **sdílejí místo** v pořadí (např. dva na 4. místě, další je 6.). **Jen u 1.–3. místa** rozhodují medaile ze soutěží: víc 1. míst, pak 2., pak 3. (při úplné shodě i tam sdílejí). Dělená místa ve výsledcích soutěží se neřeší – výsledky přicházejí ze scorekeepingového systému.
- Bodované soutěže 2026: Podivín, Golemova ruka, MČR, Břeclavská páka, Šumperk, Dobrá Voda Cup, EVLS (Malín a Vánoční páka ne).
- **Seznam členů** (jména, roky narození, platby) posílá ČAWA zvlášť – obsahuje osobní údaje, **nikdy ho nedávat do repozitáře** (je veřejný). Na web jdou jen jména a body ze soutěží.
- Postup od 2027: protokol soutěže → výsledky na web → výpočet (`tools/challenger_calc.py`) → kontrolní přehled ČAWA (nečlenové, jiné tvary jmen, shody bodů) → zveřejnění.
- Příspěvky na nový rok jsou splatné do 31. 1.: na lednové soutěži (Podivín) se body počítají členům z minulého roku i těm, kdo už zaplatili nový rok; do 31. 1. je pořadí **předběžné**, kdo nový rok nezaplatí, jeho body se škrtnou.

## Interní poznámky
Stav jednání o doméně, hostingu a přístupech **nepatří do tohoto veřejného repozitáře**. Vede je ČAWA v soukromém souboru `interni-poznamky.md`. Pokud je potřebuješ, požádej o něj.
