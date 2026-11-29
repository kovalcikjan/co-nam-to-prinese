# Uplift modeling

**Oblast 4 · Predikce a strojové učení** · otázka oblasti: *Co nás nejspíš čeká?*

## Jednou větou

**U koho kampaň opravdu něco změní.** Nehledá ty, kdo nejspíš koupí, ale ty, které kampaň ke koupi opravdu přesvědčí. Neplatíš za zákazníky, kteří by koupili i tak.

## Do hloubky

**Jak to funguje uvnitř.** Uplift je rozdíl: šance na nákup s kampaní minus šance bez ní, pro určitý typ člověka. Jeden člověk nemůže kampaň dostat i nedostat zároveň, proto potřebuješ test, ve kterém o tom rozhodla náhoda. V každé skupině lidí pak porovnáš oslovené s neoslovenými. Nejjednodušší je tabulka po segmentech. Pokročilejší postup postaví dva modely, jeden předpovídá nákup u oslovených, druhý u neoslovených, a rozdíl jejich předpovědí je uplift každého člověka.

**Čtyři typy lidí.** Přesvědčitelní koupí jen díky kampani. Jistí koupí tak jako tak. Ztracení nekoupí ani s kampaní. A spící psi: těm oslovení uškodí. Nabídka je „probudí“, takže se odhlásí, zruší předplatné nebo odejdou jinam. Platit má smysl jen za přesvědčitelné, spící psy je lepší nechat spát.

**Proč nestačí model nákupu.** Běžný model hledá ty, kdo nejspíš koupí. To jsou hlavně jistí zákazníci a těm sleva jen ubere marži. Nejvyšší šance na nákup a nejvyšší uplift bývají u různých lidí.

**Jak číst výsledek.** Lidi seřadíš podle odhadnutého upliftu a díváš se, kolik nákupů navíc získáš, když oslovíš prvních 10, 20, 30 % (uplift křivka, známá i jako Qini křivka). Kde se křivka láme, tam přestaň. O hranici ale nakonec rozhodují peníze: nákupy navíc × marže proti ceně oslovení.

**Předpoklady.** Rozdělení v testu bylo opravdu náhodné. V každé skupině jsou tisíce lidí, ne stovky, jinak jsou rozdíly mezi skupinami hlavně náhoda. Příští kampaň se podobá testované a lidé se mezi sebou neovlivňují.

**Varianty.** Dva modely (T-learner), jeden model s příznakem „oslovený“ (S-learner), kauzální lesy (causal forest), které skupiny s odlišným efektem hledají samy.

**Nástroje.** Python (`scikit-uplift`, `causalml` od Uberu, `econml` od Microsoftu). Segmentová verze jde v Excelu nebo Google Sheets kontingenční tabulkou. Data dá e-mailový nástroj nebo e-shop, pokud umí poslat kampaň jen náhodné části lidí.

## Kdy použít

- Když cílíš kampaně, slevy nebo e-maily a nechceš platit za lidi, kteří by koupili i tak.
- Když máš data z minulého testu s kontrolní skupinou.

## Kdy ne

- Bez kontrolní skupiny. Z běžných dat se uplift spočítat nedá.

## Co potřebuješ

- Data z testu, kde část lidí kampaň dostala a část náhodně ne.
- Vlastnosti lidí (historie nákupů, zdroj, segment).

## Postup s AI

1. Dej AI data z testu s kontrolní skupinou.
2. Nech odhadnout, u kterých skupin lidí kampaň zvedá nákupy nejvíc.
3. Rozděl lidi na ty, které kampaň přesvědčí, ty, kteří koupí tak jako tak, a ty, kterým je to jedno.
4. Příště cil jen na první skupinu.

## Příklad z marketingu

**Situace.** E-shop posílá slevu 10 % všem zákazníkům. Vyplatí se to? Minulý měsíc proběhl test: polovina z 18 000 zákazníků slevu dostala, druhá polovina náhodně ne.

**Vstupy.**

