# Cost of Delay

**Oblast 2 · Rozhodování a prioritizace** · otázka oblasti: *Co udělat jako první?*

## Jednou větou

**Co nás stojí každý týden odkladu; s pracností dává pořadí.** Spočítej, o kolik peněz přicházíš každý týden, kdy věc není hotová. Vyděl to pracností a dostaneš pořadí: nejdřív to, co rychle zastaví největší ztrátu.

## Do hloubky

**Jak to funguje uvnitř.** Cost of delay (náklady odkladu) je částka, o kterou přijdeš za každý týden, kdy věc není hotová. Pořadí dává podíl ztráta za týden ÷ pracnost v týdnech. Dokud děláš jednu věc, všechny ostatní čekají a ztrácejí peníze. Když jako první uděláš to, co za týden práce zastaví nejvíc ztráty, uteče dohromady nejméně peněz. Pro člověka nebo tým, který dělá věci po sobě, je tohle pořadí matematicky nejlepší, pokud je ztráta za týden stálá.

**Proč nestačí seřadit podle přínosu.** Největší věc obvykle trvá nejdéle. Když jde první, malé rychlé opravy čekají týdny a celou dobu stojí peníze. Řazení jen podle pracnosti („nejdřív rychlovky“) zase pustí dopředu drobnosti, jejichž odklad nic nestojí. Podíl spojí obojí.

**Jak vypadá ztráta v čase.** Rovnoměrná: rozbitý formulář stojí každý týden zhruba stejně. S termínem: kampaň na Black Friday nebo Vánoce po termínu ztratí většinu hodnoty, ztráta tedy skočí. Rostoucí: čím déle čekáš, tím hůř se dohání, třeba když konkurent mezitím obsadí téma. U věcí s termínem nestačí podíl, ověř i to, jestli se stihnou.

**Předpoklady.** Lidé dělají věci po sobě, ne všechno naráz. Ztráta za týden je zhruba stálá; když není, počítá se po týdnech. Pracnost je čistá práce, ne čekání na schválení. Hotová věc přinese stejně, ať ji dokončíš dřív, nebo později (kromě věcí s termínem).

**Varianty.** WSJF (vážená nejkratší práce první) z rámce SAFe: místo peněz body za hodnotu, časovou naléhavost a snížení rizika, dělené velikostí práce. RICE: dosah × dopad × jistota ÷ pracnost. Obě jsou zjednodušení téže myšlenky pro chvíle, kdy ztrátu v penězích neumíš odhadnout.

**Nástroje.** Excel a Google Sheets: sloupce ztráta za týden, pracnost a jejich podíl, pak seřadit od největšího. Ztrátu za týden odhadneš z GA4 (pokles konverzí od chyby), Search Console (ztracené kliky) nebo Google Ads (konverze, které kampaň přinese). Python: seřazení plus simulace, jestli pořadí vydrží v celém rozpětí.

*Pojem do vývoje produktů rozšířil Donald Reinertsen, mimo jiné v knize The Principles of Product Development Flow (2009).*

## Kdy použít

- Když máš víc věcí rozdělaných a nevíš, co dokončit dřív.
- U oprav a vylepšení, kde každý týden bez nich stojí peníze (rozbitý formulář, sezónní kampaň).

## Kdy ne

- Když odklad nic nestojí, třeba u obsahu, který není vázaný na sezónu.

## Co potřebuješ

- U každé věci, kolik peněz týdně ztrácíš, dokud není hotová.
- Kolik práce to zabere.

## Postup s AI

1. Ke každé položce odhadni ztrátu za týden odkladu (jako rozpětí).
2. Odhadni pracnost.
3. Nech AI vydělit ztrátu za týden pracností a seřadit od nejvyššího čísla.
4. Nahoře je to, co za málo práce zastaví největší ztrátu.

## Příklad z marketingu

**Situace.** Na srovnávači půjček čekají na jednoho vývojáře tři věci. Proklik na partnera je od posledního nasazení na mobilu rozbitý. Po redesignu nefunguje přesměrování starých adres. A obchod chce do srovnávače přidat nového partnera. Co dřív?

