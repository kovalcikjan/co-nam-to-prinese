# Klasifikace

**Oblast 4 · Predikce a strojové učení** · otázka oblasti: *Co nás nejspíš čeká?*

## Jednou větou

**Šance na úspěch, třeba který článek se dostane do top 10.** Model zařadí každou položku do skupiny a řekne, s jakou pravděpodobností. Třeba: tenhle článek má šanci 60 % na top 10, tenhle jen 15 %.

## Do hloubky

**Jak to funguje uvnitř.** Nejjednodušší model je logistická regrese. Každá vlastnost dostane váhu, o kolik šanci zvedá nebo snižuje (vyšší obtížnost klíčového slova ji sníží, blízkost k hlavnímu tématu webu zvedne). Model váhy sečte do skóre a převede ho křivkou ve tvaru S na pravděpodobnost mezi 0 a 100 %. Stromové modely (rozhodovací strom, random forest, gradient boosting) místo vah hledají pravidla typu „hledanost pod 1 000 a obtížnost pod 20“ a zachytí i souhru několika vlastností.

**Proč nestačí intuice.** Z hlavy si pamatuješ hlavně úspěchy a nápadné případy. Model počítá se všemi minulými články stejně, i s těmi zapomenutými, a dá číslo, které jde po půl roce zkontrolovat.

**Jak číst výsledek.** Sleduj dvě věci. Jestli model dobře řadí: AUC je šance, že náhodný úspěšný článek dostane vyšší skóre než náhodný neúspěšný (0,5 je házení mincí, 1 je dokonalost). A jestli sedí čísla (kalibrace): z článků se šancí 60 % má uspět zhruba 6 z 10. Pro očekávanou hodnotu potřebuješ obojí. Přesnost (podíl správných odpovědí) klame, když je úspěch vzácný: když se do top 10 dostane jen 1 článek z 10, model, který vždy řekne „ne“, má přesnost 90 % a je k ničemu.

**Jak přesné to je.** Běžné pravidlo palce: na každou vlastnost v modelu aspoň 10 případů z menší skupiny. S 50 úspěšnými články unese model zhruba 5 vlastností. S víc vlastnostmi se naučí i náhodu (přeučení), proto přesnost vždy ověřuj na článcích, které model při učení neviděl.

**Předpoklady.** Nové položky se podobají minulým (stejný web, podobná témata, podobné chování Googlu). Vlastnosti znáš už v okamžiku rozhodnutí: odkazy, které článek získal až po zveřejnění, do modelu nepatří, i když s úspěchem souvisí nejvíc. Úspěch je jasně definovaný a měřený pro všechny stejně (top 10 do šesti měsíců).

**Varianty.** Víc než dvě skupiny (top 3, top 10, mimo). Lead scoring: šance, že z poptávky bude zákazník. Predikce odchodu zákazníka. Dodatečná kalibrace, když model řadí dobře, ale jeho procenta nesedí.

**Nástroje.** Python (`scikit-learn`: `LogisticRegression`, `RandomForestClassifier`; `statsmodels`, když chceš u každé váhy vidět i její nejistotu). Vlastnosti článků dají Ahrefs a Marketing Miner (hledanost, obtížnost), výsledek Search Console nebo sledování pozic. GA4 má hotové prediktivní metriky (pravděpodobnost nákupu a odchodu), ale jen pro weby s dostatkem nákupů.

## Kdy použít

- Když chceš odhadnout šanci na úspěch u mnoha položek najednou (články, leady, produkty).
- Když chceš vědět, které vlastnosti úspěch provázejí.

## Kdy ne

- Když máš málo příkladů úspěchu i neúspěchu (desítky, ne stovky).

## Co potřebuješ

- Tabulku minulých položek s vlastnostmi (délka, téma, hledanost, síla domény) a výsledkem (uspěl, neuspěl).
- Nové položky, pro které chceš šanci.

## Postup s AI

1. Dej AI tabulku minulých položek s výsledkem.
2. Nech postavit jednoduchý model (třeba logistickou regresi) a ověřit ho na části dat, kterou neviděl.
3. Nech spočítat šanci pro nové položky.
4. Šance použij jako vstup do očekávané hodnoty.

## Příklad z marketingu

