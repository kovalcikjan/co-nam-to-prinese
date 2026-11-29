# Lineární a celočíselné programování

**Oblast 5 · Optimalizace zdrojů** · otázka oblasti: *Jak rozdělit čas a peníze?*

## Jednou větou

**Co se vejde do hodin nebo rozpočtu.** Zadáš cíl, třeba největší přínos, a omezení, třeba 40 hodin a rozpočet. Výpočet najde nejlepší kombinaci, zvládne to i Excel Solver.

## Do hloubky

**Jak to funguje uvnitř.** Úlohu zapíšeš ze tří částí. Rozhodnutí: projekt dělat, nebo nedělat, případně kolik korun dát do kampaně. Cíl: součet přínosů, který má být co největší. Omezení: hodin nejvýš 40, rozpočet nejvýš tolik a tolik. Lineární znamená, že se všechno jen sčítá a násobí stálým číslem: dvě stránky stojí dvakrát tolik hodin co jedna. Celočíselné znamená, že rozhodnutí smí být jen celé číslo, třeba 0 nebo 1, protože půlku kalkulačky neuděláš. Program, kterému se říká řešič (solver), pak najde kombinaci s nejlepším cílem, která splní všechna omezení.

**Proč nestačí seřadit projekty podle přínosu.** Když bereš projekty od nejlepšího, dokud nedojdou hodiny, může ti zbýt kapacita, do které se už nic nevejde. Nebo vynecháš dvojici menších projektů, která je dohromady lepší než jeden velký. Říká se tomu problém batohu: co naskládat do omezeného místa. Kombinací přibývá rychle, ze tří projektů je jich 8, z dvaceti přes milion. Řešič je neprochází všechny, chytře vynechá ty, které nemůžou vyhrát (metoda větví a mezí).

**Jak číst výsledek.** Řešič vrátí nejlepší kombinaci a u lineární úlohy i stínové ceny: kolik by přidala jedna hodina nebo koruna navíc. Když hodina navíc přinese víc, než stojí, vyplatí se kapacitu přikoupit (třeba externistu). Nech si ukázat i druhou a třetí nejlepší kombinaci. Když se liší jen málo, rozhodují spíš nejisté vstupy než výpočet.

**Předpoklady.** Přínosy možností se sčítají: projekty se navzájem neposilují ani si nekradou návštěvy. Každý přínos je jedno číslo, obvykle průměr ze simulace, takže výpočet nevidí riziko. A další koruna přinese stejně jako ta předchozí. Když přínos s dalšími penězi klesá (rozpočet v kanálu), potřebuješ nelineární optimalizaci nebo marginální analýzu.

**Varianty.** Úloha s rozhodnutími ano, nebo ne (výběr projektů). Smíšená úloha, kde je část rozhodnutí celá a část plynulá (které kampaně spustit a kolik do nich dát). Víc cílů s pořadím důležitosti, třeba zisk a počet nových návštěv (goal programming). Robustní a stochastické programování, když jsou vstupy nejisté.

**Nástroje.** Excel Solver (v české verzi Řešitel, doplněk je potřeba jednou zapnout), Google Sheets s doplňkem Solver. V Pythonu `scipy.optimize.linprog` a `scipy.optimize.milp`, knihovny `PuLP` nebo OR-Tools od Googlu. U pár projektů stačí projít všechny kombinace (`itertools`).

*Lineární programování popsal Leonid Kantorovič v roce 1939. Simplexovou metodu, kterou řešiče používají dodnes, vymyslel George Dantzig v roce 1947.*

## Kdy použít

- Když vybíráš kombinaci projektů nebo rozděluješ rozpočet s pevnými omezeními (hodiny, peníze, lidé).
- Když je možností tolik, že je v hlavě neporovnáš.

## Kdy ne

- Když jsou přínosy tak nejisté, že optimalizace jednoho čísla klame. Pak přidej robustní optimalizaci.

## Co potřebuješ

- Seznam možností s přínosem a nároky (hodiny, peníze).
- Omezení: kolik hodin, jaký rozpočet, co musí být splněno.

## Postup s AI

1. Sepiš možnosti, jejich přínos a nároky.
2. Napiš AI cíl (třeba největší očekávaný přínos) a omezení.
3. Nech najít nejlepší kombinaci. U pár projektů stačí projít všechny kombinace, u větších Excel Solver nebo knihovna.
4. Nech ukázat i druhou a třetí nejlepší kombinaci a jak moc jsou horší.

## Příklad z marketingu

