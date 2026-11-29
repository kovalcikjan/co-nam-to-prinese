# Holdout testy (inkrementalita)

**Oblast 3 · Měření skutečného dopadu** · otázka oblasti: *Kolik z toho je naše zásluha?*

## Jednou větou

**Část lidí kampaň neuvidí, rozdíl je přínos kampaně.** Malé skupině lidí kampaň schválně nezobrazíš. Co navíc nakoupili ti, kdo ji viděli, je skutečný přínos kampaně, ne to, co by koupili i tak.

## Do hloubky

**Jak to funguje uvnitř.** Před spuštěním náhodně vybereš část lidí, třeba 10 % publika nebo seznamu, kterým kampaň nezobrazíš (kontrolní skupina, anglicky holdout). Díky náhodě jsou si obě skupiny podobné ve všem kromě kampaně. Po skončení porovnáš, jak často v každé skupině lidé nakoupili. Přínos navíc (inkrementalita, tedy co by bez kampaně nebylo) = (míra konverze s kampaní − míra konverze v kontrole) × počet lidí ve skupině s kampaní.

**Proč nestačí čísla z platformy.** Google Ads, Meta nebo e-mailový nástroj si připíšou každou konverzi člověka, který reklamu viděl nebo na ni klikl. U remarketingu, e-mailů stávajícím zákazníkům a reklamy na značku jsou to často lidé, kteří už byli rozhodnutí a koupili by i tak. Platforma měří, kdo nakoupil s reklamou. Holdout měří, kdo nakoupil kvůli ní.

**Jak číst výsledek.** Hlavní jsou tři čísla: konverze navíc jako rozpětí, jaký podíl z konverzí hlášených platformou je opravdu navíc, a cena za jednu konverzi navíc (náklady děleno konverze navíc). Tu porovnej s marží: vyplatí se kampaň, i když počítáš jen konverze navíc?

**Jak velká kontrolní skupina.** Menší kontrola stojí méně ušlých tržeb, ale výsledek je nejistější. Rozdíly v desetinách procenta u nízkých měr konverze potřebují desítky tisíc lidí. Kolik jich potřebuješ, si nech spočítat předem (výpočet velikosti vzorku).

**Předpoklady.** Kontrolní skupina je opravdu náhodná a kampaň nevidí ani jinou cestou (jiné zařízení, přeposlaný e-mail). Obě skupiny se měří stejně a za stejné období. Výsledek platí pro tuhle kampaň a toto období, po změně rozpočtu nebo cílení se může změnit.

**Varianty.** Geo test: kampaň vypneš v náhodně vybraných regionech a srovnáš s ostatními, když vynechat jednotlivé lidi nejde. Měření inkrementality přímo v platformách (Conversion Lift v Meta a v Google Ads), jeho dostupnost ale závisí na účtu a rozpočtu. Trvalá kontrolní skupina, která nedostává žádné e-maily ani remarketing, ukáže přínos celého kanálu.

**Nástroje.** Seznam zákazníků rozdělíš náhodně předem, třeba v tabulce s `NÁHČÍSLO()` / `RAND()`. U návštěvníků webu se rozdělení dělá náhodným číslem přiděleným při návštěvě nebo přes experimenty přímo v platformě. Konverze spáruješ se skupinou v e-shopu nebo v GA4, rozdíl a rozpětí spočítá Python nebo tabulka.

## Kdy použít

- U kampaní, kde nevíš, jestli by lidé nekoupili i bez nich (remarketing, e-maily, PPC na značku).
- Když platforma hlásí skvělé výsledky a ty chceš vědět, kolik je opravdu navíc.

## Kdy ne

- Když je skupina tak malá, že rozdíl neuvidíš. Pak test prodluž nebo skupinu zvětši.

## Co potřebuješ

- Možnost schválně vynechat náhodnou část lidí (třeba 10 % seznamu).
- Konverze obou skupin za stejné období.

## Postup s AI

1. Náhodně odděl kontrolní skupinu, která kampaň neuvidí.
2. Po skončení dej AI konverze obou skupin.
3. Nech spočítat rozdíl a jeho nejistotu, třeba bayesovsky.
4. Přínos navíc porovnej s náklady kampaně.

## Příklad z marketingu

**Situace.** E-shop platí remarketing 50 000 Kč měsíčně. Google Ads mu připisuje 600 objednávek, tedy 180 000 Kč marže. Vypadá to jako skvělý obchod. Kolik z těch objednávek by přišlo i bez reklamy?

