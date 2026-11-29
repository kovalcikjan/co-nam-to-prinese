# Pravděpodobnostní rozdělení

**Oblast 1 · Pravděpodobnost a nejistota** · otázka oblasti: *Jaké výsledky jsou možné?*

## Jednou větou

**Rozpětí možných výsledků místo jednoho čísla.** Místo „přinese to 80 tisíc“ řekneš „spíš 20 až 120 tisíc, nejčastěji kolem 50“. Rozpětí přizná, co nevíš, a ukáže riziko.

## Do hloubky

**Jak to funguje uvnitř.** Rozdělení říká, jak pravděpodobná je každá možná hodnota. Ze tří čísel (nejméně, nejčastěji, nejvíc) se dá postavit trojúhelník: nejvyšší je u nejčastější hodnoty a ke krajům klesá k nule. Plocha pod ním mezi dvěma hodnotami je pravděpodobnost, že výsledek padne mezi ně. Program z rozdělení vylosuje tisíce hodnot, nebo ho spočítá přímo, a čte z něj percentily: pod 10. percentil padne jeden výsledek z deseti, pod 90. percentil devět z deseti.

**Proč nestačí jedno číslo.** Dva odhady se stejnou nejčastější hodnotou můžou nést úplně jiné riziko: „500 až 700“ je skoro jistota, „0 až 3 000“ je sázka. Jedno číslo ten rozdíl schová a neřekne, jak často výsledek spadne pod hranici, která tě zajímá.

**Jak číst výsledek.** „Typické číslo“ má tři podoby. Nejčastější hodnota je vrchol křivky. Medián je hodnota uprostřed: polovina výsledků je pod ním, polovina nad ním. Průměr je to, co vyjde v průměru, když se věc mnohokrát opakuje. U souměrného rozpětí jsou všechny tři stejné, u rozpětí s dlouhým koncem nahoru je průměr nejvýš. Pro jednu věc komunikuj medián a rozpětí od 10. do 90. percentilu. Když sčítáš víc věcí (deset článků), sčítej průměry, ne nejčastější hodnoty ani mediány.

**Jaké rozdělení zvolit.** Trojúhelníkové, když máš jen tři čísla. PERT je jeho uhlazená verze, která dá nejčastější hodnotě větší váhu. Beta rozdělení se hodí pro podíly mezi 0 a 100 % (CTR, konverzní poměr), lognormální pro veličiny, které nemůžou být záporné a mají dlouhý konec nahoru (návštěvnost, tržby). Normální rozdělení (zvon) jen pro souměrné veličiny daleko od nuly.

**Předpoklady.** Tři čísla musí znamenat, co říkají: nejméně a nejvíc jsou hranice, které skoro jistě nepřekročíš, ne „slušně nízko“ a „slušně vysoko“. Trojúhelník je bere doslova, nic pod minimem, nic nad maximem. Když jsi „nejvíc“ napsal opatrně, rozdělení podcení šťastné scénáře.

**Varianty.** Empirické rozdělení: místo trojúhelníku vezmeš rovnou výsledky podobných věcí (referenční třída). Rozdělení pro krok ano, nebo ne: hod mincí se šancí, třeba 40 %. Když se výsledek skládá z víc nejistých kroků, rozdělení se spojí v simulaci Monte Carlo.

**Nástroje.** Python (`random.triangular`, `random.lognormvariate`, `random.betavariate`, modul `statistics`). Excel a Google Sheets: `NORM.INV`, `LOGNORM.INV` a `BETA.INV` spolu s `NÁHČÍSLO()` / `RAND()` losují z běžných rozdělení; trojúhelník vestavěný nemají, dá se napsat vzorcem. Tři čísla podepřou Search Console a Ahrefs (výsledky podobných stránek, hledanost).

## Kdy použít

- Kdykoli někdo chce slyšet, kolik to přinese.
- Když potřebuješ ukázat riziko, ne jen potenciál.

## Kdy ne

- Když je výsledek opravdu jistý (pevná cena, smlouva). Tam stačí číslo.

## Co potřebuješ

- Ke každému neznámému číslu tři hodnoty: nejméně, nejčastěji, nejvíc.
- Odkud ta čísla máš (data, zkušenost, odhad).

## Postup s AI

