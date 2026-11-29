# Customer Lifetime Value (CLV) a CAC

**Oblast 6 · Ekonomika a byznys** · otázka oblasti: *Kdy se nám to vrátí?*

## Jednou větou

**Hodnota zákazníka a náklady na jeho získání.** CLV je, kolik ti zákazník přinese za celou dobu, CAC je, kolik stojí ho získat. Když je CAC vyšší než CLV, každý nový zákazník tě stojí peníze.

## Do hloubky

**Jak to funguje uvnitř.** CLV (customer lifetime value, hodnota zákazníka za celou dobu) je v nejjednodušší podobě marže z objednávky × počet objednávek za rok × počet let, po které zákazník nakupuje. Počet let odhadneš z retence (kolik zákazníků zůstane do dalšího roku): v průměru je to 1 ÷ (1 − retence), takže při retenci 50 % zákazník nakupuje v průměru dva roky. CAC (customer acquisition cost, náklady na získání zákazníka) jsou výdaje kanálu za období vydělené počtem nových zákazníků, které za tu dobu přivedl.

**Proč nestačí první objednávka.** Kanály se často porovnávají podle ceny za konverzi nebo podle ROAS (tržby ÷ výdaje na reklamu) z první objednávky. Kanál, jehož zákazníci nakoupí jednou, pak vypadá stejně jako kanál, jehož zákazníci se vracejí roky. CLV ukáže, kolik smíš za zákazníka zaplatit.

**Jak číst výsledek.** Poměr CLV ÷ CAC říká, kolik korun marže vrátí koruna vydaná na získání zákazníka. Pod 1 kanál prodělává. Nad 1 se vrací, ale z marže se musí zaplatit i provoz firmy, proto se v praxi často uvádí orientační hranice kolem 3. Ber ji jako zvyk z oboru, ne pravidlo. Sleduj i rozdíl CLV − CAC v korunách a za kolik měsíců se CAC vrátí.

**Předpoklady.** Noví zákazníci z kanálu se budou chovat jako ti dosavadní. Každého zákazníka připíšeš jednomu kanálu, i když prošel třemi; způsob přiřazení (atribuce) je sám rozhodnutí a výsledek mění. U nových firem stojí retence na krátké historii, dej ji proto jako rozpětí.

**Varianty.** Kohortní CLV: vezmeš zákazníky získané v jednom měsíci a sčítáš, kolik marže skutečně přinesli za 3, 6 a 12 měsíců. Diskontované CLV přepočítá budoucí marži na dnešní koruny (viz NPV). Pravděpodobnostní modely (třeba BG/NBD) odhadnou budoucí nákupy každého zákazníka z historie jeho objednávek.

**Nástroje.** Export objednávek z e-shopu a Excel nebo Google Sheets (kontingenční tabulka podle měsíce prvního nákupu). Výdaje kanálů z Google Ads, Skliku a faktur. GA4 přiřadí nákupy ke kanálům, počítá ale s tržbou, ne s marží. Python: `pandas` na kohorty, knihovny `lifetimes` nebo `pymc-marketing` na modely typu BG/NBD.

## Kdy použít

- Když rozhoduješ, kolik můžeš zaplatit za nového zákazníka.
- Když porovnáváš kanály, které přivádějí různě hodnotné zákazníky.

## Kdy ne

- U jednorázových nákupů bez opakování. Tam stačí marže z jedné objednávky.

## Co potřebuješ

- Marži na objednávku, jak často zákazníci nakupují a jak dlouho zůstávají.
- Náklady na získání: výdaje kanálu a počet nových zákazníků z něj.

## Postup s AI

1. Dej AI data o objednávkách a nákladech kanálů.
2. Nech spočítat CLV (marže za celou dobu vztahu) a CAC po kanálech, jako rozpětí.
3. Nech porovnat CLV a CAC u každého kanálu.
4. Kanály, kde CAC převyšuje CLV, uprav nebo omez.

## Příklad z marketingu

**Situace.** E-shop s kávou platí dva kanály: vyhledávací reklamu a slevový portál. Portál vypadá výhodněji, nový zákazník tam stojí méně. Kam přidat peníze?

**Vstupy.**

