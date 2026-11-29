# Markovovy řetězce

**Oblast 7 · Modelování systémů** · otázka oblasti: *Co tím ovlivníme jinde?*

## Jednou větou

**Přechody zákazníků mezi stavy, třeba Markovova atribuce.** Popíšou, jak zákazník přechází mezi kroky, třeba z reklamy na web a do košíku. Markovova atribuce spočítá, kolik konverzí by zmizelo bez jednoho kanálu.

## Do hloubky

**Jak to funguje uvnitř.** Řetězec má stavy (kanály, kroky na webu, fáze zákazníka) a pravděpodobnosti přechodu mezi nimi. Spočítají se z dat: kolik lidí z PPC šlo dál na web, kolik do košíku a kolik odešlo. Klíčový předpoklad: další krok závisí jen na tom, kde zákazník je teď, ne jak se tam dostal (řetězec „nemá paměť“). Pro atribuci se přidají tři stavy navíc: začátek cesty, konverze a odchod bez konverze.

**Efekt odebrání.** Program jeden kanál z řetězce vyjme (kdo by do něj šel, odejde bez konverze) a spočítá, o kolik klesne pravděpodobnost konverze. Když bez kanálu zmizí 60 % konverzí, má efekt odebrání 60 %. Efekty všech kanálů se pak přepočtou tak, aby dohromady daly 100 % konverzí.

**Proč nestačí poslední klik.** Poslední klik dá celou konverzi kanálu, který byl na cestě poslední, typicky PPC na značku nebo přímému vstupu. Kanály, kde lidé značku poprvé poznali (obsah, sociální sítě), vyjdou skoro na nule. Markov ocení každý kanál podle toho, kolik cest by bez něj do cíle nedošlo.

**Předpoklady.** Řetězec bez paměti zjednodušuje: pořadí dřívějších kroků ignoruje. Cesty musí být úplné, včetně těch, které skončily bez konverze. Efekt odebrání je výpočet na pozorovaných cestách, ne experiment: kdo by bez článku nepřišel, mohl by najít jinou cestu.

**Varianty.** Řetězec vyššího řádu si pamatuje dva až tři poslední kroky, ale potřebuje víc dat. Shapleyho hodnota z teorie her dělí konverze jinak: podle průměrného přínosu kanálu ve všech možných kombinacích kanálů. Stavy zákazníka (nový, aktivní, spící, odešel) ukážou, kolik lidí bude za rok v jakém stavu.

**Nástroje.** Python (krátký skript se standardní knihovnou stačí), balíček `ChannelAttribution` pro R i Python. Surové cesty dá export GA4 do BigQuery. GA4 a Google Ads mají vlastní atribuci založenou na datech, ale výpočet neukazují.

*Řetězce popsal ruský matematik Andrej Markov na začátku 20. století. Na stejném principu stojí PageRank: náhodný surfař kliká po odkazech a důležitost stránky je podíl času, který na ní stráví.*

## Kdy použít

- Když chceš vědět, kolik který kanál přispívá ke konverzím, když lidé přicházejí víckrát různými cestami.
- Když modeluješ přechody zákazníků mezi stavy (nový, aktivní, spící, odešel).

## Kdy ne

- Když máš data jen o posledním kliknutí. Potřebuješ celé cesty.

## Co potřebuješ

- Cesty zákazníků: posloupnosti kanálů nebo stavů a jestli konvertovali.

## Postup s AI

1. Dej AI export cest (třeba z analytiky).
2. Nech spočítat pravděpodobnosti přechodů mezi kroky.
3. Pro atribuci nech spočítat, kolik konverzí by zmizelo, kdyby kanál chyběl.
4. Porovnej to s atribucí podle posledního kliknutí.

## Příklad z marketingu

**Situace.** Srovnávač půjček získává žádosti ze čtyř kanálů: obsah (články z Googlu), PPC na značku, sociální sítě a e-mail. Podle posledního kliknutí přináší PPC na značku 82 % žádostí a obsah jen 10 %. Na poradě padne návrh škrtnout články.

**Vstupy.** Cesty za tři měsíce z exportu GA4 do BigQuery, zjednodušené na sedm typů:

| Cesta | Cest | Z toho žádost |
|---|---|---|
| Obsah | 1 200 | 24 |
| Obsah → PPC značka | 500 | 90 |
| PPC značka | 400 | 60 |
| Sociální sítě → Obsah → PPC značka | 150 | 30 |
| Sociální sítě | 700 | 7 |
| Obsah → E-mail → PPC značka | 100 | 25 |
| E-mail | 200 | 14 |

Celkem 3 250 cest a 250 žádostí.

**Výpočet.** Z cest se spočítají pravděpodobnosti přechodů. Třeba z obsahu jde 33 % lidí dál na PPC značku, 5 % na e-mail, 1 % rovnou pošle žádost a 60 % odejde. Pak program postupně vyjme každý kanál, spočítá, o kolik klesne šance, že cesta skončí žádostí, a efekty přepočte na 250 žádostí.

**Výsledek.**

| Kanál | Poslední klik | Markovova atribuce | Bez kanálu zmizí |
|---|---|---|---|
| PPC značka | 205 žádostí (82 %) | 126 (51 %) | 82 % žádostí |
| Obsah | 24 (10 %) | 93 (37 %) | 60 % |
| E-mail | 14 (6 %) | 20 (8 %) | 13 % |
| Sociální sítě | 7 (3 %) | 11 (5 %) | 7 % |

Bez obsahu by zmizelo 60 % žádostí, protože většina cest, které končí žádostí, začíná článkem. Opakovaný přepočet na náhodně přeskládaných cestách (bootstrap) dává obsahu 36 až 38 %. Rozpětí je úzké, protože cest je hodně; větší nejistotu dělá to, co v datech chybí (jiná zařízení, odmítnuté cookies).

**Rozhodnutí.** Články neškrtat: podle cest se podílejí na víc než třetině žádostí a PPC na značku z velké části sklízí poptávku, kterou vytvořily. Kolik by se ztratilo doopravdy, ukáže až test: PPC na značku na měsíc vypnout v polovině regionů ([holdout test](../3-mereni-dopadu/holdout-testy.md)).

**Stejně se dá počítat:**
- PPC: podíl kampaní na značku, obecných kampaní a remarketingu na konverzích.
- E-shop: přechody zákazníků mezi stavy nový, opakovaný, spící a ztracený; kolik jich bude za rok v každém stavu.
- Obsah a SEO: cesty po webu (návod → srovnání → proklik) a které stránky posílají lidi ke konverzi.

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Co chceš zjistit: podíl kanálů na konverzích (atribuce), nebo jak se zákazníci přesouvají mezi stavy? (podíl obsahu na žádostech, kolik zákazníků za rok usne)
2. Jakou konverzi sleduješ a za jaké období? (odeslaná žádost, nákup; poslední tři měsíce)
3. Odkud máš cesty a co v nich chybí? (export GA4 do BigQuery, CRM; jiná zařízení, odmítnuté cookies)
4. Máš i cesty, které skončily bez konverze? Bez nich atribuce nejde.
5. Které kanály nebo stavy rozlišit? (raději 4 až 8 než 30; PPC na značku zvlášť od ostatního PPC)
6. S čím výsledek porovnat? (poslední klik v GA4, dnešní rozdělení rozpočtu)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Atribuce není experiment. Ukazuje podíl na cestách, ne jistý příčinný efekt.
- Data o cestách bývají neúplná (různá zařízení, odmítnuté cookies).

## Související metody

- [Kauzální grafy (DAG)](../7-systemy/kauzalni-grafy.md): nakresli, co co ovlivňuje, než začneš měřit
- [Holdout testy (inkrementalita)](../3-mereni-dopadu/holdout-testy.md): část lidí kampaň neuvidí, rozdíl je přínos kampaně
- [Síťová analýza](../7-systemy/sitova-analyza.md): souvislosti témat, stránek a entit

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Markovovy řetězce.

Tady je export cest zákazníků (posloupnosti kanálů a jestli konvertovali): [data]. Spočítej Markovovu atribuci, tedy kolik konverzí by zmizelo bez každého kanálu, a porovnej to s atribucí podle posledního kliknutí.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda markovovy-retezce
```
