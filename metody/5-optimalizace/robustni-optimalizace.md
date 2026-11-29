# Robustní optimalizace

**Oblast 5 · Optimalizace zdrojů** · otázka oblasti: *Jak rozdělit čas a peníze?*

## Jednou větou

**Plán, který vydrží chybu v odhadech.** Nehledá plán nejlepší pro jeden odhad, ale takový, který dopadne dobře, i když se v odhadech spleteš.

## Do hloubky

**Jak to funguje uvnitř.** Místo jednoho odhadu vstupů zadáš, v čem se můžeš splést: rozpětí (šance zabrat 60 až 80 %) nebo několik scénářů (odhady sedí, pomalejší rozjezd, nižší přínos). Každý plán spočítáš v každém scénáři a vybíráš podle pravidla pro horší případy, ne podle průměru. Nejčastější pravidla jsou dvě. Maximin: vyber plán, jehož nejhorší výsledek je nejlepší. Nejmenší lítost: vyber plán, u kterého nejméně prohraješ proti volbě, kterou bys udělal, kdybys scénář znal předem. Ze simulace jde vybírat i podle 10. percentilu.

**Proč nestačí optimalizovat odhad.** Optimalizace vybere plán, u kterého vychází nejvíc. A nejvíc často vychází tam, kde jsi přínos přecenil. Proto plán „nejlepší na papíře“ v realitě často zklame, anglicky se tomu říká optimizer's curse (prokletí optimalizátoru). Robustní přístup se ptá jinak: který plán dopadne slušně, i když se v odhadech spletu?

**Jak se liší od portfolia.** Portfolio počítá s rizikem, které znáš: projekt vyjde ve 2 z 5 a výpočet s tím pracuje. Robustní optimalizace počítá s tím, že i ta 2 z 5 může být špatně, protože stojí na pěti podobných stránkách.

**Jak číst výsledek.** Tabulka plán × scénář. Když jeden plán vyhrává ve všech scénářích, je volba robustní a můžeš se na ni spolehnout. Když se pořadí v některém scénáři otočí, zjisti, jak je ten scénář pravděpodobný a o kolik bys prohrál. Rozdíl mezi průměrem nejlepšího plánu a průměrem robustního plánu je cena jistoty: kolik platíš za to, že tě chyba v odhadu nepoloží.

**Předpoklady.** Plán je robustní jen vůči chybám, které do scénářů dáš. Když chybí nepříjemný scénář (nový konkurent, update Googlu), je robustnost falešná. Naopak příliš široké rozpětí vede k plánu „nedělat nic“, protože ten nikdy neprodělá.

**Varianty.** Robustní lineární programování, kde má každý vstup místo čísla interval. Stochastické programování, které scénáře váží pravděpodobností. Hledání bodu zvratu: o kolik se musí odhad splést, aby se pořadí plánů otočilo. Optimalizace podle 10. percentilu nebo průměru nejhorších případů.

**Nástroje.** Excel a Google Sheets: tabulka plán × scénář, `MIN` pro nejhorší výsledek každého plánu, `MAX` pro výpočet lítosti. Python (`random` pro scénáře, `cvxpy` nebo `Pyomo` pro robustní lineární úlohy).

## Kdy použít

- Když si nejsi jistý vstupy a špatné rozhodnutí by bolelo.
- Když nejlepší plán na papíře stojí na jednom optimistickém předpokladu.

## Kdy ne

- Když jsou vstupy dobře známé.

## Co potřebuješ

- Možné plány a scénáře vstupů (nebo simulaci).

## Postup s AI

1. Dej AI plány a scénáře nebo rozpětí vstupů.
2. Nech spočítat, jak každý plán dopadne v každém scénáři.
3. Vyber plán, který dopadne dobře i v horších scénářích (třeba podle 10. percentilu), ne jen v průměru.
4. Porovnej, kolik průměrného přínosu za tu jistotu platíš.

## Příklad z marketingu

**Situace.** Na srovnávači půjček vybíráš, do čeho dát 40 hodin. Na dva roky vychází série článků o 30 tisíc lépe než kalkulačka se stránkou „půjčka na auto“. Jenže šance a přínosy jsou odhady ze čtyř nebo pěti podobných projektů. Vydrží volba, když se v odhadech spleteš?

**Vstupy.** Scénáře chyb, každý platí pro oba plány:

| Scénář | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Odhady sedí | vstupy z ukázky 6 | historie podobných projektů |
| Nižší šance | každá šance o jeden úspěch méně: kalkulačka 2 ze 4, auto 1 z 5, série 3 z 5 | malé referenční třídy, stačí jeden neúspěch navíc |
| Pomalejší rozjezd | všechno začne vydělávat o 3 měsíce později | zkušenost, že se věci zdrží |
| Nižší přínos | přínos po rozjezdu o třetinu nižší | pokles CTR, nižší provize |
| Všechno najednou | všechny tři chyby současně | nejhorší rozumný případ |

**Výpočet.** Simulace z ukázky 6 (10 000 scénářů) proběhne pro každý plán v každém z pěti scénářů chyb. Sleduje se průměrný zisk po odečtení nákladů po dvou letech. Pravidlo maximin: vyhraje plán s nejlepším nejhorším výsledkem.

**Výsledek.**

| Scénář | Kalkulačka + auto | Série článků |
|---|---|---|
| Odhady sedí | +76 tisíc Kč | +106 tisíc Kč |
| Nižší šance | +32 tisíc | +73 tisíc |
| Pomalejší rozjezd | +66 tisíc | +78 tisíc |
| Nižší přínos | +40 tisíc | +60 tisíc |
| Všechno najednou | +7 tisíc | +23 tisíc |

Série vyhraje ve všech pěti scénářích a i její nejhorší výsledek je lepší (+23 proti +7 tisícům). Nejvíc se náskok zmenší při pomalejším rozjezdu, z 30 na 12 tisíc. Pořadí by otočila jen chyba, která dopadne hlavně na sérii: kdyby vyšly 3 z 5 sérií a ostatní odhady seděly, vede kalkulačka + auto o 3 tisíce (+76 proti +73). Po roce je to naopak, kalkulačka + auto vede ve všech pěti scénářích.

**Rozhodnutí.** Na dva roky série. Volba je robustní, vydrží, i když se spleteš ve všem najednou. Slabé místo je jediné: šance série, která stojí na pěti podobných sériích. Než se rozhodneš, zjisti, proč se ta pátá nepovedla a jestli se to může stát znovu. Robustní optimalizace tady volbu nezměnila, ale ukázala, co ověřit. Když peníze potřebuješ zpátky do roka, je robustní volbou kalkulačka + auto.

**Stejně se dá počítat:**
- PPC: rozpočet, který vydělá, i když cena za proklik v sezóně vyskočí o třetinu nebo přijde nový konkurent.
- E-shop: kolik zboží objednat na sezónu, když poptávka může být o polovinu nižší i vyšší, než čekáš.
- SEO: obsahový plán, který se vyplatí, i když AI odpovědi ve vyhledávání uberou část prokliků.

*Čísla jsou vymyšlená pro ilustraci, vycházejí ze simulace v [příkladu Tři projekty](../../priklady/tri-projekty/).*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Mezi jakými plány vybíráš a za jaké období je hodnotíš? (kalkulačka + auto, nebo série; rok, nebo dva roky)
2. Které vstupy jsou nejistější? (šance, že projekt zabere, rozjezd, přínos po rozjezdu)
3. V čem by ses mohl realisticky splést? Popiš horší, ale možné scénáře. (o jeden úspěch méně, o 3 měsíce později, o třetinu méně)
4. Dopadne chyba na všechny plány stejně, nebo jen na některý? (pomalejší indexace zdrží všechno, slabá série jen sérii)
5. Jaký výsledek je pro tebe nepřijatelný? (ztráta přes 30 000 Kč, nevrátit se do roka)
6. Chceš plán s nejlepším nejhorším výsledkem, nebo s nejmenší lítostí? AI ti rozdíl vysvětlí na tvém případu.

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Přílišná opatrnost taky stojí peníze. Hledej rovnováhu.
- Scénáře musí zahrnout i ty nepříjemné.

## Související metody

- [Portfolio optimalizace](../5-optimalizace/portfolio.md): mix jistých malých výher a velkých sázek
- [Monte Carlo simulace](../1-nejistota/monte-carlo.md): spojí rozpětí jednotlivých kroků do tisíců scénářů
- [Lineární a celočíselné programování](../5-optimalizace/linearni-programovani.md): co se vejde do hodin nebo rozpočtu

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Robustní optimalizace.

Mám tyto plány: [plány] a nejisté vstupy v rozpětí: [vstupy]. Spočítej, jak každý plán dopadne v tisících scénářů, a doporuč plán, který dopadne dobře i v horších scénářích. Řekni, kolik průměrného přínosu za to platím.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda robustni-optimalizace
```