**Situace.** Na srovnávači půjček máš na příští měsíc 40 hodin. Ve hře jsou tři projekty: lepší kalkulačka (15 hodin), stránka „půjčka na auto“ (25 hodin) a série článků z finanční gramotnosti (40 hodin). Které udělat?

**Vstupy.**

| Vstup | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Kapacita | 40 hodin (× 800 Kč) | plán na měsíc |
| Kalkulačka | 15 h; průměrný zisk po roce +10 tisíc Kč, po dvou letech +34 tisíc | simulace z ukázky 6, zabere ve 3 ze 4 |
| Půjčka na auto | 25 h; po roce +8 tisíc, po dvou letech +42 tisíc | simulace z ukázky 1 a 6, na 1. stránku ve 2 z 5 |
| Série článků | 40 h; po roce −8 tisíc, po dvou letech +106 tisíc | simulace z ukázky 6, zabere ve 4 z 5 |

Zisk je průměr z 10 000 scénářů po odečtení nákladů (hodiny × 800 Kč).

**Výpočet.** Každý projekt dostane hodnotu 1 (dělám), nebo 0 (nedělám). Cíl: součet průměrných zisků co největší. Omezení: 15 × kalkulačka + 25 × auto + 40 × série ≤ 40 hodin. Ze tří projektů je 8 kombinací, do 40 hodin se vejde pět (i „nedělat nic“). Výpočet je projde dvakrát: jednou s cílem „zisk po roce“, jednou „zisk po dvou letech“.

**Výsledek.** S cílem „zisk po roce“ vyhraje kalkulačka + auto (+18 tisíc), druhá je samotná kalkulačka (+10 tisíc). Série je jediná v minusu (−8 tisíc), tedy horší než nedělat nic. S cílem „zisk po dvou letech“ vyhraje série (+106 tisíc) před kalkulačkou s autem (+76 tisíc).

**Rozhodnutí.** Omezení zůstalo stejné, změnil se cíl, a s ním i vítěz. Do cíle proto napiš, co opravdu potřebuješ. Když navíc platí, že se práce musí do roka vrátit aspoň v polovině scénářů, série vypadne (vrátí se ve 33 ze 100) a vyhraje kalkulačka + auto (60 ze 100), i s cílem na dva roky. Tři projekty spočítáš v hlavě, u dvaceti už potřebuješ řešič.

**Stejně se dá počítat:**
- PPC: které kampaně zapnout a kolik jim dát, když máš denní rozpočet a každá kampaň má minimum a strop (třeba podle poptávky).
- Obsah: které články z návrhu na čtvrtletí napsat, když máš 120 hodin copywritera a 30 hodin grafika.
- E-shop: které produkty dát na osm pozic v newsletteru, aby přinesly největší marži.

*Čísla jsou vymyšlená pro ilustraci, vycházejí ze simulace v [příkladu Tři projekty](../../priklady/tri-projekty/).*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Co chceš dostat co nejvyšší a za jaké období? (zisk za rok, konverze za čtvrtletí, návštěvy)
2. Z jakých možností vybíráš a kolik každá stojí hodin a peněz? (kalkulačka 15 h, série 40 h)
3. Kolik každá možnost přinese? Ideálně rozpětí nebo výsledek simulace. Odkud to číslo je?
4. Jaká máš omezení? (40 hodin, rozpočet 50 000 Kč, jeden grafik, termín)
5. Dá se možnost udělat jen celá, nebo i po částech? (stránka jen celá, kampaň dostane libovolnou částku)
6. Závisí možnosti na sobě? (jedna bez druhé nedává smysl, dvě se vylučují, kradou si návštěvy)
7. Musí plán splnit ještě něco? (vrátit se do roka, aspoň jeden projekt pro značku)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Výpočet je přesný, vstupy ne. Výsledek ber jako návrh.
- Zapiš všechna omezení. Co nezadáš, výpočet nebere v úvahu.

## Související metody

- [Portfolio optimalizace](../5-optimalizace/portfolio.md): mix jistých malých výher a velkých sázek
- [Robustní optimalizace](../5-optimalizace/robustni-optimalizace.md): plán, který vydrží chybu v odhadech
- [Opportunity cost](../6-ekonomika/opportunity-cost.md): co neuděláme, když uděláme tohle

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Lineární a celočíselné programování.

Mám tyto možnosti s přínosem a nároky: [tabulka]. Omezení: [hodiny, rozpočet, další]. Najdi kombinaci s nejvyšším očekávaným přínosem, která omezení splní, a ukaž i další dvě nejlepší kombinace.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda linearni-programovani
```
