# Clustering

**Oblast 4 · Predikce a strojové učení** · otázka oblasti: *Co nás nejspíš čeká?*

## Jednou větou

**Skupiny klíčových slov, zákazníků a příležitostí.** Algoritmus sám najde skupiny podobných věcí, aniž bys je předem určoval. Třeba témata klíčových slov nebo typy zákazníků podle chování.

## Do hloubky

**Jak to funguje uvnitř.** Každá položka se převede na řadu čísel. U zákazníků třeba počet nákupů, útrata a dny od posledního nákupu. U klíčových slov buď význam (embedding: AI převede text na čísla tak, že slova s podobným významem leží blízko sebe), nebo shoda výsledků v Googlu. Algoritmus pak hledá skupiny položek, které jsou blízko sebe a daleko od ostatních. Nejznámější je k-means: zvolíš počet skupin, algoritmus rozmístí jejich středy, každou položku přiřadí k nejbližšímu středu, středy posune doprostřed jejich položek a opakuje to, dokud se přiřazení mění.

**Klíčová slova podle SERPu.** Pro SEO je užitečnější shoda výsledků vyhledávání (SERP) než podobnost slov. Dvě slova patří na jednu stránku, když pro ně Google ukazuje z velké části stejné stránky, třeba aspoň 3 stejné URL v top 10 (práh volíš ty). Tak poznáš, že slova se stejným záměrem chtějí jednu stránku a slova podobná jen na pohled dvě.

**Jak zvolit počet skupin.** Zkus několik variant (u zákazníků třeba 4 až 8 skupin, u klíčových slov různé prahy shody) a porovnej je. Pomůže graf, ve kterém je vidět, od kolika skupin už další skupina rozdělení skoro nezlepší (metoda lokte). Rozhoduje ale, kolik skupin dokážeš obsloužit: deset e-mailových segmentů, nebo sto stránek.

**Jak číst výsledek.** U každé skupiny se dívej na velikost, typického zástupce a součet hledanosti nebo tržeb. Číselné měřítko kvality existuje (silhouette skóre: o kolik je položka blíž své skupině než té sousední), ale hlavní test je praktický: dá se s každou skupinou udělat jiné rozhodnutí?

**Předpoklady.** Výsledek závisí na tom, jaké vlastnosti do výpočtu dáš. Vlastnosti musí mít podobnou škálu, jinak útrata v korunách přehluší počet nákupů (proto se převádějí na stejné měřítko, tzv. standardizace). K-means navíc čeká zhruba kulaté a podobně velké skupiny.

**Varianty.** Hierarchické shlukování: strom skupin, ve kterém si vybereš, kde ho „říznout“. DBSCAN a HDBSCAN: najdou skupiny libovolného tvaru a položky, které nikam nepatří, nechají stranou. RFM segmentace: bez algoritmu, zákazníci se dělí podle toho, jak nedávno, jak často a za kolik nakupují.

**Nástroje.** Python (`scikit-learn`: `KMeans`, `AgglomerativeClustering`, `DBSCAN`; na význam slov `sentence-transformers` nebo embeddingy přes API jazykového modelu). Výsledky vyhledávání pro shodu SERPu dá DataForSEO, klíčová slova Ahrefs nebo Marketing Miner. Ahrefs má u slov sloupec Parent Topic, podle kterého jde slova hrubě seskupit i bez programu.

## Kdy použít

- Když máš stovky klíčových slov, zákazníků nebo produktů a chceš v nich najít skupiny.
- Na začátku obsahové strategie nebo segmentace.

## Kdy ne

- Když skupiny už znáš a jen do nich řadíš. Pak je to klasifikace.

## Co potřebuješ

- Seznam položek s vlastnostmi (klíčová slova s hledaností, zákazníci s chováním).

## Postup s AI

1. Dej AI seznam položek.
2. Nech je seskupit (podle významu slov, podle chování zákazníků).
3. Nech každou skupinu pojmenovat a popsat jednou větou.
4. Zkontroluj, jestli skupiny dávají smysl, a uprav jejich počet.

## Příklad z marketingu

**Situace.** Na srovnávači půjček chystáš obsahový plán na rok. Z Ahrefs a Marketing Miner máš 2 000 klíčových slov. Kolik stránek z nich má vzniknout a které první?

**Vstupy.**

