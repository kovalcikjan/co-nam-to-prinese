# Survival analysis

**Oblast 4 · Predikce a strojové učení** · otázka oblasti: *Co nás nejspíš čeká?*

## Jednou větou

**Za jak dlouho se něco stane.** Odhaduje čas do události: za kolik měsíců se článek dostane do top 10 nebo kdy zákazník odejde. Počítá i s těmi, u kterých se to ještě nestalo.

## Do hloubky

**Jak to funguje uvnitř.** Kaplanova-Meierova metoda rozdělí čas na úseky, třeba měsíce. V každém měsíci spočítá, kolik článků ještě čeká (nejsou v top 10 a pořád je sledujeme) a kolik z nich se v tom měsíci do top 10 dostalo. Podíly těch, kdo dál čekají, násobí měsíc po měsíci; zbytek do 100 % je podíl článků, které už jsou v cíli. Článek, který sledujeme teprve krátce, se počítá mezi čekající, dokud ho sledujeme, a pak z výpočtu tiše vypadne. Odborně se mu říká cenzurovaný: ještě nevíme, jak dopadne.

**Proč nestačí průměr.** Průměrná doba jen z článků, které už v top 10 jsou, vychází moc optimisticky: chybí v ní pomalé články, které tam ještě nejsou. Když články mimo top 10 započítáš jako neúspěch, vyjde to zase moc pesimisticky. Článek zveřejněný před dvěma měsíci není neúspěch, jen o něm ještě nevíme.

**Jak číst výsledek.** Medián je doba, za kterou se do cíle dostane polovina. Dál sleduj podíl po 3, 6 a 12 měsících a to, jestli křivka roste až ke 100 %, nebo se zastaví. Když se zastaví, část článků se do cíle nedostane nikdy. Rozpětí kolem křivky se s časem rozšiřuje, protože sledovaných ubývá.

**Předpoklady.** Sledování nekončí kvůli tomu, jak se článku daří. Když neúspěšné články mažeš nebo přesměrováváš a bereš je jako cenzurované, vyjde křivka moc optimisticky. Všechny články mají stejný začátek (zveřejnění) a podmínky se mezitím zásadně nezměnily (velký update Googlu, předělaný web).

**Varianty.** Log-rank test porovná, jestli se dvě křivky liší víc, než by odpovídalo náhodě. Coxova regrese ukáže, o kolik nějaká vlastnost (obtížnost, délka, síla tématu) cestu do cíle zrychluje nebo zpomaluje. Stejně se počítá doba do odchodu zákazníka nebo do jeho druhého nákupu.

**Nástroje.** Python (`lifelines`: `KaplanMeierFitter`, `CoxPHFitter`), v R balík `survival`. Kaplanovu-Meierovu křivku jde spočítat i ručně v Excelu nebo Google Sheets, jeden řádek na měsíc. Historii pozic dá Ahrefs nebo vlastní sledování pozic; Search Console drží jen 16 měsíců.

*Metodu publikovali Edward Kaplan a Paul Meier v roce 1958. Název pochází z medicíny, kde se takhle počítá, jak dlouho pacienti přežívají.*

## Kdy použít

- Když chceš vědět, za jak dlouho se něco stane: článek v top 10, odchod zákazníka, nákup leadu.
- Když se u části případů událost ještě nestala a nechceš je vyhodit.

## Kdy ne

- Když tě zajímá jen jestli, ne kdy.

## Co potřebuješ

- U každé položky datum začátku a datum události, nebo informaci, že zatím nenastala.

## Postup s AI

1. Dej AI tabulku s daty začátku a událostí.
2. Nech spočítat křivku přežití (Kaplanova-Meierova): jaký podíl ještě čeká po 1, 3 a 6 měsících.
3. Nech porovnat skupiny (třeba články na silná a slabá témata).
4. Výsledek použij jako náběh v odhadu návratnosti.

## Příklad z marketingu

**Situace.** Na srovnávači půjček počítáš návratnost nové série článků a potřebuješ náběh: za jak dlouho se článek dostane do top 10 a jak často se tam nedostane vůbec.

**Vstupy.**

| Krok | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Články za poslední rok a půl | 40 | redakční systém, datum zveřejnění |
| V top 10 už jsou | 26, u každého měsíc, kdy se tam dostal | Ahrefs, historie pozic |
| Zatím ne, starší než rok | 7 | Ahrefs |
| Zatím ne, zveřejněné v posledním půlroce | 7 | Ahrefs |
| Odkdy a dokdy se počítá | od měsíce zveřejnění do prvního měsíce s průměrnou pozicí do 10 | definuješ ty |

**Výpočet.** Z hlavy jsou po ruce dvě chyby. Když spočítáš jen 26 úspěšných, polovina se tam dostala do tří měsíců, a to je moc optimistické. Když 14 ostatních vezmeš jako neúspěch, uspěje jen 26 ze 40 (65 %), a to je moc pesimistické, protože 7 článků je na výsledek příliš mladých. Kaplanova-Meierova křivka počítá s každým článkem jen tak dlouho, jak dlouho ho sledujeme.

**Výsledek.** Polovina článků se do top 10 dostane do čtyř měsíců. Po půl roce je tam 55 %, po roce 74 % (95% rozpětí 58 až 90 %). Pak se křivka zastaví: zhruba čtvrtina článků se do top 10 nedostane ani po roce.

**Rozhodnutí.** Do výpočtu návratnosti dej náběh z křivky: polovina článků do čtyř měsíců, zbytek pomaleji a čtvrtina vůbec. Ta čtvrtina patří do šance na úspěch, ne jen do zpoždění. Za půl roku křivku přepočítej: sedm mladých článků už bude mít výsledek a rozpětí se zúží.

**Stejně se dá počítat:**
- E-shop: za jak dlouho zákazník nakoupí podruhé, a tedy kdy mu poslat připomínku.
- E-mail: kdy odběratelé přestávají otevírat, a tedy kdy je zkusit znovu oslovit, než odejdou.
- PPC: za kolik dní od kliknutí lidé obvykle konvertují, a tedy jak dlouho čekat, než kampaň vyhodnotíš.

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Jaká událost tě zajímá a odkdy se počítá čas? (top 10 od zveřejnění, druhý nákup od prvního)
2. Jak přesně poznáš, že událost nastala? (první měsíc s průměrnou pozicí do 10, první objednávka)
3. Kolik případů máš a u kolika už událost nastala? (40 článků, 26 v top 10)
4. Do kdy sleduješ ty, u kterých zatím nenastala? Vypadl někdo ze sledování z jiného důvodu? (smazané nebo přesměrované články)
5. Chceš porovnat skupiny? (silná a slabá témata, zákazníci z reklamy a z vyhledávání)
6. K čemu výsledek použiješ? (náběh v době návratnosti, kdy poslat připomínku)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Nevyhazuj případy, u kterých se událost ještě nestala. Právě s nimi metoda umí pracovat.
- Malé skupiny dají jen hrubou křivku.

## Související metody

- [Doba návratnosti (payback)](../6-ekonomika/doba-navratnosti.md): kdy se nám to vrátí
- [Prediktivní modely](../4-predikce/prediktivni-modely.md): kolik poptávky a tržeb přijde samo
- [Klasifikace](../4-predikce/klasifikace.md): šance na úspěch, třeba který článek se dostane do top 10

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Survival analysis.

Tady je tabulka [článků nebo zákazníků] s datem začátku a datem události (nebo že zatím nenastala): [data]. Spočítej, za jak dlouho se událost obvykle stane, jako křivku s rozpětím, a porovnej skupiny [jaké].

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda survival-analysis
```
