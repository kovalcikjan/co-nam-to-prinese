# Korelace versus kauzalita

**Oblast 3 · Měření skutečného dopadu** · otázka oblasti: *Kolik z toho je naše zásluha?*

## Jednou větou

**Růst po kampani není automaticky jejím důsledkem.** Dvě věci rostou zároveň, ale jedna nemusí způsobovat druhou. Prodeje mohly vzrůst kvůli sezóně, ne kvůli kampani.

## Do hloubky

**Jak to funguje uvnitř.** Korelace znamená, že se dvě čísla hýbou spolu: když roste jedno, roste i druhé. Kauzalita znamená, že jedno způsobuje druhé: bez tvého zásahu by výsledek byl jiný. Korelaci vidíš v datech přímo, kauzalitu ne, protože svět bez kampaně nikdy nezměříš. Metoda proto není výpočet, ale postup: ke každému „po kampani to vzrostlo“ vypíšeš jiná vysvětlení a u každého hledáš, jak ho ověřit nebo vyloučit.

**Pět běžných falešných příčin.** Společná příčina: sezóna zvedne zároveň rozpočet kampaně i prodeje. Obrácená příčina: ne kampaň zvedla poptávku, ale poptávka kampaň (víc lidí hledá značku, a tak víc kliká i na reklamu na značku). Návrat k průměru: po výjimečně slabém měsíci přijde lepší i bez zásahu, a zasahuje se právě po slabém měsíci. Výběr: upravíš jen nejsilnější stránky nebo měříš jen lidi, kteří reklamu viděli, a ti by často koupili i tak. Náhoda: čím víc metrik sleduješ, tím víc jich náhodou vzroste.

**Proč nestačí intuice.** Pořadí v čase vypadá jako příčina: nejdřív kampaň, pak růst. Příběh je přesvědčivý a mozek vezme první vysvětlení, které sedí. Reklamní systémy dělají totéž: připíšou si konverzi každého, kdo reklamu viděl nebo na ni klikl, i když by nakoupil i bez ní.

**Jak poznat kauzalitu.** Nejsilnější důkaz je experiment s náhodným rozdělením (A/B test, holdout). Bez něj pomůže srovnatelná skupina, na kterou jsi nesáhl (difference-in-differences), model toho, co by bylo bez zásahu (CausalImpact), nebo aspoň stejné období loni. Věrohodnost zvýší i jasný mechanismus (umíš říct, jak přesně zásah výsledek způsobil) a „dávka“: větší zásah, větší efekt.

**Předpoklady.** Seznam jiných vysvětlení je jen tak dobrý jako tvoje znalost toho, co se dělo: updaty Googlu, akce konkurence, změny cen, výpadky měření. Co nevíš, nevyloučíš. Proto se vyplatí vést deník změn a událostí.

**Varianty.** Kauzální graf (DAG): nakreslíš šipky, co co ovlivňuje, a uvidíš, co musíš při srovnání pohlídat. Přirozený experiment: situace, kdy změna náhodou zasáhla jen část lidí nebo regionů, třeba výpadek reklamy v jednom kraji.

**Nástroje.** Výpočet není potřeba. Pomůže Search Console a Google Trends (stejné období loni), poznámky (anotace) v grafech GA4, historie změn v Google Ads, přehled updatů v Google Search Status Dashboard a vlastní deník změn webu.

## Kdy použít

- Pokaždé, když vidíš „po kampani to vzrostlo“.
- Když reportuješ výsledky klientovi.

## Kdy ne

- Když máš čistý experiment s náhodným rozdělením. Ten příčinu řeší sám.

## Co potřebuješ

- Data před změnou a po ní.
- Seznam všeho, co se ve stejné době dělo (sezóna, update, jiné kampaně, ceny).

## Postup s AI

1. Popiš AI, co se změnilo a co jsi udělal.
2. Nech vypsat všechna jiná vysvětlení růstu.
3. U každého se zeptej, jak ho ověřit nebo vyloučit.
4. Výsledek formuluj opatrně („vzrostlo po kampani“), dokud nemáš srovnání.

## Příklad z marketingu

