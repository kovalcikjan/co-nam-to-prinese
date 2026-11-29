# CausalImpact

**Oblast 3 · Měření skutečného dopadu** · otázka oblasti: *Kolik z toho je naše zásluha?*

## Jednou větou

**Když kontrolní skupina chybí, model ji poskládá z jiných řad.** Model z dat, která tvoje změna neovlivnila, odhadne, jak by to vypadalo bez ní. Rozdíl proti skutečnosti je tvůj efekt.

## Do hloubky

**Jak to funguje uvnitř.** Model se na období před změnou naučí, jak tvoje řada souvisí se srovnávacími řadami, třeba návštěvy e-shopu s hledaností oboru a s návštěvami na jiném trhu. Po změně z vývoje srovnávacích řad předpovídá, kolik by bylo bez zásahu. Tomu se říká protifaktický odhad: svět, kde se změna nestala. Rozdíl mezi skutečností a touto předpovědí je efekt, den po dni i sečtený za celé období po změně.

**Co je uvnitř modelu.** Bayesovský model časové řady, který v jednom spojí trend, sezónnost a váhy srovnávacích řad. Sám vybere, které srovnávací řady pomáhají, a výsledek dá jako rozpětí, ne jedno číslo.

**Proč nestačí srovnání před a po.** Srovnání před a po připíše změně všechno, co se mezitím stalo. Srovnávací řady zachytí sezónu, růst trhu i update Googlu, pokud zasáhly i je, a model je odečte.

**Jak číst výsledek.** Výstup má tři grafy: skutečnost proti předpovědi bez změny, rozdíl po dnech a rozdíl sečtený. Hlavní čísla jsou efekt celkem a v procentech, jeho 95% rozpětí a pravděpodobnost, že jde o skutečný efekt. Když rozpětí obsahuje nulu, data efekt od náhody neodliší.

**Předpoklady.** Srovnávací řady změna neovlivnila. Vztah mezi nimi a tvou řadou z doby před změnou platí i po ní. Historie před změnou je dost dlouhá, aby model poznal sezónu (ideálně rok a víc). Ve stejné době nepřišlo nic, co zasáhlo jen tvou řadu. Model si to sám neohlídá, proto ho nejdřív vyzkoušej na datech před změnou: předpověď posledních týdnů musí sedět.

**Varianty.** Syntetická kontrola: srovnání poskládané z vážené směsi jiných regionů nebo webů. Předpovědní model naučený jen na datech před změnou, bez srovnávacích řad (slabší, nevidí, co se mezitím stalo na trhu). Difference-in-differences, když máš jasnou kontrolní skupinu.

**Nástroje.** Knihovna CausalImpact od Googlu pro jazyk R, pro Python existují přepisy (třeba `tfcausalimpact`). Tvoji řadu dá Search Console nebo GA4, srovnávací řady Google Trends, jiný trh nebo sekce webu, na kterou změna nesáhla.

*Knihovnu zveřejnil Google v roce 2014 (Kay Brodersen a kolegové), původně k měření dopadu reklamních kampaní.*

## Kdy použít

- Když jsi změnil celý web nebo celou kampaň a kontrolní skupina není.
- Když máš jiná data, která změna neovlivnila (jiný trh, hledanost oboru).

## Kdy ne

- Když se i srovnávací data změnila kvůli tvému zásahu.
- Když máš krátkou historii před změnou.

## Co potřebuješ

- Dlouhou řadu dat před změnou a po ní.
- Jednu nebo víc srovnávacích řad, které změna neovlivnila, ale normálně se hýbou podobně.

## Postup s AI

1. Dej AI svou řadu a srovnávací řady.
2. Nech ji napsat skript s open-source knihovnou CausalImpact nebo podobným modelem.
3. Model odhadne, jak by to vypadalo bez změny.
4. Rozdíl proti skutečnosti je tvůj efekt, i s rozpětím.

## Příklad z marketingu

**Situace.** E-shop 1. září přestavěl strukturu kategorií na české verzi webu. Změna zasáhla všechny stránky, kontrolní skupina tedy není. Slovenská verze stejného e-shopu zůstala beze změny. Kolik návštěv přestavba přinesla?

