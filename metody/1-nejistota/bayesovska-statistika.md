# Bayesovská statistika

**Oblast 1 · Pravděpodobnost a nejistota** · otázka oblasti: *Jaké výsledky jsou možné?*  
**Krok v kruhu:** 4 Změř a zpřesni (`/zmer`)

## Jednou větou

**Zpřesní odhad, když přijdou nová data.** Začneš s tím, co víš dnes, a každá nová data odhad posunou. Po měsíci máš přesnější číslo a nezačínáš od nuly.

## Do hloubky

**Jak to funguje uvnitř.** Pracuješ se třemi věcmi. Výchozí odhad (statistici říkají prior) je to, co víš před novými daty. Nová data řeknou, jak dobře která možná hodnota vysvětluje, co se stalo. Aktualizovaný odhad (posterior) vznikne jejich spojením: hodnoty, které data vysvětlují dobře, posílí, ostatní oslabí. U podílů (šance na 1. stránku, konverzní poměr) je to jednoduché: výchozí odhad zapíšeš jako „tolik úspěchů z tolika pokusů“ a nová data přičteš. Nový odhad = (výchozí úspěchy + nové úspěchy) / (výchozí pokusy + nové pokusy). Rozpětí kolem něj dá beta rozdělení.

**Proč nestačí klasický test ani intuice.** Klasický test odpoví „průkazné, nebo neprůkazné“ a výchozí znalost nepoužije. Bayesovský výpočet řekne přímo, s jakou pravděpodobností je B lepší než A nebo v jakém rozpětí šance leží, a dává smysl i s málem dat. Intuice zase jeden nový výsledek buď přecení („jedna stránka vyšla, už to umíme“), nebo přejde.

**Jak silný je výchozí odhad.** Váhu výchozího odhadu určuje, kolika pozorováním odpovídá. „2 z 5“ váží jako pět stránek, jedna nová stránka s ním tedy pohne hodně. „20 z 50“ váží jako padesát stránek a jedna nová ho skoro nepohne. Když nevíš skoro nic, začni s plochým výchozím odhadem: každá šance od 0 do 100 % je stejně pravděpodobná.

**Předpoklady.** Výchozí odhad je zapsaný předem, ne upravený podle výsledku. Nová data patří do stejné skupiny jako výchozí odhad (stejný web, podobné stránky). Pozorování na sobě nezávisí; když se změní svět (update Googlu), starší data ztrácejí váhu.

**Varianty.** Bayesovské A/B testy: pravděpodobnost, že B je lepší, a očekávaná ztráta při omylu (ukázka s tlačítkem v přednášce). Hierarchické modely: odhad pro malou kategorii si „půjčí sílu“ od ostatních kategorií. Bayesovské modely marketingového mixu (Meridian od Googlu, PyMC-Marketing) a CausalImpact pro dopad změny v čase.

**Nástroje.** Python: na podíly stačí `random.betavariate` ze standardní knihovny, na složitější modely PyMC. Excel a Google Sheets: `BETA.INV(0,1; úspěchy; neúspěchy)` a `BETA.INV(0,9; úspěchy; neúspěchy)` dají hranice 80% rozpětí. Data přinesou Search Console, GA4 a Google Ads.

*Metoda nese jméno anglického duchovního Thomase Bayese z 18. století. Jeho práci vydal po jeho smrti v roce 1763 Richard Price.*

## Kdy použít

- Když máš výchozí odhad a postupně přicházejí data (týdny kampaně, první měsíce stránky).
- Když chceš místo „průkazné ano, nebo ne“ slyšet, s jakou pravděpodobností.

## Kdy ne

- Když máš obrovské množství dat. Tam vyjde podobně jako klasická statistika.

## Co potřebuješ

- Výchozí odhad (třeba z referenční třídy) a jak moc sis jím jistý.
- Nová data: kolik pokusů a kolik úspěchů, nebo naměřené hodnoty.

## Postup s AI

1. Řekni AI, jaký byl tvůj výchozí odhad a jak moc sis jím byl jistý.
2. Dej jí nová data.
3. Nech spočítat aktualizovaný odhad jako rozpětí a ukázat, jak se posunul.
4. Opakuj s každými dalšími daty. Nový odhad je výchozí pro příště.

## Příklad z marketingu