**Situace.** Na srovnávači půjček jsi v polovině února přepsal stránku „půjčka na auto“. V březnu měla o 30 % víc kliků z Googlu než v únoru. Do reportu se chystá věta „přepis přinesl +30 %“.

**Vstupy.** Kliky a pozice ze Search Console za posledních 16 měsíců, deník změn webu, hledanost tématu (Google Trends, Ahrefs), přehled updatů Googlu.

**Jiná vysvětlení.**

| Jiné vysvětlení | Jak ho ověřit | Co ukázala data |
|---|---|---|
| Sezóna: na jaře se víc kupují auta | stejné měsíce loni v Search Console, Google Trends | potvrzeno: loni březen proti únoru +22 % bez jakékoli změny |
| Update Googlu | Google Search Status Dashboard, stránky webu, na které nikdo nesáhl | vyloučeno: žádný velký update, ostatní stránky beze změny |
| Návrat k průměru | předchozí měsíce stránky | vyloučeno: prosinec až únor byly běžné |
| Jiná změna ve stejné době | deník změn webu | nejasné: týden po přepisu přibyl odkaz z homepage |
| Chyba v měření | stejné období v GA4 a v Search Console | vyloučeno: obě ukazují podobný růst |

**Výsledek.** Většinu růstu vysvětluje sezóna. Kdyby březen bez přepisu vyrostl jako loni (+22 %), na přepis zbývá zhruba 7 % (1,30 / 1,22). A o ty se ještě dělí s novým odkazem z homepage.

**Rozhodnutí.** Do reportu napsat „kliky po přepisu vzrostly o 30 %, loni ve stejné době vzrostly o 22 % bez jakékoli změny“, ne „přepis přinesl +30 %“. Kdo chce vědět, kolik přepisy opravdu přinášejí, ať příště přepíše jen část podobných stránek a zbytek nechá jako kontrolu (difference-in-differences).

**Stejně se dá postupovat:**
- PPC: „Po zvýšení rozpočtu na značku vzrostly tržby.“ Možná ale lidi víc hledali značku kvůli televizní reklamě a rozpočet jen sledoval poptávku.
- E-mail: „Odběratelé newsletteru nakupují dvakrát častěji.“ K odběru se ale hlásí hlavně ti, kdo už nakupují.
- Sociální sítě: „Po virálním příspěvku vzrostly objednávky.“ Ve stejném týdnu ale běžela sleva.

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Co se změnilo, o kolik a za jaké období? (kliky na stránku „půjčka na auto“, březen +30 % proti únoru)
2. Co přesně jsi udělal a kdy? (přepis stránky v polovině února)
3. Jak to vypadalo ve stejném období loni a v měsících před změnou? (export ze Search Console)
4. Co dalšího se ve stejné době dělo? (sezóna, update Googlu, kampaně, slevy, změny cen, výpadky měření)
5. Sahal ve stejné době na web nebo kampaně ještě někdo jiný? (deník změn, kolega z PPC)
6. Máš něco podobného, na co jsi nesáhl? (podobné stránky, jiný trh, jiná kategorie)
7. K čemu výsledek poslouží? (report klientovi, rozhodnutí o dalších přepisech)

Pak AI shrne, co ví a co ne, nechá tě to potvrdit a teprve potom sestaví výstup: tabulku jiných vysvětlení a jak každé ověřit.

## Na co si dát pozor

- Sezóna, updaty vyhledávače a návrat k průměru vypadají jako úspěch.
- Čím víc metrik sleduješ, tím víc náhodných souvislostí najdeš.

## Související metody

- [Kauzální grafy (DAG)](../7-systemy/kauzalni-grafy.md): nakresli, co co ovlivňuje, než začneš měřit
- [Difference-in-Differences](../3-mereni-dopadu/difference-in-differences.md): srovnat změnu se srovnatelnou kontrolní skupinou
- [Časové řady](../3-mereni-dopadu/casove-rady.md): trend, sezónnost a mimořádné události

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Korelace versus kauzalita.

Po [co jsem udělal] se změnilo [co]. Vypiš všechna jiná možná vysvětlení té změny a ke každému napiš, jak ho ověřit nebo vyloučit.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Drž se mého konkrétního případu, ne obecných rad. Na konci jednou větou napiš, co z toho plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda korelace-vs-kauzalita
```
