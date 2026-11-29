# Očekávaná hodnota

**Oblast 2 · Rozhodování a prioritizace** · otázka oblasti: *Co udělat jako první?*  
**Krok v kruhu:** 2 Rozhodni (`/rozhodni`)  
**Ukázka z přednášky:** [Tři projekty: návratnost a riziko](../../priklady/tri-projekty/)

## Jednou větou

**Kolik to přinese, když započítáme šanci na neúspěch.** Vynásobíš možný přínos šancí, že to vyjde. Projekt za 100 tisíc s šancí 20 % má očekávanou hodnotu 20 tisíc, jistých 30 tisíc je tedy lepší volba.

## Do hloubky

**Jak to funguje uvnitř.** Očekávaná hodnota je vážený průměr: každý možný výsledek vynásobíš jeho šancí a výsledky sečteš. U projektu, který buď vyjde, nebo ne, je to šance × přínos, když vyjde, plus (1 − šance) × přínos, když nevyjde, minus náklady. Náklady zaplatíš v obou případech. Když je přínos rozpětí, dosadíš jeho průměr. U trojúhelníkového rozpětí je to (nejméně + nejčastěji + nejvíc) / 3, u složitějších modelů průměr z tisíců scénářů Monte Carlo.

**Proč nestačí intuice.** Intuice hodnotí projekt podle toho, co přinese, když vyjde, a šanci na neúspěch tiše přeskočí. Proto vyhrávají velké nápady s malou šancí. Očekávaná hodnota je porovná s jistějšími menšími projekty férově.

**Jak číst výsledek.** Očekávaná hodnota není předpověď jednoho projektu. Projekt za 100 tisíc s šancí 20 % nikdy nepřinese 20 tisíc: přinese buď 100, nebo nic. Je to průměr, ke kterému se blížíš, když podobných rozhodnutí uděláš hodně. Ber ji jako měřítko pro porovnání a vedle ní vždy ukaž šanci, že projekt prodělá.

**Předpoklady.** Rozhodnutí se opakuje nebo je malé vůči rozpočtu, takže se výkyvy časem vyrovnají. Šance a přínosy jsou odhadnuté z referenční třídy, ne z nadšení. Koruna dnes a za dva roky má stejnou cenu; když na tom záleží, přepočítej budoucí peníze na dnešní (čistá současná hodnota, NPV).

**Varianty.** Očekávaná hodnota na hodinu práce, když se projekty liší pracností. Očekávaná hodnota po měsících, když se liší rozjezdem (příklad níže). Očekávaný užitek: místo korun počítá, jak moc výsledek firmě pomůže nebo ublíží, takže ztráta, která by ohrozila rozpočet, váží víc než stejně velká výhra. Očekávaná ztráta: kolik v průměru proděláš, když zvolíš špatně (používá ji bayesovské A/B testování).

**Nástroje.** Excel a Google Sheets: sloupec šancí, sloupec přínosů a `SUMPRODUCT()` je vynásobí a sečte. Python: pár řádků bez knihoven, u rozpětí simulace jako u Monte Carlo (`random`).

*Základy položili v roce 1654 Blaise Pascal a Pierre de Fermat v dopisech o tom, jak spravedlivě rozdělit sázky z nedohrané hazardní hry.*

## Kdy použít

- Když porovnáváš projekty s různou šancí na úspěch.
- Když máš sklon vybírat to, co může přinést nejvíc, bez ohledu na šanci.

## Kdy ne

- Když by neúspěch firmu vážně poškodil. Pak řeš i riziko, ne jen průměr (portfolio).

## Co potřebuješ

- U každého projektu možný přínos (nejlépe jako rozpětí) a šanci, že vyjde.
- Pracnost v hodinách, pokud chceš přínos na hodinu.

## Postup s AI

1. Sepiš projekty, u každého přínos, šanci na úspěch a pracnost.
2. Nech AI spočítat očekávanou hodnotu (přínos × šance) a přínos na hodinu práce.
3. Nech je seřadit a porovnat s pořadím, které jste měli podle pocitu.
4. U projektů s velkým rozdílem se zeptej, který předpoklad by pořadí otočil.

## Příklad z marketingu

**Situace.** Na srovnávači půjček máš 40 hodin práce. Dát je do lepší kalkulačky a stránky „půjčka na auto“ (15 + 25 hodin), nebo do série článků z finanční gramotnosti (40 hodin)? Obě možnosti stojí 32 000 Kč.

**Vstupy.**

