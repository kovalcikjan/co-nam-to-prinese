# Agentní modelování (agent-based modeling)

**Oblast 7 · Modelování systémů** · otázka oblasti: *Co tím ovlivníme jinde?*

## Jednou větou

**Simulace mnoha zákazníků najednou.** Nasimuluješ tisíce zákazníků s jednoduchými pravidly a sleduješ, co udělají dohromady. „Syntetičtí zákazníci“ z AI ale skutečná data nenahradí.

## Do hloubky

**Jak to funguje uvnitř.** Každý agent (simulovaný zákazník) má vlastní vlastnosti: kolik má známých, jestli už je zákazník, kdy naposledy nakoupil. A má jednoduchá pravidla: po nákupu osm týdnů doporučuje; když mu známý něco doporučí, s určitou pravděpodobností nakoupí. Simulace jde po krocích (dnech, týdnech) a v každém kroku se každý agent rozhodne podle svého okolí. Chování celku vznikne ze vzájemného působení, i když ho nikdo přímo nenaprogramoval (tomu se říká emergence).

**Proč nestačí průměr.** Systémová dynamika počítá s průměrným zákazníkem. Když se lidé hodně liší nebo záleží na tom, kdo koho zná, průměr klame. Doporučení se častěji dostane k lidem s velkým okruhem známých a ti ho pošlou dál víckrát. Šíření se proto rozjede dřív, než by čekal průměr, a malá změna kolem bodu zlomu rozhodne, jestli vyhasne, nebo se samo udrží.

**Jak číst výsledek.** Každý scénář spusť stokrát až tisíckrát s jinou náhodou a s parametry z rozpětí; výsledek je rozpětí, ne jedno číslo. Scénáře porovnávej se stejnými náhodnými čísly, aby rozdíl dělala jen změna, kterou zkoušíš. Hledej body zlomu: od jaké hodnoty se šíření samo udrží.

**Předpoklady.** Pravidla a parametry vymýšlíš ty, takže výsledek je hypotéza. Síť známostí je odhad. Model ověř na skutečných datech nebo pilotem.

**Varianty.** Agenti v síti známostí, v prostoru (obchody, pobočky) nebo ve frontě (sklad, zákaznická podpora). „Syntetičtí zákazníci“ z jazykového modelu (persony v chatu, které odpovídají na otázky) jsou něco jiného: pomůžou s nápady, ale jejich odpovědi nejsou změřené chování.

**Nástroje.** Python (vlastní smyčka se standardní knihovnou, knihovna `Mesa` pro agentní modely, `networkx` pro sítě známostí), NetLogo (zdarma, s knihovnou hotových modelů), komerční AnyLogic.

*Jedním z prvních agentních modelů byl model segregace Thomase Schellinga z roku 1971: i mírné preference jednotlivců vedly k silně rozděleným čtvrtím.*

## Kdy použít

- Když výsledek vzniká z chování mnoha lidí, kteří se navzájem ovlivňují (doporučení, šíření, fronty).
- Když chceš zkusit „co kdyby“ bez nasazení naostro.

## Kdy ne

- Jako náhradu skutečných dat o zákaznících. Syntetičtí zákazníci z AI můžou přinést nápady, ne skutečné chování.

## Co potřebuješ

- Jednoduchá pravidla chování (kdy člověk nakoupí, komu to řekne).
- Hrubé odhady parametrů, ideálně z dat.

## Postup s AI

1. Popiš AI chování zákazníků jednoduchými pravidly.
2. Nech napsat simulaci tisíců zákazníků.
3. Nech spustit scénáře (třeba s doporučovacím programem a bez něj).
4. Výsledky ověř na skutečných datech nebo malým testem.

## Příklad z marketingu

**Situace.** E-shop zvažuje doporučovací program: za každého nového zákazníka, kterého někdo přivede, dostane doporučitel 200 Kč. Rozjede to šíření, nebo jen zaplatíš lidem, kteří by značku doporučili i tak?

**Vstupy.**

