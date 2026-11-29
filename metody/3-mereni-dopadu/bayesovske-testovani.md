# Experimenty a Bayesovské testování

**Oblast 3 · Měření skutečného dopadu** · otázka oblasti: *Kolik z toho je naše zásluha?*  
**Krok v kruhu:** 4 Změř a zpřesni (`/zmer`)  
**Ukázka z přednášky:** [Tlačítko A/B: bayesovské vyhodnocení](../../priklady/tlacitko-ab/)

## Jednou větou

**Náhodné rozdělení; pravděpodobnost místo ano, nebo ne.** Lidi náhodně rozdělíš na dvě skupiny a každé ukážeš jinou variantu. Bayesovské vyhodnocení řekne, s jakou pravděpodobností je která lepší.

## Do hloubky

**Jak to funguje uvnitř.** Skutečnou míru prokliku obou variant z testu přesně neznáš, víš jen, co test naměřil. Program si proto představí tisíce možných skutečných měr prokliku A a B, které by klidně mohly dát výsledek testu, a ty věrohodnější vybírá častěji (matematicky beta rozdělení, spočítané z počtu prokliků a neprokliků). U každé představené dvojice se podívá, jestli je B vyšší než A. Když je B vyšší v 94 dvojicích ze 100, říká se tomu „B je lepší s pravděpodobností 94 %“.

**Co to číslo znamená a co ne.** Říká, jak často je B lepší aspoň o chlup. Neříká, o kolik: rozdíl může být velký i zanedbatelný. Proto k pravděpodobnosti vždy patří rozpětí přínosu v korunách a to, kolik proděláš, když se spleteš.

**Stejná informace jako p-hodnota.** Klasický test i bayesovské vyhodnocení vidí stejná data, liší se otázkou. Klasický test se ptá: „Kdyby mezi variantami žádný rozdíl nebyl, jak často by náhoda dala aspoň takhle velký rozdíl?“ To je p-hodnota. Bayesovské vyhodnocení se ptá: „Jak pravděpodobné je, že je lepší B?“ U velkých testů a plochého výchozího předpokladu se čísla dají zhruba převést. Hodnota p = 0,12 počítá s odchylkou na obě strany. Polovina z ní, 0,06, odpovídá zhruba šanci, že je ve skutečnosti lepší A, a 100 % − 6 % = 94 %.

**Jak číst výsledek.** Hledej tři čísla. Pravděpodobnost, že je B lepší. Rozpětí přínosu za měsíc (třeba v 80 % scénářů). A očekávanou ztrátu: kolik v průměru proděláš, když nasadíš B a lepší je ve skutečnosti A, přepočteno přes všechny scénáře. Rozhoduj podle ztráty a podle toho, jak snadno jde změna vrátit, ne podle hranice 95 %.

**Předpoklady.** Lidi se do variant rozdělují náhodně a každý vidí jen jednu. Test běží celé týdny, aby zahrnul všední dny i víkendy, a jeho délku určíš předem. U malých dat výsledek posune výchozí předpoklad (prior, tedy co si myslíš před testem). Plochý prior znamená „předem je každá míra prokliku stejně možná“.

**Varianty.** Víc variant najednou (A/B/C): pravděpodobnost, že je každá z nich nejlepší. Spojité metriky, třeba hodnota objednávky, místo podílu. Prior z minulých testů, když víš, jak velké rozdíly obvykle bývají. Multi-armed bandit, který už během testu posílá víc lidí na lepší variantu.

**Nástroje.** Python (`random.betavariate`, `numpy`, `scipy.stats`). Excel a Google Sheets: funkce `BETA.INV` s náhodným číslem (`NÁHČÍSLO()` / `RAND()`), prokliky + 1 a neprokliky + 1, rozkopírovaná do tisíců řádků. Počty návštěv a konverzí po variantách dá GA4 nebo testovací nástroj, některé testovací nástroje vyhodnocují rovnou bayesovsky.

*Náhodné rozdělení do skupin prosadil ve 20. a 30. letech 20. století statistik Ronald Fisher při polních pokusech, bayesovské vyhodnocení stojí na větě Thomase Bayese z 18. století.*

## Kdy použít

- Když můžeš návštěvníky náhodně rozdělit na dvě skupiny (A/B test).
- Když klasické vyhodnocení skončí „rozdíl není průkazný“ a ty stejně musíš rozhodnout.

## Kdy ne

- Když návštěvníky rozdělit nejde (změna celého webu). Pak difference-in-differences nebo CausalImpact.

## Co potřebuješ

- Počet návštěv a konverzí (třeba prokliků) v každé variantě.
- Kolik má jedna konverze hodnotu, pokud chceš výsledek v korunách.

## Postup s AI

