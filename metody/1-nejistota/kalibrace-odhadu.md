# Kalibrace odhadů

**Oblast 1 · Pravděpodobnost a nejistota** · otázka oblasti: *Jaké výsledky jsou možné?*

## Jednou větou

**Aby rozpětí „na 90 %“ opravdu sedělo devětkrát z deseti.** Zapisuj si odhady s rozpětím a po čase je porovnej se skutečností. Když se trefuješ jen v polovině případů, dávej širší rozpětí.

## Do hloubky

**Jak to funguje uvnitř.** Každý odhad zapíšeš jako rozpětí s jistotou. Rozpětí „na 90 %“ je takové, o kterém si myslíš, že do něj skutečnost padne devětkrát z deseti. Po čase spočítáš míru zásahu: kolik skutečností padlo do rozpětí, děleno počtem odhadů. U rozpětí na 90 % má vyjít kolem 90 %. Odhady typu ano, nebo ne („stránka bude do půl roku v top 10, šance 70 %“) seskupíš podle jistoty: z věcí, kterým jsi dal 70 %, se má splnit zhruba sedm z deseti.

**Proč nestačí intuice.** Lidé dávají rozpětí příliš úzká. V psychologických pokusech se do rozpětí „na 90 %“ obvykle trefí výrazně méně než devět z deseti. Bez deníku na to nepřijdeš: paměť si nechá zásahy a omyly přepíše na „to se nedalo čekat“.

**Jak přesné to je.** S deseti odhady je vyhodnocení hrubé. I dokonale kalibrovaný člověk se při deseti odhadech na 90 % trefí devětkrát nebo desetkrát jen asi ve třech případech ze čtyř. Sedm a méně zásahů z deseti už je ale varování: dokonale kalibrovanému se to stane asi v 7 případech ze 100.

**Jak číst výsledek.** Nestačí počet zásahů, dívej se i na to, kam skutečnost padla mimo. Když skoro vždy pod rozpětí, nejsi jen moc sebejistý, ale i optimista, a celé rozpětí patří níž.

**Předpoklady.** Rozpětí zapisuješ předem, ne až po výsledku. Vyhodnocuješ všechny odhady, i ty nepříjemné. Kalibrace platí pro podobný druh odhadů: kdo se trefuje v návštěvnosti, nemusí se trefovat v termínech.

**Varianty.** Rovnocenná sázka: vsadil bys raději na to, že skutečnost padne do tvého rozpětí, nebo na kolo štěstí s výhrou v 9 případech z 10? Když na kolo, je rozpětí užší, než si myslíš. Kalibrační trénink na otázkách se známou odpovědí dá zpětnou vazbu za hodinu místo za čtvrtletí. Brierovo skóre hodnotí odhady ano, nebo ne jedním číslem: průměr druhých mocnin rozdílu mezi odhadnutou šancí a výsledkem (1 = stalo se, 0 = nestalo se), čím nižší, tím lepší.

**Nástroje.** Šablona kalibračního deníku, tabulka v Google Sheets nebo Excelu (sloupec „trefa“ přes `IF` a `AND`, míra zásahu přes `AVERAGE`), Python (modul `statistics`). Skutečnosti doplníš z GA4, Search Console nebo Google Ads.

*Brierovo skóre navrhl v roce 1950 meteorolog Glenn Brier pro hodnocení předpovědí počasí.*

## Kdy použít

- Když pravidelně odhaduješ přínosy, termíny nebo rozpočty a chceš se trefovat častěji.
- Když tým dává rozpětí, ale nikdo nekontroluje, jestli sedí.

## Kdy ne

- U jednorázového odhadu. Kalibrace potřebuje víc odhadů a čas.

## Co potřebuješ

- Deník odhadů: co jsi odhadl, jaké rozpětí, jak moc sis byl jistý. Šablona je v [sablony/kalibracni-denik.md](../../sablony/kalibracni-denik.md).
- Po čase skutečný výsledek.

## Postup s AI