**Situace.** Na srovnávači půjček máš v plánu čtyři nové články a kapacitu na dva. Který má největší šanci dostat se do top 10 a který přinese nejvíc?

**Vstupy.**

| Krok | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Minulé články | 200, z toho 50 v top 10 do šesti měsíců (25 %) | Search Console, sledování pozic |
| Vlastnosti článků | hledanost, obtížnost klíčového slova, blízkost k hlavnímu tématu webu, délka | Ahrefs, Marketing Miner, redakční systém |
| Ověření | učení na 150 článcích, test na 50, které model neviděl | náhodné rozdělení |
| Přínos článku, když uspěje | 12 000 až 240 000 Kč ročně podle tématu | odhad z hledanosti a výdělku na návštěvu |

**Výpočet.** Model (logistická regrese) se naučí váhy na 150 článcích. Na 50 testovacích dobře řadí (AUC 0,75) a čísla sedí: z článků, kterým dal kolem 30 %, se do top 10 dostala zhruba třetina. Pak spočítá šanci pro plánované články. Očekávaná hodnota = šance × přínos, když článek uspěje.

**Výsledek.**

| Článek | Šance na top 10 | Přínos, když uspěje | Očekávaná hodnota |
|---|---|---|---|
| Půjčka na rekonstrukci | 60 % | 50 000 Kč | 30 000 Kč |
| Půjčka pro OSVČ | 35 % | 40 000 Kč | 14 000 Kč |
| Rychlá půjčka ihned | 15 % | 240 000 Kč | 36 000 Kč |
| Půjčka na svatbu | 75 % | 12 000 Kč | 9 000 Kč |

Nejvyšší šanci má svatba, ale nejnižší přínos. Nejvyšší očekávanou hodnotu má rychlá půjčka, jenže v 85 ze 100 případů nepřinese nic.

**Rozhodnutí.** První slot dostane rekonstrukce: vysoká šance i slušný přínos. O druhém rozhoduje, kolik sneseš riskovat. Rychlá půjčka je sázka s vysokou výhrou, která dává smysl, když takových sázek uděláš víc. Svatba je skoro jistá, ale malá. Šance z modelu jdou jako vstup do očekávané hodnoty.

**Stejně se dá počítat:**
- PPC: které nové hledané výrazy nejspíš přinesou konverzi, i když mají zatím málo kliků.
- E-shop: kteří zákazníci v příštích třech měsících znovu nakoupí a komu poslat připomínku.
- E-mail: kteří odběratelé přestanou otevírat a komu snížit frekvenci, než se odhlásí.

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Co je úspěch a do kdy se počítá? (top 10 do šesti měsíců, poptávka se stane zákazníkem do 30 dnů)
2. Kolik máš minulých případů a kolik z nich uspělo? (200 článků, 50 v top 10)
3. Které vlastnosti znáš už před rozhodnutím? (hledanost, obtížnost, téma; ne odkazy, které článek získá až po zveřejnění)
4. Liší se nové položky od minulých? (nové téma, jiný typ obsahu, mezitím velký update Googlu)
5. Které položky chceš ohodnotit? (seznam plánovaných článků, dnešní poptávky)
6. Co se šancí uděláš a kolik stojí omyl na každou stranu? (napsat článek, který neuspěje, proti vynechání článku, který by uspěl)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Model najde souvislosti, ne příčiny. Délka článku může souviset s úspěchem jen proto, že dlouhé články píšeš na silná témata.
- Ověřuj na datech, která model neviděl, jinak přecení svou přesnost.

## Související metody

- [Očekávaná hodnota](../2-rozhodovani/ocekavana-hodnota.md): kolik to přinese, když započítáme šanci na neúspěch
- [Clustering](../4-predikce/clustering.md): skupiny klíčových slov, zákazníků a příležitostí
- [Odhad podle referenční třídy (base rate)](../1-nejistota/referencni-trida.md): začni tím, jak obvykle dopadly podobné projekty

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Klasifikace.

Tady je tabulka minulých [položek] s vlastnostmi a výsledkem: [data]. Postav jednoduchý model, ověř ho na části dat, kterou neviděl, a spočítej šanci na úspěch pro tyto nové položky: [data].

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda klasifikace
```
