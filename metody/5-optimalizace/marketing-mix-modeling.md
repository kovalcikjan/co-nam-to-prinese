# Marketing Mix Modeling (MMM)

**Oblast 5 · Optimalizace zdrojů** · otázka oblasti: *Jak rozdělit čas a peníze?*

## Jednou větou

**Kam dát další korunu mezi kanály.** Model z historie výdajů a prodejů odhadne, kolik přinesl který kanál a kde už další koruna skoro nic nepřidá. Obejde se bez cookies.

## Do hloubky

**Jak to funguje uvnitř.** Je to regrese, tedy výpočet, který hledá, jak moc každá proměnná vysvětluje prodeje. Model rozloží týdenní prodeje na základ (co prodáš i bez reklamy), sezónu, ceny a akce a příspěvek každého kanálu. Hledá takové parametry, aby vypočtené prodeje co nejlépe seděly na skutečné.

**Přenos a nasycení.** Výdaje nejdou do modelu napřímo, ale se dvěma úpravami. Přenos (adstock): reklama z tohoto týdne působí i v dalších týdnech, u videa déle než u vyhledávání. Nasycení (saturace): každá další koruna přinese méně než předchozí a křivka se postupně zplošťuje.

**Jak číst výsledek.** Tři čísla po kanálech: příspěvek (kolik prodejů kanál přinesl), průměrná návratnost (příspěvek děleno výdaji) a marginální návratnost (kolik přinese další koruna při dnešních výdajích). Pro rozdělení rozpočtu je důležitá ta poslední. Rozpočet je rozdělený nejlíp, když další koruna přinese ve všech kanálech stejně: kde přinese víc, přidej, kde míň, uber.

**Proč nestačí atribuce v GA4 nebo Google Ads.** Atribuce přiřazuje konverze kliknutím a zobrazením, která viděla. Nevidí lidi bez souhlasu s cookies, offline kanály ani to, co by se prodalo i bez reklamy. PPC na značku proto v atribuci vypadá skvěle, i když část lidí by přišla i tak. MMM pracuje s celkovými prodeji, takže to vidí, ale hrubě: po kanálech a týdnech, ne po kampaních.

**Předpoklady.** Výdaje se v historii dost měnily, jinak model nepozná, co způsobily. Kanály se nezvedaly a nesnižovaly všechny současně, jinak je od sebe nerozliší. V modelu je všechno důležité (sezóna, akce, ceny, výpadky skladu). Výsledek je pořád souvislost očištěná o známé vlivy, příčinu potvrdí až test. A mimo rozsah výdajů, které v historii byly, model jen odhaduje.

**Varianty.** Bayesovské MMM, které přidá dřívější znalosti (třeba výsledky testů) a výsledek dá jako rozpětí. Kalibrace modelu výsledky geo testů nebo holdoutů. Pro jeden kanál a menší rozpočty stačí marginální analýza.

**Nástroje.** Otevřené knihovny Meridian (Google), Robyn (Meta) a PyMC-Marketing. Data z Google Ads, Meta Ads a z e-shopu nebo účetnictví (tržby, marže), sezónu a akce z vlastního kalendáře. V Excelu jde jen hrubá lineární regrese (`LINEST`) bez přenosu a nasycení.

## Kdy použít

- Když rozděluješ rozpočet mezi víc kanálů (PPC, sociální sítě, TV, rádio, e-mail).
- Když nemůžeš sledovat jednotlivé lidi (cookies, offline kanály).

## Kdy ne

- Když máš krátkou historii nebo skoro neměnné výdaje. Model pak nemá z čeho se učit.

## Co potřebuješ

- Týdenní výdaje na každý kanál a prodeje, obvykle za dlouhé období (třeba dva roky).
- Další vlivy: sezóna, ceny, akce, konkurence.

## Postup s AI

1. Dej AI týdenní data výdajů a prodejů.
2. Nech postavit model, který odhadne přínos každého kanálu a jak klesá s dalšími penězi.
3. Nech spočítat, kam přesunout rozpočet, aby přinesl víc.
4. Doporučení ověř testem (třeba na části regionů), než přesuneš všechno.

## Příklad z marketingu

**Situace.** E-shop dává do reklamy 300 000 Kč měsíčně ve čtyřech kanálech. Google Ads i GA4 ukazují nejlepší návratnost u PPC na značku. Má další koruna jít tam?

**Vstupy.**

