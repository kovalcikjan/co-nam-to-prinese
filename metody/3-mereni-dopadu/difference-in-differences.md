# Difference-in-Differences

**Oblast 3 · Měření skutečného dopadu** · otázka oblasti: *Kolik z toho je naše zásluha?*

## Jednou větou

**Srovnat změnu se srovnatelnou kontrolní skupinou.** Porovnáš, jak se změnily stránky, které jsi upravil, a podobné stránky, na které jsi nesáhl. Co zasáhlo obě skupiny, třeba sezóna, se odečte samo.

## Do hloubky

**Jak to funguje uvnitř.** Máš dvě skupiny (upravenou a neupravenou) a dvě období (před změnou a po ní). Spočítáš, o kolik se změnila každá skupina, a tyhle dvě změny od sebe odečteš, odtud název „rozdíl rozdílů“. Neupravená skupina ukazuje, co by se s upravenými stránkami stalo i bez zásahu: sezóna, update Googlu, výkyvy trhu. Prakticky: upravené před změnou × růst neupravených = kolik by upravené měly bez změny. Co mají navíc, je tvůj efekt.

**Klíčový předpoklad: souběžné trendy.** Metoda platí, jen když by se obě skupiny bez zásahu vyvíjely stejně. Přímo to ověřit nejde, ale můžeš se podívat do minulosti: šly křivky obou skupin před změnou souběžně? Když se rozcházely už předtím, výsledek klame.

**Proč nestačí srovnání před a po.** Srovnání před a po připíše tvé změně všechno, co se mezitím stalo. Kontrolní skupina tyhle vlivy zachytí a odečte, pokud zasáhly obě skupiny stejně.

**Jak přesné to je.** Nejistotu odhadneš z minulosti: spočítej stejný rozdíl rozdílů pro několik období, kdy jsi nic neměnil. Jak moc tehdy kolísal, tak velké rozpětí má i tvůj efekt. Efekt menší než toto běžné kolísání od náhody neodlišíš. Přesnější rozpětí dá regrese (statistický model, který rozdíl spočítá i s nejistotou).

**Předpoklady.** Souběžné trendy (viz výše). Skupiny se navzájem neovlivňují: upravené stránky neberou návštěvy neupraveným (kanibalizace) ani jim nepřidávají odkazy. Ve stejné době se u jedné ze skupin nestalo nic dalšího. Složení skupin se během měření nemění.

**Varianty.** Víc stránek a víc týdnů v jednom modelu (regrese, která zohlední každou stránku i každý týden). Postupné nasazení, kdy stránky upravuješ ve vlnách: tam prostý výpočet umí zkreslit a používají se novější varianty metody. Syntetická kontrola: kontrolní skupinu poskládáš z vážené směsi neupravených stránek tak, aby před změnou co nejlíp seděla.

**Nástroje.** Excel nebo Google Sheets stačí na čtyři součty a dvě odečtení. Python (`pandas`, `statsmodels`) na regresi a graf. Data po stránkách a týdnech dá Search Console (filtr na URL, i regulárním výrazem), data po regionech GA4.

*Proslavila ji studie ekonomů Davida Carda a Alana Kruegera z roku 1994: srovnali zaměstnanost ve fastfoodech v New Jersey, kde zvýšili minimální mzdu, a v sousední Pensylvánii, kde ne.*

## Kdy použít

- Když jsi změnil jen část stránek, kategorií nebo regionů a ostatní nechal.
- Když nejde dělat A/B test, ale máš srovnatelnou skupinu.

## Kdy ne

- Když se skupiny vyvíjely odlišně už před změnou. Pak srovnání klame.

## Co potřebuješ

- Data upravené a neupravené skupiny před změnou a po ní (třeba týdenní kliky ze Search Console).
- Datum změny.

## Postup s AI

1. Vyber srovnatelnou skupinu, na kterou jsi nesáhl (stejný typ stránek, podobná návštěvnost).
2. Dej AI data obou skupin před změnou a po ní.
3. Nech zkontrolovat, jestli se před změnou vyvíjely podobně.
4. Nech spočítat rozdíl změn a jeho nejistotu.

## Příklad z marketingu

**Situace.** Na srovnávači půjček jsi přepsal 20 z 57 recenzí poskytovatelů (tabulka poplatků, zkušenosti, časté otázky). Které přepsat, rozhodl los. Zbylých 37 zůstalo beze změny. Kolik přepis opravdu přinesl a vyplatí se přepsat i zbytek?

