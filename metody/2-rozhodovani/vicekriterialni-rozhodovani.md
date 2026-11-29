# Vícekriteriální rozhodování

**Oblast 2 · Rozhodování a prioritizace** · otázka oblasti: *Co udělat jako první?*

## Jednou větou

**Když nejde jen o peníze.** Stanovíš si pár kritérií, třeba přínos, riziko, pracnost a dopad na značku, a dáš jim váhy. Projekty pak porovnáš podle všech najednou.

## Do hloubky

**Jak to funguje uvnitř.** Nejčastější postup je vážený součet. Každá možnost dostane v každém kritériu body na stejné stupnici, třeba 1 až 5. Body vynásobíš vahou kritéria (váhy dávají dohromady 100 %) a sečteš. U kritérií, kde je víc horší (riziko, pracnost), stupnici otoč: 5 bodů znamená nejmenší riziko nebo nejméně práce. Kritéria v různých jednotkách (Kč, hodiny) nejdřív převeď na body, třeba nejlepší možnost 5, nejhorší 1 a ostatní poměrně mezi nimi.

**Proč nestačí diskuse.** V debatě vyhraje kritérium, o kterém se zrovna mluví, nebo názor nejvýš postaveného. Tabulka oddělí dvě otázky: co je pro nás důležité (váhy) a jak si která možnost vede (body). Spor se pak zúží na konkrétní buňku, o které se dá mluvit.

**Odkud brát body.** Peněžní kritérium vezmi z odhadu očekávané hodnoty a převeď na body. Riziko a soulad se strategií ať hodnotí dva až tři lidé nezávisle a body se zprůměrují. Velký rozdíl mezi hodnotiteli je sám o sobě informace: vidí každý jiné riziko.

**Jak číst výsledek.** Malý rozdíl ve skóre (3,6 proti 3,5) je remíza, ne vítězství. Důležitější než pořadí je otázka, jak moc by se musely změnit váhy, aby vyhrála jiná možnost. Když stačí malá změna, rozhodnutí je na hraně a stojí za to dál diskutovat.

**Předpoklady.** Kritéria se nepřekrývají (přínos a tržby by byly totéž dvakrát). Slabost v jednom kritériu jde vyvážit silou v jiném. Když nejde (právní riziko, strop rozpočtu), udělej z kritéria podmínku a možnosti, které ji nesplní, vyřaď předem.

**Varianty.** AHP (analytický hierarchický proces): váhy nevymýšlíš přímo, ale odvodíš je z párového srovnání („kolikrát je přínos důležitější než riziko?“). TOPSIS: vyhrává možnost nejbližší ideálu a nejvzdálenější nejhoršímu případu. Váhy od víc lidí: každý je dá sám a hned je vidět, kde se tým rozchází.

**Nástroje.** Excel a Google Sheets: váhy v jednom řádku, body pod nimi a `SUMPRODUCT()` spočítá skóre každé možnosti. Python: pár řádků bez knihoven, plus přepočet s jinými vahami.

## Kdy použít

- Když rozhodnutí nestojí jen na penězích: značka, riziko, pracnost, strategie.
- Když se tým neshodne, protože každý hodnotí podle jiného kritéria.

## Kdy ne

- Když jde opravdu jen o peníze. Pak stačí očekávaná hodnota.

## Co potřebuješ

- Tři až pět kritérií a jejich váhy (kolik které znamená).
- Hodnocení každé možnosti podle každého kritéria.

## Postup s AI

1. Nech AI pomoct vybrat tři až pět kritérií, která opravdu rozhodují.
2. Dohodněte váhy dřív, než uvidíte výsledky.
3. Ohodnoťte každou možnost a nech AI spočítat vážené skóre.
4. Nech AI ukázat, jak by se pořadí změnilo při jiných vahách.

## Příklad z marketingu

**Situace.** Srovnávač půjček vybírá jeden větší projekt na příští čtvrtletí: novou stránku „půjčka na auto“, PPC kampaň na „rychlá půjčka“, nebo sérii článků z finanční gramotnosti. PPC slibuje nejvíc peněz nejrychleji, ale „rychlé půjčky“ mají špatnou pověst. Rozhodnout jen podle peněz?

**Vstupy.** Váhy tým dohodl předem. Body 1 až 5, víc je lepší: u rizika a pracnosti 5 znamená nejmenší riziko a nejméně práce.

