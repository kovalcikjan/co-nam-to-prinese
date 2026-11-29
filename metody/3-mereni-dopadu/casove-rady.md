# Časové řady

**Oblast 3 · Měření skutečného dopadu** · otázka oblasti: *Kolik z toho je naše zásluha?*

## Jednou větou

**Trend, sezónnost a mimořádné události.** Rozložíš data v čase na dlouhodobý trend, pravidelné výkyvy během roku a jednorázové události. Teprve pak vidíš, co je opravdu nové.

## Do hloubky

**Jak to funguje uvnitř.** Každou hodnotu v čase rozložíš na tři části. Trend je dlouhodobý směr, třeba pomalý růst webu. Sezónnost je to, co se pravidelně opakuje: propad v létě, špička před Vánoci, slabší víkendy. Zbytek je to, co zbude po odečtení trendu a sezónnosti. Trend se počítá klouzavým průměrem přes celý cyklus (u měsíčních dat přes 12 měsíců), sezónnost jako průměrná odchylka každého měsíce od trendu napříč roky.

**Sčítat, nebo násobit.** Rozklad může části sčítat (leden má o 5 000 návštěv méně) nebo násobit (leden má o 15 % méně). Když web roste a výkyvy rostou s ním, hodí se násobení.

**Proč nestačí srovnat s minulým měsícem.** Meziměsíční srovnání míchá sezónu se skutečnou změnou. Meziroční srovnání (stejný měsíc loni) sezónu odstraní, ale ne trend ani posunuté svátky. Rozklad ukáže všechno najednou.

**Jak číst výsledek.** Graf má čtyři řádky: data, trend, sezónnost a zbytek. Pozornost si zaslouží zbytek, který vybočí výrazně víc než obvykle, často se bere dvojnásobek jeho typického výkyvu (směrodatné odchylky). Zlom v trendu ukazuje změnu, která trvá.

**Předpoklady.** Spolehlivý rozklad chce aspoň dva celé cykly, u roční sezóny ideálně dva až tři roky. Sezónnost se v čase moc nemění. Měření je celou dobu stejné: přechod na GA4, consent mode nebo nová cookie lišta vypadají v datech jako skutečný zlom.

**Varianty.** STL: rozklad, který snese odlehlé hodnoty a pomalu se měnící sezónnost. Prophet: knihovna, která počítá i se svátky a zlomy trendu. U denních dat týdenní cyklus a sedmidenní klouzavý průměr.

**Nástroje.** Python (`statsmodels` s funkcemi `seasonal_decompose` a `STL`, knihovna `prophet`). V Excelu a Google Sheets klouzavý průměr a průměr podle měsíců, v Excelu i `FORECAST.ETS`, který sezónnost počítá sám. Data dá GA4 a Search Console (drží jen 16 měsíců, starší data si ukládej exportem), sezónnost oboru Google Trends.

## Kdy použít

- Když potřebuješ vědět, co je sezóna a co skutečná změna.
- Před každým srovnáním před a po.

## Kdy ne

- Když máš data kratší než jeden celý cyklus (u roční sezóny aspoň rok).

## Co potřebuješ

- Data v čase, ideálně týdenní nebo denní, aspoň rok nebo dva.
- Seznam známých událostí (kampaně, updaty, výpadky).

## Postup s AI

1. Dej AI export dat v čase.
2. Nech je rozložit na trend, sezónnost a zbytek.
3. Nech označit neobvyklé výkyvy a porovnej je se seznamem událostí.
4. Teprve zbytek po odečtení trendu a sezóny ukazuje, co je opravdu nové.

## Příklad z marketingu

**Situace.** Srovnávač půjček měl v lednu o 20 % méně návštěv z Googlu než v prosinci. Šéf se ptá, jestli se něco rozbilo.

**Vstupy.**

| Krok | Hodnota | Odkud |
|---|---|---|
| Návštěvy z Googlu po měsících | 3 roky | GA4 |
| Prosinec | 55 000 návštěv | GA4 |
| Leden | 44 000 návštěv (−20 %) | GA4 |
| Trend | +1 % měsíčně | rozklad dat za 3 roky |
| Sezónnost | prosinec 5 % nad trendem, leden 15 % pod ním | rozklad dat za 3 roky |
| Typický výkyv zbytku | ±3 % | rozklad dat za 3 roky |

**Výpočet.** Prosinec je 5 % nad trendem, trend je tedy 55 000 / 1,05 ≈ 52 400. V lednu trend povyroste o 1 % na 52 900 a leden bývá 15 % pod ním: čekat se dalo 52 900 × 0,85 ≈ 45 000 návštěv. Přišlo 44 000.

**Výsledek.** Sezóna s trendem vysvětlí 18 z 20 procentních bodů poklesu. Leden je jen o 2 % pod očekáváním, což je v mezích typického výkyvu (±3 %). Nic se nerozbilo, je to sezóna.

**Rozhodnutí.** Nic neopravovat. V reportu ukazovat leden proti očekávání (−2 %), ne proti prosinci (−20 %). Hlídat únor: kdyby skončil pod očekáváním o 6 % a víc (dvojnásobek typického výkyvu), je to signál hledat příčinu.

**Stejně se dá počítat:**
- PPC: letní pokles konverzí (méně poptávky v sezóně, ne horší kampaně).
- E-shop: lednový propad tržeb po Vánocích proti trendu a loňskému lednu.
- Sociální sítě: dosah příspěvků, který kolísá podle dne v týdnu (týdenní cyklus).

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Co sleduješ a co tě znepokojilo nebo potěšilo? (návštěvy z Googlu, leden −20 % proti prosinci)
2. Jak dlouhou historii máš a po jakých úsecích? (3 roky po měsících, rok po dnech; Search Console drží jen 16 měsíců)
3. Jaký cyklus v datech čekáš? (roční sezóna, týden, výplatní termíny)
4. Jaké známé události v datech jsou? (kampaně, updaty Googlu, výpadky, Velikonoce a další posunuté svátky)
5. Měnilo se během té doby měření? (přechod na GA4, consent mode, nová cookie lišta)
6. Na co má rozklad odpovědět? (je pokles sezóna, nebo problém; od kdy se zlomil trend)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Svátky se každý rok posouvají (Velikonoce). Řekni to AI.
- Jednorázová událost v datech zkreslí sezónnost, pokud ji neoznačíš.

## Související metody

- [Prediktivní modely](../4-predikce/prediktivni-modely.md): kolik poptávky a tržeb přijde samo
- [Detekce anomálií](../4-predikce/detekce-anomalii.md): problém uvidíš dřív než klient
- [CausalImpact](../3-mereni-dopadu/causalimpact.md): když kontrolní skupina chybí, model ji poskládá z jiných řad

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Časové řady.

Tady jsou moje data v čase: [export]. Rozlož je na trend, sezónnost a zbytek, označ neobvyklé výkyvy a řekni, co je skutečná změna a co jen sezóna.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda casove-rady
```
