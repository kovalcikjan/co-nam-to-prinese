# Analýza citlivosti

**Oblast 1 · Pravděpodobnost a nejistota** · otázka oblasti: *Jaké výsledky jsou možné?*  
**Krok v kruhu:** 3 Hledej, co ti uniklo (`/proverit`)  
**Ukázka z přednášky:** [Půjčka na auto: Monte Carlo](../../priklady/pujcka-na-auto/)

## Jednou větou

**Který předpoklad nejvíc hýbe výsledkem.** Měníš jeden předpoklad po druhém a sleduješ, jak moc se pohne výsledek. Ten, který hýbe nejvíc, ověř jako první.

## Do hloubky

**Jak to funguje uvnitř.** Vezmeš hotový výpočet a všechny vstupy nastavíš na střed rozpětí. Pak jeden vstup posuneš dolů a nahoru, ostatní necháš na místě, a zapíšeš oba výsledky. Rozdíl mezi výsledkem „nízko“ a „vysoko“ je vliv vstupu. Vstupy seřazené od největšího vlivu dají tornádový graf: vodorovné pruhy, nejdelší nahoře, takže tvarem připomíná tornádo.

**Proč nestačí intuice.** Tým se obvykle dohaduje o vstupech, které umí změřit nebo ovlivnit (provize, hledanost), ne nutně o těch, které rozhodují. Citlivost převede debatu na čísla: místo „co si myslíme, že je důležité“ ukáže, co výsledkem opravdu hýbe.

**Kam vstupem hýbat.** Krajní hodnoty (nejméně a nejvíc) vliv přeženou, protože jsou málo pravděpodobné. Spravedlivější je 10. a 90. percentil každého rozpětí: všechny vstupy se tak posunou stejně daleko, měřeno pravděpodobností. Krok ano, nebo ne (stránka na 1. stránce) porovnáš v obou variantách.

**Jak číst výsledek.** Dlouhý pruh je vstup, který stojí za ověření. Krátký pruh je vstup, na jehož přesnosti nezáleží, i když se o něm v týmu mluví nejvíc. Když ani nejdelší pruh nepřekročí hranici rozhodnutí (třeba náklady), rozhodnutí je pevné a další ověřování je zbytečné. Když ji překročí, rozhodnutí visí na tomhle vstupu.

**Předpoklady.** Výsledek je jen tak dobrý jako vzorec a rozpětí, ze kterých vychází. Ve vzorci, kde se kroky násobí, se i vlivy násobí: dva vstupy zároveň nízko udělají víc než každý zvlášť a hýbání jedním vstupem to neukáže.

**Varianty.** Scénáře: pesimistický, realistický a optimistický, kdy se pohne všechno najednou. Bod zvratu: jakou hodnotu musí vstup mít, aby se projekt právě vrátil. Globální citlivost ze simulace Monte Carlo: hýbe všemi vstupy zároveň a měří, kolik z rozptylu výsledku vysvětluje každý z nich (třeba Sobolovy indexy).

**Nástroje.** Excel: What-If Analysis (Data Table pro řadu hodnot jednoho vstupu, Goal Seek pro bod zvratu) a pruhový graf jako tornádo. Google Sheets: tabulka, kde v každém řádku změníš jeden vstup. Python: krátká smyčka přes vstupy, na globální citlivost knihovna SALib.

## Kdy použít

- Po každém odhadu, abys věděl, co ověřit jako první.
- Když se tým hádá, který předpoklad je důležitý.

## Kdy ne

- Když máš jen jeden vstup.

## Co potřebuješ

- Hotový výpočet nebo simulaci se vstupy v rozpětí.

## Postup s AI

1. Nech AI nastavit všechny vstupy na střed rozpětí.
2. Pak hýbej vždy jedním vstupem od jeho nízké k vysoké hodnotě (třeba 10. a 90. percentil rozpětí) a sleduj, jak se změní výsledek.
3. Nech seřadit vstupy podle toho, jak moc výsledkem hýbou, a nakreslit tornádový graf.
4. Ten nahoře ověř jako první, ideálně levným testem.

## Příklad z marketingu

**Situace.** Simulace pro novou stránku „půjčka na auto“ na srovnávači půjček vyšla: v 60 ze 100 scénářů se nevrátí náklady 20 000 Kč. Tým se dohaduje, co ověřit, než stránku schválí. Jedni chtějí přesnější hledanost, druzí vyjednat vyšší provize.

**Vstupy.**

| Krok | Rozpětí nebo hodnota | Odkud |
|---|---|---|
| Dostane se na 1. stránku Googlu? | 2 z 5 (40 %) | z 5 podobných stránek webu se tam dostaly 2 |
| Hledanost tématu za měsíc | 4 000 až 10 000, nejčastěji 7 000 | Ahrefs, Marketing Miner |
| CTR na 1. stránce | 4 až 12 %, nejčastěji 8 % | Search Console podobných stránek |
| Proklik na partnera | 15 až 29 %, nejčastěji 22 % | měření prokliků na webu |
| Schválení žádosti | 4 až 8 %, nejčastěji 6 % | reporty partnerů |
| Provize za schválený úvěr | 600 až 1 200 Kč, nejčastěji 900 Kč | partnerský program |

