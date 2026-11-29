# Portfolio optimalizace

**Oblast 5 · Optimalizace zdrojů** · otázka oblasti: *Jak rozdělit čas a peníze?*  
**Krok v kruhu:** 2 Rozhodni (`/rozhodni`)  
**Ukázka z přednášky:** [Tři projekty: návratnost a riziko](../../priklady/tri-projekty/)

## Jednou větou

**Mix jistých malých výher a velkých sázek.** Jako u investic: neskládáš jen nejvýnosnější projekty, ale mix, který vydělá a zároveň tě nepoloží, když jedna sázka nevyjde.

## Do hloubky

**Jak to funguje uvnitř.** Každou kombinaci projektů popíšeš dvěma čísly: očekávaný přínos (průměr ze simulace) a riziko, třeba šance, že skončíš v minusu. Přínosy se sčítají, rizika ne. Když projekty nezávisí na stejné věci, špatný výsledek jednoho často vyrovná dobrý výsledek druhého. Proto bývá mix méně rizikový než každý projekt zvlášť. Výpočet projde kombinace, které se vejdou do kapacity, a vyřadí ty, které jsou v přínosu i v riziku horší než nějaká jiná.

**Proč nestačí vybrat projekty s nejvyšším průměrem.** Průměr neřekne, jak často prohraješ. Projekt s pěkným průměrem může být sázka, která většinou nevyjde a průměr jí táhne nahoru pár velkých výher. Když na jedné takové sázce visí celé čtvrtletí, je to nepříjemné, i když se „v průměru“ vyplatí.

**Jak číst výsledek.** Kombinace si nakresli do grafu: vodorovně riziko, svisle průměrný přínos. Nejlepší kombinace leží na horním levém okraji, říká se mu efektivní hranice: víc přínosu tam jde získat jen za víc rizika. Kterou z nich vybrat, rozhodne riziko, které snesete. To si určete předem, jinak si pravidlo přizpůsobíte výsledku.

**Předpoklady.** Přínos a riziko každého projektu znáš aspoň jako rozpětí nebo simulaci. Víš, jak moc projekty závisí na stejné věci (stejné klíčové slovo, jeden update Googlu, jeden kanál). Když závislost nezadáš, výpočet ukáže riziko menší, než je.

**Varianty.** Klasický model měří riziko rozptylem (jak moc výsledky kolísají) a závislost korelací (jak moc se projekty hýbou spolu). Pro marketing bývá srozumitelnější šance na ztrátu nebo 10. percentil. Bez výpočtu se používá hrubé pravidlo 70/20/10: většina do osvědčeného, menší část do rozšíření, malá část do pokusů.

**Nástroje.** Python (`random`, `numpy`; pro finanční portfolia knihovna `PyPortfolioOpt`). Excel a Google Sheets: scénáře ze simulace ve sloupcích, `AVERAGE`, `PERCENTILE` a `COUNTIF` pro šanci na minus, Solver pro výběr kombinace.

*Teorii portfolia publikoval Harry Markowitz v roce 1952, v roce 1990 za ni dostal Nobelovu cenu za ekonomii.*

## Kdy použít

- Když skládáš plán na čtvrtletí nebo rok z víc projektů s různým rizikem.
- Když nechceš, aby jeden neúspěch zničil celé období.

## Kdy ne

- U jediného projektu.

## Co potřebuješ

- U každého projektu rozpětí přínosu (nejlépe ze simulace) a nároky.
- Kolik rizika snesete (třeba „nechceme skončit v minusu s pravděpodobností vyšší než 20 %“).

## Postup s AI

1. Dej AI simulace nebo rozpětí přínosů projektů.
2. Nech spočítat různé kombinace: očekávaný přínos a šanci na špatný výsledek.
3. Vyber kombinaci s dobrým přínosem a přijatelným rizikem.
4. Typicky: pár jistých menších výher a jedna nebo dvě velké sázky.

## Příklad z marketingu

**Situace.** Na srovnávači půjček máš 40 hodin. Stránka „půjčka na auto“ je sázka: na 1. stránku Googlu se dostane ve 2 z 5 případů. Chceš ji udělat, ale nechceš, aby výsledek celé práce visel na jedné sázce. Co k ní přidat, nebo ji vyměnit za něco jiného?

**Vstupy.**

