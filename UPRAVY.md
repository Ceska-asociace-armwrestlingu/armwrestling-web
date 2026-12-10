# Seznam úprav ke zveřejnění

Drobné úpravy se sbírají sem a zveřejňují se **najednou** (každé zveřejnění na Netlify stojí 15 kreditů).
Po zveřejnění úpravu přesunout do části „Hotovo“ s datem.

## Čeká na zveřejnění
- [ ] **Ochrana osobních údajů** (`ochrana-osobnich-udaju.html`, odkaz jen v patičce, stará adresa přesměrovaná). Text je návrh – **před zveřejněním ho musí schválit ČAWA** (body Jaké údaje a Jak dlouho).
- [ ] **Přesměrování starých adres** (`site/_redirects`, 71 pravidel): stránky, kategorie, události a všech 44 článků starého WordPressu + převzaté dokumenty z `wp-content/uploads` vedou na nový web (301). Projeví se až po přepnutí domény.
- [ ] **Silná ruka škol (nová stránka `silna-ruka-skol.html`):** připravovaný projekt ČAWA a ČASPV, kontakt Jakub Dulawa. Položka v menu O asociaci (za Členstvím), červený pruh na úvodu pod kalendářem a na stránce Partneři, novinka „Připravujeme projekt Silná ruka škol“ (10. 12.).
- [ ] **E-mail Jakuba Dulawy sjednocen na jakub.dulawa@seznam.cz** (u ubytování na Golemovu ruku byl gmail).
- [ ] **Karty soutěží (stránka Soutěže):** plakát vlevo už nemá pod sebou prázdný černý pruh – je na bílém podkladu se stínem a zaoblenými rohy (na mobilu beze změny).
- [ ] **Golemova ruka 2027:** nový plakát, karta doplněná o vážení (pá 12. 2. 17–20, so 13. 2. 8–10), program, startovné (EUR + členové ČAWA v Kč), prize money a ubytování (sleva přes jakub.dulawa@seznam.cz). Odpočet a kalendář .ics na so 13. 2. 11:30. Soutěž je v sobotu 13. 2. (potvrzeno ČAWA); plakát vyměněn za opravenou verzi 9. 12.
- [ ] **Golem's Hand 2027 – anglická stránka** `golems-hand.html` (termín, místo, timetable, weight classes, entry fee, prize money, ubytování s plakátem hotelů), odkaz „English version →“ z české karty.
- [ ] **Převzaté články:** z tabulek se vyhazují sloupce, které jsou celé prázdné (např. článek o dopingových kontrolách MČR 2026 a několik starších výsledkových článků).

## Před vypnutím starého hostingu (soubory ze starého WordPressu)
Stáhnout do `dokumenty/` (PDF, xlsx) nebo `assets/img/` (obrázky) a přepsat odkazy:
- [x] Stanovy ČAWA 2024 (`2024/10/CAWA-STANOVY-2024.pdf`) – Ke stažení
- [x] Evidence členů klubu (převzato 4. 12., `OLD_FILES` ve `features.py`) (`2024/09/CAWA-evidence-clenu-klubu.xlsx`) – Ke stažení + články Členské příspěvky 2025/2026/2027
- [x] Informace pro pořadatele soutěže (`2026/03/…`) – Ke stažení
- [x] Pravidla pro pořádání MČR (`2026/03/…`) – Ke stažení
- [x] Koncepce vzdělávání trenérů – nahrazena novou verzí (`2024/09/cawa-koncepce-treneri.pdf`) – Ke stažení + Trenéři
- [x] Pořadí Golemova ruka 2026 levá/pravá (`2026/02/Standings-*-2026-done.pdf`) – výsledky Golem 2026
- [ ] Pozvánka na konferenci 2024 (`2024/04/…`) – článek
- [ ] 4 fotky z ME 2025 (`2025/06/Obrazek-WhatsApp-…`) – článek Úspěšné mistrovství Evropy
- [ ] Logo Jihomoravského kraje (`2022/06/…`) – článek MČR 2022

## Hotovo
- 7. 12. 2026 (4): z převzatého článku „Dopingové kontroly – MČR 28. 3. 2026“ odstraněny nalezené látky (zůstala délka trestu); odstraněny i z `data/posts.json`. Pravidlo ve `features.py` vyřadí tabulku „Nalezené látky“ z každého převzatého článku.
- 7. 12. 2026 (3): sloučení 4 duplicitních profilů závodníků (379 profilů).
- 7. 12. 2026 (2): krátké popisy stránek doplněny z titulku, obrázky pro sdílení už nevedou na starý WordPress, nová klikací kontrola `qa/funkce.py`.
- 7. 12. 2026: OPRAVA prázdné stránky Výsledky (soubor results.js se při sestavení vyprázdnil – chyba z 6. 12.), nové funkční kontroly v `qa/gfx.py`; hlavička na iPhonech 402–620 px, pojistky Safari; Můj první závod bez startovného; Golemova ruka 2026 z PDF; profily pro všechny kromě zahraničních (383); trenéři podle klubů.
- 6. 12. 2026 (3): nová stránka Můj první závod (`prvni-zavod.html`), odkazy z úvodu a ze Soutěží.
- 6. 12. 2026 (2): oprava „10 klubů“ v úvodních číslech; počty klubů, rozhodčích a trenérů se nově počítají automaticky.
- 6. 12. 2026: soutěžní řád 2027 (pravidla zápasu = WAF, starý PDF 2024 zrušen), koncepce trenérů 2027, technický ředitel Jakub Dulawa ve vedení (Číp jen DR), nové kluby AWK Český Těšín a AWK JMK (12 klubů), převzaté dokumenty ze starého webu (Stanovy, Evidence členů, Informace pro pořadatele, Pravidla MČR, pořadí Golem 2026), Břeclavská páka 12. 6. 2027, MČR 2027 v Challengeru, štítky kalendáře na mobilu.
- 4. 12. 2026 (2): klidnější karta antidopingového trestu, Pravidla WAF 2026 a nová Koncepce vzdělávání rozhodčích (2027) v `dokumenty/`, technický ředitel Jakub Dulawa, 7 nových rozhodčích (23 celkem).
- 4. 12. 2026: jednotná typografie, nové karty soutěží, EAF/WAF a sociální sítě v liště, obrázky WebP.