**Vstupy.**

| Krok | Hodnota | Odkud |
|---|---|---|
| Návštěvy české verze z Googlu po týdnech | rok před změnou a 12 týdnů po ní | Search Console |
| Srovnávací řada 1: návštěvy slovenské verze z Googlu | stejné období, změna se jí netýká | Search Console |
| Srovnávací řada 2: hledanost oboru v Česku | stejné období | Google Trends |
| Test modelu na datech před změnou | posledních 8 týdnů před změnou předpověděl s odchylkou do 3 % | model |
| Návštěvy české verze za 12 týdnů před změnou a po ní | 90 000 a 108 000 (+20 %) | Search Console |

**Výpočet.** Model se na roce před změnou naučí, jak české návštěvy souvisí se slovenskými a s hledaností oboru. Pro 12 týdnů po změně z nich předpoví, kolik by česká verze měla bez přestavby: 96 000 návštěv (95% rozpětí 89 000 až 103 000). Efekt = skutečnost − předpověď = 108 000 − 96 000 = 12 000 návštěv.

**Výsledek.** Přestavba přinesla zhruba 12 000 návštěv navíc za 12 týdnů, tedy +12,5 % proti tomu, co by bylo bez ní (rozpětí 5 000 až 19 000, tedy +5 až +20 %). Rozpětí neobsahuje nulu, efekt je nejspíš skutečný. Srovnání před a po by ukázalo +20 % a přestavbě by připsalo i růst trhu, který zvedl i slovenskou verzi.

**Rozhodnutí.** Strukturu nechat a nasadit ji i na slovenské verzi. Česká verze se přestavbou sama změnila, jako srovnání se proto nehodí. Srovnávací řady vybrat předem (třeba hledanost oboru na Slovensku) a ověřit je na datech před změnou.

**Stejně se dá počítat:**
- PPC: vypnutí reklamy na značku v celé zemi (srovnávací řady: hledanost značky v Google Trends, jiný trh).
- E-mail: nový uvítací e-mail pro všechny nové odběratele (srovnávací řada: objednávky lidí, kteří e-maily neodebírají).
- Sociální sítě: velká kampaň na Instagramu jen v Česku (srovnávací řada: návštěvy ze Slovenska).

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Co jsi změnil, kdy přesně a na co to mohlo mít vliv? (struktura kategorií 1. září, návštěvy z Googlu)
2. Jakou řadu chceš vyhodnotit a jak dlouhá je historie před změnou? (týdenní návštěvy, aspoň rok)
3. Které řady změna určitě neovlivnila, ale normálně se hýbou podobně? (jiný trh, hledanost oboru v Google Trends)
4. Stalo se ve stejné době ještě něco, co zasáhlo jen tvou řadu? (kampaň, sleva, update Googlu, výpadek měření)
5. Jak dlouhé období po změně chceš vyhodnotit? (12 týdnů; změny ve vyhledávání se usazují pomalu)
6. Chceš výsledek v korunách? Kolik má jedna návštěva nebo konverze hodnotu?

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit, model nejdřív vyzkouší na datech před změnou a teprve potom počítá.

## Na co si dát pozor

- Výsledek stojí a padá na srovnávacích řadách. Když se chovají jinak, efekt je špatně.
- Je to statistický model, ne experiment. Ber výsledek jako dobrý odhad, ne jako důkaz.

## Související metody

- [Časové řady](../3-mereni-dopadu/casove-rady.md): trend, sezónnost a mimořádné události
- [Difference-in-Differences](../3-mereni-dopadu/difference-in-differences.md): srovnat změnu se srovnatelnou kontrolní skupinou
- [Prediktivní modely](../4-predikce/prediktivni-modely.md): kolik poptávky a tržeb přijde samo

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou CausalImpact.

Změnil jsem [co] k datu [datum] a kontrolní skupinu nemám. Mám tato data před změnou a po ní: [data] a srovnávací řady, které změna neovlivnila: [data]. Odhadni, jak by to vypadalo bez změny, a spočítej efekt jako rozpětí.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda causalimpact
```