1. Každý odhad zapiš jako rozpětí s jistotou, třeba „na 90 % mezi X a Y“.
2. Po skončení dopiš skutečnost.
3. Po 10 až 20 odhadech dej deník AI a nech spočítat, kolik skutečností padlo do rozpětí.
4. Když je to výrazně méně než devět z deseti, rozšiř rozpětí. Když skoro vždy, můžeš je zúžit.

## Příklad z marketingu

**Situace.** Za čtvrtletí jsi na srovnávači půjček u 12 nových článků odhadl návštěvnost za první tři měsíce, vždy jako rozpětí „na 90 %“. Čtvrtletí skončilo a chceš vědět, jestli se tvým rozpětím dá věřit, než podle nich schválíš další plán obsahu.

**Vstupy.**

| Vstup | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Odhady na 90 % | 12 článků, návštěvy z Googlu za první 3 měsíce | kalibrační deník |
| Ukázka jednoho řádku | odhad 800 až 1 500 návštěv, skutečnost 520 | deník, GA4 |
| Skutečnost v rozpětí | 6 z 12 | GA4 |
| Skutečnost mimo rozpětí | 5× pod spodní hranicí, 1× nad horní | GA4 |

**Výpočet.** Míra zásahu je 6 z 12 = 50 %, cíl je 90 %. Kdyby rozpětí opravdu platila na 90 %, šest a méně zásahů z dvanácti by přišlo čistou smůlou asi v 5 případech z 10 000. Smůla to tedy není. Navíc pět ze šesti omylů leží pod rozpětím.

**Výsledek.** Tvoje rozpětí „na 90 %“ se chovají jako rozpětí na 50 %. Jsou moc úzká a k tomu posunutá nahoru: odhaduješ optimisticky.

**Rozhodnutí.** Příští čtvrtletí dávej rozpětí zhruba dvakrát až dvaapůlkrát širší (při zvonovitém rozložení chyb je rozpětí na 90 % asi 2,4× širší než rozpětí na 50 %) a spodní hranici posuň dolů víc než horní nahoru. Rozšiř i rozpětí v rozpracovaných odhadech, třeba ve vstupech do simulace. Po dalším čtvrtletí deník vyhodnoť znovu.

**Stejně se dá počítat:**
- PPC: odhady měsíční ceny za konverzi u nových kampaní.
- E-mail: odhady míry prokliku jednotlivých rozesílek.
- E-shop: odhady tržeb z akcí a výprodejů.

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Co odhaduješ opakovaně? (návštěvnost nových článků, cenu za konverzi kampaní, hodiny na zakázku)
2. Máš deník odhadů? Kolik má řádků a s jakou jistotou jsou rozpětí (na 90 %, na 80 %)? (šablona `sablony/kalibracni-denik.md`)
3. Zapsal jsi rozpětí předem? Jsou v deníku i odhady, které nevyšly?
4. Jaká byla u každého řádku skutečnost a odkud ji máš? (GA4, Search Console, Google Ads, výkazy hodin)
5. Máš v deníku i šance typu ano, nebo ne? (stránka bude v top 10 s pravděpodobností 70 %; vyhodnocují se zvlášť)
6. Jsou to tvoje odhady, nebo celého týmu? Chceš výsledek po lidech?

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Lidé bývají přehnaně sebejistí. Studenti, kteří odhadovali, kdy dopíšou práci, „když se všechno pokazí“, ten termín dodrželi jen v 48,7 % případů (Buehler, Griffin, Ross, 1994).
- Vyhodnocuj poctivě i odhady, které nevyšly. Bez nich kalibrace nefunguje.

## Související metody

- [Pravděpodobnostní rozdělení](../1-nejistota/pravdepodobnostni-rozdeleni.md): rozpětí možných výsledků místo jednoho čísla
- [Odhad podle referenční třídy (base rate)](../1-nejistota/referencni-trida.md): začni tím, jak obvykle dopadly podobné projekty
- [Bayesovská statistika](../1-nejistota/bayesovska-statistika.md): zpřesní odhad, když přijdou nová data

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Kalibrace odhadů.

Tady je můj deník odhadů s rozpětím a skutečnými výsledky: [deník]. Spočítej, jak často se skutečnost trefila do rozpětí, a řekni, jestli mám rozpětí rozšířit, nebo zúžit.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda kalibrace-odhadu
```
