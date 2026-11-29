# Multi-armed bandit

**Oblast 5 · Optimalizace zdrojů** · otázka oblasti: *Jak rozdělit čas a peníze?*

## Jednou větou

**Testuje a zároveň vydělává.** Na rozdíl od klasického testu posílá už během testu víc lidí k variantě, která zatím vede. Méně návštěv propálíš na horší variantě.

## Do hloubky

**Jak to funguje uvnitř.** Bandit řeší spor mezi zkoumáním (zkoušet všechny varianty, abys věděl, která je nejlepší) a vytěžováním (posílat lidi k té, která zatím vede). Nejpoužívanější pravidlo, Thompsonův výběr, drží ke každé variantě rozpětí, kde může ležet její konverzní poměr (beta rozdělení z dosavadních konverzí a nekonverzí). Pro každého návštěvníka z každého rozpětí vylosuje jedno číslo a pošle ho k variantě s nejvyšším. Vedoucí varianta vyhrává losování nejčastěji, nejistá občas taky, takže dostane šanci se ukázat. S přibývajícími daty se rozpětí zužují a provoz se přelévá k nejlepší variantě.

**Jak se liší od A/B testu.** A/B test drží rozdělení rovnoměrné až do konce a teprve pak rozhodne. Jeho cílem je změřit. Bandit mění rozdělení průběžně a jeho cílem je vydělat už během testu. Kolik konverzí ztratíš proti tomu, kdybys nejlepší variantu znal od začátku, se jmenuje lítost (regret). Bandit ji drží nízko, rovnoměrný test ji platí po celou dobu.

**Jak číst výsledek.** Sleduj, jaký podíl provozu dostává každá varianta a jaká je pravděpodobnost, že je nejlepší. Když jedna varianta dlouhodobě bere většinu provozu, je to vítěz. O kolik je lepší, řekne bandit hůř, protože horší varianty mají málo dat.

**Předpoklady.** Výsledek (proklik, konverze) přijde rychle, ne až za týdny. Varianty ani lidé se v čase nemění: v pondělí reagují stejně jako v sobotu. Když ne, potřebuješ pravidlo, které starší data postupně zapomíná. Bandit sleduje jednu metriku: když nadpis vyhraje na proklicích, ale prohraje na schválených půjčkách, nepozná to.

**Varianty.** Epsilon-greedy: většinou vedoucí varianta, v pevném podílu případů náhodná. UCB: vybírá variantu s nejvyšší horní hranicí odhadu, tedy tu, která ještě může být nejlepší. Kontextový bandit: jiná varianta pro jiný segment (mobil a počítač, nový a vracející se návštěvník). Nejjednodušší příbuzný postup: otestovat na části provozu a vítěze poslat zbytku.

**Nástroje.** Python (`random.betavariate` pro Thompsonův výběr). Některé testovací nástroje (třeba VWO nebo Optimizely) mají režim „multi-armed bandit“. E-mailové nástroje často umí otestovat předměty na části seznamu a vítěze poslat zbytku. Rotace reklam v Google Ads s upřednostněním nejvýkonnějších reklam funguje podobně, jak přesně, Google nezveřejňuje.

*Název je od hracích automatů, kterým se anglicky říká jednorucí banditi (one-armed bandit): hráč stojí před řadou automatů a hledá, který vyplácí nejvíc. Thompsonův výběr popsal William R. Thompson v roce 1933.*

## Kdy použít

- Když testuješ víc variant (titulky, kreativy, nabídky) a nechceš ztrácet peníze na horších.
- U krátkých akcí, kde není čas na dlouhý test.

## Kdy ne

- Když potřebuješ přesně změřit rozdíl mezi variantami (třeba pro rozhodnutí na rok dopředu). Pak klasický test.

## Co potřebuješ

- Varianty a průběžné výsledky (zobrazení, kliky, konverze).

## Postup s AI

1. Popiš AI varianty a cíl.
2. Nech navrhnout pravidlo, jak průběžně posílat víc lidí k vedoucí variantě (třeba Thompsonův výběr).
3. Nech nasimulovat, kolik konverzí tím ušetříš proti rovnoměrnému testu.
4. Nastav to v nástroji, který to umí, nebo nech AI napsat skript.

## Příklad z marketingu

