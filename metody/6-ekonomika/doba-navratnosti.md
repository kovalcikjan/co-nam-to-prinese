# Doba návratnosti (payback)

**Oblast 6 · Ekonomika a byznys** · otázka oblasti: *Kdy se nám to vrátí?*  
**Krok v kruhu:** 2 Rozhodni (`/rozhodni`)  
**Ukázka z přednášky:** [Tři projekty: návratnost a riziko](../../priklady/tri-projekty/)

## Jednou větou

**Kdy se nám to vrátí.** Za kolik měsíců přínos pokryje náklady. Pro klienta nejsrozumitelnější odpověď a se simulací ji dáš jako rozpětí, ne jedno datum.

## Do hloubky

**Jak to funguje uvnitř.** Měsíc po měsíci sčítáš přínos a odečítáš od něj náklady. Doba návratnosti je první měsíc, kdy tenhle průběžný součet (kumulovaný zisk) přestane být záporný. Při stálém měsíčním přínosu stačí vydělit náklady měsíčním přínosem: 12 000 Kč při 2 500 Kč měsíčně se vrátí za necelých pět měsíců. U SEO ale přínos roste pomalu (náběh), takže prosté dělení návratnost podcení a počítá se po měsících.

**Proč nestačí jedno datum.** Náklady znáš docela přesně, přínos a náběh ne. Když projekt nemusí vyjít, datum z hlavy tiše počítá s tím, že vyjde. Simulace dá místo data dvě čísla: v kolika scénářích ze 100 se projekt vrátí do zvolené lhůty a ve kterém měsíci se typicky vrací.

**Jak číst výsledek.** „Do roka se vrátí v 60 ze 100 scénářů, nejspíš za 7 měsíců“ znamená i to, že ve 40 ze 100 se do roka nevrátí. Typický měsíc se počítá jen ze scénářů, které se do lhůty vrátily, proto ho vždy uváděj spolu s podílem.

**Předpoklady.** Náklady jsou hlavně na začátku a přínos pak přichází průběžně. Návratnost nevidí nic po bodu, kdy se projekt vrátí: projekt, který se vrátí za čtyři měsíce a pak přestane vydělávat, vypadá lépe než projekt, který se vrátí za rok a vydělává pět let. A neřeší, že koruna za rok má menší cenu než dnes.

**Varianty.** Diskontovaná doba návratnosti nejdřív přepočítá přínosy na dnešní koruny (viz NPV), proto vyjde o něco delší. Zisk po pevném horizontu (po roce, po dvou letech) doplní, co návratnost nevidí. U placených kanálů se stejně počítá návratnost CAC: za kolik měsíců marže zákazníka pokryje, co stálo ho získat.

**Nástroje.** Excel nebo Google Sheets: sloupec s měsíci, sloupec s průběžným součtem přínosů minus náklady a první měsíc, kdy je součet kladný. Na simulaci Python se standardní knihovnou. Jak rychle se rozjížděly podobné stránky, vyčteš ze Search Console (prokliky po měsících od zveřejnění), přínos z GA4.

## Kdy použít

- Když klient nebo šéf chce slyšet, kdy se to vrátí.
- Když porovnáváš projekty s různým náběhem.

## Kdy ne

- Jako jediné kritérium. Rychlá návratnost neznamená nejvyšší přínos.

## Co potřebuješ

- Náklady (peníze, nebo hodiny × sazba).
- Měsíční přínos po rozjezdu a jak dlouho trvá náběh, obojí jako rozpětí.

## Postup s AI

1. Dej AI náklady, přínos a náběh v rozpětí.
2. Nech nasimulovat kumulovaný přínos minus náklady po měsících.
3. Nech spočítat, ve kterém měsíci se to nejspíš vrátí a s jakou šancí se to do roka nevrátí.
4. Komunikuj rozpětí: „nejspíš za šest měsíců, s šancí 15 %, že se do roka nevrátí“.

## Příklad z marketingu

**Situace.** Na srovnávači půjček máš 40 hodin práce, tedy 32 000 Kč. Můžeš je dát do lepší kalkulačky a stránky „půjčka na auto“ (15 + 25 hodin), nebo do série deseti článků z finanční gramotnosti (40 hodin). Šéf se ptá: kdy se nám to vrátí?

**Vstupy.**