| Kritérium (váha) | Stránka auto | PPC kampaň | Série článků | Odkud |
|---|---|---|---|---|
| Přínos (40 %) | 3 | 5 | 4 | odhad očekávané hodnoty, převedený na body |
| Riziko pro značku (30 %) | 4 | 1 | 5 | nezávislé hodnocení tří lidí z týmu |
| Pracnost (20 %) | 4 | 4 | 2 | odhad hodin |
| Soulad se strategií (10 %) | 3 | 2 | 5 | strategie webu: důvěryhodný rádce, ne prodejce úvěrů |

**Výpočet.** Skóre je součet bodů × váha. Série: 4 × 0,4 + 5 × 0,3 + 2 × 0,2 + 5 × 0,1 = 4,0. Stránka auto: 3 × 0,4 + 4 × 0,3 + 4 × 0,2 + 3 × 0,1 = 3,5. PPC: 5 × 0,4 + 1 × 0,3 + 4 × 0,2 + 2 × 0,1 = 3,3. Program pak zkouší jiné váhy a hledá, kdy se pořadí otočí.

**Výsledek.** Vyhrává série (4,0) před stránkou o autě (3,5) a PPC (3,3). PPC má nejvyšší přínos, ale prohraje na riziku pro značku. Vyhrála by, až kdyby přínos vážil zhruba 65 % a víc (ostatní váhy v dnešním poměru). Když má tým málo lidí a pracnost dostane 40 % (přínos 30 %, riziko 20 %, strategie 10 %), vyhraje stránka o autě, ale jen o desetinu bodu (3,6 proti 3,5).

**Rozhodnutí.** Série článků, pokud tým za vahami stojí. Výsledek je citlivější na kapacitu než na peníze: při nedostatku lidí je stránka o autě stejně dobrá volba. Diskuse se přesune od „co se mi líbí“ k „kolik nám vadí riziko pro značku a kolik máme lidí“.

**Stejně se dá počítat:**
- E-shop: výběr dopravce nebo platební brány (cena, spolehlivost, co chtějí zákazníci, pracnost napojení).
- PPC: výběr nástroje nebo agentury na správu kampaní (cena, funkce, podpora, napojení na data).
- Sociální sítě: na kterou síť jít (dosah cílové skupiny, náklady na tvorbu obsahu, riziko pro značku).

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Mezi čím vybíráš? (dvě až pět možností: tři kampaně, tři témata, dva dodavatelé)
2. Co pro rozhodnutí opravdu hraje roli? AI navrhne tři až pět kritérií, ty je opravíš. (přínos, riziko pro značku, pracnost, soulad se strategií)
3. Je některé kritérium nepřekročitelné? (právní riziko, strop rozpočtu) Možnosti, které ho nesplní, se vyřadí předem, ne vahou.
4. Jakou váhu má každé kritérium, dohromady 100 %? Rozhodni dřív, než uvidíš skóre. (přínos 40 %, riziko 30 %)
5. Kolik bodů od 1 do 5 dostane každá možnost v každém kritériu a podle čeho? (přínos z odhadu v Kč, pracnost z hodin)
6. Kdo další by vážil jinak? (vedení, obchod, klient) AI pak ukáže, jak se pořadí změní.

Pak AI shrne váhy a body do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Váhy určují výsledek. Stanov je předem, jinak si je nevědomky upravíš podle oblíbené možnosti.
- Kritéria se nemají překrývat, jinak jedno počítáš dvakrát.

## Související metody

- [Očekávaná hodnota](../2-rozhodovani/ocekavana-hodnota.md): kolik to přinese, když započítáme šanci na neúspěch
- [Portfolio optimalizace](../5-optimalizace/portfolio.md): mix jistých malých výher a velkých sázek
- [Pre-mortem](../2-rozhodovani/pre-mortem.md): představ si, že projekt selhal, a zeptej se proč

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Vícekriteriální rozhodování.

Rozhoduji mezi [možnosti]. Pomoz mi vybrat tři až pět kritérií a jejich váhy, pak se mě zeptej na hodnocení každé možnosti, spočítej vážené skóre a ukaž, jak se pořadí změní při jiných vahách.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda vicekriterialni-rozhodovani
```
