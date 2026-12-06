# Seznam úprav ke zveřejnění

Drobné úpravy se sbírají sem a zveřejňují se **najednou** (každé zveřejnění na Netlify stojí 15 kreditů).
Po zveřejnění úpravu přesunout do části „Hotovo“ s datem.

## Čeká na zveřejnění
- [ ] **Koncepce vzdělávání trenérů 2027:** po schválení VV vyexportovat PDF do `dokumenty/` a nahradit odkaz `2024/09/cawa-koncepce-treneri.pdf` (Ke stažení, Trenéři) – stačí přidat do `OLD_FILES` ve `features.py`.
- [ ] **Kalendář 2027:** Břeclavská páka přesunuta na 12. 6. 2027 (šablona `EVENTS` + timeline, `EV_FULL`). MČR 2027 se započítává do Challenger Series (štítek „MČR · Challenger“, `ch:1`, popis v .ics). Na mobilu štítek v kalendáři pod názvem (dřív se ořezával).
- [ ] **Vedení:** u Stanislava Čípa jen „Člen dozorčí rady“.
- [ ] **Vedení:** technický ředitel soutěží Jakub Dulawa (jakub.dulawa@seznam.cz).
- [ ] **Nové kluby:** AWK Český Těšín (předseda Jakub Dulawa, +420 792 370 041, jakub.dulawa@seznam.cz) a AWK JMK (Brno, vedoucí Ján Michalov – další údaje dodá ČAWA). Počet klubů 12. Nové kluby mají `new=True` (stránka „Nový klub“ místo prázdných medailí).
- [ ] **Soubory ze starého webu převzaté 6. 12.:** Stanovy 2024, Informace pro pořadatele, Pravidla pro pořádání MČR, pořadí Golemova ruka 2026 (levá/pravá) – v `dokumenty/`, odkazy přepisuje `OLD_FILES` ve `features.py`.
- [ ] **Soutěžní řád ČAWA 2027:** PDF je v `dokumenty/Soutezni-rad-CAWA-2027.pdf` a odkazy v Ke stažení i u rozhodčích jsou přepsané (zdroje hotové, čeká na zveřejnění). Starý PDF z roku 2024 se ruší (pravidla zápasu = pravidla WAF 2026).

## Před vypnutím starého hostingu (soubory ze starého WordPressu)
Stáhnout do `dokumenty/` (PDF, xlsx) nebo `assets/img/` (obrázky) a přepsat odkazy:
- [x] Stanovy ČAWA 2024 (`2024/10/CAWA-STANOVY-2024.pdf`) – Ke stažení
- [x] Evidence členů klubu (převzato 4. 12., `OLD_FILES` ve `features.py`) (`2024/09/CAWA-evidence-clenu-klubu.xlsx`) – Ke stažení + články Členské příspěvky 2025/2026/2027
- [x] Informace pro pořadatele soutěže (`2026/03/…`) – Ke stažení
- [x] Pravidla pro pořádání MČR (`2026/03/…`) – Ke stažení
- [ ] Koncepce vzdělávání trenérů (`2024/09/cawa-koncepce-treneri.pdf`) – Ke stažení + Trenéři
- [x] Pořadí Golemova ruka 2026 levá/pravá (`2026/02/Standings-*-2026-done.pdf`) – výsledky Golem 2026
- [ ] Pozvánka na konferenci 2024 (`2024/04/…`) – článek
- [ ] 4 fotky z ME 2025 (`2025/06/Obrazek-WhatsApp-…`) – článek Úspěšné mistrovství Evropy
- [ ] Logo Jihomoravského kraje (`2022/06/…`) – článek MČR 2022

## Hotovo
- 4. 12. 2026 (2): klidnější karta antidopingového trestu, Pravidla WAF 2026 a nová Koncepce vzdělávání rozhodčích (2027) v `dokumenty/`, technický ředitel Jakub Dulawa, 7 nových rozhodčích (23 celkem).
- 4. 12. 2026: jednotná typografie, nové karty soutěží, EAF/WAF a sociální sítě v liště, obrázky WebP.