**Vstupy.**

| Krok | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Rozbitý proklik: ztráta za týden | 2 000 až 3 000 Kč, nejčastěji 2 500 Kč | GA4: prokliky z mobilu spadly na polovinu |
| Rozbitý proklik: pracnost | 1 až 3 dny, nejčastěji 2 dny (0,4 týdne) | odhad vývojáře |
| Přesměrování: ztráta za týden | 1 000 až 2 000 Kč, nejčastěji 1 500 Kč | Search Console: kliky na staré adresy |
| Přesměrování: pracnost | 1 týden | odhad vývojáře |
| Nový partner: přínos za týden, až poběží | 2 000 až 5 000 Kč, nejčastěji 3 000 Kč | provize × odhad schválených žádostí |
| Nový partner: pracnost | 3 až 6 týdnů, nejčastěji 4 týdny | napojení na data partnera |

**Výpočet.** Pořadí = ztráta za týden ÷ pracnost. Proklik 2 500 ÷ 0,4 = 6 250, přesměrování 1 500 ÷ 1 = 1 500, partner 3 000 ÷ 4 = 750. Program pak sečte, kolik peněz uteče, než bude hotové všechno, a 10 000krát vylosuje hodnoty z rozpětí, aby ověřil, že pořadí vydrží.

**Výsledek.** Pořadí je proklik, přesměrování, partner. Než bude hotové všechno (5,4 týdne), uteče 19 300 Kč. Když začneš největší věcí, partnerem, uteče 31 100 Kč. Samotné pořadí rozhodne o 11 800 Kč. V simulaci je rozdíl v 80 ze 100 scénářů mezi 9 000 a 16 700 Kč a pořadí podle podílu vydrží v 99 ze 100.

**Rozhodnutí.** Proklik jde první, i když nový partner vypadá největší. Partner není méně důležitý, jen trvá dlouho a zablokoval by dvě rychlé opravy, které mezitím každý týden stojí peníze.

**Stejně se dá počítat:**
- PPC: konverze, které se po změně webu přestaly měřit, neschválené reklamy, nebo nová kampaň?
- E-shop: chyby v produktovém feedu, pomalý košík, nebo nová kategorie?
- E-mail: rozbitý uvítací e-mail, nebo nová série pro zákazníky, kteří dlouho nenakoupili?

*Čísla jsou vymyšlená pro ilustraci.*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Které věci čekají na stejné lidi? (oprava prokliku, přesměrování, nový partner)
2. Kolik peněz týdně přicházíš, dokud každá věc není hotová? Nejméně, nejčastěji, nejvíc. (2 000 až 3 000 Kč, nejčastěji 2 500 Kč)
3. Odkud to číslo je? (pokles v GA4, ztracené kliky v Search Console, přínos nové věci, až poběží)
4. Kolik čisté práce každá věc zabere? (dva dny, čtyři týdny; bez čekání na schválení)
5. Má některá věc termín, po kterém přínos zmizí nebo prudce klesne? (Black Friday, Vánoce, konec akce partnera)
6. Pracuje na tom jeden člověk po sobě, nebo víc lidí naráz?

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Sezónní věci mají ztrátu, která po termínu skočí, ne roste rovnoměrně. Řekni to AI.
- Ztrátu za týden je těžké odhadnout. Dej ji jako rozpětí.

## Související metody

- [Očekávaná hodnota](../2-rozhodovani/ocekavana-hodnota.md): kolik to přinese, když započítáme šanci na neúspěch
- [Opportunity cost](../6-ekonomika/opportunity-cost.md): co neuděláme, když uděláme tohle
- [Lineární a celočíselné programování](../5-optimalizace/linearni-programovani.md): co se vejde do hodin nebo rozpočtu

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Cost of Delay.

Tady je seznam rozdělaných úkolů: [úkoly]. U každého se mě zeptej, kolik peněz týdně stojí, že není hotový, a kolik práce zabere. Pak je seřaď podle ztráty za týden dělené pracností.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda cost-of-delay
```
