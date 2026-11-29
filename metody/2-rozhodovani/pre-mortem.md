# Pre-mortem

**Oblast 2 · Rozhodování a prioritizace** · otázka oblasti: *Co udělat jako první?*  
**Krok v kruhu:** 3 Hledej, co ti uniklo (`/proverit`)

## Jednou větou

**Představ si, že projekt selhal, a zeptej se proč.** Představ si, že je rok po spuštění a projekt nevyšel. Sepiš všechny důvody proč. S AI to zabere pět minut a odhalí rizika, která jinak přehlédneš.

## Do hloubky

**Jak to funguje uvnitř.** Otázku „co by se mohlo pokazit?“ nahradíš větou „projekt selhal, proč?“. Když je neúspěch hotová věc, nehájíš plán, ale hledáš vysvětlení, a důvody bývají konkrétnější. Každý sepíše důvody sám a potichu, aby se nepřizpůsobil ostatním. Pak se důvody sečtou, seřadí podle pravděpodobnosti a dopadu a k nejhorším se přiřadí signál a opatření.

**Proč nestačí porada o rizicích.** V nadšeném týmu se nikdo nechce stavět proti plánu, zvlášť když ho navrhl šéf. Pre-mortem z hledání problémů udělá úkol: kdo najde důvod selhání, pomáhá. Navíc lidé u vlastních plánů přeceňují, jak hladce půjdou (klam plánování), a otázka „proč to selhalo“ tenhle optimismus obchází.

**Jak vypadá dobrý výstup.** Ne seznam obav, ale tabulka: důvod selhání, pravděpodobnost a dopad (nízká, střední, vysoká), včasný signál (co a kdy uvidíš jako první) a opatření (předejít, zmírnit, nebo vědomě přijmout). Signál musí jít změřit, jinak na riziko přijdeš, až když je pozdě.

**Předpoklady.** Projekt jde ještě změnit; po spuštění je to rozbor, ne prevence. Lidé můžou mluvit otevřeně bez následků. AI zná jen to, co jí řekneš: obecná rizika doplní sama, ta specifická pro tvůj web a trh musíš přinést ty nebo tým.

**Varianty.** Obrácená verze: představ si, že projekt dopadl nad očekávání, a hledej, co k tomu vedlo, abys to mohl posílit. Ďáblův advokát nebo červený tým: jeden člověk nebo skupina má za úkol plán rozbít. FMEA (analýza možných selhání a jejich důsledků): systematická verze z průmyslu, kde se každé riziko boduje podle závažnosti, četnosti a toho, jak snadno se odhalí. Postmortem: stejné otázky po skončení projektu, aby se chyby příště neopakovaly.

**Nástroje.** AI chat na první seznam důvodů, sdílený dokument nebo tabule (Miro, FigJam) na tichý sběr v týmu, Google Sheets na tabulku rizik. Signály pak hlídej tam, kde je měříš: Search Console (indexace, pozice, CTR), GA4 (konverze), přehledy provizí od partnerů.

*Metodu popsal psycholog Gary Klein v roce 2007 v Harvard Business Review, proslavil ji Daniel Kahneman v knize Myšlení rychlé a pomalé.*

## Kdy použít

- Před každým větším projektem nebo kampaní.
- Když je tým nadšený a nikdo nechce mluvit o rizicích.

## Kdy ne

- Až po spuštění. Pak už je to rozbor, ne prevence.

## Co potřebuješ

- Popis projektu: cíl, plán, termín.
- Pět minut a ochotu představit si neúspěch.

## Postup s AI

1. Řekni AI: „Je rok po spuštění a projekt nevyšel. Proč?“
2. Nech vypsat deset důvodů a doplň vlastní.
3. Seřaďte je podle pravděpodobnosti a dopadu.
4. U tří nejhorších vymysli, jak jim předejít nebo je včas poznat.

## Příklad z marketingu

**Situace.** Na srovnávači půjček jste schválili plán deseti stránek z jednoho klastru (půjčka na auto, na motorku, na karavan…), jak doporučila ukázka 1. Než se začne psát, uděláte s AI pre-mortem: „Je rok po spuštění a plán nevyšel. Proč?“

**Vstupy.** Cíl: deset stránek do půl roku, do roka vrátit náklady 200 000 Kč (10 × 20 000 Kč). Plán závisí na Googlu, na provizích partnerů, na jednom copywriterovi a na tom, jak nové stránky zapadnou mezi stávající.

