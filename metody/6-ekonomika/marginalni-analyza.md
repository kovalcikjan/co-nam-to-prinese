# Marginální analýza

**Oblast 6 · Ekonomika a byznys** · otázka oblasti: *Kdy se nám to vrátí?*

## Jednou větou

**Kolik přinese další koruna.** Neptáš se, jestli se kanál vyplácí celkově, ale kolik přinese další koruna. Prvních 10 tisíc do reklamy může vydělat hodně, dalších 10 tisíc už málo.

## Do hloubky

**Jak to funguje uvnitř.** Místo celku se díváš na přírůstky: o kolik objednávek víc přinese dalších 5 000 Kč oproti dnešní úrovni. Marginální návratnost (návratnost poslední přidané koruny) je marže navíc vydělená výdaji navíc. Dokud je nad 1, další koruna přinese víc, než stojí, a vyplatí se přidávat. Nejvyšší zisk je tam, kde klesne právě na 1.

**Proč nestačí průměr.** Průměrná návratnost kanálu (celková marže nebo tržby ÷ celkové výdaje, třeba ROAS) míchá levné první konverze s drahými posledními. První koruny obvykle jdou na nejochotnější lidi a nejlevnější kliky, další už na dražší a méně ochotné. Kanál proto může mít skvělý průměr, i když poslední desetitisícovka prodělává.

**Jak číst výsledek.** Křivka přínosu podle výdajů nejdřív roste strmě a pak se zplošťuje (klesající výnosy). Hledáš místo, kde další koruna přestane přinášet korunu marže. Každý bod z dat kolísá, proto výsledek ber jako pásmo rozpočtu, ne přesnou částku.

**Předpoklady.** Ostatní věci se nemění: sezóna, ceny, konkurence v aukci. Data pocházejí z dost různých rozpočtů; když jsi vždy utrácel 20 000 Kč, o 30 000 Kč ti nic neřeknou. Přínos počítáš z marže, ne z tržby, a u opakovaných nákupů ideálně z hodnoty zákazníka (CLV).

**Varianty.** Test rozpočtu: na pár týdnů zvedneš rozpočet jen v některých regionech a porovnáš je se zbytkem (geo test). Saturační křivky v marketing mix modelingu dělají totéž pro víc kanálů najednou. Mezi kanály přesouváš korunu tam, kde má nejvyšší marginální návratnost.

**Nástroje.** Google Ads má Plánovač výkonu, který odhadne konverze při různých rozpočtech, a simulátory nabídek a rozpočtu. Obojí jsou odhady Googlu, ne změřená data. Excel nebo Google Sheets: bodový graf výdajů a výsledků po měsících s logaritmickou spojnicí trendu. Python: `numpy` a `scipy.optimize.curve_fit` na proložení křivky.

## Kdy použít

- Když rozhoduješ, jestli přidat nebo ubrat rozpočet v kanálu.
- Když kanál funguje, ale nevíš, jestli by fungovaly i další peníze.

## Kdy ne

- Když rozhoduješ jen o celých projektech ano, nebo ne. Pak očekávaná hodnota.

## Co potřebuješ

- Výdaje a výsledky kanálu při různých úrovních (po měsících nebo z testů).

## Postup s AI

1. Dej AI data výdajů a výsledků.
2. Nech odhadnout křivku: jak přínos roste s výdaji a kde se zplošťuje.
3. Nech spočítat, kolik přinese další koruna na dnešní úrovni.
4. Přidávej tam, kde další koruna přinese víc, než stojí.

## Příklad z marketingu

**Situace.** E-shop s kávou dává do vyhledávací reklamy 20 000 Kč měsíčně. Kanál se celkově vyplácí a vedení chce přidat dalších 5 000 Kč. Vyplatí se to?

**Vstupy.**

| Krok | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Objednávky při rozpočtu 5, 10, 15, 20 a 25 tisíc Kč měsíčně | 25, 40, 50, 56, 60 | měsíce s různým rozpočtem mimo Vánoce, 25 tisíc z dvoutýdenního testu |
| Marže z jedné objednávky | 500 Kč | účetnictví, po odečtení zboží, dopravy a platby |
| Dnešní rozpočet | 20 000 Kč měsíčně | Google Ads |

