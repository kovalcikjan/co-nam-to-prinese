#!/usr/bin/env python3
"""Example 2: Bayesian evaluation of an A/B test of a button in a loan comparison tool.

A = today's button "Zobrazit půjčku", B = new button "Porovnat nabídky". All numbers are ILLUSTRATIVE (made up for
the talk, website cleverpujcky.cz). Standard library only, fixed seed.

Run:  python3 vyhodnoceni.py
Writes vysledek.html next to this script.
"""
import html
import math
import random
from pathlib import Path

SEED = 2026 + 3
DRAWS = 20_000
A = (2400, 288)              # visits, clicks to a lender
B = (2400, 324)
VISITS_PER_MONTH = 3000      # visits of the comparison tool per month
VALUE_PER_CLICK = 0.06 * 900  # Kč per click = approval 6 % x commission 900 Kč
OUT = Path(__file__).resolve().parent / "vysledek.html"


def pct(xs, p):
    s = sorted(xs)
    k = (len(s) - 1) * p
    f, c = math.floor(k), math.ceil(k)
    return s[f] + (s[c] - s[f]) * (k - f)


def proc(x, dec=0):
    return f"{x * 100:.{dec}f}".replace(".", ",") + " %"


def kc(x):
    return f"{round(x, -1):,.0f}".replace(",", " ") + " Kč"


def classic_p_value(a, b):
    """Two-sided two-proportion z-test, the 'usual' evaluation."""
    (na, xa), (nb, xb) = a, b
    pool = (xa + xb) / (na + nb)
    z = (xb / nb - xa / na) / math.sqrt(pool * (1 - pool) * (1 / na + 1 / nb))
    return math.erfc(abs(z) / math.sqrt(2))


def posterior_draws(a, b, draws, seed):
    """Differences pB - pA from Beta(1 + clicks, 1 + misses) posteriors (uniform prior)."""
    random.seed(seed)
    (na, xa), (nb, xb) = a, b
    a_post, b_post = (1 + xa, 1 + na - xa), (1 + xb, 1 + nb - xb)
    return [random.betavariate(*b_post) - random.betavariate(*a_post) for _ in range(draws)]


def main():
    p_value = classic_p_value(A, B)
    diffs = posterior_draws(A, B, DRAWS, SEED)
    gain = [d * VISITS_PER_MONTH * VALUE_PER_CLICK for d in diffs]
    p_better = sum(d > 0 for d in diffs) / DRAWS
    g10, g50, g90, gmean = pct(gain, .1), pct(gain, .5), pct(gain, .9), sum(gain) / DRAWS
    risk = sum(max(-g, 0) for g in gain) / DRAWS  # expected monthly loss of picking B, averaged over all cases
    win = sum(g for g in gain if g > 0) / max(1, sum(g > 0 for g in gain))  # average gain in the cases where B is better
    loss = sum(-g for g in gain if g < 0) / max(1, sum(g < 0 for g in gain))  # average loss in the cases where A is better

    print("Ilustrační čísla, cleverpujcky.cz, tlačítko ve srovnávači")
    print(f"A: {proc(A[1] / A[0], 1)} prokliků, B: {proc(B[1] / B[0], 1)} prokliků")
    print(f"Klasické vyhodnocení: p = {p_value:.2f}".replace(".", ",") + " → rozdíl není průkazný")
    print(f"Bayesovsky: B je lepší s pravděpodobností {proc(p_better, 1)}")
    print(f"Přínos B za měsíc: 80 % mezi {kc(g10)} a {kc(g90)}, průměr {kc(gmean)}")
    print(f"Když je B lepší ({proc(p_better)}): vyděláme v průměru {kc(win)} měsíčně")
    print(f"Když je lepší A ({proc(1 - p_better)}): proděláme v průměru {kc(loss)} měsíčně")
    print(f"Očekávaná ztráta přes všechny případy: {kc(risk)} měsíčně")
    print("Rozhodnutí: nasadit B. Rozhoduje cena omylu: změna je levná a vratná.")

    p_txt = f"{p_value:.2f}".replace(".", ",")  # computed outside the template, older Pythons need that
    OUT.write_text(f"""<!doctype html><html lang="cs"><meta charset="utf-8"><title>Tlačítko A/B: vyhodnocení</title>
<style>body{{font-family:system-ui,sans-serif;max-width:820px;margin:32px auto;padding:0 16px;color:#1a1a1a}}
.big{{font-size:28px;font-weight:700;color:#E5712C}} .note{{color:#666;font-size:14px}}</style>
<h1>Nové tlačítko: vyplatí se?</h1>
<p class="note">Ilustrační čísla vymyšlená pro přednášku. {DRAWS:,} vzorků z bayesovského rozdělení, pevný seed {SEED}.</p>
<p>A (dnes): {html.escape(proc(A[1] / A[0], 1))} · B (nové): {html.escape(proc(B[1] / B[0], 1))}<br>
Klasicky: p = {p_txt}, „rozdíl není průkazný“.</p>
<p class="big">B je lepší s pravděpodobností {proc(p_better)}</p>
<p class="note">Skutečnou šanci tlačítka na klik z testu přesně neznáme. Program si {DRAWS:,}krát představí možné skutečné
šance A a B, které by klidně mohly dát výsledek testu (věrohodnější častěji), a spočítá, jak často je B vyšší.
Je to stejná informace jako klasický test, jen řečená tak, že se podle ní dá rozhodnout.</p>
<p>Přínos B za měsíc: 80 % mezi {kc(g10)} a {kc(g90)}, průměr {kc(gmean)}.<br>
Když je B lepší ({proc(p_better)}): vyděláme v průměru {kc(win)} měsíčně.<br>
Když je lepší A ({proc(1 - p_better)}): proděláme v průměru {kc(loss)} měsíčně.<br>
Očekávaná ztráta přes všechny případy: {kc(risk)} měsíčně.</p>
<p><b>Rozhodnutí:</b> nasadit B. Ne proto, že je to dokázané, ale protože omyl je levný: tlačítko se dá vrátit za pět minut.
U drahé nevratné změny (redesign celého webu) by {proc(p_better)} nestačilo. Rozhoduje cena omylu, ne průkaznost.</p>
</html>""".replace(f"{DRAWS:,}", f"{DRAWS:,}".replace(",", " ")), encoding="utf-8")
    print(f"Výstup: {OUT}")


if __name__ == "__main__":
    main()
