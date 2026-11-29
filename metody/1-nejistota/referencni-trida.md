# Odhad podle referenční třídy (base rate)

**Oblast 1 · Pravděpodobnost a nejistota** · otázka oblasti: *Jaké výsledky jsou možné?*  
**Krok v kruhu:** 1 Odhadni rozpětí (`/odhadni`)

## Jednou větou

**Začni tím, jak obvykle dopadly podobné projekty.** Než začneš odhadovat, podívej se, jak dopadly podobné věci, třeba tvých posledních pět stránek. Když se do top 10 dostaly dvě, začínáš na šanci 40 %, ne na pocitu.

## Do hloubky

**Jak to funguje uvnitř.** Místo abys odhadoval zevnitř (jak dobrý máš text a plán), podíváš se zvenčí: do jaké skupiny podobných věcí tvůj případ patří a jak ta skupina dopadla. Té skupině se říká referenční třída. Pro otázku ano, nebo ne spočítáš podíl úspěchů: úspěchy děleno počtem, třeba 2 z 5 = 40 %. Pro čísla (návštěvy, tržby) vezmeš rozpětí skupiny: nejhorší, prostřední (medián) a nejlepší výsledek. Teprve potom odhad posuneš podle toho, čím je tvůj případ jiný, a to spíš málo než hodně.

**Proč nestačí intuice.** Zevnitř vidíš hlavně svůj plán a scénář, ve kterém všechno vyjde. Přehlížíš, jak často podobné věci nevyšly z důvodů, které předem nikdo neviděl (update Googlu, silnější konkurence, pomalá indexace). Tomu se říká plánovací klam a pohled zvenčí ho tlumí.

**Jak přesné to je.** Pět případů dává jen hrubý start. Za 2 z 5 se klidně může schovávat skutečná šance kolem 15 % i kolem 70 %. Víc případů odhad zpřesní, ale jen když jsou pořád podobné: širší skupina je přesnější, užší je výstižnější. Hledáš rozumný kompromis mezi podobností a počtem.

**Předpoklady.** Minulé případy jsou opravdu podobné (podobně silná doména, stejný typ stránky, podobná konkurence) a mezitím se nezměnila pravidla hry. Do skupiny patří i neúspěchy: smazané stránky, zastavené kampaně. Když počítáš jen to, co si pamatuješ, pamatuješ si hlavně úspěchy.

**Varianty.** Víc referenčních tříd vedle sebe (vlastní web, celý obor, konkurence) a porovnání, jak moc se liší. Rozpětí místo podílu: 10., 50. a 90. percentil výsledků skupiny jako vstup do simulace Monte Carlo. Postupné zpřesňování: každý nový výsledek přidáš do skupiny a odhad se posune (bayesovská statistika).

**Nástroje.** Search Console (pozice a kliky vlastních podobných stránek), Ahrefs nebo Marketing Miner (jak si vedou podobné stránky konkurence), Google Ads (historie podobných kampaní). Spočítat to zvládne tabulka v Excelu nebo Google Sheets (`COUNTIF`, `MEDIAN`, `PERCENTILE`) i Python (modul `statistics`).

*Plánovací klam popsali psychologové Daniel Kahneman a Amos Tversky. Z jejich práce vychází i odhad podle referenční třídy, který pro velké projekty rozpracoval Bent Flyvbjerg.*

## Kdy použít

- Než odhadneš přínos nového článku, kampaně nebo stránky.
- Když tým odhaduje z pocitu a každý říká jiné číslo.

## Kdy ne

- Když děláš něco opravdu poprvé a nemáš s čím srovnat. I pak pomůže obecná zkušenost: v Microsoftu zlepšila metriku, kterou zlepšit měla, jen třetina testovaných nápadů (Kohavi a kol., 2012).

## Co potřebuješ

- Seznam 5 až 20 podobných věcí, které už proběhly (články, kampaně, landing pages).
- U každé, jak dopadla: dostala se do top 10, kolik přinesla, za jak dlouho.

## Postup s AI

