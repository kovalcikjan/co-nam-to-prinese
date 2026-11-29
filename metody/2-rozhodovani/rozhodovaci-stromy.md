# Rozhodovací stromy

**Oblast 2 · Rozhodování a prioritizace** · otázka oblasti: *Co udělat jako první?*

## Jednou větou

**Navazující kroky: nejdřív test, pak rozhodnutí.** Nakreslíš rozhodnutí jako větvení: co uděláš, co se může stát a co pak. Hned vidíš, jestli se vyplatí nejdřív malý test, nebo rovnou celý projekt.

## Do hloubky

**Jak to funguje uvnitř.** Strom má tři druhy uzlů. Rozhodnutí (kreslí se čtverečkem): co uděláš ty. Náhoda (kroužek): co se může stát, každá větev se svou šancí. Konec větve: výsledek v korunách. Počítá se odzadu: v každém kroužku spočítáš očekávanou hodnotu (výsledky × šance, sečtené), v každém čtverečku vybereš větev s nejvyšší hodnotou. Co zbude na začátku stromu, je hodnota nejlepší cesty.

**Proč nestačí rozhodnout naráz.** Úvaha „test stojí peníze navíc“ přehlíží, že po testu se můžeš rozhodnout jinak. Hodnota testu je v tom, že při špatném výsledku zastavíš a zbytek peněz ušetříš. Strom to započítá, intuice obvykle ne.

**Kdy se test vyplatí.** Když je nejistota velká (šance kolem poloviny), test je levný proti celé sázce a jeho výsledek opravdu změní, co uděláš dál. Když jsi si skoro jistý, že to vyjde, test jen zdrží.

**Jak číst výsledek.** Kromě nejlepší cesty se dívej na nejhorší konec každé cesty a na to, při jaké šanci se rozhodnutí otočí. Když je ta hranice daleko od tvého odhadu, rozhodnutí je pevné. Když je blízko, nejdřív zpřesni šanci.

**Předpoklady.** Šance ve větvích jsou poctivé, ideálně z referenční třídy. Test ukáže pravdu; když se může splést, musí strom počítat i s tím, jak často (to řeší hodnota informace). Rozhoduje průměr; když by tě nejhorší konec ohrozil, zvaž ho zvlášť. Peníze v různých časech bereš jako stejně cenné.

**Varianty.** Strom s nedokonalým testem: Bayesova věta přepočte šance podle výsledku testu. Diagram vlivů: úspornější zápis téhož, když by strom byl moc velký. Monte Carlo ve větvích: na konci větve celé rozpětí místo jednoho čísla. Real options: stejná logika „zkus, pak rozšiř, nebo ukonči“ u investic.

**Nástroje.** Python: pár funkcí bez knihoven, které projdou strom odzadu. Excel a Google Sheets: každý uzel jedna buňka se vzorcem; doplňky do Excelu jako PrecisionTree nebo TreePlan strom i nakreslí. Na kreslení stačí draw.io nebo diagram v Mermaidu, který ti AI napíše.

## Kdy použít

- Když rozhodnutí probíhá v krocích: test, vyhodnocení, rozšíření.
- Když se ptáš, jestli nejdřív zkusit malý pilot.

## Kdy ne

- U jednoduchého ano, nebo ne bez navazujících kroků.

## Co potřebuješ

- Možné kroky a co se po každém může stát.
- Šance na jednotlivé výsledky a jejich přínos nebo náklad.

## Postup s AI

1. Popiš AI rozhodnutí a nech ji nakreslit strom: co uděláš, co se může stát, co pak.
2. Ke každé větvi doplň šanci a přínos nebo náklad.
3. Nech spočítat, která cesta má nejvyšší očekávanou hodnotu.
4. Zeptej se, kolik by stálo za to mít informaci dřív (hodnota informace).

## Příklad z marketingu

**Situace.** Srovnávač půjček zvažuje sérii deseti článků o refinancování půjček. Pro web je to nové téma. Napsat rovnou všech deset, nebo nejdřív dva testovací a podle výsledku dalších osm?

**Vstupy.**