| Krok | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Marže z jedné objednávky | 250 Kč | účetnictví, po odečtení zboží, dopravy a platby |
| Reklama: výdaje a noví zákazníci za kvartál | 60 000 Kč, 150 zákazníků | Google Ads, objednávky s prvním nákupem |
| Reklama: objednávek za rok | 4 | zákazníci z kanálu za minulý rok |
| Reklama: zůstane do dalšího roku | 40 až 60 %, nejčastěji 50 % | kohorty z minulých let |
| Portál: výdaje a noví zákazníci za kvartál | 30 000 Kč, 120 zákazníků | faktura portálu, objednávky s prvním nákupem |
| Portál: objednávek za rok | 1,2 | zákazníci z kanálu za minulý rok |
| Portál: zůstane do dalšího roku | 10 až 30 %, nejčastěji 20 % | kohorty z minulých let |

**Výpočet.** CAC = výdaje ÷ noví zákazníci: reklama 60 000 ÷ 150 = 400 Kč, portál 30 000 ÷ 120 = 250 Kč. Délka vztahu = 1 ÷ (1 − retence): reklama 1 ÷ 0,5 = 2 roky, portál 1 ÷ 0,8 = 1,25 roku. CLV = marže × objednávek za rok × roky: reklama 250 × 4 × 2 = 2 000 Kč, portál 250 × 1,2 × 1,25 = 375 Kč. Totéž pro nejnižší a nejvyšší retenci dá rozpětí.

**Výsledek.**

| Kanál | CAC | CLV (při nejnižší až nejvyšší retenci) | Koruna na získání vrátí |
|---|---|---|---|
| Vyhledávací reklama | 400 Kč | 2 000 Kč (1 670 až 2 500) | 5,0 Kč (4,2 až 6,3) |
| Slevový portál | 250 Kč | 375 Kč (330 až 430) | 1,5 Kč (1,3 až 1,7) |

Portál je levnější na získání, ale zákazník z něj přinese jen o 125 Kč víc, než stál. Zákazník z reklamy přinese o 1 600 Kč víc.

**Rozhodnutí.** Přidat do vyhledávací reklamy, portál nerozšiřovat. CAC je ale průměr a další zákazníci z reklamy budou dražší (viz marginální analýza). Přidávej proto postupně a sleduj CAC nových zákazníků. Retenci ověř za šest až dvanáct měsíců na kohortě nově získaných zákazníků.

**Stejně se dá počítat:**
- SEO: náklady na obsah a odkazy ÷ noví zákazníci z vyhledávání, porovnané s jejich marží za celou dobu.
- E-mail: kolik stojí získat odběratele (soutěž, slevový kód) a kolik marže přinese, než se odhlásí.
- Sociální sítě: jestli zákazníci z reklamy na Instagramu nakupují znovu stejně často jako zákazníci z vyhledávání.

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Které kanály chceš porovnat a za jaké období? (vyhledávací reklama a slevový portál za poslední kvartál)
2. Kolik šlo do každého kanálu a kolik nových zákazníků z něj přišlo? Odkud to číslo je? (Google Ads, faktury, objednávky s prvním nákupem)
3. Jaká je marže z jedné objednávky po odečtení zboží, dopravy a platby? Liší se po kanálech? (slevy z portálu)
4. Kolikrát ročně zákazník z každého kanálu nakoupí? (4krát, 1,2krát)
5. Kolik zákazníků zůstane do dalšího roku: nejméně, nejčastěji, nejvíc? (kohorty z minulých let, jinak odhad)
6. Jak přiřazuješ zákazníka, který přišel přes víc kanálů? (první kontakt, poslední kontakt)
7. Jakou rezervu nad CAC potřebuješ, aby se kanál vyplatil? (ostatní náklady firmy, cílový poměr CLV ÷ CAC)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Počítej s marží, ne s tržbou.
- U nových firem je délka vztahu odhad. Dej ji jako rozpětí.

## Související metody

- [Marginální analýza](../6-ekonomika/marginalni-analyza.md): kolik přinese další koruna
- [Diskontované cash flow a NPV](../6-ekonomika/npv.md): koruna za rok má menší cenu než dnes
- [Doba návratnosti (payback)](../6-ekonomika/doba-navratnosti.md): kdy se nám to vrátí

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Customer Lifetime Value (CLV) a CAC.

Tady jsou data o objednávkách zákazníků a nákladech kanálů: [data]. Spočítej CLV (z marže) a CAC po kanálech jako rozpětí, porovnej je a řekni, které kanály se vyplácejí a které ne.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda clv-a-cac
```