**Postup.** AI vypsala dvanáct důvodů, tým přidal tři vlastní. Podobné se sloučily, každý dostal pravděpodobnost a dopad a k nejhorším tým doplnil signál a opatření.

**Výsledek.**

| Důvod selhání | Pravděpodobnost | Dopad | Včasný signál | Opatření |
|---|---|---|---|---|
| Google webu v tématu nevěří, nevyjde žádná stránka | střední | vysoký | první dvě stránky jsou po 8 týdnech mimo top 30 | začít dvěma stránkami, další až podle signálu |
| Nové stránky berou návštěvy stávajícím (kanibalizace) | střední | střední | v Search Console se dvě adresy webu střídají na stejné dotazy | předem rozdělit témata, jedna stránka na jeden záměr hledání |
| AI odpovědi ve vyhledávání sníží prokliky | střední | střední | zobrazení rostou, CTR klesá | v odhadu počítat s nižším CTR, sledovat ho každý měsíc |
| Partner zruší nebo sníží provizi | nízká | vysoký | oznámení partnera, pokles v přehledu provizí | u každého tématu aspoň dva partneři |
| Stránky se neindexují | nízká | vysoký | stav v Search Console po 2 týdnech | odkazy z kalkulačky a z rozcestníku, stránky v sitemapě |
| Sazby a podmínky v textech zastarají | vysoká | nízký | poslední kontrola sazeb je starší než 3 měsíce | kontrola jednou za čtvrtletí |

**Rozhodnutí.** Plán zůstává, mění se pořadí: nejdřív dvě stránky, o dalších osmi se rozhodne po 8 týdnech podle pozic (rozhodovací strom). Do kalendáře přibudou tři kontroly:
- za 2 týdny → indexace v Search Console
- za 8 týdnů → pozice prvních dvou stránek; mimo top 30 = zastavit a zjistit proč
- každý měsíc → CTR a adresy, které se střídají na stejné dotazy

Nejdražší riziko, že nevyjde žádná stránka, je právě to, které simulace v ukázce 1 podcenila, protože počítala stránky jako nezávislé.

**Stejně se dá použít:**
- PPC: před spuštěním nové kampaně („rozpočet je pryč a konverze nikde, proč?“).
- E-shop: před redesignem nebo migrací webu („tržby po spuštění spadly, proč?“).
- E-mail: před novou automatizací („lidé se hromadně odhlašují, proč?“).

*Čísla jsou vymyšlená pro ilustraci, plán deseti stránek je z [příkladu](../../priklady/pujcka-na-auto/).*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Jaký projekt chystáš, co je jeho cíl a do kdy? (deset stránek z jednoho klastru, do roka vrátit náklady)
2. Jak by vypadal neúspěch, konkrétně a v číslech? (do roka se nevrátí náklady, žádná stránka na 1. stránce)
3. Na čem projekt závisí mimo tebe? (Google, partneři a jejich provize, vývojář, schválení klientem)
4. Co se pokazilo u podobných projektů dřív? (stránka se neindexovala, partner skončil, návštěvy vzala jiná stránka webu)
5. Kdo další by měl důvody sepsat, každý sám za sebe? (copywriter, vývojář, obchod)
6. Co už měříš a kde bys první varování uviděl? (Search Console, GA4, přehledy provizí)

Pak AI shrne, co o projektu ví, nechá tě to potvrdit a teprve potom sestaví výstup: důvody seřazené podle pravděpodobnosti a dopadu, u nejhorších se signálem a opatřením.

## Na co si dát pozor

- AI vymyslí obecná rizika. Nech ji ptát se na tvůj konkrétní případ.
- Cílem není projekt zabít, ale najít, co hlídat.

## Související metody

- [Kauzální grafy (DAG)](../7-systemy/kauzalni-grafy.md): nakresli, co co ovlivňuje, než začneš měřit
- [Analýza citlivosti](../1-nejistota/analyza-citlivosti.md): který předpoklad nejvíc hýbe výsledkem
- [Vícekriteriální rozhodování](../2-rozhodovani/vicekriterialni-rozhodovani.md): když nejde jen o peníze

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Pre-mortem.

Plánuji [projekt]. Představ si, že je rok po spuštění a projekt nevyšel. Vypiš deset nejpravděpodobnějších důvodů pro můj konkrétní případ, seřaď je podle pravděpodobnosti a dopadu a ke třem nejhorším navrhni, jak jim předejít nebo je včas poznat.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Drž se mého konkrétního případu, ne obecných rad. Na konci jednou větou napiš, co z toho plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda pre-mortem
```