| Krok | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Nové téma zabere? | 2 ze 4 (50 %) | ze 4 nových témat na webu zabrala 2 |
| Jeden článek | 4 hodiny × 800 Kč = 3 200 Kč | vlastní sazba |
| Přínos deseti článků za dva roky, když téma zabere | 60 000 až 100 000 Kč, nejčastěji 80 000 Kč | podobné série, Search Console |
| Přínos deseti článků, když téma nezabere | 8 000 Kč | podobné série, které nezabraly |
| Výsledek testu | za 3 měsíce; zbytek série začne později, přínos klesne o 10 000 Kč | za jak dlouho se nové články chytají |

**Výpočet.** Strom se počítá odzadu, výsledky jsou za dva roky po odečtení nákladů:

```text
Co udělat?
├─ Rovnou 10 článků (−32 000 Kč)
│   ├─ zabere (50 %): přínos +80 000 Kč → +48 000 Kč
│   └─ nezabere (50 %): přínos +8 000 Kč → −24 000 Kč
│   očekávaně 0,5 × 48 000 + 0,5 × (−24 000) = +12 000 Kč
└─ Nejdřív 2 články (−6 400 Kč), výsledek za 3 měsíce
    ├─ zabere (50 %): dopsat 8 (−25 600 Kč), přínos +70 000 Kč → +38 000 Kč
    └─ nezabere (50 %): zastavit, 2 články přinesou +1 600 Kč → −4 800 Kč
    očekávaně 0,5 × 38 000 + 0,5 × (−4 800) = +16 600 Kč
```

**Výsledek.** Test vede o 4 600 Kč. Hlavně ale nejhorší případ je −4 800 Kč místo −24 000 Kč. Rozhodnutí se otočí, když je šance, že téma zabere, vyšší než zhruba dvě třetiny (66 %). Pak už test jen zdržuje.

**Rozhodnutí.** U nového tématu nejdřív dva články. Kdyby šlo o osvědčený typ obsahu, který vychází ve 4 z 5 případů, piš rovnou všech deset: přímá cesta pak dá očekávaně +33 600 Kč, test +29 440 Kč.

**Stejně se dá počítat:**
- PPC: týden testu na malém rozpočtu a pak celá kampaň, nebo hned celý rozpočet?
- E-shop: nová kategorie nejdřív s 20 produkty, nebo rovnou celý sortiment?
- Sociální sítě: tři testovací videa, nebo rovnou pravidelný formát na půl roku?

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. O čem rozhoduješ a jaké máš možnosti teď? (rovnou celé, nejdřív test, nedělat nic)
2. Co se může po každé možnosti stát? AI navrhne větve, ty je opravíš. (téma zabere, nezabere)
3. Jak často podobné věci vyšly? (referenční třída: ze 4 nových témat zabrala 2)
4. Kolik stojí každý krok a co přinese každý konec větve? Nejméně, nejčastěji, nejvíc. (test 6 400 Kč, série 60 000 až 100 000 Kč za dva roky)
5. Jak dlouho trvá, než test něco ukáže, a co to zdržení stojí? (3 měsíce, přínos o 10 000 Kč nižší)
6. Jak spolehlivě test ukáže pravdu? (dva články napoví, ale můžou se splést)

Pak AI nakreslí strom, shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Strom rychle roste. Drž se dvou až tří kroků a hlavních větví.
- Šance ve větvích ber z dat nebo referenční třídy.

## Související metody

- [Hodnota informace (Value of Information)](../2-rozhodovani/hodnota-informace.md): kdy se vyplatí nejdřív levně ověřit
- [Očekávaná hodnota](../2-rozhodovani/ocekavana-hodnota.md): kolik to přinese, když započítáme šanci na neúspěch
- [Real options](../6-ekonomika/real-options.md): začni pilotem, pak rozšiř, nebo ukonči

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Rozhodovací stromy.

Rozhoduji se [o čem]. Nakresli rozhodovací strom (kroky, co se může stát, co pak), zeptej se mě na šance a přínosy ve větvích a spočítej, která cesta má nejvyšší očekávanou hodnotu.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda rozhodovaci-stromy
```
