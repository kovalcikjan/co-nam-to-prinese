# Systémová dynamika

**Oblast 7 · Modelování systémů** · otázka oblasti: *Co tím ovlivníme jinde?*

## Jednou větou

**Zpětné vazby v čase.** Modeluje smyčky, které se samy posilují nebo brzdí: víc obsahu, víc odkazů, vyšší autorita, víc návštěv. Nebo časté slevy naučí lidi čekat na další slevu.

## Do hloubky

**Jak to funguje uvnitř.** Systém popíšeš zásobami a toky. Zásoba je to, co se hromadí: publikované články, odkazy, zákazníci, odběratelé. Tok zásobu plní nebo vyprazdňuje: nové články za měsíc, odchody zákazníků. Simulace jde po měsících: zásoba příští měsíc = zásoba teď + přítok − odtok. Toky přitom závisí na zásobách, a tak vznikají smyčky.

**Dva druhy smyček.** Posilující smyčka roste sama: víc obsahu, víc odkazů, vyšší autorita, víc návštěv. Vyrovnávající smyčka brzdí: čím víc zákazníků už máš, tím méně jich na trhu zbývá. Do toho vstupuje zpoždění: článek se rozjíždí měsíce, sleva zabere hned.

**Proč nestačí intuice.** Hlava odhaduje přímou úměrou: dvakrát víc práce, dvakrát víc výsledku. Smyčky se zpožděním dávají zrychlující růst, pozdní nástup nebo propad po počátečním úspěchu. Akce, která pomůže tento měsíc, může přes smyčku za rok škodit.

**Jak číst výsledek.** Porovnávej tvar křivek a pořadí strategií v čase, ne přesné číslo ve 24. měsíci. Hledej parametr, který pořadí strategií mění. Ten se vyplatí změřit.

**Předpoklady.** Model počítá s průměrem: všichni zákazníci a všechny články jsou stejné. Smyčky a zpoždění musíš znát, nebo aspoň odhadnout. Struktura (které smyčky v systému jsou) je důležitější než přesná čísla.

**Varianty.** Diagram smyček bez čísel jako rychlá verze na papír. Bassův model šíření novinky (inovátoři a napodobovatelé). Agentní modelování, když se lidé hodně liší. Monte Carlo přes rozpětí parametrů.

**Nástroje.** Excel nebo Google Sheets (řádek = měsíc, sloupce = zásoby a toky), Python se standardní knihovnou, specializované programy Vensim, Stella nebo online Insight Maker.

*Metodu založil Jay Forrester na MIT v 50. letech. Proslavila ji kniha Meze růstu z roku 1972, která takhle modelovala celý svět.*

## Kdy použít

- Když výsledek závisí na smyčkách, které se v čase posilují nebo brzdí.
- Když krátkodobé zlepšení může dlouhodobě škodit (slevy, agresivní reklama).

## Kdy ne

- Když jde o jednorázový efekt bez zpětné vazby.

## Co potřebuješ

- Popis hlavních veličin (zákazníci, obsah, autorita, rozpočet) a jak se navzájem ovlivňují.
- Hrubé odhady rychlostí (kolik zákazníků měsíčně přijde a odejde).

## Postup s AI

1. Popiš AI systém a nech nakreslit smyčky: co co posiluje a co brzdí.
2. Doplň hrubé odhady rychlostí.
3. Nech napsat jednoduchou simulaci na jeden až tři roky.
4. Porovnej strategie: co udělá krátkodobá akce za rok.

## Příklad z marketingu

**Situace.** Srovnávač půjček má na dva roky 30 000 Kč měsíčně. Dát je do PPC, nebo do článků? PPC je kohoutek: návštěvy tečou, dokud platíš. Obsah je nádrž: plní se pomalu, ale zůstává. A čím víc článků, tím víc odkazů a tím líp se daří i ostatním (posilující smyčka).

**Vstupy.**

| Krok | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Rozpočet | 30 000 Kč měsíčně, 24 měsíců | plán |
| Cena prokliku v PPC | 8 až 14 Kč, nejčastěji 10 Kč | Google Ads, plánovač klíčových slov |
| Výdělek na návštěvu | 4 až 28 Kč, nejčastěji 12 Kč | proklik × schválení × provize |
| Článků za měsíc | 1,5 (článek 25 hodin × 800 Kč = 20 000 Kč) | ceník práce |
| Rozjezd článku | 2 až 8 měsíců, nejčastěji 4 | Search Console podobných článků |
| Návštěv na článek po rozjezdu | 100 až 400 měsíčně, nejčastěji 200 | podobné články webu |
| Smyčka: každých 10 článků zvedne návštěvy všech o | 0 až 20 %, nejčastěji 10 % | odhad, nejméně jisté číslo |

