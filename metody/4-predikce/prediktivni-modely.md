# Prediktivní modely

**Oblast 4 · Predikce a strojové učení** · otázka oblasti: *Co nás nejspíš čeká?*  
**Krok v kruhu:** 1 Odhadni rozpětí (`/odhadni`)

## Jednou větou

**Kolik poptávky a tržeb přijde samo.** Model se z minulých dat naučí, kolik poptávky a tržeb obvykle přichází. Dostaneš výchozí čáru, od které se počítá přínos tvé práce.

## Do hloubky

**Jak to funguje uvnitř.** Model rozloží historii na tři části: trend (dlouhodobý růst nebo pokles), sezónnost (co se každý rok nebo týden opakuje) a šum (náhodné výkyvy, které nic neznamenají). Předpověď je trend prodloužený dopředu a k němu přidaný sezónní vzorec. Nejjednodušší verze jde spočítat i v tabulce: loňský stejný měsíc × meziroční růst. Rozpětí předpovědi model bere z toho, jak moc se skutečnost v minulosti od jeho čáry odchylovala.

**Proč nestačí srovnání s minulým měsícem.** Srovnání s předchozím měsícem plete sezónu s výsledkem: březen bývá silnější než únor, i když nic neuděláš. Meziroční srovnání sezónu odstraní, ale připíše tvé práci i růst, který by přišel sám. Výchozí čára zohlední obojí.

**Jak poznat, že model něco umí.** Schovej mu posledních 6 až 12 měsíců, nech je předpovědět z dřívějších dat a porovnej se skutečností (zpětný test). Měřítkem je průměrná chyba v procentech. Model musí porazit naivní předpověď „jako loni ve stejném měsíci“, jinak nemá smysl.

**Jak číst výsledek.** 80% rozpětí znamená, že skutečnost má spadnout dovnitř zhruba v 8 z 10 měsíců. Padá-li ven častěji, je rozpětí moc úzké. Přínos tvé práce je rozdíl mezi skutečností a čárou. Když skutečnost zůstane uvnitř rozpětí, od běžného kolísání ji nerozeznáš.

**Předpoklady.** Budoucnost se chová jako minulost: stejná sezóna, žádný zlom. Zlomem je migrace webu, změna měření (nový cookie banner, jiné nastavení GA4), velký update Googlu nebo nový silný konkurent. Data před zlomem buď vyřaď, nebo modelu zlom řekni.

**Varianty.** Exponenciální vyrovnávání (Holt-Winters): novější měsíce mají větší váhu než staré. Prophet: knihovna od Mety (Facebooku), která zvládá svátky a zlomy v trendu. Regrese s vnějšími vlivy (rozpočet kampaní, cena, počet stránek). Pro stovky řad najednou (každá kategorie nebo stránka zvlášť) se používá strojové učení, třeba gradient boosting.

**Nástroje.** Python (`statsmodels` pro Holt-Winters, `prophet`). Excel umí sezónní předpověď funkcí `FORECAST.ETS` a nástrojem Forecast Sheet na kartě Data, Google Sheets jen lineární trend (`FORECAST`, `TREND`). Historii návštěv vezmi z GA4: Search Console drží jen 16 měsíců, na sezónu dvou let nestačí.

## Kdy použít

- Když potřebuješ výchozí čáru: kolik přijde samo, bez tvé práce.
- Při plánování rozpočtu, kapacit a cílů.

## Kdy ne

- Když se trh právě zásadně mění a minulost neplatí.
- Když chceš dokázat příčinu. Predikce ukáže, co přijde, ne proč.

## Co potřebuješ

- Historická data (návštěvy, poptávky, tržby), ideálně aspoň dva roky.
- Co je ovlivňuje (sezóna, cena, kampaně), pokud to víš.

## Postup s AI

1. Dej AI historická data.
2. Nech ji postavit jednoduchý model s trendem a sezónností a předpověď s rozpětím.
3. Nech model otestovat na posledních měsících, které neviděl.
4. Předpověď použij jako výchozí čáru, od které měříš přínos své práce.