| Krok | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Kalkulačka zabere? | 3 ze 4 (75 %) | ze 4 podobných úprav webu zabraly 3 |
| Kalkulačka: přínos, když zabere | 1 500 až 4 000 Kč měsíčně, nejčastěji 2 500 Kč, od 2. měsíce | GA4, prokliky z dnešní kalkulačky |
| Stránka „půjčka na auto“ na 1. stránce Googlu? | 2 z 5 (40 %) | [ukázka 1](../../priklady/pujcka-na-auto/) |
| Stránka: přínos za rok | na 1. stránce v průměru 80 000 Kč, mimo ni 3 000 Kč; rozjezd 2 až 8 měsíců | simulace z ukázky 1 |
| Série zabere? | 4 z 5 (80 %) | z 5 podobných sérií zabraly 4 |
| Série: přínos, když zabere | 7 000 až 17 000 Kč měsíčně, nejčastěji 12 000 Kč; začne za 5 až 9 měsíců, plně o půl roku později | Search Console podobných sérií |
| Náklady | 40 hodin × 800 Kč = 32 000 Kč u obou možností | vlastní sazba |

**Výpočet.** Z hlavy vyhraje série: když vyjde, nese 12 000 Kč měsíčně. Očekávaná hodnota započítá šanci. Po rozjezdu přinese série v průměru 0,8 × 12 000 = 9 600 Kč měsíčně. Kalkulačka 0,75 × 2 667 = 2 000 Kč (2 667 Kč je průměr jejího rozpětí). Stránka o autě (0,4 × 80 000 + 0,6 × 3 000) / 12, tedy asi 2 800 Kč. Po rozjezdu vede série zhruba dvakrát. Jenže začne vydělávat až za 5 až 9 měsíců, proto simulace sčítá přínos měsíc po měsíci v 10 000 scénářích a odečítá náklady.

**Výsledek.** Po roce má kalkulačka + auto průměrný zisk po odečtení nákladů +18 tisíc Kč, série −8 tisíc. Po dvou letech je to +76 proti +106 tisícům. Do roka se kalkulačka + auto vrátí v 60 ze 100 scénářů (nejspíš za 7 měsíců), série ve 33 ze 100.

**Rozhodnutí.** Záleží, kdy to potřebuješ zpátky. Do roka kalkulačka + auto, na dva roky série. Průměr ale neukáže všechno: i po dvou letech vede série jen v 60 ze 100 scénářů. Proto k očekávané hodnotě vždy přidej šanci, že projekt prodělá.

**Stejně se dá počítat:**
- PPC: kampaň na nová obecná slova, nebo víc peněz do té, která už funguje (šance, že se vrátí × zisk − rozpočet).
- E-shop: doprava zdarma, nebo sleva 10 % (šance, že zvedne objednávky × marže navíc − náklady).
- Sociální sítě: jedna velká spolupráce s influencerem, nebo pět menších (šance na zásah × hodnota zásahu − cena).

*Čísla jsou vymyšlená pro ilustraci, celý výpočet je v [příkladu](../../priklady/tri-projekty/).*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Mezi čím vybíráš a na jak dlouho dopředu se díváš? (dva projekty na 40 hodin, zisk po roce a po dvou letech)
2. Co každá možnost přinese, když vyjde? Nejméně, nejčastěji, nejvíc. (1 500 až 4 000 Kč měsíčně, nejčastěji 2 500 Kč)
3. Jak často vyšly podobné věci? (referenční třída: 3 ze 4 úprav, 2 z 5 stránek)
4. Přinese něco i neúspěch, nebo je to nula? (stránka mimo 1. stránku 3 000 Kč ročně)
5. Kolik každá možnost stojí a kdy začne vydělávat? (hodiny × sazba, rozjezd v měsících)
6. Jakou nejhorší ztrátu ještě uneseš? (podle toho AI kromě průměru ukáže i šanci, že k ní dojde)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Průměr nevidí riziko. Dva projekty se stejnou očekávanou hodnotou můžou mít úplně jinou šanci na nulu.
- Šanci na úspěch ber z referenční třídy, ne z nadšení.

## Související metody

- [Hodnota informace (Value of Information)](../2-rozhodovani/hodnota-informace.md): kdy se vyplatí nejdřív levně ověřit
- [Portfolio optimalizace](../5-optimalizace/portfolio.md): mix jistých malých výher a velkých sázek
- [Odhad podle referenční třídy (base rate)](../1-nejistota/referencni-trida.md): začni tím, jak obvykle dopadly podobné projekty

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Očekávaná hodnota.

Tady jsou moje projekty s možným přínosem, šancí na úspěch a pracností: [tabulka]. Spočítej očekávanou hodnotu a přínos na hodinu práce, seřaď je a řekni, který předpoklad by pořadí nejvíc změnil.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda ocekavana-hodnota
```
