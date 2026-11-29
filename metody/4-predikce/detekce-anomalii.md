# Detekce anomálií

**Oblast 4 · Predikce a strojové učení** · otázka oblasti: *Co nás nejspíš čeká?*

## Jednou větou

**Problém uvidíš dřív než klient.** Hlídá data a upozorní, když se něco chová jinak než obvykle, třeba náhlý pokles návštěv. Problém řešíš dřív, než si ho všimne klient.

## Do hloubky

**Jak to funguje uvnitř.** Nejdřív se určí, co je pro daný den normální, a pak se měří, jak daleko je od toho skutečnost. Jednoduchý a spolehlivý postup: vezmi stejný den v týdnu za posledních 8 týdnů a spočítej medián (prostřední hodnotu). Obvyklé kolísání je medián odchylek od mediánu, vynásobený 1,48, aby odpovídal směrodatné odchylce. Hodnota víc než 3 obvyklá kolísání od mediánu je anomálie. Medián se na rozdíl od průměru nenechá rozhodit jednou starou anomálií v historii.

**Proč nestačí koukat do reportu.** Měsíční report problém ukáže, až když stojí celý měsíc. Srovnání se včerejškem zase plete běžné výkyvy (víkend, svátek) s problémem. Hlídání proti normálu pro konkrétní den odpoví každé ráno na jednu otázku: je to ještě běžné kolísání?

**Jak nastavit citlivost.** Přísnější práh znamená méně falešných poplachů, ale pozdější odhalení. Když se kolísání chová jako normální rozdělení, dá hlídání poklesu s prahem 2 falešný poplach zhruba jednou za 44 dní, s prahem 3 jednou za dva roky. Jenže poplachy se sčítají: u 20 hlídaných metrik přijde s prahem 2 falešný poplach skoro každý druhý den, s prahem 3 zhruba jednou za pět týdnů.

**Jak číst výsledek.** Poplach říká jen „něco je jinak“, ne proč. Nejdřív prověř měření (měřicí kód, filtry, změny nastavení), pak web (nasazení nové verze, výpadek, rychlost) a teprve potom trh (konkurence, update Googlu, sezóna).

**Předpoklady.** Historie ukazuje normál: staré výpadky a mimořádné kampaně z ní vyřaď, nebo počítej s mediánem. Sezóna se musí promítnout do normálu (Vánoce, svátky, výplatní termíny). Data musí být úplná: včerejšek se v GA4 ještě může dopočítávat a Search Console má data se zpožděním 2 až 3 dny.

**Varianty.** Pevná pravidla pro jasné případy (nula konverzí = poplach hned). Předpověď s rozpětím: model časové řady řekne, co čekat, a hlídá se, co padne mimo. CUSUM: sčítá malé odchylky den po dni a odhalí plíživý pokles, který denní práh nevidí. Pro stovky metrik najednou strojové učení, třeba Isolation Forest.

**Nástroje.** GA4 umí vlastní statistiky (custom insights), které při neobvyklé změně pošlou e-mail. Python (`pandas` na klouzavý medián, `statsmodels` na rozklad řady na trend, sezónu a zbytek, `scikit-learn` na `IsolationForest`). Jednoduché hlídání zvládne i Google Sheets se skriptem v Apps Scriptu, který ráno pošle e-mail.

## Kdy použít

- Když hlídáš víc webů, kampaní nebo metrik a nestíháš je kontrolovat ručně.
- Když chceš poznat problém (výpadek měření, pokles pozic) dřív než klient.

## Kdy ne

- Když data skáčou tak, že běžné výkyvy jsou větší než problémy, které hledáš.

## Co potřebuješ

- Pravidelný export metrik (denně nebo týdně).
- Historii, ze které je vidět, co je normální.

## Postup s AI

1. Dej AI historii metriky.
2. Nech určit normální rozpětí pro každý den nebo týden, i se sezónou.
3. Nech označit hodnoty mimo rozpětí.
4. Pro pravidelné hlídání nech napsat skript, který to dělá automaticky.

