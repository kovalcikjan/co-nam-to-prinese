# Real options

**Oblast 6 · Ekonomika a byznys** · otázka oblasti: *Kdy se nám to vrátí?*

## Jednou větou

**Začni pilotem, pak rozšiř, nebo ukonči.** Hodnotu má i možnost rozhodnout se později. Malý pilot ti koupí právo projekt rozšířit, když vyjde, nebo ho levně ukončit, když ne.

## Do hloubky

**Jak to funguje uvnitř.** Porovnáš dvě cesty. Všechno hned: zaplatíš celý projekt a dostaneš, co vyjde. Pilot: zaplatíš malou část, počkáš na první data a podle nich rozšíříš, nebo skončíš. Hodnota každé cesty je očekávaná hodnota přes všechny větve: šance na každý výsledek × co v něm vyděláš nebo proděláš, sečtené dohromady. Rozdíl mezi cestami je hodnota opce, tedy kolik ti stojí za to rozhodnout se až s daty.

**Proč to funguje.** Pilot ořízne špatné scénáře: když nevyjde, zbytek neutratíš. Dobré scénáře si necháš, jen o pár měsíců později. Čím větší nejistota a čím levnější pilot proti celku, tím víc možnost rozhodnout se později stojí.

**Jak číst výsledek.** Cesta s pilotem vyhrává, když pilot spolehlivě odliší dobrý projekt od špatného a když čekání nestojí moc. Když je výsledek skoro jistý, nebo když odklad stojí hodně (téma obsadí konkurence), vyhraje všechno hned.

**Předpoklady.** Pilot vypovídá o celku: tři stránky jsou podobné ostatním, ne nejsnazší z nich. Po pilotu jde opravdu rozšířit i skončit bez velkých ztrát. Kritérium rozšíření je dané předem. A pilot se může mýlit: vyjde náhodou, nebo nevyjde smůlou, proto počítej i s jeho chybami.

**Varianty.** Opce rozšířit (pilot, pak víc), opce ukončit (spustit a v půlce zastavit, když to nejde), opce počkat (rozhodnout se až za kvartál). Výpočet je rozhodovací strom: nejdřív pilot, pak rozhodnutí. Ve financích se reálné opce oceňují i modely pro finanční opce, v marketingu ale stačí strom.

**Nástroje.** Rozhodovací strom v Excelu nebo Google Sheets (v každé větvi pravděpodobnost × výsledek), Python se standardní knihovnou na simulaci obou cest. Výsledek pilotu změříš v Search Console (pozice a zobrazení nových stránek) a v GA4 (prokliky a konverze).

*Pojem real options zavedl v roce 1977 ekonom Stewart Myers z MIT.*

## Kdy použít

- Když jde projekt rozdělit na malý začátek a pozdější rozšíření.
- Když je nejistota velká, ale brzy se zmenší (po prvních datech).

## Kdy ne

- Když se musíš rozhodnout naráz a nejde to vrátit.

## Co potřebuješ

- Náklady pilotu a plné verze.
- Co se z pilotu dozvíš a jak to změní odhad.

## Postup s AI

1. Popiš AI projekt a možné etapy.
2. Nech porovnat dvě cesty: všechno hned, nebo pilot a pak rozhodnutí.
3. Nech spočítat očekávanou hodnotu obou cest, včetně možnosti po pilotu skončit.
4. Když má cesta s pilotem vyšší hodnotu, začni pilotem a předem si urči, podle čeho rozšíříš.

## Příklad z marketingu

**Situace.** Na srovnávači půjček chceš klastr 30 stránek o půjčkách na konkrétní účel (na auto, na bydlení, na dovolenou…). Celý stojí 150 000 Kč. Nebo napíšeš nejdřív tři stránky za 15 000 Kč a podle výsledku dopíšeš zbytek za 135 000 Kč.

**Vstupy.**

