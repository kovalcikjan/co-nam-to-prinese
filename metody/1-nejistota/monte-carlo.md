# Monte Carlo simulace

**Oblast 1 · Pravděpodobnost a nejistota** · otázka oblasti: *Jaké výsledky jsou možné?*  
**Krok v kruhu:** 1 Odhadni rozpětí (`/odhadni`)  
**Ukázka z přednášky:** [Půjčka na auto: Monte Carlo](../../priklady/pujcka-na-auto/)

## Jednou větou

**Spojí rozpětí jednotlivých kroků do tisíců scénářů.** Počítač tisíckrát náhodně vybere hodnotu z každého rozpětí a pokaždé spočítá výsledek. Z tisíců výsledků vidíš, co je pravděpodobné a co jen možné.

## Do hloubky

**Jak to funguje uvnitř.** Výsledek zapíšeš jako vzorec z kroků, třeba přínos = šance na 1. stránku × hledanost × CTR × konverze × hodnota konverze. Každý nejistý krok dostane místo jednoho čísla rozdělení. Program pak 10 000krát vylosuje z každého rozdělení jednu hodnotu, dosadí je do vzorce a výsledek si uloží. Z 10 000 výsledků spočítá percentily (10., 50. a 90.), průměr a podíl scénářů pod hranicí, třeba pod náklady.

**Jaké rozdělení zvolit.** Nejjednodušší je trojúhelníkové: nejméně, nejčastěji, nejvíc. Pro podíly (CTR, konverze) se hodí beta rozdělení, pro veličiny s dlouhým koncem nahoru (návštěvnost, tržby) lognormální. Krok, který buď vyjde, nebo ne (stránka na 1. stránce, schválení rozpočtu), se losuje jako hod mincí s pravděpodobností z referenční třídy.

**Proč nestačí vynásobit nejčastější hodnoty.** Když je v modelu krok „vyjde, nebo nevyjde“, číslo z hlavy ho tiše počítá jako jistotu. A u nesouměrných rozpětí není součin nejčastějších hodnot ani průměrný, ani nejčastější výsledek. Hlavně ale jedno číslo neřekne, jak často se mýlíš.

**Jak přesné to je.** Chyba odhadu podílu je zhruba odmocnina z p × (1 − p) / N. U 10 000 scénářů je to nejvýš kolem ±1 procentního bodu, ať má model tři vstupy, nebo třicet. Přesnost výsledku ale nikdy nepřekoná přesnost vstupů.

**Předpoklady.** Kroky jsou na sobě nezávislé, dokud závislost nezadáš. Vzorec popisuje realitu dost dobře. Simulace nezná, co do ní nedáš (update Googlu, nový konkurent).

**Varianty.** Simulace po měsících (rozjezd, doba návratnosti). Závislé vstupy losované společně (lepší pozice zvedne CTR i konverzi). Latin hypercube: chytřejší losování, které dá stejnou přesnost s menším počtem běhů.

**Nástroje.** Python (`random`, `numpy`), Excel a Google Sheets (`NÁHČÍSLO()` / `RAND()` a tabulka dat), doplňky do Excelu jako @RISK nebo Crystal Ball.

*Metodu rozvinuli ve 40. letech v Los Alamos Stanisław Ulam a John von Neumann. Název dostala podle kasina v Monaku: výsledek se hledá spoustou náhodných hodů.*

## Kdy použít

- Když výsledek závisí na několika krocích za sebou a každý je nejistý (návštěvy, konverze, objednávka).
- Když chceš vědět nejen průměr, ale i šanci, že se projekt nevrátí.

## Kdy ne

- Když máš jediné neznámé číslo. Tam stačí rozdělení.
- Když nemáš o vstupech ani hrubou představu. Simulace z vymyšlených čísel dá vymyšlený výsledek.

## Co potřebuješ

- Rozklad výsledku na kroky, které se násobí nebo sčítají.
- Ke každému kroku rozpětí: nejméně, nejčastěji, nejvíc.
- Náklady, pokud chceš vědět, jestli se to vrátí.

## Postup s AI

