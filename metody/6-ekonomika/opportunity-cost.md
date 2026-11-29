# Opportunity cost

**Oblast 6 · Ekonomika a byznys** · otázka oblasti: *Kdy se nám to vrátí?*

## Jednou větou

**Co neuděláme, když uděláme tohle.** Každá hodina na jednom projektu chybí jinde. Skutečná cena projektu je i přínos nejlepší alternativy, kterou kvůli němu neuděláš.

## Do hloubky

**Jak to funguje uvnitř.** Opportunity cost (náklady obětované příležitosti) je přínos nejlepší alternativy, kterou kvůli projektu neuděláš. Projekt pak neporovnáváš s nulou, ale s ní: skutečný přínos = přínos projektu − přínos nejlepší alternativy za stejné hodiny nebo peníze a za stejné období. Když vyjde záporně, projekt sice vydělává, ale jiná práce by vydělala víc.

**Proč nestačí „vyplatí se to“.** Skoro každý rozumný projekt přinese víc než nulu, a tak projde. U vlastní práce je omezení většinou čas týmu, ne peníze. Když tým platíš tak jako tak, hodiny samy nic navíc nestojí; skutečnou cenou je, co jiného by za ně udělal. Hodinová sazba v kalkulaci je jen hrubá náhrada téhle ceny.

**Jak číst výsledek.** Porovnávej přínos ze stejných zdrojů a za stejné období, nejlépe jako rozpětí. Užitečná je otázka, v kolika scénářích ze 100 projekt porazí nejlepší alternativu. Když se rozpětí hodně překrývají, rozdíl není jistý a rozhodne něco jiného: riziko, rychlost, co se naučíš.

**Předpoklady.** Kapacita je opravdu omezená a projekty si konkurují. Alternativa je reálná: máš na ni lidi i data a dá se začít hned. Přínosy všech možností odhaduješ stejně pečlivě; nadšený odhad vlastního projektu proti střízlivému odhadu alternativy srovnání pokřiví.

**Varianty.** Když je alternativ víc a vejde se jich několik, vybere nejlepší kombinaci lineární programování. Cost of Delay přidá čas: co stojí každý týden odkladu. Seřazení podle přínosu na hodinu dá jednoduché pořadí priorit.

**Nástroje.** Tabulka v Excelu nebo Google Sheets: možnosti v řádcích, hodiny, přínos jako rozpětí, přínos na hodinu. Přínos alternativ odhadneš z podobných stránek v Search Console a GA4, hledanost z Ahrefs nebo Marketing Mineru. Python: stejná simulace jako u Monte Carlo, jen pro všechny možnosti najednou.

## Kdy použít

- Když hodnotíš projekt samotný a vychází dobře.
- Když máš omezenou kapacitu týmu.

## Kdy ne

- Když kapacita není omezená a projekty si nekonkurují.

## Co potřebuješ

- Seznam alternativ, které by šly dělat místo toho.
- Jejich odhadovaný přínos (stačí hrubě).

## Postup s AI

1. Popiš AI projekt a jeho přínos.
2. Nech vypsat, co jiného by šlo za stejné hodiny nebo peníze udělat.
3. Odhadni přínos nejlepší alternativy.
4. Projekt se vyplatí, jen když porazí nejlepší alternativu, ne nulu.

## Příklad z marketingu

**Situace.** Na srovnávači půjček máš na příští dva měsíce 60 hodin práce. Návrh zní: redesign blogu, aby čtenáři víc proklikávali do srovnávače. Odhad přínosu je kladný, jenže za stejných 60 hodin jde napsat 10 nových článků, nebo aktualizovat 15 starých. Co z toho se vyplatí nejvíc?

**Vstupy.**

| Krok | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Kapacita | 60 hodin, tým placený tak jako tak | plán práce |
| Redesign blogu: přínos za rok | 10 000 až 30 000 Kč, nejčastěji 20 000 Kč | proklik z blogu do srovnávače, odhad zlepšení |
| 10 nových článků: přínos za rok | 15 000 až 95 000 Kč, nejčastěji 40 000 Kč | Search Console podobných článků |
| Aktualizace 15 starých článků: přínos za rok | 15 000 až 45 000 Kč, nejčastěji 30 000 Kč | články, které spadly z 1. stránky |

**Výpočet.** Simulace 10 000krát vylosuje přínos všech tří možností a spočítá, jak často redesign porazí nejlepší alternativu. Opportunity cost redesignu je přínos nejlepší z ostatních možností.

**Výsledek.** Redesign přinese v průměru 20 000 Kč, nové články 50 000 Kč, aktualizace 30 000 Kč. Nejlepší alternativou jsou články. Redesign tě tedy ve skutečnosti připraví v průměru o 30 000 Kč, i když sám o sobě vydělává. Články porazí redesign v 98 ze 100 scénářů, aktualizaci v 87 ze 100.

**Rozhodnutí.** Hodiny dát do nových článků, redesign odložit, až se uvolní kapacita. Kdyby se rozpětí článků a aktualizace překrývala víc, rozhodlo by i to, co začne vydělávat dřív.

**Stejně se dá počítat:**
- PPC: hodiny specialisty na nový typ kampaně, nebo na pročištění vyhledávacích dotazů ve stávajících kampaních.
- E-shop: vývojář na nový filtr v kategorii, nebo na zrychlení košíku.
- Sociální sítě: rozpočet na spolupráci s influencerem, nebo stejná částka do placené reklamy s měřitelnými konverzemi.

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. O jakém projektu rozhoduješ a kolik zdrojů spotřebuje? (60 hodin, 30 000 Kč rozpočtu)
2. Co přesně je omezené: hodiny lidí, rozpočet, nebo termín? (jeden copywriter do konce kvartálu)
3. Co jiného by šlo za stejné zdroje udělat? AI navrhne i možnosti, na které nemyslíš.
4. Ke každé možnosti: přínos za stejné období, nejméně, nejčastěji, nejvíc. Odkud to číslo je?
5. Může některá možnost nevyjít? Jak často vyšly podobné věci? (referenční třída)
6. Liší se možnosti v něčem, co čísla nezachytí? (riziko, rychlost, co se naučíš)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Alternativy mají taky nejistotu. Porovnávej rozpětí, ne jen čísla.
- Nejlepší alternativa nemusí být vidět. Nech AI navrhnout i ty, na které nemyslíš.

## Související metody

- [Očekávaná hodnota](../2-rozhodovani/ocekavana-hodnota.md): kolik to přinese, když započítáme šanci na neúspěch
- [Lineární a celočíselné programování](../5-optimalizace/linearni-programovani.md): co se vejde do hodin nebo rozpočtu
- [Cost of Delay](../2-rozhodovani/cost-of-delay.md): co nás stojí každý týden odkladu; s pracností dává pořadí

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Opportunity cost.

Zvažuji [projekt] s přínosem [odhad] za [hodiny nebo peníze]. Vypiš, co jiného by šlo za stejné zdroje udělat, pomoz mi odhadnout přínos nejlepší alternativy a řekni, jestli ji projekt porazí.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda opportunity-cost
```