| Krok | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Náklady každé možnosti | 40 h × 800 Kč = 32 000 Kč | vlastní hodinová sazba |
| Kalkulačka zabere? | 3 ze 4 (75 %) | podobné úpravy webu |
| Kalkulačka: přínos | 1 500 až 4 000 Kč měsíčně, nejčastěji 2 500 Kč, od 2. měsíce | podobné úpravy webu |
| Stránka „půjčka na auto“ | na 1. stránku 2 z 5 (40 %), rozjezd 2 až 8 měsíců | [ukázka 1](../../priklady/pujcka-na-auto/) |
| Série zabere? | 4 z 5 (80 %) | podobné série článků |
| Série: přínos | 7 000 až 17 000 Kč měsíčně, nejčastěji 12 000 Kč | podobné série článků |
| Série: rozjezd | začne za 5 až 9 měsíců, naplno o půl roku později | Search Console podobných sérií |

**Výpočet.** Simulace 10 000krát vylosuje, jestli každý projekt zabere, kolik vydělá a jak dlouho se rozjíždí. Pak měsíc po měsíci na dva roky dopředu sčítá přínos, odečte 32 000 Kč a hledá první měsíc, kdy je součet kladný.

**Výsledek.**

| Možnost | Vrátí se do roka | Průměrný zisk po roce | Po dvou letech |
|---|---|---|---|
| Kalkulačka + auto | v 60 ze 100 scénářů, nejspíš za 7 měsíců | +18 tisíc Kč | +76 tisíc Kč |
| Série článků | ve 33 ze 100 scénářů | −8 tisíc Kč | +106 tisíc Kč |

Série se do roka vrací zřídka, protože začne vydělávat až za 5 až 9 měsíců. Do dvou let se ale vrátí obě možnosti zhruba stejně často (v 84 a 80 ze 100 scénářů) a série pak vydělá v průměru zhruba o 30 tisíc Kč víc.

**Rozhodnutí.** Záleží, kdy to potřebuješ zpátky. Musí se to vrátit do roka? Kalkulačka + auto. Můžeš čekat dva roky? Série článků. Doba návratnosti sama nestačí: řekne, kdy se to vrátí, ne kolik to celkem přinese.

**Stejně se dá počítat:**
- PPC: kampaň na nový produkt (nastavení a první měsíce testů, pak měsíční marže z objednávek).
- E-shop: nové srovnání produktů v kategorii (vývoj, pak víc objednávek každý měsíc).
- E-mail: automatická série pro opuštěný košík (nastavení, pak marže z košíků, které se vrátí).

*Čísla jsou vymyšlená pro ilustraci, celý výpočet je v [příkladu](../../priklady/tri-projekty/).*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Co porovnáváš a kolik to stojí? (40 hodin × sazba, cena nástroje, rozpočet kampaně)
2. Do kdy se to musí vrátit a na jak dlouho dopředu počítat? (do roka, horizont dva roky)
3. Může projekt nevyjít? Jak často vyšly podobné věci? (3 ze 4 podobných úprav)
4. Kolik přinese měsíčně, až se rozjede: nejméně, nejčastěji, nejvíc? Odkud to číslo je?
5. Za jak dlouho začne vydělávat a kdy naplno? (začne za 5 až 9 měsíců, naplno o půl roku později)
6. Jsou i průběžné náklady po spuštění? (údržba, aktualizace obsahu, měsíční poplatek za nástroj)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Návratnost nevidí, co přijde po ní. Doplň ji očekávanou hodnotou.
- U SEO je náběh dlouhý a nejistý. Dej ho jako rozpětí.

## Související metody

- [Monte Carlo simulace](../1-nejistota/monte-carlo.md): spojí rozpětí jednotlivých kroků do tisíců scénářů
- [Diskontované cash flow a NPV](../6-ekonomika/npv.md): koruna za rok má menší cenu než dnes
- [Portfolio optimalizace](../5-optimalizace/portfolio.md): mix jistých malých výher a velkých sázek

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Doba návratnosti (payback).

Projekt [jaký] stojí [náklady]. Po rozjezdu přinese měsíčně [rozpětí] a náběh trvá [rozpětí měsíců]. Nasimuluj kumulovaný přínos minus náklady po měsících a řekni, kdy se to nejspíš vrátí a s jakou šancí se to do roka nevrátí.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda doba-navratnosti
```