1. Popiš AI, co chceš spočítat, a nech ji navrhnout kroky.
2. Ke každému kroku dodej rozpětí a referenční třídu (jak dopadly podobné věci).
3. Nech AI napsat krátký program, který spočítá 10 000 scénářů, a spustit ho.
4. Chtěj výsledek jako rozpětí (10., 50. a 90. percentil), průměr a šanci, že nepokryje náklady.
5. Nech si ukázat graf rozdělení a zeptej se, co nejvíc hýbe výsledkem (analýza citlivosti).

## Příklad z marketingu

**Situace.** Na srovnávači půjček chceš novou stránku „půjčka na auto“. Stojí 25 hodin práce, tedy 20 000 Kč. Vyplatí se?

**Vstupy.**

| Krok | Rozpětí | Odkud |
|---|---|---|
| Dostane se na 1. stránku Googlu? | 2 z 5 (40 %) | z 5 podobných stránek webu se tam dostaly 2 |
| Hledanost tématu za měsíc | 4 000 až 10 000, nejčastěji 7 000 | Ahrefs, Marketing Miner |
| CTR na 1. stránce | 4 až 12 %, nejčastěji 8 % | Search Console podobných stránek |
| Kolik vyděláme na návštěvě | 4 až 28 Kč, nejčastěji 12 Kč | proklik × schválení × provize |

**Výpočet.** Z hlavy: 560 lidí × 12 Kč × 12 měsíců = 80 000 Kč ročně. Simulace 10 000krát hodí kostkou, jestli stránka vyjde, vylosuje ostatní hodnoty a spočítá rok.

**Výsledek.** Na 1. stránku se stránka dostane ve 40 ze 100 scénářů. V 60 ze 100 se nevrátí ani náklady, v 17 ze 100 vydělá víc než 80 000 Kč. Číslo z hlavy platí, jen když stránka vyjde.

**Rozhodnutí.** Jedna stránka je sázka. Deset témat z jednoho klastru prodělá jen v 15 ze 100 scénářů, takže se vyplatí schvalovat obsahový plán, ne jednu stránku. (Stránky na jednom webu na sobě závisí, skutečné riziko je o něco vyšší.)

**Stejně se dá počítat:**
- PPC: nová kampaň (kolik kliků za rozpočet × konverze × marže).
- E-shop: nová kategorie (najdou ji × kolik lidí přijde × kolik nakoupí a za kolik).
- E-mail: nová série (kolik lidí otevře × klikne × koupí).

*Čísla jsou vymyšlená pro ilustraci, celý výpočet je v [příkladu](../../priklady/pujcka-na-auto/).*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Co chceš odhadnout a za jaké období? (přínos stránky za rok, tržby kampaně za kvartál)
2. Z jakých kroků se výsledek skládá? AI navrhne rozklad, ty ho opravíš.
3. Je v tom krok, který buď vyjde, nebo ne? Jak často vyšel u podobných věcí? (referenční třída)
4. Ke každému kroku: nejméně, nejčastěji, nejvíc. Odkud to číslo je (data, nástroj, zkušenost, odhad)?
5. Závisí některé kroky na sobě? (lepší pozice zvedne i konverzi)
6. Kolik to stojí a jakou hranici sleduješ? (náklady, cíl, minimum, které musí přinést)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Výsledek je jen tak dobrý jako rozpětí na vstupu.
- Počítat má program, ne chat. Jazykový model v textu počítá nespolehlivě.
- Když jsou kroky na sobě závislé (vyšší pozice zvedne CTR i proklik), řekni to AI. Jinak simulace rozptyl podcení.

## Související metody

- [Pravděpodobnostní rozdělení](../1-nejistota/pravdepodobnostni-rozdeleni.md): rozpětí možných výsledků místo jednoho čísla
- [Analýza citlivosti](../1-nejistota/analyza-citlivosti.md): který předpoklad nejvíc hýbe výsledkem
- [Doba návratnosti (payback)](../6-ekonomika/doba-navratnosti.md): kdy se nám to vrátí

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Monte Carlo simulace.

Chci odhadnout [co]. Rozlož výsledek na kroky, ke každému se mě zeptej na rozpětí (nejméně, nejčastěji, nejvíc) a napiš program, který spočítá 10 000 scénářů. Ukaž 10., 50. a 90. percentil, průměr a šanci, že výsledek nepokryje náklady [částka].

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda monte-carlo
```