| Krok | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Klastr zabere? | 2 z 5 (40 %) | podobná témata na webu |
| Přínos 30 stránek za dva roky | 300 000 Kč, když zabere; 30 000 Kč, když ne | Search Console a provize podobných stránek |
| Pilot | 3 stránky za 15 000 Kč, výsledek za tři měsíce | plán práce |
| Jak spolehlivý je pilot | ukáže úspěch u 80 ze 100 klastrů, které zaberou, ale i u 20 ze 100, které nezaberou | podobné pilotní stránky v minulosti |
| Cena čekání | rozšíření začne o tři měsíce později, za dva roky proto vydělá o 10 % méně | odhad |

**Výpočet.** Všechno hned: 40 % × 300 000 + 60 % × 30 000 − 150 000. Pilot: rozhodovací strom se čtyřmi větvemi (klastr zabere, nebo ne × pilot ukáže úspěch, nebo ne). V každé větvi sečteš přínos a náklady, vynásobíš šancí větve a větve sečteš.

**Výsledek.**

| Cesta | Průměrný výsledek | Co se může stát |
|---|---|---|
| Všechno hned | −12 000 Kč | ve 40 ze 100 +150 000 Kč, v 60 ze 100 −120 000 Kč |
| Pilot, pak rozhodnutí | +20 000 Kč | ve 32 ze 100 +123 000 Kč, v 8 ze 100 +15 000 Kč, ve 48 ze 100 −12 000 Kč, ve 12 ze 100 zhruba −123 000 Kč |

Projekt, který naráz v průměru prodělá, s pilotem v průměru vydělá. Možnost rozhodnout se po pilotu má hodnotu zhruba 32 000 Kč. Velkou ztrátu riskuješ jen ve 12 ze 100 případů, když tě pilot oklame, místo v 60 ze 100.

**Rozhodnutí.** Začni třemi stránkami a předem napiš kritérium: když se do tří měsíců aspoň dvě ze tří dostanou do top 20 pro hlavní dotaz (Search Console), dopíšeš zbytek. Když ne, skončíš a ušetříš 135 000 Kč. Do pilotu vyber typická témata, ne nejsnazší, jinak tě pilot oklame častěji.

**Stejně se dá počítat:**
- PPC: nový trh nebo jazyk nejdřív s malým rozpočtem na měsíc, pak plná kampaň.
- E-shop: nová kategorie nejdřív s deseti produkty bez vlastního skladu, pak širší sortiment.
- Sociální sítě: krátká videa nejdřív na šest týdnů, pak stálý člověk na jejich tvorbu.

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Jaký projekt zvažuješ a jak jde rozdělit na pilot a rozšíření? (3 stránky z 30, kampaň v jednom regionu)
2. Kolik stojí pilot a kolik zbytek? (15 000 Kč a 135 000 Kč)
3. Jak často podobné projekty vyšly a kolik přinesou, když vyjdou a když ne? (2 z 5 podobných témat, přínos jako rozpětí)
4. Co z pilotu uvidíš a za jak dlouho? Jak často pilot ukáže úspěch, i když projekt nevyjde, a naopak? (pozice v Search Console po třech měsících)
5. Kolik stojí čekání na výsledek pilotu? (rozšíření o tři měsíce později, téma mezitím obsadí konkurence)
6. Podle čeho po pilotu rozšíříš, nebo skončíš? Kritérium stanov teď, ne až po výsledcích.

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Pilot musí být opravdu informativní. Malý vzorek může mást.
- Kritéria pro rozšíření stanov předem.

## Související metody

- [Hodnota informace (Value of Information)](../2-rozhodovani/hodnota-informace.md): kdy se vyplatí nejdřív levně ověřit
- [Rozhodovací stromy](../2-rozhodovani/rozhodovaci-stromy.md): navazující kroky: nejdřív test, pak rozhodnutí
- [Diskontované cash flow a NPV](../6-ekonomika/npv.md): koruna za rok má menší cenu než dnes

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Real options.

Zvažuji [projekt]. Můžu začít malým pilotem za [náklady] a pak rozšířit za [náklady]. Porovnej očekávanou hodnotu cesty „všechno hned“ a „pilot, pak rozhodnutí“ a navrhni kritéria, podle kterých po pilotu rozšířím, nebo skončím.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda real-options
```
