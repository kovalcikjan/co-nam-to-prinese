# Hodnota informace (Value of Information)

**Oblast 2 · Rozhodování a prioritizace** · otázka oblasti: *Co udělat jako první?*  
**Krok v kruhu:** 2 Rozhodni (`/rozhodni`)

## Jednou větou

**Kdy se vyplatí nejdřív levně ověřit.** Kolik by stálo za to znát odpověď dřív, než se rozhodneš. Když je test levnější než možná chyba, nejdřív testuj.

## Do hloubky

**Jak to funguje uvnitř.** Spočítáš dvě čísla. První: očekávaný výsledek, když se rozhodneš hned podle toho, co víš teď. Druhé: očekávaný výsledek, kdybys předem věděl, jak to dopadne, a v každém případě zvolil to nejlepší. Rozdíl je hodnota dokonalé informace. Je to strop: víc nesmí stát žádný test, ať je jakkoli přesný. Skutečný test se občas splete, proto má hodnotu nižší. Spočítá se přes Bayesovu větu, tedy podle toho, jak výsledek testu změní šance.

**Proč nestačí „radši to ověříme“.** Informace má cenu jen tehdy, když může změnit rozhodnutí. Když bys udělal totéž, ať test dopadne jakkoli, má test nulovou hodnotu, i když je zajímavý. Naopak u drahého rozhodnutí na hraně může mít velkou cenu i levný test.

**Jak číst výsledek.** Hodnotu informace porovnej s cenou testu v penězích i v čase. Nejvyšší je, když jsi blízko hranice mezi ano a ne a v sázce je hodně. U tlačítka z ukázky 3 vyšla očekávaná ztráta jen 40 Kč měsíčně. To je zároveň hodnota dokonalé informace, proto nemělo smysl test prodlužovat.

**Předpoklady.** Umíš říct, jak by který výsledek testu změnil rozhodnutí. Šance před testem jsou poctivé (referenční třída). Výpočet nepočítá se zdržením: když test trvá týdny, přičti k jeho ceně, co mezitím nevyděláš (cost of delay).

**Varianty.** Hodnota dokonalé informace (strop) a hodnota konkrétního testu nebo vzorku, který se může mýlit. Hodnota informace o jednom předpokladu: po analýze citlivosti víš, co nejvíc hýbe výsledkem, a počítáš, kolik stojí za to ověřit právě to. Rozhodovací strom, kde je test první větví.

**Nástroje.** Python: simulace jako u Monte Carlo, kde se pro každý scénář spočítá i nejlepší volba, kdybys ho znal předem. Excel a Google Sheets: tabulka scénářů se šancí a výsledkem každé možnosti, `MAX()` po řádcích a `SUMPRODUCT()`. Cenu testu zjistíš snadno: hodiny práce, rozpočet testovací kampaně v Google Ads, dny, než se výsledek ukáže v Search Console.

*Teorii hodnoty informace popsal v roce 1966 Ronald Howard ze Stanfordovy univerzity.*

## Kdy použít

- Když nevíš klíčový předpoklad a rozhodnutí je drahé.
- Po analýze citlivosti: víš, co nejvíc hýbe výsledkem, a ptáš se, jestli to nejdřív ověřit.

## Kdy ne

- Když je rozhodnutí levné a vratné. Pak je rychlejší to zkusit.

## Co potřebuješ

- Rozhodnutí a jeho možné výsledky.
- Nejistý předpoklad, který chceš ověřit, a kolik by test stál.

## Postup s AI

1. Řekni AI, o čem rozhoduješ a který předpoklad je nejistý.
2. Nech spočítat očekávaný výsledek, když se rozhodneš hned, a když budeš předpoklad znát.
3. Rozdíl je hodnota informace. Porovnej ji s cenou testu.
4. Když je test levnější, nejdřív testuj.

## Příklad z marketingu

**Situace.** Stránka „půjčka na auto“ z ukázky 1 stojí 25 hodin, tedy 20 000 Kč. Přinese buď hodně, nebo skoro nic, podle toho, jestli se dostane na 1. stránku Googlu. Vyplatí se nejdřív za 3 hodiny napsat menší testovací článek na příbuzné slovo a podle něj se rozhodnout?

**Vstupy.**

