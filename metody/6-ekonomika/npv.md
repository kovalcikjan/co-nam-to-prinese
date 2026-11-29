# Diskontované cash flow a NPV

**Oblast 6 · Ekonomika a byznys** · otázka oblasti: *Kdy se nám to vrátí?*

## Jednou větou

**Koruna za rok má menší cenu než dnes.** Peníze, které přijdou později, mají menší hodnotu, protože na ně čekáš a nesou riziko. NPV převede budoucí přínosy na dnešní koruny, aby šly projekty férově porovnat.

## Do hloubky

**Jak to funguje uvnitř.** Každou budoucí částku vydělíš číslem (1 + sazba) tolikrát, kolik let na ni čekáš. Při sazbě 10 % ročně má 100 000 Kč za rok dnes hodnotu 100 000 ÷ 1,1 ≈ 90 900 Kč, za dva roky 100 000 ÷ 1,21 ≈ 82 600 Kč. NPV (net present value, čistá současná hodnota) je součet takto přepočítaných přínosů minus náklady. Čekání nemusí být v celých letech: za rok a půl se dělí číslem 1,1 umocněným na 1,5, tedy zhruba 1,154.

**Proč nestačí sečíst peníze.** Prostý součet bere korunu za dva roky stejně jako dnešní. Tím zvýhodní pomalé projekty (SEO, obsah) proti rychlým (PPC, úpravy webu). Diskontní sazba říká, kolik by peníze vynesly jinde, kdybys je měl dřív.

**Jak číst výsledek.** Kladné NPV znamená, že projekt vydělá víc, než by peníze vynesly jinde při zvolené sazbě. Mezi projekty vyhrává vyšší NPV. Užitečnější než jedno číslo je sazba, při které se pořadí projektů otočí: když je daleko od té vaší, rozhodnutí je pevné.

**Předpoklady.** Sazba je dohoda, ne fakt; jakou firma používá, ti řekne finanční oddělení. Přínosy přijdou tehdy, kdy předpokládáš. Nejistotu počítej buď v sazbě, nebo simulací, ne v obou, jinak ji započítáš dvakrát.

**Varianty.** IRR (vnitřní výnosové procento) je sazba, při které vyjde NPV přesně nula; čím vyšší, tím lepší projekt. Diskontovaná doba návratnosti říká, kdy se projekt vrátí v dnešních korunách. NPV ze simulace dá místo jednoho čísla rozpětí a šanci, že vyjde záporné.

**Nástroje.** Excel a Google Sheets mají funkce `NPV`, `XNPV` (pro nepravidelná data) a `IRR`. Pozor: `NPV` v Excelu diskontuje už první hodnotu, dnešní náklad proto přičti mimo funkci. V Pythonu stačí vzorec na jeden řádek, nebo knihovna `numpy-financial`.

## Kdy použít

- Když porovnáváš projekty, jejichž přínosy přicházejí v různé době (SEO za rok, PPC hned).
- U větších investic na víc let.

## Kdy ne

- U krátkých akcí na pár měsíců. Rozdíl bude zanedbatelný.

## Co potřebuješ

- Náklady a přínosy po měsících nebo letech.
- Diskontní sazbu: jaký výnos by peníze měly jinde (třeba 10 % ročně). Dohodni ji s financemi.

## Postup s AI

1. Dej AI tok nákladů a přínosů v čase.
2. Nech převést budoucí přínosy na dnešní koruny podle diskontní sazby.
3. Sečti je, to je NPV. Kladné NPV znamená, že projekt vydělá víc než alternativa s danou sazbou.
4. Nech porovnat projekty podle NPV a ukázat, jak se pořadí mění při jiné sazbě.

## Příklad z marketingu

**Situace.** Na srovnávači půjček můžeš 30 000 Kč dát do PPC kampaně, nebo do obsahového klastru pro SEO. Kampaň vrátí provize hned, klastr víc, ale později. Co má dnes větší hodnotu?