| Projekt | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Kalkulačka | 15 h (12 000 Kč); zabere ve 3 ze 4, pak 1 500 až 4 000 Kč měsíčně (nejčastěji 2 500) od 2. měsíce | historie podobných úprav |
| Půjčka na auto | 25 h (20 000 Kč); na 1. stránku ve 2 z 5, rozjezd 2 až 8 měsíců | simulace z ukázky 1 |
| Série článků | 40 h (32 000 Kč); zabere ve 4 z 5, pak 7 000 až 17 000 Kč měsíčně (nejčastěji 12 000), začne za 5 až 9 měsíců, plně o půl roku později | historie podobných sérií |

**Výpočet.** Stejná simulace jako v ukázce 6: 10 000 scénářů po měsících na dva roky dopředu. Pro každou možnost se spočítá průměrný zisk po odečtení nákladů a v kolika scénářích skončí v minusu, po roce a po dvou letech.

**Výsledek.**

| Možnost | V minusu po roce | V minusu po dvou letech | Průměrný zisk po dvou letech |
|---|---|---|---|
| Jen auto (25 h) | 60 ze 100 | 60 ze 100 | +42 tisíc Kč |
| Jen kalkulačka (15 h) | 25 ze 100 | 25 ze 100 | +34 tisíc Kč |
| Kalkulačka + auto (40 h) | 40 ze 100 | 16 ze 100 | +76 tisíc Kč |
| Série článků (40 h) | 67 ze 100 | 20 ze 100 | +106 tisíc Kč |

Samotné auto je v minusu i po dvou letech v 60 ze 100: když se nedostane na 1. stránku, nevydělá skoro nic. S kalkulačkou je po dvou letech v minusu jen v 16 ze 100, méně než auto i kalkulačka samy. Do minusu se kombinace dostane hlavně tehdy, když nevyjde ani jedno. Série je sama malé portfolio deseti článků, proto po dvou letech prodělá jen ve 20 ze 100, ale první rok ji drží pomalý rozjezd.

**Rozhodnutí.** Riziko, které snesete, si určete předem. Když platí „po roce nechceme být v minusu ve víc než polovině případů“, projde samotná kalkulačka a kalkulačka s autem. Kombinace má vyšší průměr (po roce +18 tisíc proti +10 tisícům). Na dva roky projde i série a vyhraje průměrem, rizikem je na tom podobně jako kombinace. Samotné auto neprojde ani v jednom horizontu.

**Stejně se dá počítat:**
- PPC: rozpočet mezi osvědčené kampaně a testy nových formátů, aby test, který nevyjde, nepoložil celý měsíc.
- Obsah a SEO: redakční plán jako mix aktualizací starých článků (častá menší výhra) a nových témat (sázky).
- Sociální sítě: pravidelné formáty, které spolehlivě drží dosah, a pár pokusů o virální obsah nebo spolupráci s tvůrci.

*Čísla jsou vymyšlená pro ilustraci, vycházejí ze simulace v [příkladu](../../priklady/tri-projekty/).*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Jaké projekty zvažuješ a kolik každý stojí? (hodiny, peníze)
2. Kolik máš celkem kapacity a na jaké období plánuješ? (40 hodin, čtvrtletí)
3. Jak často vyšly podobné projekty a kolik přinesou, když vyjdou? (referenční třída; nejméně, nejčastěji, nejvíc)
4. Kdy začne každý projekt vydělávat? (od 2. měsíce, za 5 až 9 měsíců)
5. Závisí projekty na stejné věci? (stejné klíčové slovo, jeden update Googlu, stejný kanál)
6. Kolik rizika snesete a za jak dlouho? (po roce nechceme být v minusu ve víc než polovině případů)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Když projekty závisí na stejné věci (třeba na jednom updatu Googlu), rizika se nevyruší, ale sečtou.
- Riziko, které snesete, si určete předem.

## Související metody

- [Lineární a celočíselné programování](../5-optimalizace/linearni-programovani.md): co se vejde do hodin nebo rozpočtu
- [Robustní optimalizace](../5-optimalizace/robustni-optimalizace.md): plán, který vydrží chybu v odhadech
- [Očekávaná hodnota](../2-rozhodovani/ocekavana-hodnota.md): kolik to přinese, když započítáme šanci na neúspěch

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Portfolio optimalizace.

Tady jsou moje projekty s rozpětím přínosu a nároky: [data]. Spočítej různé kombinace, které se vejdou do [kapacita]: očekávaný přínos a šanci, že skončíme pod [hranice]. Doporuč kombinaci s dobrým poměrem přínosu a rizika.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda portfolio
```
