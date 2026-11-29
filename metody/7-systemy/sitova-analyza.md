# Síťová analýza

**Oblast 7 · Modelování systémů** · otázka oblasti: *Co tím ovlivníme jinde?*

## Jednou větou

**Souvislosti témat, stránek a entit.** Stránky, témata nebo značky bereš jako body a odkazy či zmínky jako spojnice. Ukáže, co je v síti důležité a kde chybí propojení, třeba v interním prolinkování.

## Do hloubky

**Jak to funguje uvnitř.** Síť tvoří body (stránky, témata, značky) a spojnice (odkazy, společné zmínky). Spojnice může mít směr (odkaz z A na B) a váhu (kolikrát). Program z toho spočítá důležitost každého bodu: počet spojnic dovnitř a ven, PageRank (důležitý je ten, na koho odkazují důležití) a mezilehlost (jak často bod leží na nejkratší cestě mezi jinými, tedy jestli je mostem mezi sekcemi).

**Interní PageRank.** Představ si návštěvníka, který náhodně kliká po interních odkazech a občas skočí na náhodnou stránku. Interní PageRank stránky je podíl času, který na ní stráví. Každá stránka dělí svou váhu mezi všechny odkazy, které z ní vedou, takže odkaz ze stránky s 300 odkazy předá méně než odkaz ze stránky s deseti.

**Skupiny a díry.** Algoritmy na hledání komunit (třeba Louvain) najdou skupiny bodů propojených hlavně mezi sebou, typicky tematické klastry. Osiřelá stránka nemá žádný příchozí odkaz. Hloubka říká, kolik kliknutí je stránka od domovské.

**Jak číst výsledek.** Postav vedle sebe důležitost v síti a obchodní hodnotu (prokliky, tržby). Příležitost je tam, kde se rozcházejí. Úpravy porovnej přepočtem sítě dřív, než na webu něco změníš.

**Předpoklady.** Interní PageRank je model, ne číslo, které počítá Google; skutečné váhy odkazů (menu, patička, text) Google nezveřejňuje. Crawl musí vidět všechny odkazy, i ty vložené JavaScriptem. Odkazy v menu a patičce, které jsou na každé stránce, výsledek silně ovlivní.

**Varianty.** Síť dotazů, které sdílejí stejné URL ve výsledcích Googlu (shlukování podle SERPu). Síť zmínek značky nebo entit. Síť webů, které odkazují na konkurenci.

**Nástroje.** Screaming Frog (metrika Link Score a export všech interních odkazů), Sitebulb, Ahrefs Site Audit (příležitosti pro interní odkazy), Python `networkx` (PageRank, mezilehlost, komunity), Gephi na kreslení velkých sítí.

*Teorie grafů začala úlohou o sedmi mostech v Královci, kterou v roce 1736 vyřešil Leonhard Euler.*

## Kdy použít

- U interního prolinkování webu: které stránky jsou důležité a které odříznuté.
- Když mapuješ témata, entity nebo zmínky značky a jejich souvislosti.

## Kdy ne

- Když máš pár stránek. Síť je vidět i bez výpočtu.

## Co potřebuješ

- Seznam spojení: odkud kam vede odkaz, které téma souvisí s kterým (třeba export z crawleru).

## Postup s AI

1. Dej AI seznam spojení.
2. Nech spočítat, které body jsou nejdůležitější a které osamocené.
3. Nech najít skupiny, které spolu hodně souvisí, a chybějící propojení.
4. Navrhni úpravy: kam přidat odkazy nebo obsah.

## Příklad z marketingu

**Situace.** Srovnávač půjček má 12 obchodních stránek se srovnáním. Čtyři jsou v menu, osm mimo menu a ty se v Googlu drží na 2. stránce. Chceš vědět, jestli za to může prolinkování a co s tím.

**Vstupy.**

| Krok | Hodnota | Odkud |
|---|---|---|
| Stránky webu | 455 URL | crawl ve Screaming Frogu |
| Interní odkazy | 8 974 různých dvojic stránek (odkud, kam) | export všech interních odkazů |
| Obchodní stránky | 12 (4 v menu, 8 mimo menu) | struktura webu |
| Výdělek stránek | prokliky k poskytovatelům podle stránky | GA4, poslední tři měsíce |

