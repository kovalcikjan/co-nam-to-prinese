#!/usr/bin/env python3
"""Example 1: Monte Carlo estimate of the yearly benefit of a new comparison page "půjčka na auto".

All inputs are ILLUSTRATIVE (made up for the talk, website cleverpujcky.cz). Standard library only, fixed seed,
so every run prints the same numbers, and they match the talk's slides 11 to 14.

Run:  python3 simulace.py
Writes vysledek.html next to this script (open it in a browser).
"""
import html
import math
import random
from pathlib import Path

SEED = 2026
N = 10_000          # number of simulated scenarios
RATE = 800          # Kč per hour of own work
HOURS = 25          # hours to build the page
SCALE_PAGES = (1, 5, 10, 20)  # the same kind of page made this many times (topics from one cluster)
OUT = Path(__file__).resolve().parent / "vysledek.html"

# Each step as a triangular range: (lowest, highest, most likely). The most likely value sits in the middle of every
# range, so the single number "from the head" equals the typical result when the page reaches page one.
INPUTS = {
    "hledanost": (4000, 10000, 7000),   # searches per month for the topic
    "p_top10": 0.4,                      # reference class: 2 of 5 similar pages reached page one (top 10)
    "ctr_top": (0.04, 0.12, 0.08),       # CTR when the page is on page one
    "ctr_out": (0.0, 0.006, 0.003),      # CTR when it is not
    "proklik": (0.15, 0.29, 0.22),       # visit -> click to a lender
    "schvaleni": (0.04, 0.08, 0.06),     # click -> approved loan
    "provize": (600, 1200, 900),         # Kč per approved loan
}
SENSITIVITY = (("hledanost", "Hledanost"), ("ctr_top", "CTR na 1. stránce"), ("proklik", "Proklik na partnera"),
               ("schvaleni", "Schválení žádosti"), ("provize", "Provize"))


def tri(t):
    lo, hi, mode = t
    return random.triangular(lo, hi, mode)


def q_tri(u, t):
    """Quantile u of a triangular distribution (lo, hi, mode)."""
    a, b, c = t
    fc = (c - a) / (b - a)
    return a + math.sqrt(u * (b - a) * (c - a)) if u < fc else b - math.sqrt((1 - u) * (b - a) * (b - c))


def pct(xs, p):
    s = sorted(xs)
    k = (len(s) - 1) * p
    f, c = math.floor(k), math.ceil(k)
    return s[f] + (s[c] - s[f]) * (k - f)


def yearly(h, ctr, pk, sch, prov):
    return h * 12 * ctr * pk * sch * prov


def one_page(inputs):
    """One simulated year of one page: (Kč, reached page one). Same draw order as the talk's demo script."""
    top = random.random() < inputs["p_top10"]
    ctr = tri(inputs["ctr_top"]) if top else tri(inputs["ctr_out"])
    return yearly(tri(inputs["hledanost"]), ctr, tri(inputs["proklik"]), tri(inputs["schvaleni"]), tri(inputs["provize"])), top


def sensitivity(inputs):
    """Page one no / yes, then every other input at its 10th and 90th percentile while the page IS on page one."""
    med = {k: q_tri(.5, inputs[k]) for k in ("hledanost", "ctr_top", "ctr_out", "proklik", "schvaleni", "provize")}

    def ev(p, **over):
        m = {**med, **over}
        return m["hledanost"] * 12 * m["proklik"] * m["schvaleni"] * m["provize"] * (p * m["ctr_top"] + (1 - p) * m["ctr_out"])

    rows = [(name, ev(1, **{k: q_tri(.1, inputs[k])}), ev(1, **{k: q_tri(.9, inputs[k])})) for k, name in SENSITIVITY]
    return (ev(0), ev(1)), sorted(rows, key=lambda r: r[2] - r[1], reverse=True)


def proc(x, dec=0):
    return f"{x * 100:.{dec}f}".replace(".", ",") + " %"


def tis(x):
    return f"{x / 1000:,.1f}".replace(",", " ").replace(".", ",") + " tis. Kč"