**Výpočet.** Všechny vstupy na středu a stránka na 1. stránce: 80 000 Kč ročně. Mimo 1. stránku: 3 000 Kč. Pak program hýbe vždy jedním vstupem mezi 10. a 90. percentilem jeho rozpětí a ostatní nechá na středu.

**Výsledek.**

| Předpoklad | Nízko | Vysoko |
|---|---|---|
| Na 1. stránce? (ne / ano) | 3 tis. Kč | 80 tis. Kč |
| CTR na 1. stránce | 58 tis. Kč | 102 tis. Kč |
| Hledanost | 61 tis. Kč | 99 tis. Kč |
| Schválení žádosti | 65 tis. Kč | 95 tis. Kč |
| Provize | 65 tis. Kč | 95 tis. Kč |
| Proklik na partnera | 66 tis. Kč | 94 tis. Kč |

Jestli stránka vyjde, hýbe výsledkem o 77 tisíc. Když vyjde, ostatní předpoklady ji posunou jen mezi 58 a 102 tisíci a žádný z nich ji nesrazí pod náklady.

**Rozhodnutí.** Přesnější hledanost ani vyšší provize rozhodnutí nezmění, hýbou výsledkem jen nad hranicí nákladů. Rozhoduje jedna otázka: dostane se stránka na 1. stránku? Za zpřesnění stojí jen tahle šance (víc podobných stránek v referenční třídě). Jednou stránkou ji levně neověříš, proto se vyplatí schvalovat sérii témat z jednoho klastru (prodělá v 15 ze 100 scénářů), ne jednu stránku.

**Stejně se dá počítat:**
- PPC: co víc hýbe ziskem kampaně, cena za proklik, konverzní poměr, nebo marže.
- E-shop: jestli u nové kategorie víc rozhoduje návštěvnost, konverzní poměr, nebo průměrná objednávka.
- E-mail: jestli zisk ze série určí víc míra otevření, proklik, nebo velikost databáze.

*Čísla jsou vymyšlená pro ilustraci, celý výpočet je v [příkladu](../../priklady/pujcka-na-auto/).*

## Otázky do rozhovoru

Skill `/metoda` se ptá v tomhle pořadí, nejvýš na tři věci najednou:

1. Jaký výpočet zkoumáš a co je jeho výsledek? (roční přínos stránky, zisk kampaně) Když výpočet ještě nemáš, začni `/metoda monte-carlo`.
2. Jaké vstupy výpočet má a s jakým rozpětím (nejméně, nejčastěji, nejvíc)? AI je vezme z výpočtu, ty je potvrdíš.
3. Je mezi nimi krok, který buď vyjde, nebo ne? (stránka na 1. stránce, schválení rozpočtu)
4. Pohybují se některé vstupy spolu? (lepší pozice zvedne CTR i proklik)
5. Jakou hranici rozhodnutí sleduješ? (náklady 20 000 Kč, cílový zisk)
6. Které vstupy umíš levně ověřit a jak? (Search Console podobných stránek, krátký test v Google Ads)

Pak AI shrne vstupy do tabulky, nechá tě je potvrdit a teprve potom počítá.

## Na co si dát pozor

- Hýbání jedním vstupem nevidí, když se dva vstupy pohnou spolu.
- Důležitost závisí na šířce rozpětí. Vstup může jen vypadat nedůležitě, protože jsi jeho rozpětí odhadl příliš sebejistě.

## Související metody

- [Monte Carlo simulace](../1-nejistota/monte-carlo.md): spojí rozpětí jednotlivých kroků do tisíců scénářů
- [Hodnota informace (Value of Information)](../2-rozhodovani/hodnota-informace.md): kdy se vyplatí nejdřív levně ověřit
- [Rozhodovací stromy](../2-rozhodovani/rozhodovaci-stromy.md): navazující kroky: nejdřív test, pak rozhodnutí

## Zkopíruj do chatu

Funguje v ChatGPT, Claude i Gemini. Hranaté závorky nahraď svými údaji. Nevkládej citlivá ani klientská data.

```text
Pomoz mi s metodou Analýza citlivosti.

Tady je můj výpočet se vstupy v rozpětí: [výpočet]. Udělej analýzu citlivosti: nastav vstupy na střed, hýbej vždy jedním od jeho nízké k vysoké hodnotě (10. a 90. percentil rozpětí), seřaď je podle vlivu na výsledek a řekni, který mám ověřit jako první.

Moje situace: [popiš svůj případ]

Pravidla: Ptej se mě postupně, nejvýš na tři věci najednou. Žádná čísla si nevymýšlej, odhady chci jako rozpětí (nejméně, nejčastěji, nejvíc). Počítej programem, ne z hlavy. Výsledek ukaž jako rozpětí (10., 50. a 90. percentil) a jednou větou napiš, co z něj plyne pro rozhodnutí. Piš srozumitelně, bez zkratek.
```

## V Claude Code

```text
/metoda analyza-citlivosti
```