**Výpočet.** Program spočítá interní PageRank všech 455 stránek, sečte ho po skupinách a přepočítá síť pro čtyři varianty úprav, aniž by se na webu cokoli změnilo.

**Výsledek.**

| Skupina stránek | Stránek | Podíl na váze webu |
|---|---|---|
| Novinky | 300 | 22,3 % |
| Obchodní stránky v menu | 4 | 21,2 % |
| Patička (O nás, Kontakt, Podmínky, Cookies) | 4 | 20,6 % |
| Výpisy a štítky | 58 | 15,1 % |
| Návody | 80 | 10,9 % |
| Domovská stránka | 1 | 5,4 % |
| Obchodní stránky mimo menu | 8 | 4,5 % |

Čtyři stránky z patičky mají dohromady skoro stejnou váhu jako čtyři obchodní stránky v menu, protože na ně odkazuje každá stránka webu. Osm obchodních stránek mimo menu je na 12. až 39. místě z 455 a každá má menší váhu než stránka Cookies. Nejslabší z nich má jediný interní odkaz, a podle GA4 je přitom třetí nejvýdělečnější.

| Úprava | Váha 8 stránek mimo menu | Váha 4 obchodních stránek v menu |
|---|---|---|
| Dnes | 4,5 % | 21,2 % |
| 40 odkazů z 20 nejčtenějších návodů | 4,9 % | 21,1 % |
| Blok odkazů na domovské stránce | 5,6 % | 21,0 % |
| Obojí | 6,1 % (12. až 19. místo) | 20,9 % |
| Přidat všech 8 do menu | 29,9 % | 14,9 % |

**Rozhodnutí.** Udělat obojí: váha osmi stránek se zvedne v průměru o 42 % a stránky v menu ztratí jen asi 1 %. Menu ne: osm stránek by si polepšilo, ale čtyři hlavní by ztratily necelou třetinu váhy. Interní PageRank je ale model. Jestli se stránky v Googlu opravdu posunou, ukáže až měření za dva až tři měsíce proti podobným stránkám, které se neměnily.

**Stejně se dá počítat:**
- SEO: síť dotazů, které ve výsledcích Googlu sdílejí stejné URL, ukáže, která témata patří na jednu stránku.
- Sociální sítě: kdo koho sdílí a zmiňuje. Lidé, kteří spojují dvě komunity, jsou dobří partneři pro spolupráci.
- E-shop: produkty kupované spolu (síť z košíků) ukážou, co k čemu doporučovat.

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Co jsou body a co spojnice? (stránky a interní odkazy, dotazy a společné URL ve výsledcích Googlu)
2. Odkud máš seznam spojení a je úplný? (export z crawleru; vidí crawler i odkazy vložené JavaScriptem?)
3. Mají všechny spojnice stejnou váhu? (odkaz z menu, z patičky, z textu článku)
4. Které body jsou pro tebe obchodně důležité a podle čeho? (prokliky, tržby z GA4)
5. Co chceš najít? (slabě prolinkované obchodní stránky, osiřelé stránky, témata, mosty mezi sekcemi)
6. Co smíš změnit a co ne? (odkazy v článcích ano, šablonu menu ne)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Důležitost v síti není totéž co obchodní hodnota. Kombinuj obojí.
- Velké sítě je těžké číst z obrázku. Chtěj tabulky a seznamy.

## Související metody

- [Clustering](../4-predikce/clustering.md): skupiny klíčových slov, zákazníků a příležitostí
- [Markovovy řetězce](../7-systemy/markovovy-retezce.md): přechody zákazníků mezi stavy, třeba Markovova atribuce
- [Systémová dynamika](../7-systemy/systemova-dynamika.md): zpětné vazby v čase

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Síťová analýza.

Tady je seznam interních odkazů [nebo souvislostí témat]: [data]. Spočítej, které stránky jsou v síti nejdůležitější a které osamocené, najdi chybějící propojení a navrhni, kam přidat odkazy.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda sitova-analyza
```