| Vstup | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Výdaje po kanálech, týdně za dva roky | teď měsíčně: PPC na značku 60 000, PPC Shopping 120 000, Meta 80 000, YouTube video 40 000 Kč | Google Ads, Meta Ads |
| Marže, týdně za dva roky | tržby minus cena zboží | e-shop, účetnictví |
| Další vlivy | sezóna, Black Friday, změny cen, výpadky skladu | kalendář akcí |
| Jak dlouho reklama působí | vyhledávání dny, Meta a video týdny | model odhadne z dat |

**Výpočet.** Model rozloží týdenní marži na základ, sezónu, akce a příspěvky kanálů a pro každý kanál najde křivku nasycení. Z ní spočítá, kolik marže kanál přináší v průměru z 1 000 Kč a kolik by přineslo dalších 1 000 Kč.

**Výsledek.**

| Kanál | Měsíčně | Průměrně z 1 000 Kč | Dalších 1 000 Kč |
|---|---|---|---|
| PPC na značku | 60 000 Kč | 2 270 Kč marže | 540 Kč marže |
| PPC Shopping | 120 000 Kč | 1 840 Kč | 1 200 Kč |
| Meta | 80 000 Kč | 1 530 Kč | 820 Kč |
| YouTube video | 40 000 Kč | 1 650 Kč | 1 340 Kč |

PPC na značku má nejlepší průměr, ale je nasycené: dalších 1 000 Kč přinese jen 540 Kč marže, tedy prodělá. Video má horší průměr, ale další koruna tam přinese nejvíc. Kdyby model rozpočet přeskládal sám, dal by na značku zhruba 43 000, na Shopping 135 000, na Metu 61 000 a na video 61 000 Kč. Při stejném rozpočtu by čekal o 11 000 Kč marže měsíčně víc.

**Rozhodnutí.** Nepřesouvej všechno najednou. S vyššími výdaji na video model nemá zkušenost z historie, takže si tam je nejméně jistý. Přesuň zatím 15 000 Kč ze značky do videa (model čeká +7 500 Kč marže měsíčně) a ověř to testem. Video navíc pusť jen v části regionů (geo test) a PPC na značku na dva týdny vypni v jiné části (holdout). Sleduj, kolik prodejů v prvních regionech opravdu přibude a ve druhých zmizí. Podle výsledku model uprav a pokračuj.

**Stejně se dá počítat:**
- SEO a obsah: počet nových článků nebo organickou viditelnost přidej do modelu jako další proměnnou a uvidíš, kolik prodejů nese vedle placených kanálů.
- E-mail: počet kampaní za měsíc jako proměnná ukáže, od kolika newsletterů už další skoro nic nepřidá.
- Sociální sítě: spolupráce s tvůrci, které atribuce skoro nevidí, protože lidé pak značku hledají napřímo.

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Jaké kanály chceš porovnat a kolik do nich teď dáváš? (PPC na značku, Shopping, Meta, video; měsíčně)
2. Jaká data máš a za jak dlouho? (týdenní výdaje po kanálech a tržby nebo marže, ideálně dva roky)
3. Co dalšího hýbalo prodeji? (sezóna, slevové akce, změny cen, výpadky skladu, konkurence)
4. Měnily se výdaje v čase dost? Byla období, kdy kanál běžel naplno, a kdy vůbec? (bez toho model nepozná, co kanál způsobil)
5. Jak dlouho podle tebe reklama v jednotlivých kanálech působí? (vyhledávání dny, video týdny)
6. Máš výsledky testů, se kterými model porovnat? (geo test, holdout, vypnutý kanál)
7. Kolik rozpočtu jsi ochotný přesunout a jak to ověříš? (15 000 Kč, test v části regionů)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Výsledky modelu jsou citlivé na předpoklady. Ověřuj je experimenty.
- Je to pokročilá metoda. Pro malé rozpočty stačí marginální analýza po kanálech.

## Související metody

- [Marginální analýza](../6-ekonomika/marginalni-analyza.md): kolik přinese další koruna
- [Holdout testy (inkrementalita)](../3-mereni-dopadu/holdout-testy.md): část lidí kampaň neuvidí, rozdíl je přínos kampaně
- [Časové řady](../3-mereni-dopadu/casove-rady.md): trend, sezónnost a mimořádné události

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Marketing Mix Modeling (MMM).

Tady jsou týdenní výdaje po kanálech a prodeje za [období]: [data]. Postav jednoduchý model marketingového mixu, odhadni přínos každého kanálu a jak klesá s dalšími penězi a doporuč, jak přesunout rozpočet. Řekni, co by šlo ověřit testem.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda marketing-mix-modeling
```