| Krok | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Lidé v simulaci | 10 000, z toho 2 000 zákazníků | velikost cílové skupiny, CRM |
| Známí na člověka | 10, desetina lidí 50 | odhad |
| Stálí zákazníci, kteří týdně znovu nakoupí | 100 | data e-shopu |
| Kolika známým doporučí čerstvý zákazník za 8 týdnů bez odměny | 0,2 až 0,6, nejčastěji 0,4 (člověk s 50 známými pětkrát víc) | dotazník „Jak jste se o nás dozvěděli?“ |
| Kolikrát víc doporučí s odměnou | 1,2 až 3krát, nejčastěji 1,75krát | odhad, nejméně jisté číslo |
| Doporučený známý nakoupí | 15 až 35 %, nejčastěji 25 % | konverze návštěv z doporučení v GA4 |
| Zisk z nového zákazníka za první rok | 500 Kč | marže × průměrný počet nákupů |

**Výpočet.** Každý týden 100 stálých zákazníků nakoupí a dalších 8 týdnů doporučuje svým známým. Kdo na doporučení nakoupí, začne doporučovat taky. Simulace jede 26 týdnů, pro každý scénář dvakrát (s odměnou a bez, se stejnými náhodnými čísly) a celé se to opakuje 1 000krát s parametry vylosovanými z rozpětí. Odměna se platí za každého doporučeného zákazníka, i za toho, kdo by přišel i bez ní.

**Výsledek.** Bez programu přinesou doporučení za půl roku 160 až 350 zákazníků (10. až 90. percentil), s programem 300 až 850. Program přidá 120 až 530 zákazníků, typicky kolem 280, a stojí 61 000 až 170 000 Kč na odměnách. Zákazník navíc vyjde na 300 až 540 Kč, v polovině scénářů do 370 Kč; pod ziskem 500 Kč je v 86 ze 100 scénářů. Skoro polovinu odměn (33 až 63 %) ale dostanou lidé za doporučení, která by přišla i bez programu. Samo se šíření nerozjede: to by běžný zákazník musel doporučit zhruba 1,6 známým, čtyřikrát víc než dnes. Model s průměrným zákazníkem by tu hranici čekal výš, kolem 2,5 až 3, protože nevidí lidi s velkým okruhem.

**Rozhodnutí.** Program je spíš nákup zákazníků za zhruba 370 Kč než rozjezd šíření. Vyplatí se, jen když odměna zvedne doporučení aspoň o 60 %. Než ho spustíš všem, nabídni ho na dva měsíce náhodné polovině zákazníků ([holdout test](../3-mereni-dopadu/holdout-testy.md)) a změř, o kolik doporučení opravdu přibude.

**Stejně se dá počítat:**
- Sociální sítě: jak se šíří soutěž nebo příspěvek, když ho sdílí pár lidí s velkým dosahem, nebo hodně běžných fanoušků.
- E-shop: fronty a vyprodané zboží při akci, když zákazníci bez zboží odcházejí a už se nevrátí.
- Obsah: jak se nová kalkulačka šíří přes zmínky na fórech a odkazy z jiných webů.

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Co chceš nasimulovat a za jaké období? (doporučovací program na půl roku, fronty při akci)
2. Kdo jsou agenti a čím se liší? (zákazníci a nezákazníci, lidé s malým a velkým okruhem známých)
3. Jaká jednoduchá pravidla řídí jejich chování? AI navrhne, ty opravíš. (po nákupu osm týdnů doporučuje, doporučený nakoupí s nějakou pravděpodobností)
4. Kdo s kým je ve spojení? (známí, sledující, zákazníci jedné pobočky)
5. Ke každému parametru: nejméně, nejčastěji, nejvíc. Odkud to číslo je? (dotazník, CRM, GA4, odhad)
6. Jaké scénáře porovnat a podle čeho rozhodneš? (s odměnou a bez; cena za zákazníka navíc proti zisku z něj)

Pak AI shrne pravidla a vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Pravidla si vymýšlíš ty. Výsledek je jen tak dobrý jako ona.
- Výsledky ber jako hypotézy k ověření, ne jako předpověď.

## Související metody

- [Systémová dynamika](../7-systemy/systemova-dynamika.md): zpětné vazby v čase
- [Monte Carlo simulace](../1-nejistota/monte-carlo.md): spojí rozpětí jednotlivých kroků do tisíců scénářů
- [Uplift modeling](../4-predikce/uplift-modeling.md): u koho kampaň opravdu něco změní

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Agentní modelování (agent-based modeling).

Chci nasimulovat [situaci]. Pomoz mi popsat chování zákazníků jednoduchými pravidly, napiš simulaci tisíců zákazníků a porovnej scénáře [A] a [B]. Upozorni mě, co z výsledku je jen hypotéza.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda agentni-modelovani
```