1. Popiš AI, co chceš odhadnout, a nech ji navrhnout, co je podobná věc.
2. Dej jí výsledky podobných věcí (tabulku nebo export).
3. Nech spočítat, jak často se to podařilo a jaké bylo obvyklé rozpětí.
4. Teprve potom uprav odhad podle toho, čím je tvůj případ jiný.

## Příklad z marketingu

**Situace.** Na srovnávači půjček chceš novou stránku „půjčka na auto“. Kolega říká: „Na první stránku Googlu se určitě dostaneme, máme dobrý obsah.“ Než začneš počítat přínos, potřebuješ poctivou šanci, že se tam stránka opravdu dostane.

**Vstupy.** Referenční třída: srovnávací stránky na stejném webu z posledních dvou let s podobnou hledaností.

| Podobná stránka | Na 1. stránce Googlu? | Odkud |
|---|---|---|
| půjčka na rekonstrukci | ano | Search Console, průměrná pozice hlavního dotazu |
| půjčka pro OSVČ | ne, drží se na 2. stránce | Search Console |
| konsolidace půjček | ano | Search Console |
| půjčka na svatbu | ne | Search Console |
| půjčka pro důchodce | ne, po roce ji redakce smazala | archiv redakce |

**Výpočet.** 2 úspěchy z 5 stránek = 40 %. Pak úprava podle odlišností: téma auta má podobnou konkurenci i hledanost jako skupina, takže odhad zůstává na 40 %. Kolegovo „určitě“ znamená tiše 100 %.

**Výsledek.** Výchozí šance je 40 %, ne „určitě“. Pět stránek je málo, skutečná šance může být kolem 15 % i kolem 70 %. Když 40 % dosadíš do simulace přínosu, náklady 20 000 Kč se nevrátí v 60 ze 100 scénářů.

**Rozhodnutí.** Do odhadu přínosu jde šance 40 %, ne 100 %. Jedna stránka je tedy sázka a vyplatí se schvalovat spíš sérii témat. Po každé nové stránce doplň referenční třídu, ať se odhad zpřesňuje.

**Stejně se dá počítat:**
- PPC: kolik z posledních nových kampaní dosáhlo do měsíce cílové ceny za konverzi.
- E-shop: kolik nových kategorií přineslo do půl roku aspoň 100 objednávek.
- E-mail: jak často nová série překonala průměrnou míru prokliku newsletteru.

*Čísla jsou vymyšlená pro ilustraci, celý výpočet je v [příkladu](../../priklady/pujcka-na-auto/).*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Co chceš odhadnout a jak poznáš úspěch? (stránka na 1. stránce Googlu do půl roku, kampaň pod cílovou cenou za konverzi)
2. Co je „podobná věc“? AI navrhne kritéria, ty je upřesníš. (stejný web, podobná hledanost, posledních 18 měsíců)
3. Které podobné věci už proběhly a jak každá dopadla? Počítej i neúspěchy a smazané stránky. (export ze Search Console, přehled kampaní)
4. Odkud výsledky jsou? (Search Console, Google Ads, Ahrefs, paměť týmu)
5. Čím je tvůj případ jiný než skupina? Posouvá to šanci nahoru, nebo dolů? (silnější konkurence, nová doména, lepší obsah)
6. Máš i širší skupinu pro srovnání? (celý obor, podobné stránky konkurence z Ahrefs)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Vyber opravdu podobné věci. Stránka na silné doméně se nesrovnává se stránkou na novém webu.
- Malý vzorek (třeba pět) dává jen hrubý odhad. Ber ho jako start, ne jako pravdu.

## Související metody

- [Pravděpodobnostní rozdělení](../1-nejistota/pravdepodobnostni-rozdeleni.md): rozpětí možných výsledků místo jednoho čísla
- [Kalibrace odhadů](../1-nejistota/kalibrace-odhadu.md): aby rozpětí „na 90 %“ opravdu sedělo devětkrát z deseti
- [Bayesovská statistika](../1-nejistota/bayesovska-statistika.md): zpřesní odhad, když přijdou nová data

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Odhad podle referenční třídy (base rate).

Chci odhadnout [co]. Pomoz mi najít skupinu podobných věcí, které už proběhly, a z jejich výsledků spočítej výchozí šanci a obvyklé rozpětí.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda referencni-trida
```
