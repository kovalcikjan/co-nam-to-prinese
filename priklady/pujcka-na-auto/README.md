# Příklad 1: Kolik přinese stránka „půjčka na auto“?

Ukázka 1 z přednášky (slidy 11 až 14). Metody [Monte Carlo simulace](../../metody/1-nejistota/monte-carlo.md),
[Odhad podle referenční třídy](../../metody/1-nejistota/referencni-trida.md) a
[Analýza citlivosti](../../metody/1-nejistota/analyza-citlivosti.md), krok 1 kruhu (`/odhadni`).

**Všechna čísla jsou vymyšlená** pro přednášku, na příkladu webu cleverpujcky.cz.

## Rozhodovací otázka

Vyplatí se napsat novou srovnávací stránku „půjčka na auto“ za 25 hodin práce (20 000 Kč)?

## Vstupy (rozpětí: nejméně, nejčastěji, nejvíc)

| Krok | Rozpětí |
|---|---|
| Dostaneme se na 1. stránku Googlu? | šance 40 % (z 5 podobných stránek se tam dostaly 2) |
| Hledanost tématu za měsíc | 4 000 až 10 000, nejčastěji 7 000 |
| CTR na 1. stránce | 4 až 12 %, nejčastěji 8 % (mimo 1. stránku 0 až 0,6 %) |
| Proklik na partnera | 15 až 29 %, nejčastěji 22 % |
| Schválení žádosti | 4 až 8 %, nejčastěji 6 % |
| Provize za schválený úvěr | 600 až 1 200 Kč, nejčastěji 900 Kč |
| Náklady | 25 hodin × 800 Kč = 20 000 Kč |

Nejčastější hodnota leží uprostřed každého rozpětí. Proto číslo z hlavy odpovídá tomu, co stránka typicky
vydělá, když se na 1. stránku dostane.

## Postup

Roční přínos = hledanost × 12 × CTR × proklik × schválení × provize. Program 10 000krát hodí kostkou, jestli se
stránka dostane na 1. stránku (vyjde ve 2 případech z 5), z každého rozpětí vylosuje hodnotu a spočítá rok.
Pak hýbe vždy jedním předpokladem, aby ukázal, co nejvíc rozhoduje. Nakonec stejně spočítá 5, 10 a 20 stránek.

## Výsledek

| | |
|---|---|
| Číslo z hlavy | kolem 80 tisíc Kč, tiše počítá s tím, že stránka vyjde |
| Na 1. stránku se dostane | ve 40 ze 100 scénářů, když ano, typicky 75 tisíc Kč |
| Náklady se nevrátí | v 60 ze 100 scénářů |
| Víc než z hlavy | v 17 ze 100, ve 23 vyjde, ale vydělá méně |
| Co nejvíc hýbe výsledkem | 1. stránka: mimo ni 3 tisíce, na ní 80 tisíc; ostatní předpoklady jen 58 až 102 tisíc |
| Jedna stránka, nebo plán | 1 stránka prodělá v 60 ze 100, 10 témat z jednoho klastru v 15 ze 100 |

**Rozhodnutí:** jedna stránka je sázka, plán je investice. Neschvaluj jednu stránku, ale sérii témat.
Pozor: výpočet předpokládá, že stránky na sobě nezávisí. Na jednom webu závisí (když Google webu nevěří,
nevyjde žádná), takže skutečné riziko série je vyšší.

## Jak to spustit

```bash
python3 simulace.py
```

Stačí Python 3, žádné další knihovny. Vypíše výsledky a uloží `vysledek.html` s grafem.
Vstupy změníš nahoře ve skriptu v `INPUTS`.