**Vstupy.**

| Krok | Hodnota | Odkud |
|---|---|---|
| Přepsané recenze (20), kliky za 8 týdnů před změnou | 6 000 | Search Console, filtr na URL |
| Přepsané recenze, kliky za 8 týdnů po změně | 8 400 (+40 %) | Search Console |
| Nepřepsané recenze (37), kliky za 8 týdnů před změnou | 9 000 | Search Console |
| Nepřepsané recenze, kliky za 8 týdnů po změně | 11 250 (+25 %) | Search Console |
| Vývoj obou skupin za poslední rok | souběžný, v osmitýdenních úsecích bez změn se poměr mezi nimi hýbal nejvýš o ±4 % | Search Console |
| Náklady přepisu | 20 recenzí × 4 h × 800 Kč = 64 000 Kč | odhad týmu |
| Hodnota návštěvy | 12 Kč | proklik × schválení × provize |

**Výpočet.** Kdyby přepsané recenze rostly jako nepřepsané (+25 %), měly by 6 000 × 1,25 = 7 500 kliků. Mají 8 400, tedy 900 kliků navíc za 8 týdnů. Rozpětí z dřívějšího kolísání (±4 % kolem 7 500): 600 až 1 200 kliků. Za rok to je 900 × 52 / 8 = 5 850 kliků × 12 Kč = 70 200 Kč, pokud efekt vydrží.

**Výsledek.** Přepis přinesl zhruba 900 kliků za 8 týdnů navíc, tedy +12 % proti tomu, co by bylo bez něj (rozpětí +8 až +17 %). Zbytek růstu přinesla sezóna, která zvedla i nepřepsané recenze. Za rok to dělá 47 000 až 94 000 Kč, nejspíš kolem 70 000 Kč, při nákladech 64 000 Kč. Přepis se vrátí zhruba za 11 měsíců (8 až 16). Srovnání před a po (+40 %) slibovalo návratnost za 4 měsíce.

**Rozhodnutí.** Přepsat i zbylých 37 recenzí se vyplatí, ale s očekáváním návratnosti kolem roku, ne čtyř měsíců. Přepsat je ve dvou vlnách, aby druhá polovina posloužila jako kontrola první.

**Stejně se dá počítat:**
- PPC: nová struktura kampaní jen v části regionů, ostatní regiony jako kontrola.
- E-shop: nové popisy produktů v jedné kategorii, podobná kategorie bez změny jako kontrola.
- Obsah: aktualizace starších článků blogu, podobné neaktualizované články jako kontrola.

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Co jsi změnil, u kterých stránek (kategorií, regionů) a kdy? (20 recenzí poskytovatelů, 3. března)
2. Podle čeho jsi vybíral, co upravit? (los, nebo nejlepší stránky)
3. Co zůstalo beze změny a je to srovnatelné? (37 recenzí stejného typu a podobné návštěvnosti)
4. Máš data obou skupin po týdnech, aspoň několik měsíců před změnou a celé období po ní? (kliky ze Search Console)
5. Mohly se skupiny navzájem ovlivnit, nebo se v jedné z nich stalo ve stejné době něco jiného? (interní odkazy, kanibalizace, jiná úprava)
6. Kolik změna stála a kolik má jedna návštěva hodnotu? (64 000 Kč, 12 Kč)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit, zkontroluje souběžné trendy a teprve potom počítá.

## Na co si dát pozor

- Skupiny se nesmí ovlivňovat navzájem (interní odkazy, kanibalizace).
- Nevybírej k úpravě jen nejlepší stránky. Pak srovnáváš nesrovnatelné.

## Související metody

- [Časové řady](../3-mereni-dopadu/casove-rady.md): trend, sezónnost a mimořádné události
- [CausalImpact](../3-mereni-dopadu/causalimpact.md): když kontrolní skupina chybí, model ji poskládá z jiných řad
- [Korelace versus kauzalita](../3-mereni-dopadu/korelace-vs-kauzalita.md): růst po kampani není automaticky jejím důsledkem

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Difference-in-Differences.

Změnil jsem [co] u skupiny [A], skupinu [B] jsem nechal. Tady jsou data obou skupin před změnou a po ní: [data]. Zkontroluj, jestli se před změnou vyvíjely podobně, a spočítej efekt metodou difference-in-differences jako rozpětí.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda difference-in-differences
```