**Situace.** Pro stránku „půjčka na auto“ na srovnávači půjček jsi šanci na 1. stránku Googlu odhadl z referenční třídy: 2 z 5 podobných stránek, tedy 40 %. Mezitím vyšla šestá podobná stránka a na 1. stránku se dostala. Jak se změní odhad pro příští stránku?

**Vstupy.**

| Krok | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Výchozí odhad | 2 z 5 podobných stránek na 1. stránce (40 %) | referenční třída, Search Console |
| Váha výchozího odhadu | jako 5 stránek | tolik případů za odhadem stojí |
| Nová data | 1 nová stránka, na 1. stránce je | Search Console |

**Výpočet.** Nová data se přičtou: (2 + 1) / (5 + 1) = 3 z 6 = 50 %. Program z beta rozdělení spočítá i 80% rozpětí, ve kterém skutečná šance webu leží. Pro srovnání spočítá, co kdyby stránka nevyšla, a co kdyby výchozí odhad stál na 50 stránkách místo pěti.

**Výsledek.**

| | Šance pro příští stránku | 80% rozpětí |
|---|---|---|
| Před (2 z 5) | 40 % | 14 až 68 % |
| Po úspěchu (3 z 6) | 50 % | 25 až 75 % |
| Kdyby nevyšla (2 z 6) | 33 % | 11 až 58 % |
| Výchozí 20 z 50, pak úspěch (21 z 51) | 41 % | 32 až 50 % |

Jedna úspěšná stránka posune odhad o 10 procentních bodů, protože výchozí odhad stojí jen na pěti stránkách. Kdyby stál na padesáti, posune ho zhruba o jeden bod.

**Rozhodnutí.** Do simulace pro půjčku na auto dej 50 % místo 40 %: náklady se pak nevrátí v 50 ze 100 scénářů místo 60. Rozpětí 25 až 75 % je ale pořád široké, takže jedna stránka zůstává sázka a dál platí schvalovat sérii témat. Výsledek každé další stránky přičti a odhad se bude zpřesňovat.

**Stejně se dá počítat:**
- PPC: konverzní poměr nové kampaně po prvním týdnu (výchozí odhad z podobných kampaní, pak nové kliky a konverze).
- E-mail: míra prokliku nové šablony po prvních rozesílkách.
- E-shop: konverzní poměr nové kategorie, dokud má málo návštěv.

*Čísla jsou vymyšlená pro ilustraci, výchozí odhad je z [příkladu](../../priklady/pujcka-na-auto/).*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Co chceš zpřesňovat? (šanci stránek na 1. stránku, konverzní poměr kampaně, průměrnou objednávku)
2. Jaký byl tvůj výchozí odhad a z čeho vychází? Zapsal sis ho předem? (referenční třída 2 z 5, podobné kampaně)
3. Jak silně mu věříš, kolika případům odpovídá? (pět vlastních stránek, nebo padesát stránek z oboru)
4. Jaká nová data máš a odkud? Kolik pokusů a kolik úspěchů, nebo naměřené hodnoty? (Search Console, Google Ads, GA4)
5. Patří nová data do stejné skupiny jako výchozí odhad? Nezměnilo se mezitím něco? (update Googlu, jiný typ stránky)
6. K jakému rozhodnutí odhad potřebuješ? (kolik stránek schválit, kdy ukončit test)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Výchozí odhad ovlivní výsledek hlavně u malých dat. Napiš ho poctivě a předem, ne až podle výsledku.
- Pravděpodobnost 90 % není jistota. Jednou z deseti to dopadne jinak.

## Související metody

- [Odhad podle referenční třídy (base rate)](../1-nejistota/referencni-trida.md): začni tím, jak obvykle dopadly podobné projekty
- [Experimenty a Bayesovské testování](../3-mereni-dopadu/bayesovske-testovani.md): náhodné rozdělení; pravděpodobnost místo ano, nebo ne
- [Kalibrace odhadů](../1-nejistota/kalibrace-odhadu.md): aby rozpětí „na 90 %“ opravdu sedělo devětkrát z deseti

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Bayesovská statistika.

Můj výchozí odhad byl [co, s jakou jistotou]. Teď mám nová data: [data]. Spočítej bayesovsky aktualizovaný odhad jako rozpětí a vysvětli, jak a proč se posunul.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda bayesovska-statistika
```