1. Dej AI počty návštěv a konverzí obou variant.
2. Nech spočítat bayesovsky, s jakou pravděpodobností je B lepší.
3. Nech převést rozdíl na peníze za měsíc, jako rozpětí.
4. Zeptej se, kolik riskuješ, když zvolíš B a mýlíš se.
5. Rozhodni podle pravděpodobnosti a rizika, ne jen podle hranice 5 %.

## Příklad z marketingu

**Situace.** Ve srovnávači půjček testuješ tlačítko. A je dnešní „Zobrazit půjčku“, B nové „Porovnat nabídky“. Nasadit B? A co to přinese?

**Vstupy.**

| Krok | Hodnota | Odkud |
|---|---|---|
| Varianta A (dnes) | 2 400 návštěv, 288 prokliků na partnera (12,0 %) | A/B test |
| Varianta B (nové) | 2 400 návštěv, 324 prokliků na partnera (13,5 %) | A/B test |
| Návštěvy srovnávače za měsíc | 3 000 | GA4 |
| Hodnota jednoho prokliku | 54 Kč | schválení 6 % × provize 900 Kč |

**Výpočet.** Klasický test dvou podílů dá p = 0,12, tedy „rozdíl není průkazný“. Z hlavy: o 1,5 procentního bodu víc prokliků × 3 000 návštěv × 54 Kč = 2 430 Kč měsíčně, ale bez tušení, jak moc tomu věřit. Bayesovsky si program 20 000krát představí možné skutečné míry prokliku A a B, spočítá, jak často je B vyšší, a každý rozdíl převede na koruny za měsíc.

**Výsledek.** B je lepší s pravděpodobností 94 %. Přínos B za měsíc je v 80 % scénářů 440 až 4 410 Kč, v průměru 2 440 Kč. Když je B lepší, vyděláš v průměru asi 2 630 Kč měsíčně. Když je lepší A, proděláš asi 690 Kč. Očekávaná ztráta přes všechny scénáře je jen 40 Kč měsíčně, protože horší možnost nastává jen v 6 scénářích ze 100.

**Rozhodnutí.** Nasadit B. Ne proto, že je to dokázané, ale protože omyl je levný: tlačítko se dá vrátit za pět minut. U drahé nevratné změny (redesign celého webu) by 94 % nestačilo. Rozhoduje cena omylu, ne průkaznost.

**Stejně se dá počítat:**
- PPC: dvě verze textu reklamy (zobrazení, kliky, hodnota kliku).
- E-shop: dvě verze košíku (návštěvy košíku, objednávky, marže na objednávku).
- E-mail: dvě verze newsletteru na náhodných polovinách seznamu (doručené e-maily, kliky, hodnota kliku).

*Čísla jsou vymyšlená pro ilustraci, celý výpočet je v [příkladu](../../priklady/tlacitko-ab/).*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Co testuješ a jaké jsou varianty? (dnešní tlačítko „Zobrazit půjčku“ proti novému „Porovnat nabídky“)
2. Jak se lidi do variant rozdělovali? Náhodně a každý viděl jen jednu? (testovací nástroj, rozdělení podle cookie)
3. Co počítáš jako konverzi a kolik návštěv a konverzí měla každá varianta? (2 400 návštěv a 288 prokliků na partnera)
4. Jak dlouho test běžel a určil jsi délku předem? (dva celé týdny)
5. Kolik má jedna konverze hodnotu a kolik lidí změna zasáhne za měsíc? (54 Kč za proklik, 3 000 návštěv)
6. Jak draze se změna nasazuje a vrací? (tlačítko za pět minut, redesign za měsíce)
7. Víš z minulých testů, jak velké rozdíly bývají? Když ne, AI použije plochý výchozí předpoklad.

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Test neukončuj ve chvíli, kdy se ti výsledek hodí. Délku si urči předem.
- U malých dat hraje roli výchozí předpoklad. Napiš ho předem.

## Související metody

- [Bayesovská statistika](../1-nejistota/bayesovska-statistika.md): zpřesní odhad, když přijdou nová data
- [Holdout testy (inkrementalita)](../3-mereni-dopadu/holdout-testy.md): část lidí kampaň neuvidí, rozdíl je přínos kampaně
- [Multi-armed bandit](../5-optimalizace/multi-armed-bandit.md): testuje a zároveň vydělává

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Experimenty a Bayesovské testování.

Mám A/B test: varianta A [návštěvy, konverze], varianta B [návštěvy, konverze]. Jedna konverze má hodnotu [Kč] a měsíčně je [počet] návštěv. Vyhodnoť to bayesovsky: s jakou pravděpodobností je B lepší, kolik přinese za měsíc jako rozpětí a kolik riskuji, když zvolím B a mýlím se.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda bayesovske-testovani
```