**Situace.** Na srovnávači půjček chystáš dvoutýdenní podzimní akci a pro hlavní stránku máš čtyři nadpisy. Akce je krátká, na klasický test a potom nasazení vítěze není čas.

**Vstupy.**

| Vstup | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Návštěvy za akci | 20 000 za 14 dní | GA4, loňská akce |
| Proklik na poskytovatele teď (nadpis A) | 12 % | GA4 |
| Rozdíly mezi nadpisy | nejvýš 1 až 2 procentní body | dřívější testy |
| Hodnota prokliku | 54 Kč | provize × schválení, jako v [ukázce s tlačítkem](../../priklady/tlacitko-ab/) |

Simulace předpokládá, že skutečné prokliky jsou 12, 11, 12,5 a 13,5 % (nadpisy A až D). Ve skutečnosti je předem nikdo nezná, simulace jen zkouší, jak si s nimi poradí různá pravidla.

**Výpočet.** Simulace 1 000krát projde celou akci třemi způsoby: rovnoměrně (každý nadpis dostane čtvrtinu návštěv), nejdřív test na 4 000 návštěvách a pak vítěz pro zbytek, a bandit s Thompsonovým výběrem po každé návštěvě.

**Výsledek.** Rovnoměrně 2 450 prokliků, test a pak vítěz kolem 2 580, bandit kolem 2 610. Kdybys nejlepší nadpis D znal od začátku, bylo by to 2 700. Bandit pošle k D dvě třetiny všech návštěv a v posledních dvou dnech přes 80 %, nejhorší nadpis B dostane jen kolem 950 návštěv. Test na 4 000 návštěvách vybere špatný nadpis zhruba ve 37 ze 100 akcí.

**Rozhodnutí.** Na krátkou akci bandit: proti rovnoměrnému testu přinese asi o 160 prokliků víc, zhruba 8 600 Kč. Když ale potřebuješ vědět, o kolik je D lepší než A, protože podle toho rozhoduješ na rok dopředu, pusť po akci klasický test. Bandit horším nadpisům nedal dost dat na přesné srovnání.

**Stejně se dá počítat:**
- PPC: texty reklam nebo kreativy v krátké kampani (Black Friday), kde se nevyplatí čekat na konec testu.
- E-mail: předměty newsletteru odesílaného po dávkách, další dávky dostávají víc vedoucího předmětu.
- E-shop: pořadí bannerů nebo doporučených produktů na hlavní stránce během výprodeje.

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Jaké varianty chceš porovnat a kolik jich je? (čtyři nadpisy, tři kreativy)
2. Co je úspěch a jak rychle ho uvidíš? (proklik hned, schválená půjčka až za týden)
3. Kolik máš provozu a jak dlouho akce běží? (20 000 návštěv za 14 dní)
4. Jaký je dnešní konverzní poměr a jak velké rozdíly mezi variantami čekáš? (12 %, nejvýš 1 až 2 procentní body)
5. Jakou hodnotu má jedna konverze? (proklik 54 Kč)
6. Potřebuješ na konci přesně vědět, o kolik je vítěz lepší, nebo hlavně vydělat během akce? (rozhodne mezi banditem a klasickým testem)
7. Mění se chování lidí v čase? (víkend, výplata, sezóna)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Bandit rychleji vydělává, ale hůř měří. Na otázku „o kolik je lepší“ odpoví méně přesně.
- Když se chování lidí v čase mění (víkend, sezóna), musí s tím pravidlo počítat.

## Související metody

- [Experimenty a Bayesovské testování](../3-mereni-dopadu/bayesovske-testovani.md): náhodné rozdělení; pravděpodobnost místo ano, nebo ne
- [Holdout testy (inkrementalita)](../3-mereni-dopadu/holdout-testy.md): část lidí kampaň neuvidí, rozdíl je přínos kampaně
- [Portfolio optimalizace](../5-optimalizace/portfolio.md): mix jistých malých výher a velkých sázek

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Multi-armed bandit.

Testuji tyto varianty: [varianty] s cílem [cíl]. Navrhni pravidlo, které bude průběžně posílat víc lidí k vedoucí variantě, a nasimuluj, kolik konverzí tím ušetřím proti rovnoměrnému testu.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda multi-armed-bandit
```