| Krok | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Stránka na 1. stránce Googlu? | 2 z 5 (40 %) | [ukázka 1](../../priklady/pujcka-na-auto/), podobné stránky webu |
| Přínos za rok na 1. stránce | v průměru 80 000 Kč | simulace z ukázky 1 |
| Přínos za rok mimo 1. stránku | v průměru 3 000 Kč | simulace z ukázky 1 |
| Stránka | 25 hodin × 800 Kč = 20 000 Kč | vlastní sazba |
| Testovací článek | 3 hodiny × 800 Kč = 2 400 Kč | vlastní sazba |
| Jak často test ukáže pravdu | 4 z 5 (80 %) | odhad ze zkušenosti s podobnými testy |

**Výpočet.**
- Rozhodnout hned: stránka se vyplatí, očekávaně 0,4 × 80 000 + 0,6 × 3 000 − 20 000 = 13 800 Kč za rok.
- Kdybys věděl předem: když se dostane na 1. stránku, napíšeš ji a vyděláš 60 000 Kč, jinak ji nenapíšeš a neztratíš nic. V průměru 0,4 × 60 000 = 24 000 Kč.
- Hodnota dokonalé informace: 24 000 − 13 800 = 10 200 Kč.
- Test, který trefí 4 z 5: po dobrém výsledku stoupne šance na 1. stránku na 73 % a stránku napíšeš, po špatném klesne na 14 % a nenapíšeš. Program z toho spočítá hodnotu testu.

**Výsledek.** Dokonalá informace by měla cenu nejvýš 10 200 Kč. Test, který trefí pravdu ve 4 z 5 případů, má hodnotu 3 360 Kč, po odečtení jeho ceny zbude asi 960 Kč. Vyplatí se, ale těsně: musí trefit pravdu aspoň zhruba v 77 ze 100 případů. Kdyby trefil jen v 7 z 10, neměl by žádnou hodnotu, protože i po špatném výsledku by se stránka pořád vyplatila napsat.

**Rozhodnutí.** Testovací článek napiš, jen když bude výsledek rychle a dá se mu věřit. Strop 10 200 Kč říká i to, že test za víc než 10 200 Kč (necelých 13 hodin práce) se nevyplatí nikdy, ať by byl jakkoli přesný.

**Stejně se dá počítat:**
- PPC: týden testu nového cílení na malém rozpočtu, než do něj přesuneš všechno.
- E-shop: krátký průzkum mezi zákazníky, než zavedeš dopravu zdarma.
- E-mail: test dvou předmětů na 10 % adres, než rozešleš všem.

*Čísla jsou vymyšlená pro ilustraci, výchozí výpočet je v [příkladu](../../priklady/pujcka-na-auto/).*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. O čem rozhoduješ a jaké máš možnosti? (napsat stránku, nebo ne; spustit kampaň, nebo ne)
2. Který předpoklad nejvíc rozhoduje a jak často podobné věci vyšly? (dostane se na 1. stránku: 2 z 5)
3. Co přinese každá možnost, když předpoklad vyjde, a co když ne? (80 000 Kč ročně, nebo 3 000 Kč)
4. Jaký test by předpoklad ověřil, kolik stojí a za jak dlouho dá výsledek? (testovací článek za 3 hodiny, výsledek za šest týdnů)
5. Jak často test ukáže pravdu? (4 z 5 případů; stačí hrubý odhad)
6. Udělal bys něco jinak, kdyby test dopadl špatně? Když ne, test nemá hodnotu.

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Test nemusí dát úplnou odpověď. Počítej s tím, že informace bude jen částečná.
- Hodnota informace je nejvyšší u nejistých a drahých rozhodnutí. U jistých se testovat nevyplatí.

## Související metody

- [Analýza citlivosti](../1-nejistota/analyza-citlivosti.md): který předpoklad nejvíc hýbe výsledkem
- [Rozhodovací stromy](../2-rozhodovani/rozhodovaci-stromy.md): navazující kroky: nejdřív test, pak rozhodnutí
- [Real options](../6-ekonomika/real-options.md): začni pilotem, pak rozšiř, nebo ukonči

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Hodnota informace (Value of Information).

Rozhoduji se [o čem]. Nejistý je hlavně předpoklad [jaký]. Spočítej, kolik by stálo za to ho znát dřív, než se rozhodnu, a porovnej to s cenou testu [částka nebo hodiny].

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda hodnota-informace
```
