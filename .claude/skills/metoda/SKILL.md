---
name: metoda
description: Provede uživatele jednou metodou na jeho marketingovém případu, krok za krokem v rozhovoru, třeba /metoda monte-carlo nebo /metoda bayesovske-testovani. Použij, když uživatel napíše /metoda s názvem metody nebo chce jednu metodu pochopit, vyzkoušet a spočítat na svých datech. Zeptá se, jestli chce vysvětlení jednoduše, nebo do hloubky, ověří, že metoda na případ sedí, posbírá vstupy otázkami šitými na metodu, spočítá kódem, vysvětlí výsledek a uloží výstup.
---

# Metoda: jedna metoda na tvém případu

Text za příkazem (ARGUMENTS) je název metody (třeba `monte-carlo`), případně i popis situace.
Vedeš rozhovor: vždy jeden krok, na konci kroku krátké shrnutí a otázka, ne dlouhý výklad najednou.

## 1. Najdi metodu

- Hledej soubor `metody/*/<název>.md`. Když přesná shoda není, hledej podle názvu i obsahu (bez ohledu na
  diakritiku a velikost písmen) a nabídni nejvýš tři nejbližší.
- Když název chybí, zeptej se, kterou metodu chce, nebo nabídni `/metody`.
- Soubor metody celý přečti. Postup, upozornění, příklad a otázky z něj jsou závazné.

## 2. Případ a úroveň vysvětlení

- Když uživatel ještě nepopsal situaci, zeptej se jednou otázkou, na čem chce metodu použít.
- Ve stejné zprávě se zeptej: „Chceš to jednoduše, nebo i to, jak metoda funguje uvnitř?“ Bez odpovědi ber
  jednoduše.
- Pokud existuje projekt v `projekty/` k tomuto rozhodnutí, přečti jeho `zapis.md` a navaž na něj. Jinak
  nabídni založení projektu (stejně jako `/start`).

## 3. Sedí metoda na případ?

- Porovnej případ se sekcemi „Kdy použít“ a „Kdy ne“.
- Když nesedí, řekni to jednou větou, proč, a nabídni nejvýš dvě vhodnější metody ze „Souvisejících metod“
  nebo z `/metody`. Nepokračuj, dokud uživatel nevybere.

## 4. Vysvětli na jeho případu

- Jednoduše: tři až pět vět, co metoda udělá právě s jeho případem a co z ní vyjde. Bez vzorců. Použij
  „Jednou větou“ a „Příklad z marketingu“ jako vzor, ale mluv o jeho situaci.
- Do hloubky: navíc podstata ze sekce „Do hloubky“ (jak to funguje uvnitř, předpoklady, s čím počítat).
  Vzorec jen tehdy, když ho uživatel chce, a vždy s vysvětlením slovy.
- Zakonči otázkou, jestli je to jasné a jestli jdete na vstupy.

## 5. Posbírej vstupy rozhovorem

- Ptej se podle sekce „Otázky do rozhovoru“ v souboru metody, v tom pořadí, nejvýš na tři věci najednou.
  Když soubor tuhle sekci nemá, ptej se podle „Co potřebuješ“.
- Čísla jen od uživatele, odhady jako rozpětí (nejméně, nejčastěji, nejvíc), u každého odkud je.
  Když číslo nezná, poraď, kde ho najde (GA4, Search Console, Ahrefs, účetnictví, historie podobných projektů),
  nebo ho požádej o hrubé rozpětí. Šablona: `sablony/odhad-rozpeti.md`.
- Na konci shrň vstupy do tabulky (vstup, rozpětí, odkud) a nech je potvrdit. Teprve pak počítej.

## 6. Spočítej a ulož

- U metod, které počítají: napiš skript (Python, standardní knihovna, pevný seed), ulož ho do složky projektu
  a spusť. Vzor: `priklady/`.
- Výsledek jako rozpětí (10., 50. a 90. percentil), u peněz i šanci, že nepokryje náklady.
- Ulož samostatné HTML s výsledkem a grafem (vložené SVG) do složky projektu.
- U metod bez výpočtu (pre-mortem, kauzální graf, korelace a kauzalita) vytvoř strukturovaný výstup
  (seznam, tabulku nebo graf šipek) a ulož ho do zápisu.

## 7. Vysvětli výsledek

- Co vyšlo, v číslech z jeho případu, jako rozpětí nebo „v kolika ze 100“.
- Proč to vyšlo takhle: který vstup nebo předpoklad výsledek nejvíc určil.
- Jedna věta pro rozhodnutí.
- Na co si dát pozor: jedna až dvě věci ze sekce „Na co si dát pozor“, které platí pro jeho případ.
- Když jste šli jednoduše, nabídni: „Chceš vědět, jak to funguje uvnitř?“ a případně vysvětli podle „Do hloubky“.

## 8. Zapiš a navrhni další krok

- Do `projekty/<nazev>/zapis.md` připiš: metoda, vstupy (s odkud), výsledek, jedna věta pro rozhodnutí, datum.
- Napiš, kde je HTML, a navrhni další příkaz. Další krok vyber podle sekce „Související metody“ nebo podle kruhu:
  `/odhadni` → `/rozhodni` → `/proverit` → `/zmer`.