**Výpočet.** Pro každý krok o 5 000 Kč spočítáš, kolik objednávek přibylo, vynásobíš je marží a vydělíš 5 000 Kč.

| Krok rozpočtu | Objednávek přibylo | Marže navíc | Z další koruny |
|---|---|---|---|
| 5 → 10 tisíc | +15 | 7 500 Kč | 1,50 Kč |
| 10 → 15 tisíc | +10 | 5 000 Kč | 1,00 Kč |
| 15 → 20 tisíc | +6 | 3 000 Kč | 0,60 Kč |
| 20 → 25 tisíc | +4 | 2 000 Kč | 0,40 Kč |

**Výsledek.** V průměru kanál při 20 000 Kč vrací 1,40 Kč marže na korunu (56 × 500 = 28 000 Kč), takže vypadá dobře. Posledních 5 000 Kč ale přineslo jen 3 000 Kč marže a dalších 5 000 Kč by přineslo 2 000 Kč. Zisk po odečtení reklamy je nejvyšší při 10 až 15 tisících (10 000 Kč měsíčně), při 20 tisících je 8 000 Kč a při 25 tisících by byl 5 000 Kč.

**Rozhodnutí.** Nepřidávat, naopak vrátit rozpočet k 15 000 Kč měsíčně: zisk vzroste o 2 000 Kč a ušetřených 5 000 Kč můžeš dát tam, kde další koruna přinese víc. Body z jednotlivých měsíců kolísají, proto po změně sleduj objednávky ještě měsíc nebo dva. Když se zákazníci vracejí (CLV), má každá objednávka vyšší hodnotu a rozumný rozpočet je o něco vyšší.

**Stejně se dá počítat:**
- SEO: kolik návštěv přinese každý další článek v klastru, když první už pokryly nejhledanější dotazy.
- Sociální sítě: kolik konverzí přinese vyšší rozpočet, když reklamu začnou vidět pořád titíž lidé (roste frekvence).
- E-mail: kolik objednávek přidá třetí kampaň týdně oproti dvěma a kolik lidí se kvůli ní odhlásí.

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. O kterém kanálu rozhoduješ a jaký je dnešní rozpočet? (vyhledávací reklama, 20 000 Kč měsíčně)
2. Jaké výsledky měl kanál při různých rozpočtech? (měsíce s jiným rozpočtem, test, odhad z Plánovače výkonu)
3. Byly ty měsíce srovnatelné? Co se mezitím změnilo? (sezóna, ceny, akce, konkurence v aukci)
4. Kolik marže přinese jedna konverze? Vracejí se zákazníci? (500 Kč z objednávky, opakované nákupy)
5. O jakém kroku rozhoduješ? (přidat 5 000 Kč, ubrat, přesunout do jiného kanálu)
6. Kam jinam by šly ušetřené peníze a kolik by přinesly tam? (jiný kanál, obsah)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Data z běžného provozu jsou zkreslená sezónou. Nejlepší jsou výsledky z testů různých rozpočtů.
- Průměrná návratnost kanálu přeceňuje návratnost další koruny.

## Související metody

- [Marketing Mix Modeling (MMM)](../5-optimalizace/marketing-mix-modeling.md): kam dát další korunu mezi kanály
- [Customer Lifetime Value (CLV) a CAC](../6-ekonomika/clv-a-cac.md): hodnota zákazníka a náklady na jeho získání
- [Opportunity cost](../6-ekonomika/opportunity-cost.md): co neuděláme, když uděláme tohle

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Marginální analýza.

Tady jsou výdaje a výsledky kanálu [jakého] při různých rozpočtech: [data]. Odhadni, jak přínos roste s výdaji, a spočítej, kolik přinese další koruna na dnešní úrovni. Doporuč, jestli přidat, nebo ubrat.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda marginalni-analyza
```