## Příklad z marketingu

**Situace.** Na srovnávači půjček chceš hlídat prokliky k poskytovatelům. Každé ráno skript porovná včerejšek s normálem pro stejný den v týdnu.

**Vstupy.**

| Krok | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Metrika | prokliky k poskytovatelům za den | GA4, událost prokliku |
| Posledních 8 úterků | 109 až 131, medián 119,5 | GA4 |
| Obvyklé kolísání | ±9 prokliků | medián odchylek × 1,48, spočítá skript |
| Práh poplachu | 3 obvyklá kolísání pod mediánem, tedy pod 93 | volíš ty |
| Výdělek na prokliku | 54 Kč | provize partnerů |
| Včera (úterý) | 64 | GA4 |

**Výpočet.** Stejný den v týdnu proto, že víkendy mají jiný normál: srovnání se včerejškem by každé pondělí hlásilo růst a každou sobotu pokles. Včerejších 64 prokliků je o 55,5 pod mediánem, tedy zhruba 6 obvyklých kolísání. Takový pád náhodou nepřichází.

**Výsledek.** Ve středu v 7 ráno přijde e-mail. Za hodinu je jasno: po úterním nasazení nové verze webu nefunguje na mobilu tlačítko „Chci půjčku“. Každý den výpadku stojí zhruba 55 prokliků po 54 Kč, tedy asi 3 000 Kč. Kdyby se na to přišlo až v měsíčním reportu za tři týdny, bylo by to přes 60 000 Kč.

**Rozhodnutí.** Hlídání nech běžet denně pro pět hlavních metrik s prahem 3. Falešný poplach pak přijde zhruba jednou za pět měsíců, takže poplachy nikdo nepřestane číst. Pro nulu (žádné prokliky, žádné konverze) přidej pevné pravidlo, které hlásí hned. Každý poplach zapiš i s příčinou, ať příště víš, kde hledat.

**Stejně se dá počítat:**
- PPC: denní útrata a cena za konverzi (přestřelený rozpočet, rozbitá konverzní akce).
- E-shop: objednávky po hodinách (výpadek platební brány v pátek večer).
- SEO: prokliky z Search Console po týdnech pro každý typ stránek (pokles po nasazení nebo po updatu Googlu).

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Jakou metriku chceš hlídat a jak často? (prokliky denně, útrata v Google Ads po hodinách)
2. Jak dlouhou historii máš a jsou v ní známé výpadky nebo mimořádné kampaně? (aspoň 8 týdnů, kvůli sezóně lépe rok)
3. Jak se metrika mění během týdne a roku? (slabší víkendy, Vánoce, svátky)
4. Hlídáš pokles, růst, nebo obojí? (pokles konverzí, skok útraty)
5. Kolik falešných poplachů sneseš a jak rychle potřebuješ problém poznat? (jeden za měsíc, do druhého rána)
6. Kdo upozornění dostane a co pak udělá? (e-mail správci webu, seznam nejčastějších příčin)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Moc citlivé hlídání otravuje falešnými poplachy a lidé ho přestanou číst.
- Anomálie není vysvětlení. Příčinu musíš najít sám.

## Související metody

- [Časové řady](../3-mereni-dopadu/casove-rady.md): trend, sezónnost a mimořádné události
- [Prediktivní modely](../4-predikce/prediktivni-modely.md): kolik poptávky a tržeb přijde samo
- [Korelace versus kauzalita](../3-mereni-dopadu/korelace-vs-kauzalita.md): růst po kampani není automaticky jejím důsledkem

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Detekce anomálií.

Tady je historie metriky [jaké]: [data]. Urči normální rozpětí pro každý den (i se sezónou), označ hodnoty mimo něj a napiš skript, který to bude kontrolovat pravidelně.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda detekce-anomalii
```
