# Seznam úprav ke zveřejnění

Drobné úpravy se sbírají sem a zveřejňují se **najednou** (každé zveřejnění na Netlify stojí 15 kreditů).
Po zveřejnění úpravu přesunout do části „Hotovo“ s datem.

## Čeká na zveřejnění
- [ ] **Trenéři:** seznam seřazený podle klubů (trenéři stejného klubu vedle sebe, kluby v pořadí jako v `CLUBS`).
- [ ] **Golemova ruka 2026:** výsledky převedené z PDF (42 kategorií, 362 umístění, `tools/golem26_import.py`), na stránce soutěže zůstávají i původní PDF. Jména z PDF spárována s ostatními výsledky; u 7 jmen, která jinde nejsou, doplněna diakritika odhadem (Gramer Štěpán, Michalov Ján, Neumann Jonathan, Dorazil Lukáš, Tielová Markéta, Naboichenko Oleksandr, Drábek Pavel).
- [ ] **Závodníci:** profil mají všichni kromě těch, kteří startovali za jiný stát (383 profilů místo 123). Nově např. Václav Dolák.
- [ ] **Mobil – hlavička přetékala na iPhonech 402–620 px (iPhone 17 Pro):** podnadpis „Česká asociace armwrestlingu“ v hlavičce se schová do 620 px (dřív jen do 400 px), takže se vejde menu. Kontrola `qa/gfx.py` nově testuje i 360, 402, 440 a 1024 px a hlídá přesah libovolného prvku.
- [ ] **Mobil (Safari/iPhone):** pojistky proti „širší stránce“ – `overflow-x:clip` na html/body, vypnuté zvětšování textu (`text-size-adjust`), formulářová pole 16 px (iPhone jinak při klepnutí přiblíží stránku), obrázky max. na šířku.
- [ ] **Můj první závod:** odebráno startovné a přepínač členství (startovné určují propozice každé soutěže). Upraven i text odkazu na stránce Soutěže.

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
- 6. 12. 2026 (3): nová stránka Můj první závod (`prvni-zavod.html`), odkazy z úvodu a ze Soutěží.
- 6. 12. 2026 (2): oprava „10 klubů“ v úvodních číslech; počty klubů, rozhodčích a trenérů se nově počítají automaticky.
- 6. 12. 2026: soutěžní řád 2027 (pravidla zápasu = WAF, starý PDF 2024 zrušen), koncepce trenérů 2027, technický ředitel Jakub Dulawa ve vedení (Číp jen DR), nové kluby AWK Český Těšín a AWK JMK (12 klubů), převzaté dokumenty ze starého webu (Stanovy, Evidence členů, Informace pro pořadatele, Pravidla MČR, pořadí Golem 2026), Břeclavská páka 12. 6. 2027, MČR 2027 v Challengeru, štítky kalendáře na mobilu.
- 4. 12. 2026 (2): klidnější karta antidopingového trestu, Pravidla WAF 2026 a nová Koncepce vzdělávání rozhodčích (2027) v `dokumenty/`, technický ředitel Jakub Dulawa, 7 nových rozhodčích (23 celkem).
- 4. 12. 2026: jednotná typografie, nové karty soutěží, EAF/WAF a sociální sítě v liště, obrázky WebP.