1. Řekni AI, co odhaduješ, a nech ji rozložit výsledek na pár neznámých.
2. Ke každé neznámé dej tři hodnoty: nejméně, nejčastěji, nejvíc.
3. Nech AI nakreslit, jak rozdělení vypadá, a říct, s jakou pravděpodobností padne výsledek do které části.
4. Výsledek komunikuj jako rozpětí: „s 80% pravděpodobností mezi X a Y, nejčastěji Z“.

## Příklad z marketingu

**Situace.** Na srovnávači půjček plánuješ průvodce „Jak spočítat RPSN“. Šéf se ptá, kolik návštěv měsíčně bude mít, až se usadí. Chce jedno číslo do plánu obsahu, kde je cíl 1 000 návštěv měsíčně na článek.

**Vstupy.**

| Vstup | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Nejméně | 200 návštěv měsíčně | nejslabší z podobných průvodců na webu |
| Nejčastěji | 600 návštěv měsíčně | typický podobný průvodce, Search Console |
| Nejvíc | 3 000 návštěv měsíčně | nejlepší podobný průvodce, hledanost tématu z Ahrefs |
| Tvar | trojúhelníkové rozdělení | víc než tři čísla nevíme |

**Výpočet.** Z hlavy by do plánu šlo 600, nejčastější hodnota. Program místo toho vezme trojúhelník 200, 600 a 3 000 a spočítá z něj medián, průměr, 10. a 90. percentil a šanci, že článek překoná cíl 1 000.

**Výsledek.** Nejčastěji 600, ale víc než 600 bude mít článek v 86 ze 100 případů, protože rozpětí má dlouhý konec nahoru. Medián je 1 170, průměr 1 270. S 80% pravděpodobností bude mezi 530 a 2 180 návštěvami. Cíl 1 000 překoná v 60 ze 100 případů.

**Rozhodnutí.** Do plánu napiš: „Polovina scénářů nad 1 170 návštěv, s 80% pravděpodobností 530 až 2 180, cíl 1 000 splní asi v 6 z 10 případů.“ Pro plán deseti takových článků sečti průměry: zhruba 12 700 návštěv měsíčně, ne 10 × 600 = 6 000. Pokud články na sobě nezávisí, je součet v 9 z 10 scénářů nad 10 000.

**Stejně se dá počítat:**
- PPC: kolik poptávek přinese kampaň za měsíc při pevném rozpočtu.
- E-shop: průměrná hodnota objednávky v nové kategorii.
- Sociální sítě: dosah placeného příspěvku.

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Jaké číslo odhaduješ a za jaké období? (návštěvy článku měsíčně po roce, poptávky z kampaně za měsíc)
2. Je to jedno neznámé číslo, nebo se skládá z víc nejistých kroků? (u víc kroků AI navrhne simulaci Monte Carlo)
3. Pod jakou hodnotu to skoro jistě nespadne a nad jakou to skoro jistě nepůjde? (nejméně a nejvíc)
4. Jaká hodnota je nejčastější? Odkud čísla máš (data, nástroj, zkušenost, odhad)? (Search Console podobných článků, Ahrefs)
5. Může to dopadnout mnohem líp než obvykle, ale mnohem hůř ne? (dlouhý konec nahoru, typicky u návštěvnosti a tržeb)
6. Jakou hranici sleduješ? (cíl, minimum, náklady: AI spočítá šanci, že ji výsledek překoná)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Rozpětí z hlavy bývají moc úzká. Zkontroluj je kalibrací.
- Nejčastější hodnota není totéž co průměr. U nesouměrných rozdělení se liší hodně.

## Související metody

- [Kalibrace odhadů](../1-nejistota/kalibrace-odhadu.md): aby rozpětí „na 90 %“ opravdu sedělo devětkrát z deseti
- [Monte Carlo simulace](../1-nejistota/monte-carlo.md): spojí rozpětí jednotlivých kroků do tisíců scénářů
- [Odhad podle referenční třídy (base rate)](../1-nejistota/referencni-trida.md): začni tím, jak obvykle dopadly podobné projekty

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Pravděpodobnostní rozdělení.

Chci odhadnout [co]. Pomoz mi vyjádřit odhad jako rozdělení: zeptej se na nejnižší, nejčastější a nejvyšší hodnotu každého neznámého čísla a ukaž, jak pravděpodobné jsou různé výsledky.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda pravdepodobnostni-rozdeleni
```