## Příklad z marketingu

**Situace.** Na srovnávači půjček jsi v únoru přidal osm nových stránek. V březnu přišlo z Googlu 12 000 návštěv, v únoru 7 800. Kolik z toho je tvoje práce?

**Vstupy.**

| Krok | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Návštěvy loni v únoru a v březnu | 6 500 a 7 500 | GA4, organická návštěvnost |
| Meziroční růst webu | +20 % (posledních 12 měsíců proti předchozím 12) | GA4 |
| Návštěvy letos v únoru | 7 800 (model čekal 6 500 × 1,2 = 7 800) | GA4 |
| Přesnost modelu na zpětném testu | v 10 z 12 měsíců do ±10 % | předpověď posledních 12 měsíců z dřívějších dat |
| Skutečnost letos v březnu | 12 000 | GA4 |

**Výpočet.** Z hlavy: proti únoru +4 200 návštěv, proti loňskému březnu dokonce +4 500 (+60 %). Jenže březen je silnější než únor každý rok a web roste i bez nových stránek. Výchozí čára je 7 500 × 1,2 = 9 000 návštěv, s rozpětím ±10 % tedy 8 100 až 9 900.

**Výsledek.** Přínos nových stránek je 12 000 − 9 000 = 3 000 návštěv (2 100 až 3 900), ne 4 500. Březen je nad horní hranicí rozpětí, takže nejde o běžné kolísání. Třetina „růstu“ z meziročního srovnání by přišla i bez tebe.

**Rozhodnutí.** Do reportu a do kalibračního deníku zapiš za březen +3 000 návštěv (2 100 až 3 900), ne +60 %. Stejnou čáru prodluž na další měsíce a přínos počítej proti ní každý měsíc. Kdyby březen vyšel 9 500, je uvnitř rozpětí a o přínosu stránek zatím nic neříká.

**Stejně se dá počítat:**
- PPC: kolik lidí bude hledat značku v listopadu a prosinci, aby rozpočet značkové kampaně nedošel v půlce měsíce.
- E-shop: kolik objednávek přijde před Vánoci, aby stačil sklad i zákaznická podpora.
- Obsah: kolik návštěv přinesou staré články bez aktualizace, tedy od čeho se počítá přínos jejich přepsání.

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Co chceš předpovědět, na jak dlouho dopředu a k čemu? (návštěvy na březen jako výchozí čára, poptávky na příští kvartál pro plán kapacit)
2. Jaká data máš a za jak dlouho? (měsíční návštěvy za dva roky z GA4; Search Console drží jen 16 měsíců)
3. Co v té době data narušilo? (migrace webu, změna měření, výpadek, velký update Googlu, mimořádná kampaň)
4. Kdy je tvůj rok silný a kdy slabý? (Vánoce u e-shopu, letní útlum) AI to pak ověří v datech.
5. Co v předpovídaném období uděláš jinak? (nové stránky, kampaň, změna cen) To do čáry nepatří, to se proti ní měří.
6. Jak přesnou předpověď potřebuješ, aby ti k rozhodnutí stačila? (stačí ±10 %, nebo musí být přesnější?)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Předpověď bez rozpětí je zase jen číslo z hlavy, jen z počítače.
- Čím dál do budoucnosti, tím širší rozpětí.

## Související metody

- [Časové řady](../3-mereni-dopadu/casove-rady.md): trend, sezónnost a mimořádné události
- [Detekce anomálií](../4-predikce/detekce-anomalii.md): problém uvidíš dřív než klient
- [Klasifikace](../4-predikce/klasifikace.md): šance na úspěch, třeba který článek se dostane do top 10

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Prediktivní modely.

Tady jsou moje historická data: [data]. Postav jednoduchý model s trendem a sezónností, předpověz další [počet] měsíců jako rozpětí a otestuj ho na posledních měsících, které model neviděl.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda prediktivni-modely
```