| Krok | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Test | 18 000 zákazníků, náhodně 9 000 se slevou a 9 000 bez | e-mailový nástroj |
| Skupiny | věrní (víc nákupů za poslední rok) 4 000, usnulí (poslední nákup před víc než rokem) 8 000, noví (jeden nákup za poslední rok) 6 000 | historie nákupů |
| Průměrná objednávka | 1 500 Kč | e-shop |
| Marže z objednávky | 450 Kč bez slevy, 300 Kč se slevou (sleva 150 Kč) | účetnictví |

**Výpočet.** V každé skupině porovnáš, kolik lidí nakoupilo do 14 dnů se slevou a bez ní. Sleva se vyplatí, když nákupy × 300 Kč převáží nákupy × 450 Kč bez slevy, tedy když sleva zvedne nákupy aspoň o polovinu.

| Skupina | Nakoupilo se slevou | Bez slevy | Uplift (procentní body) | Nákupy vzrostly | Vyplatí se? |
|---|---|---|---|---|---|
| Věrní | 20,0 % | 19,0 % | +1,0 | 1,05× | ne |
| Usnulí | 6,0 % | 3,0 % | +3,0 | 2× | ano |
| Noví | 8,0 % | 6,5 % | +1,5 | 1,23× | ne |

**Výsledek.** Celkově sleva nákupy zvedla, z 7,7 na 9,8 %. Přesto když ji příště pošleš všem 18 000 zákazníkům, vyděláš o 97 500 Kč méně, než kdybys neposlal nic. Když ji pošleš jen 8 000 usnulým, vyděláš o 36 000 Kč víc než bez kampaně a o 133 500 Kč víc než při rozeslání všem. Model „kdo nejspíš koupí“ by slevu poslal věrným, protože nakupují nejčastěji. Přesně tam prodělá nejvíc: 102 000 Kč.

**Rozhodnutí.** Slevu posílej jen usnulým, věrným pošli novinky bez slevy. U věrných je naměřený rozdíl klidně náhoda (rozpětí −1,5 až +3,5 bodu), ale aby se sleva vyplatila, musela by zvednout nákupy o 9,5 bodu. To nevyjde ani na horní hranici. Další kampaň pošli zase s kontrolní skupinou, ať víš, jestli to platí i dál.

**Stejně se dá počítat:**
- PPC: komu remarketing opravdu přidá nákupy a kdo by se na web vrátil sám.
- E-mail: komu poslat připomínku opuštěného košíku se slevou, komu bez slevy a komu vůbec.
- Předplatné: komu nabídnout výhodné prodloužení a koho nechat spát, aby si nevzpomněl, že může zrušit.

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Jakou kampaň nebo nabídku chceš cílit a co je úspěch? (sleva 10 %, nákup do 14 dnů)
2. Máš test, kde část lidí náhodně nic nedostala? Kolik lidí bylo v každé skupině? (bez náhodné kontroly to nejde, AI pak navrhne test)
3. Co o lidech víš ještě před odesláním? (počet nákupů, datum posledního nákupu, zdroj, segment)
4. Kolik stojí oslovení jednoho člověka? (sleva z marže, cena SMS, cena zobrazení reklamy)
5. Kolik vyděláš na jednom nákupu navíc? (marže z objednávky, ne tržba)
6. Může oslovení někomu uškodit? (odhlášení, zrušení předplatného, stížnosti)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Potřebuje dost dat. U malých testů jsou výsledky pro jednotlivé skupiny nespolehlivé.
- Je to pokročilá metoda. Začni s holdout testem.

## Související metody

- [Holdout testy (inkrementalita)](../3-mereni-dopadu/holdout-testy.md): část lidí kampaň neuvidí, rozdíl je přínos kampaně
- [Klasifikace](../4-predikce/klasifikace.md): šance na úspěch, třeba který článek se dostane do top 10
- [Experimenty a Bayesovské testování](../3-mereni-dopadu/bayesovske-testovani.md): náhodné rozdělení; pravděpodobnost místo ano, nebo ne

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Uplift modeling.

Mám data z testu [kampaně], kde náhodná část lidí kampaň nedostala: [data s vlastnostmi lidí]. Odhadni, u kterých skupin lidí kampaň nákupy opravdu zvedá, a navrhni, na koho příště cílit.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda uplift-modeling
```