**Výpočet.** PPC: návštěvy = rozpočet ÷ cena prokliku, každý měsíc stejně, a s rozpočtem skončí. Obsah: zásoba článků roste o 1,5 měsíčně, každý článek se rozjíždí několik měsíců a smyčka zvedá návštěvy všech článků podle toho, kolik jich už je. S nejčastějšími hodnotami přinese PPC hned 3 000 návštěv a 36 000 Kč měsíčně, po odečtení rozpočtu 6 000 Kč, za dva roky 144 000 Kč. Obsah PPC v návštěvách dožene ve 12. měsíci a za dva roky vydělá 377 000 Kč. Simulace pak jde po měsících 10 000krát s hodnotami vylosovanými z rozpětí.

**Výsledek.** Obsah dožene PPC v měsíčních návštěvách mezi 8. a 14. měsícem (10. až 90. percentil), v polovině scénářů do 11. měsíce. Po roce je obsah v mínusu v 77 ze 100 scénářů, po dvou letech vydělá víc než PPC v 88 ze 100. PPC prodělává ve 23 ze 100 (drahý proklik a málo výdělku na návštěvu). Když rozpočet po dvou letech zastavíš, PPC hned spadne na nulu, články vydělávají dál. Bez posilující smyčky by ale za dva roky vyšly obě strategie skoro stejně (153 000 proti 144 000 Kč při nejčastějších hodnotách): náskok obsahu dělá hlavně smyčka, tedy nejméně jisté číslo v modelu. (Model nepočítá se stárnutím článků, skutečný náskok bude menší.)

**Rozhodnutí.** Na dva roky vyhrává obsah, ale jen díky smyčce, kterou zatím nikdo nezměřil. Rozumný postup: začít psát, PPC držet, dokud obsah nedožene, a mezitím měřit smyčku. Přinášejí nové články odkazy (Ahrefs)? Rostou s nimi i starší články (Search Console)? Když se smyčka do půl roku neukáže, poměr přehodnotit.

**Stejně se dá počítat:**
- E-shop: časté slevy zvednou prodej v akci, ale roste zásoba zákazníků, kteří čekají na slevu, a mimo akce se prodává míň.
- E-mail: častější rozesílky přinesou víc hned, ale zásoba odběratelů se rychleji vyprazdňuje odhlášením.
- Sociální sítě: víc sledujících dá větší dosah a další sledující, dokud se cílová skupina nevyčerpá.

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Jaký výsledek sleduješ a v jakém horizontu? (výdělek za dva roky, počet zákazníků za tři roky)
2. Jaké strategie chceš porovnat? (vše do PPC, vše do obsahu; slevy každý měsíc, nebo jednou za čtvrtletí)
3. Co se v systému hromadí a co to plní nebo vyprazdňuje? (články přibývají a stárnou, zákazníci přicházejí a odcházejí)
4. Co se samo posiluje a co brzdí? AI navrhne smyčky, ty je opravíš.
5. Jak dlouho trvá, než se změna projeví? (rozjezd článku, doba, než si zákazníci zvyknou na slevy)
6. Ke každé rychlosti a zpoždění: nejméně, nejčastěji, nejvíc. Odkud to číslo je (data, nástroj, zkušenost, odhad)?

Pak AI nakreslí smyčky, shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Model je zjednodušení. Používej ho na porovnání strategií, ne na přesná čísla.
- Rychlosti a zpoždění dej jako rozpětí.

## Související metody

- [Kauzální grafy (DAG)](../7-systemy/kauzalni-grafy.md): nakresli, co co ovlivňuje, než začneš měřit
- [Agentní modelování (agent-based modeling)](../7-systemy/agentni-modelovani.md): simulace mnoha zákazníků najednou
- [Prediktivní modely](../4-predikce/prediktivni-modely.md): kolik poptávky a tržeb přijde samo

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Systémová dynamika.

Tady jsou hlavní veličiny a vazby v mém systému: [popis]. Nakresli, co co posiluje a brzdí, zeptej se mě na hrubé rychlosti a nasimuluj vývoj na [období] pro strategie [A] a [B].

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda systemova-dynamika
```
