# Příklad 3: Do čeho dát příštích 40 hodin?

Ukázka 6 z přednášky (slidy 28 až 30). Metody [Doba návratnosti](../../metody/6-ekonomika/doba-navratnosti.md),
[Očekávaná hodnota](../../metody/2-rozhodovani/ocekavana-hodnota.md) a
[Monte Carlo simulace](../../metody/1-nejistota/monte-carlo.md), krok 2 kruhu (`/rozhodni`).

**Všechna čísla jsou vymyšlená** pro přednášku, na příkladu webu cleverpujcky.cz.

## Rozhodovací otázka

Máme 40 hodin. Dát je do lepší kalkulačky a stránky „půjčka na auto“ (15 + 25 hodin), nebo do celé série článků
z finanční gramotnosti (40 hodin)?

## Vstupy

Šance, že projekt zabere, jsou z vlastní historie podobné práce.

| Projekt | Hodiny (× 800 Kč) | Šance, že zabere | Přínos po rozjezdu | Rozjezd |
|---|---|---|---|---|
| Kalkulačka | 15 h (12 000 Kč) | 75 % (3 ze 4 podobných úprav) | 1 500 až 4 000 Kč měsíčně | od 2. měsíce |
| Půjčka na auto | 25 h (20 000 Kč) | 40 % na 1. stránku (2 z 5) | z [příkladu 1](../pujcka-na-auto/), typicky 6,3 tisíce měsíčně | 2 až 8 měsíců |
| Série článků | 40 h (32 000 Kč) | 80 % (4 z 5 podobných sérií) | 7 000 až 17 000 Kč měsíčně | začne za 5 až 9 měsíců, plně o půl roku později |

Série je deset článků, ne jedna stránka, proto je spolehlivější (stejný princip jako „plán“ v příkladu 1).

## Postup

Stejná simulace jako v příkladu 1, jen po měsících na dva roky dopředu a pro obě možnosti. V každém scénáři
se sčítá přínos minus náklady. Pak se spočítá, jak často se možnost vrátí do roka a jaký je průměrný zisk
po roce a po dvou letech.

## Výsledek

| Možnost | Vrátí se do roka | Průměrný zisk po roce | Po dvou letech |
|---|---|---|---|
| Kalkulačka + auto | 60 % scénářů, nejspíš za 7 měsíců | +18 tisíc Kč | +76 tisíc Kč |
| Série článků | 33 % scénářů | −8 tisíc Kč | +106 tisíc Kč |

Do roka vede kalkulačka + auto, za dva roky se pořadí otočí.

**Rozhodnutí:** záleží, kdy to potřebuješ zpátky. Do roka kalkulačka + auto, na dva roky série článků.
Simulace nepočítá s tím, že série posílí ostatní stránky (odkazy, autorita), ani s kanibalizací.
To řeší krok 3 (`/proverit`).

## Jak to spustit

```bash
python3 porovnani.py
```

Stačí Python 3, žádné další knihovny. Vypíše výsledky a uloží `vysledek.html` s grafem průměrného zisku v čase.
Vstupy změníš nahoře ve skriptu (`AUTO`, `PROJECTS`, `RATE`, `CAPACITY`).