| Krok | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Klíčová slova | 2 000, dohromady 180 000 hledání měsíčně | Ahrefs, Marketing Miner |
| Top 10 výsledků ke každému slovu | 2 000 × 10 URL | DataForSEO |
| Pravidlo pro jednu stránku | aspoň 3 stejné URL v top 10 | práh volíš ty |
| Stránky, které už máš | 25 | Search Console |

**Výpočet.** Program porovná každou dvojici slov, zhruba 2 miliony dvojic, a slova se 3 a více shodnými URL spojí do skupin. AI pak každou skupinu pojmenuje podle nejhledanějšího slova a přiřadí k ní stávající stránku, pokud nějaká sedí.

**Výsledek.** Z 2 000 slov vznikne 140 skupin, tedy 140 kandidátů na stránku, ne 2 000. Šest největších drží 41 % hledanosti:

| Skupina | Slov | Hledání měsíčně | Stránku máme? | Co s ní |
|---|---|---|---|---|
| Rychlá půjčka | 180 | 38 000 | ano | udržovat, hlídat pozice |
| Refinancování a konsolidace | 120 | 14 000 | ano, dvě | sloučit do jedné |
| Půjčka na auto | 64 | 7 000 | ne | nová stránka |
| Půjčka na rekonstrukci | 70 | 6 000 | ne | nová stránka |
| Kalkulačka půjčky | 40 | 5 000 | ne | nástroj místo článku |
| Co je RPSN | 35 | 3 000 | ne | článek do poradny |
| Ostatních 134 skupin | 1 491 | 107 000 | u 22 ano | seřadit podle přínosu |

Dvě stávající stránky o refinancování a konsolidaci padly do jedné skupiny: Google pro ně ukazuje stejné výsledky, takže se navzájem perou o pozice.

**Rozhodnutí.** Obsahový plán stavíš ze skupin, ne ze slov: jedna skupina, jedna stránka. Stránky o refinancování a konsolidaci slouč do jedné a druhou na ni přesměruj. Nové stránky seřaď podle hledanosti a šance na úspěch. První kandidáti jsou auto, rekonstrukce a kalkulačka.

**Stejně se dá počítat:**
- E-shop: zákazníci podle toho, jak často, kolik a jak dávno nakupují; každá skupina dostane jinou komunikaci.
- PPC: hledané výrazy z přehledu vyhledávacích dotazů do reklamních sestav s vlastní reklamou a vstupní stránkou.
- Sociální sítě: komentáře a recenze podle témat, na co si lidé stěžují a co chválí.

*Čísla jsou vymyšlená pro ilustraci. Skupina „půjčka na auto“ navazuje na [ukázku Půjčka na auto](../../priklady/pujcka-na-auto/), kalkulačka na [ukázku Tři projekty](../../priklady/tri-projekty/).*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Co chceš seskupit a k čemu skupiny použiješ? (klíčová slova pro obsahový plán, zákazníky pro e-maily)
2. Kolik položek máš a odkud? (2 000 slov z Ahrefs, 30 000 zákazníků z e-shopu)
3. Podle čeho mají být dvě položky „podobné“? (stejné výsledky v Googlu, podobný význam, podobné nákupní chování)
4. Kolik skupin zhruba čekáš nebo dokážeš obsloužit? (deset segmentů pro e-maily, sto stránek za rok)
5. Co už máš, k čemu se mají skupiny přiřadit? (stávající stránky, kategorie, segmenty)
6. Co do analýzy nepatří? (značková slova konkurence, testovací objednávky, interní účty)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Algoritmus vždy nějaké skupiny najde, i když v datech nejsou. Kontroluj je selským rozumem.
- Počet skupin volíš ty. Zkus víc variant.

## Související metody

- [Klasifikace](../4-predikce/klasifikace.md): šance na úspěch, třeba který článek se dostane do top 10
- [Síťová analýza](../7-systemy/sitova-analyza.md): souvislosti témat, stránek a entit
- [Prediktivní modely](../4-predikce/prediktivni-modely.md): kolik poptávky a tržeb přijde samo

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Clustering.

Tady je seznam [klíčových slov nebo zákazníků] s vlastnostmi: [data]. Seskup je do smysluplných skupin, každou pojmenuj a popiš jednou větou a navrhni, co s každou skupinou dělat.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda clustering
```