**Vstupy.**

| Krok | Hodnota | Odkud |
|---|---|---|
| Publikum remarketingu za měsíc | 60 000 lidí | návštěvníci webu za 30 dní |
| Velikost kontrolní skupiny | 10 %, tedy 6 000 lidí, vybraných náhodně | vyloučené publikum |
| Skupina s reklamou | 54 000 lidí, 1 620 objednávek (3,0 %) | objednávky e-shopu spárované se skupinou |
| Kontrolní skupina (reklamu neviděla) | 6 000 lidí, 150 objednávek (2,5 %) | objednávky e-shopu |
| Objednávky, které hlásí Google Ads | 600 | Google Ads |
| Náklady za měsíc | 50 000 Kč | Google Ads |
| Marže na objednávku | 300 Kč | e-shop |

**Výpočet.** Bez reklamy by skupina nakupovala jako kontrola: 2,5 % z 54 000 = 1 350 objednávek. Nakoupilo 1 620, navíc je tedy (3,0 % − 2,5 %) × 54 000 = 270 objednávek. Program si pak 20 000krát představí možné skutečné míry konverze obou skupin (stejně jako u A/B testu) a spočítá rozpětí a šanci, že se kampaň vrátí. Aby se vrátila, musí přinést aspoň 167 objednávek navíc (50 000 Kč / 300 Kč).

**Výsledek.** Remarketing přinesl zhruba 270 objednávek navíc (v 80 % scénářů 110 až 410), ne 600. Opravdu navíc je jen 45 % z toho, co hlásí platforma. Objednávka navíc stojí 185 Kč, ne 83 Kč. Že remarketing přináší aspoň něco, vychází v 98 scénářích ze 100. Že se vrátí, zhruba v 80 ze 100.

**Rozhodnutí.** Remarketing nechat, ale plánovat s 270 objednávkami navíc, ne s 600: marže navíc je 81 000 Kč, ne 180 000 Kč. O navýšení rozpočtu rozhodovat podle ceny objednávky navíc (185 Kč při marži 300 Kč), ne podle 83 Kč z platformy. Kontrolní skupinu nechat běžet dál, aby se rozpětí zúžilo.

**Stejně se dá počítat:**
- E-mail: sleva pro stávající zákazníky (10 % seznamu ji nedostane, rozdíl v objednávkách je přínos slevy).
- PPC: reklama na vlastní značku (vypnutá v náhodně vybraných regionech, sleduješ, kolik kliků přejde do neplacených výsledků).
- Sociální sítě: placená kampaň na fanoušky stránky (část publika vyloučená, porovnáš nákupy).

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Jakou kampaň chceš ověřit a co o ní hlásí platforma? (remarketing, 600 objednávek měsíčně)
2. Test už proběhl, nebo ho teprve plánuješ? Když plánuješ, AI spočítá, jak velká musí být kontrolní skupina.
3. Jak se kontrolní skupina vybrala a jak byla velká? (náhodně 10 % publika, náhodně rozdělený seznam)
4. Kolik lidí bylo v každé skupině a kolik z nich za stejné období konvertovalo? (54 000 a 1 620, 6 000 a 150)
5. Jak spáruješ konverze se skupinou? (objednávky podle e-mailu nebo ID uživatele)
6. Mohla kontrolní skupina kampaň vidět jinou cestou? (jiné zařízení, jiný kanál, přeposlaný e-mail)
7. Kolik kampaň stála a kolik vyděláš na jedné konverzi? (50 000 Kč měsíčně, marže 300 Kč)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Kontrolní skupina musí být náhodná, ne „ti, na které nezbyl rozpočet“.
- Vynechání stojí trochu tržeb. Je to cena za pravdivé číslo.

## Související metody

- [Experimenty a Bayesovské testování](../3-mereni-dopadu/bayesovske-testovani.md): náhodné rozdělení; pravděpodobnost místo ano, nebo ne
- [Uplift modeling](../4-predikce/uplift-modeling.md): u koho kampaň opravdu něco změní
- [Korelace versus kauzalita](../3-mereni-dopadu/korelace-vs-kauzalita.md): růst po kampani není automaticky jejím důsledkem

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Holdout testy (inkrementalita).

Pustil jsem kampaň [jakou]. Náhodná kontrolní skupina ji neviděla. Výsledky: kampaň [lidé, konverze], kontrola [lidé, konverze]. Spočítej přínos navíc jako rozpětí a porovnej ho s náklady [Kč].

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda holdout-testy
```