def histogram_svg(vals, marks, width=760, height=260, top=200_000, step=10_000):
    bins = top // step + 1
    counts = [0] * bins
    for v in vals:
        counts[min(int(v // step), bins - 1)] += 1
    cmax = max(counts)
    bw = width / bins
    bars = "".join(f'<rect x="{i * bw + 1:.1f}" y="{height - 30 - (height - 50) * c / cmax:.1f}" width="{bw - 2:.1f}" '
                   f'height="{(height - 50) * c / cmax:.1f}" fill="#E5712C" opacity=".85"/>' for i, c in enumerate(counts))
    lines = "".join(f'<line x1="{width * min(x, top) / (top + step):.1f}" y1="14" x2="{width * min(x, top) / (top + step):.1f}" '
                    f'y2="{height - 30}" stroke="#202020" stroke-dasharray="4 4"/><text x="{width * min(x, top) / (top + step) + 4:.1f}" '
                    f'y="12" font-size="12">{html.escape(t)}</text>' for x, t in marks)
    ticks = "".join(f'<text x="{width * t / (top + step):.1f}" y="{height - 10}" font-size="11" text-anchor="middle">'
                    f'{t // 1000}</text>' for t in range(0, top + 1, 50_000))
    return (f'<svg viewBox="0 0 {width} {height}" width="100%" role="img" aria-label="Rozdělení ročního přínosu">'
            f'{bars}{lines}{ticks}<text x="{width}" y="{height - 10}" font-size="11" text-anchor="end">tis. Kč za rok</text></svg>')


def main():
    random.seed(SEED)
    rows = [one_page(INPUTS) for _ in range(N)]
    vals = [v for v, _ in rows]
    cost = HOURS * RATE
    guess = yearly(INPUTS["hledanost"][2], INPUTS["ctr_top"][2], INPUTS["proklik"][2], INPUTS["schvaleni"][2],
                   INPUTS["provize"][2])
    p10, p50, p90, mean = pct(vals, .1), pct(vals, .5), pct(vals, .9), sum(vals) / N
    below_cost = sum(v < cost for v in vals) / N
    above_guess = sum(v >= guess for v in vals) / N
    top_share = sum(t for _, t in rows) / N
    top_median = pct([v for v, t in rows if t], .5)
    (no_top, yes_top), sens = sensitivity(INPUTS)
    lose = {}
    for k in SCALE_PAGES:  # same random stream as the talk's demo script, so the shares match the slide
        totals = vals if k == 1 else [sum(one_page(INPUTS)[0] for _ in range(k)) for _ in range(N)]
        lose[k] = sum(t < k * cost for t in totals) / N

    print("Ilustrační čísla, cleverpujcky.cz, stránka „půjčka na auto“")
    print(f"Číslo z hlavy (vše nejčastější a stránka na 1. stránce): {tis(guess)}")
    print(f"Na 1. stránku se dostane v {round(top_share * 100)} ze 100 scénářů; když ano, typicky {tis(top_median)}")
    print(f"10 000 scénářů: P10 {tis(p10)}, P50 {tis(p50)}, P90 {tis(p90)}, průměr {tis(mean)}")
    print(f"Náklady {tis(cost)}: nevrátí se v {round(below_cost * 100)} ze 100, víc než z hlavy v {round(above_guess * 100)} ze 100")
    print(f"Mimo 1. stránku {tis(no_top)}, na 1. stránce {tis(yes_top)}. Když vyjde, ostatní předpoklady:")
    for name, lo, hi in sens:
        print(f"  {name}: {tis(lo)} až {tis(hi)}")
    print("Prodělá: " + ", ".join(f"{k} stránek v {proc(v, 1)}" for k, v in lose.items()) + " (předpoklad: stránky na sobě nezávisí)")

    n_txt = f"{N:,}".replace(",", " ")
    srows = "".join(f"<tr><td>{html.escape(n)}</td><td>{tis(lo)}</td><td>{tis(hi)}</td></tr>" for n, lo, hi in sens)
    OUT.write_text(f"""<!doctype html><html lang="cs"><meta charset="utf-8"><title>Půjčka na auto: simulace přínosu</title>
<style>body{{font-family:system-ui,sans-serif;max-width:820px;margin:32px auto;padding:0 16px;color:#1a1a1a}}
td,th{{padding:4px 10px;border-bottom:1px solid #eee;text-align:left}} .note{{color:#666;font-size:14px}}</style>
<h1>Půjčka na auto: kolik přinese za rok?</h1>
<p class="note">Ilustrační čísla vymyšlená pro přednášku. {n_txt} simulovaných scénářů, pevný seed {SEED}.</p>
<p>Z hlavy: <b>{tis(guess)}</b>. Počítá s tím, že se stránka dostane na 1. stránku Googlu. To se stane jen ve
{round(top_share * 100)} ze 100 scénářů.</p>
<p>Náklady {tis(cost)} se nevrátí v <b>{round(below_cost * 100)} ze 100</b> scénářů, víc než z hlavy vydělá v {round(above_guess * 100)} ze 100.
80 % scénářů: {tis(p10)} až {tis(p90)}, průměr {tis(mean)}.</p>
{histogram_svg(vals, [(guess, "z hlavy"), (cost, "náklady")])}
<h2>Co nejvíc hýbe výsledkem</h2>
<p>Mimo 1. stránku {tis(no_top)} ročně, na 1. stránce {tis(yes_top)}. Když stránka vyjde, ostatní předpoklady výsledek posunou jen takhle:</p>
<table><tr><th>Předpoklad</th><th>nízko</th><th>vysoko</th></tr>{srows}</table>
<h2>Jedna stránka, nebo plán?</h2>
<p>Jedna stránka prodělá v {proc(lose[1])} scénářů, deset témat z jednoho klastru v {proc(lose[10])}.
Pozor: počítá se, že stránky na sobě nezávisí. Na jednom webu závisí, skutečné riziko je vyšší.</p>
<p><b>Rozhodnutí:</b> jedna stránka je sázka, plán je investice. Neschvaluj jednu stránku, ale sérii témat.</p>
</html>""", encoding="utf-8")
    print(f"Výstup: {OUT}")


if __name__ == "__main__":
    main()