**Vstupy.**

| Krok | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Náklady každé možnosti | 30 000 Kč dnes | rozpočet a hodiny |
| PPC kampaň: provize | 80 000 Kč během prvních měsíců, počítáme jako dnes | podobné kampaně v Google Ads |
| Obsahový klastr: provize | 100 000 Kč, zjednodušeně najednou za rok a půl | Search Console a provize podobných klastrů |
| Diskontní sazba | 10 % ročně, pro srovnání 0 až 20 % | dohoda s financemi |

**Výpočet.** Kampaň: 80 000 − 30 000 = 50 000 Kč. Klastr: 100 000 ÷ 1,154 ≈ 86 700 Kč v dnešních korunách, po odečtení nákladů 56 700 Kč. Totéž pro další sazby:

| Sazba ročně | Klastr v dnešních korunách | NPV klastru | NPV kampaně |
|---|---|---|---|
| 0 % | 100 000 Kč | 70 000 Kč | 50 000 Kč |
| 10 % | 86 700 Kč | 56 700 Kč | 50 000 Kč |
| 16 % | 80 000 Kč | 50 000 Kč | 50 000 Kč |
| 20 % | 76 100 Kč | 46 100 Kč | 50 000 Kč |

**Výsledek.** Při 10 % ročně vede klastr o 6 700 Kč, ne o 20 000 Kč, jak říká prostý součet. Pořadí se otočí kolem 16 % ročně, nad touhle sazbou vyhraje kampaň.

**Rozhodnutí.** Když firma počítá s 10 %, klastr. Když peníze potřebuje brzy a jsou pro ni dražší než 16 % ročně (drahý úvěr, napjaté cash flow), kampaň. Náskok klastru je malý a jeho přínos nejistější, proto před rozhodnutím přidej simulaci s rozpětím.

**Stejně se dá počítat:**
- E-mail: koupit nástroj na automatizaci na tři roky dopředu se slevou, nebo platit měsíčně.
- E-shop: věrnostní program (náklady hned, vyšší nákupy postupně několik let) proti jednorázové akci.
- PPC: kolik smíš zaplatit za zákazníka, když jeho nákupy přicházejí tři roky (CLV v dnešních korunách).

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Jaké projekty porovnáváš a kolik stojí dnes? (PPC kampaň a obsahový klastr, 30 000 Kč)
2. Kdy a kolik každý přinese? Po měsících nebo letech, jako rozpětí. (kampaň hned, klastr až za rok a půl)
3. Na jak dlouho dopředu počítat a kdy přínos skončí? (kampaň skončí s rozpočtem, obsah vydrží pár let)
4. Jsou i průběžné náklady v dalších letech? (aktualizace obsahu, správa kampaně)
5. Jakou sazbu firma používá? Když nevíš, zeptej se financí, nebo počítej pro několik sazeb. (10 % ročně)
6. Počítáš nejistotu zvlášť simulací, nebo ji chceš mít v sazbě? (jen jedno z toho, ne obojí)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Sazba je předpoklad. Ukaž výsledek pro víc sazeb.
- NPV z jednoho čísla zase skrývá nejistotu. Kombinuj ji se simulací.

## Související metody

- [Doba návratnosti (payback)](../6-ekonomika/doba-navratnosti.md): kdy se nám to vrátí
- [Real options](../6-ekonomika/real-options.md): začni pilotem, pak rozšiř, nebo ukonči
- [Customer Lifetime Value (CLV) a CAC](../6-ekonomika/clv-a-cac.md): hodnota zákazníka a náklady na jeho získání

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Diskontované cash flow a NPV.

Tady jsou náklady a přínosy projektů po měsících: [data]. Spočítej NPV při diskontní sazbě [sazba] ročně, porovnej projekty a ukaž, jak se pořadí mění při jiné sazbě.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda npv
```
