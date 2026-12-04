# Typografie webu ČAWA

Platí pro celý web armwrestling.cz. Vychází z logomanuálu ČAWA, který pro písmo uvádí **Teko**. Na webu doplňuje Teko pro běžný text písmo **Inter**, protože Teko je velmi úzké a v delším textu se špatně čte.

Živá ukázka všech stylů: stránka `typografie.html` na webu. Není v menu a vyhledávače ji neindexují.

## Dvě rodiny písma

| Písmo | K čemu | Řezy na webu |
|---|---|---|
| **Teko** | Nadpisy, data, čísla a body, menu. Vždy VELKÝMI PÍSMENY. | Medium 500 (jen menu), SemiBold 600 (vše ostatní) |
| **Inter** | Běžný text, popisky, tlačítka, tabulky | Regular 400, SemiBold 600, Bold 700 |

Obě písma jsou uložená přímo na webu ve složce `assets/fonts/`, nic se nenačítá z Google Fonts. Jiné řezy (Teko Light a Bold, Inter Medium a ExtraBold) se nepoužívají a web je nestahuje.

## Škála velikostí

### Teko (nadpisy a čísla)
| Styl | Velikost | Použití |
|---|---|---|
| Display | clamp(64–140 px) | Hlavní nadpis na úvodní stránce |
| H1 | clamp(40–84 px) | Nadpis stránky v tmavém záhlaví |
| H2 | clamp(44–72 px) | Nadpis sekce („Kalendář“, „Aktuální tresty“) |
| XL | 56 px | Velká čísla a statistiky |
| L | 48 px | Datum na kartě soutěže, menší statistiky |
| M | 40 px | Nadpis bloku |
| S | 32 px | Nadpis karty, širší karty |
| XS | 28 px | Nadpis karty (kluby, články, kategorie) |
| 2XS | 24 px | Body v tabulkách, malé nadpisy |
| Menu | 21 px (19 px na užších obrazovkách) | Položky hlavního menu, Medium 500 |

Řádkování nadpisů je 0,9–1. Nadpisy jsou vždy velkými písmeny s mírným prostrkáním (0,01 em).

### Inter (text)
| Styl | Velikost / řez | Použití |
|---|---|---|
| Lead | 18–20 px / 400 | Úvodní odstavec pod nadpisem |
| Text | 16 px / 400, řádkování 1,6 | Běžný text článků a stránek |
| Zvýraznění | 16 px / 700 | Tučné části textu |
| UI | 15 px / 700 | Tlačítka, tabulky výsledků |
| Malý text | 14 px / 400–600 | Popisky karet, poznámky, místo konání |
| Meta | 13 px / 400–600 | Datum článku, drobečková navigace, kluby v tabulkách |
| Popisek | 12 px / 400 | Malé popisky pod hodnotou |
| Štítek | 11–12 px / 700, VELKÁ PÍSMENA, prostrkání 0,08–0,12 em | Štítky („Zákaz činnosti“, „Kategorie“), záhlaví tabulek |

## Barvy textu
- Hlavní text: tmavá `#121317`
- Vedlejší text: šedá `#646a78`
- Odkazy a akcenty: modrá `#2b50aa`
- Varování, datum akce a štítky: červená `#cc2229`
- Na tmavém pozadí: bílá, vedlejší text `#c4c9d6`

## Pravidla
1. Na webu jsou **jen dvě písma**: Teko a Inter. Žádná další.
2. **Teko nikdy pro delší text.** Jen nadpisy, čísla, data a menu, vždy velkými písmeny.
3. **Inter nikdy pro velké nadpisy.**
4. **Bez řezů mimo škálu.** Teko 500 nebo 600, Inter 400, 600 nebo 700.
5. **Velikosti jen ze škály.** Nové prvky použijí nejbližší velikost z tabulek výše.
6. Generátor webu (`features.py`, část *typografie*) při sestavení automaticky srovná váhy a velikosti v CSS na tuto škálu.
