# Seznam úprav ke zveřejnění

Drobné úpravy se sbírají sem a zveřejňují se **najednou** (každé zveřejnění na Netlify stojí 15 kreditů).
Po zveřejnění úpravu přesunout do části „Hotovo“ s datem.

## Čeká na zveřejnění
- [ ] **Výsledky Vánoční páky 2026** (`vysledky-vanocni26.html`, 9 kategorií, `tools/vanocni26_import.py`): jména doplněná podle ostatních výsledků (potvrzeno ČAWA), u 11 závodníků jen příjmení (Sedláčková, Hrynchak, Hannych, Kellykh, Zygmunt, Birner, Shatanov, Nechanický, Tesař, Zahálka, Kubánek – bez profilu, doplnit křestní jména), kluby podle ostatních soutěží, jinak „—“. Profily: 382 závodníků. Karta Vánoční páky z kalendáře odebrána (akce proběhla).
- [ ] **Poslední soubory starého WordPressu:** z článků odstraněny 4 fotky z ME 2025, článek s pozvánkou na konferenci 2024 vyřazen (stará adresa vede na Novinky), logo Jihomoravského kraje nahrazeno textovým odkazem. Web už na starý hosting neodkazuje.
- [ ] **Bezpečnostní hlavičky** (`site/_headers`): web nejde vložit do cizí stránky, při odchodu na jiný web se neprozradí přesná adresa stránky, bez kamery/mikrofonu/polohy, prohlížeč spustí jen skripty z webu (výjimky pro YouTube a Google Mapy). Skripty z HTML přesunuty do souborů (menu, Můj první závod). HSTS až po přepnutí domény.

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

## Hotovo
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
