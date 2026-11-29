# Kauzální grafy (DAG)

**Oblast 7 · Modelování systémů** · otázka oblasti: *Co tím ovlivníme jinde?*  
**Krok v kruhu:** 3 Hledej, co ti uniklo (`/proverit`)

## Jednou větou

**Nakresli, co co ovlivňuje, než začneš měřit.** Šipkami nakreslíš, co podle tebe co ovlivňuje: sezóna prodeje, kampaň návštěvy, cena konverze. Hned vidíš, co musíš při měření zohlednit.

## Do hloubky

**Jak to funguje uvnitř.** Body grafu jsou veličiny (sezóna, kampaň, návštěvy, žádosti), šipka znamená „přímo ovlivňuje“. DAG je zkratka pro orientovaný acyklický graf: šipky mají směr a žádná cesta po nich se nevrátí tam, kde začala. Z grafu pak čteš, které cesty mezi zásahem a výsledkem nesou skutečný účinek (vedou po šipkách od zásahu k výsledku) a které jen vyrábějí souvislost (vedou přes společnou příčinu).

**Tři tvary, které stačí znát.** Řetěz: kampaň → návštěvy → žádosti. Návštěvy jsou prostředník, kudy účinek teče, takže je při měření neodečítej. Vidlička: sezóna → kampaň a sezóna → žádosti. Sezóna je společná příčina (matoucí proměnná) a musíš ji zohlednit, jinak kampani připíšeš i sezónu. Srážka: odkazy → 1. stránka Googlu ← kvalita obsahu. Když zkoumáš jen stránky z 1. stránky, vyjde ti, že odkazy a kvalita jdou proti sobě, i když spolu nesouvisí.

**Jak číst výsledek.** Výstupem je seznam: co při měření zohlednit (společné příčiny), co naopak nezohledňovat (prostředníky a společné důsledky) a co z dat zjistit nejde, protože to nemáš. Tam pomůže jen experiment nebo kontrolní skupina.

**Předpoklady.** Graf je hypotéza, ne důkaz. Každá chybějící šipka je tvrzení „tohle na to nemá vliv“. Smyčky (víc obsahu, víc odkazů, víc obsahu) DAG neumí; rozlož je v čase po měsících, nebo použij systémovou dynamiku.

**Varianty.** Diagram smyček pro zpětné vazby (systémová dynamika). Strukturní kauzální model, kde ke každé šipce patří rovnice. Hledání grafu přímo z dat (causal discovery), které ale musí zkontrolovat člověk, který obor zná.

**Nástroje.** Papír, Miro nebo FigJam. DAGitty, webový nástroj, který z nakresleného grafu řekne, co při měření zohlednit. Python: `networkx` na kreslení, `DoWhy` na odhad účinku z grafu a dat.

*Kauzální grafy rozvinul hlavně Judea Pearl v 80. a 90. letech; v roce 2011 za to dostal Turingovu cenu.*

## Kdy použít

- Než začneš měřit dopad, abys věděl, co všechno výsledek ovlivňuje.
- Když se tým neshodne, co je příčina a co důsledek.

## Kdy ne

- Jako důkaz. Graf zachycuje, co si myslíš, a data ho mají ověřit.

## Co potřebuješ

- Výsledek, který tě zajímá, a vše, co ho podle tebe ovlivňuje.

## Postup s AI

1. Řekni AI, jaký výsledek sleduješ a co měníš.
2. Nech nakreslit graf: co ovlivňuje co, šipkami.
3. Doplň, co AI neví (vaše sezóna, jiné kampaně, ceny).
4. Nech říct, na co musíš při měření dát pozor: společné příčiny, které vyrábějí falešné souvislosti.

## Příklad z marketingu

**Situace.** Na srovnávači půjček vyjde v dubnu nová stránka „půjčka na auto“ a ve stejném měsíci se spustí PPC kampaň na stejné téma. Obojí jste načasovali na jaro, protože z minulých let víš, že tehdy hledanost tématu roste. Po třech měsících chceš vědět, kolik žádostí přinesla stránka.

**Graf.** Šipky, na kterých se tým shodl:

```text
sezóna (jaro)            → načasování stránky i kampaně
sezóna (jaro)            → hledanost tématu
hledanost tématu         → organické návštěvy nové i stávající stránky
nová stránka             → organické návštěvy nové stránky
nová stránka             → organické návštěvy stávající stránky „spotřebitelský úvěr“ (sníží je)
PPC kampaň               → placené návštěvy a hledanost značky
návštěvy (všechny)       → žádosti
nabídka poskytovatelů    → žádosti (sazby, schvalování)
```

**Co s tím při měření.**

| Veličina | Role v grafu | Co s ní |
|---|---|---|
| Sezóna | společná příčina zásahu i výsledku (vidlička) | srovnat se stejným obdobím loni, nebo s podobnými stránkami, které se neměnily |
| PPC kampaň | souběžný zásah | v GA4 oddělit placené návštěvy od organických, ideálně kampaň pustit o měsíc později |
| Organické návštěvy nové stránky | prostředník | neodečítat, tudy účinek teče |
| Stávající stránka „spotřebitelský úvěr“ | ztráta jinde (kanibalizace) | počítat žádosti za celé téma, ne jen za novou stránku |
| Nabídka poskytovatelů | vliv jen na výsledek | zapsat změny sazeb, vysvětlí výkyvy |

**Výsledek.** Graf ukázal dvě cesty, které by stránce připsaly cizí zásluhy (sezóna a PPC), a jednu skrytou ztrátu (kanibalizace). Srovnání žádostí za celé téma před a po spuštění by stránce připsalo jaro i kampaň. Počítání jen žádostí z nové stránky by zase nezapočítalo, co vzala stávající stránce.

**Rozhodnutí.** PPC kampaň posunout o měsíc, žádosti počítat za celé téma (nová i stávající stránka) a srovnávat s loňským rokem a se skupinou podobných stránek, které se neměnily ([difference-in-differences](../3-mereni-dopadu/difference-in-differences.md)).

**Stejně se dá kreslit:**
- PPC: rozpočet na kampaň na značku zvýšíš ve stejné době, kdy běží televizní reklama. Hledanost značky zvedne hlavně televize.
- E-shop: doporučení v košíku spustíš před Black Friday. Nákupy zvedne i sezóna.
- E-mail: newsletter chodí častěji aktivním zákazníkům, kteří by nakoupili i bez něj. Aktivita je společná příčina.

*Situace je vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Jaký výsledek sleduješ a co měníš? (žádosti z tématu „půjčka na auto“, nová stránka)
2. Co dalšího se ve stejné době dělo? (kampaně, sezóna, změny cen, update Googlu)
3. Proč jste zásah spustili právě teď a právě tady? (kvůli sezóně, vybrali jste nejlepší stránky: obojí může být společná příčina)
4. Co ovlivňuje výsledek i bez tvého zásahu? (sezóna, nabídka partnerů, konkurence)
5. Mohl zásah něco vzít jinde? (kanibalizace, přesun rozpočtu, nákupy přesunuté z jiného měsíce)
6. Co z toho umíš změřit a odkud? (GA4, Search Console, Google Ads; co nemáš vůbec)

Pak AI shrne šipky do seznamu, nechá tě je opravit a doplnit a teprve potom sestaví graf a seznam, na co si dát pozor při měření.

## Na co si dát pozor

- Graf je jen tak dobrý jako tvoje znalost. Nech AI navrhnout i vazby, na které jsi nepomyslel.
- Šipky mají směr. Ujasni si, co je příčina.

## Související metody

- [Korelace versus kauzalita](../3-mereni-dopadu/korelace-vs-kauzalita.md): růst po kampani není automaticky jejím důsledkem
- [Systémová dynamika](../7-systemy/systemova-dynamika.md): zpětné vazby v čase
- [Pre-mortem](../2-rozhodovani/pre-mortem.md): představ si, že projekt selhal, a zeptej se proč

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Kauzální grafy (DAG).

Sleduji [výsledek] a měním [co]. Nakresli kauzální graf: co všechno výsledek ovlivňuje a jak spolu věci souvisí. Pak řekni, na co si mám při měření dát pozor, abych dopad nepřecenil.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Drž se mého konkrétního případu, ne obecných rad. Na konci jednou větou napiš, co z toho plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda kauzalni-grafy
```
