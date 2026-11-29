#!/usr/bin/env python3
"""Example 3: where to put the next 40 hours? Two options compared after one and after two years.

Option 1: a better loan calculator (15 h) + the "půjčka na auto" page from example 1 (25 h).
Option 2: a series of financial-literacy articles (40 h), slow to start but earning the most once it runs.
All numbers are ILLUSTRATIVE (made up for the talk, website cleverpujcky.cz). Standard library only, fixed seeds,
the car page reuses the exact scenarios of example 1, so the numbers match the talk's slides 28 to 30.

Run:  python3 porovnani.py
Writes vysledek.html next to this script.
"""
import html
import math
import random
from itertools import accumulate
from pathlib import Path

SEED = 2026
N = 10_000
MONTHS = 24
HORIZONS = (12, 24)  # compare the options after one and after two years
RATE = 800  # Kč per hour of own work
CAPACITY = 40  # hours available
OUT = Path(__file__).resolve().parent / "vysledek.html"

AUTO = {  # same inputs as example 1
    "hledanost": (4000, 10000, 7000), "p_top10": 0.4, "ctr_top": (0.04, 0.12, 0.08), "ctr_out": (0.0, 0.006, 0.003),
    "proklik": (0.15, 0.29, 0.22), "schvaleni": (0.04, 0.08, 0.06), "provize": (600, 1200, 900),
    "hodiny": 25, "nabeh": (2, 8, 4),  # months until full effect (lowest, highest, most likely)
}
PROJECTS = {  # chances from our own history of similar work
    "kalkulacka": {"hodiny": 15, "p": 0.75, "mesicne": (1500, 4000, 2500), "start": 2},  # 3 of 4 similar changes, from month 2
    "serie": {"hodiny": 40, "p": 0.80, "mesicne": (7000, 17000, 12000),                 # 4 of 5 similar series
              "start": (5, 9, 7), "nabeh": 6},  # starts earning after 5-9 months, full after another 6
}
OPTIONS = {"kombinace": "Kalkulačka + auto", "serie": "Série článků"}
COLORS = {"kombinace": "#5E8C2A", "serie": "#E5712C"}


def tri(t):
    lo, hi, mode = t
    return random.triangular(lo, hi, mode)


def car_yearly(n, seed):
    """Yearly benefit of the car page, identical draws to example 1."""
    random.seed(seed)
    vals = []
    for _ in range(n):
        top = random.random() < AUTO["p_top10"]
        ctr = tri(AUTO["ctr_top"]) if top else tri(AUTO["ctr_out"])
        vals.append(tri(AUTO["hledanost"]) * 12 * ctr * tri(AUTO["proklik"]) * tri(AUTO["schvaleni"]) * tri(AUTO["provize"]))
    return vals


def monthly_runs(car_vals, seed):
    """Monthly revenue of both options in every scenario (same draw order as the talk's demo script)."""
    random.seed(seed)
    k, s = PROJECTS["kalkulacka"], PROJECTS["serie"]
    runs = {"kombinace": [], "serie": []}
    for i in range(N):
        full, ramp = car_vals[i] / 12, tri(AUTO["nabeh"])
        auto = [full * min(1, m / ramp) for m in range(1, MONTHS + 1)]
        k_ok, k_month = random.random() < k["p"], tri(k["mesicne"])
        kalk = [k_month if k_ok and m >= k["start"] else 0 for m in range(1, MONTHS + 1)]
        s_ok, s_month, s_start = random.random() < s["p"], tri(s["mesicne"]), tri(s["start"])
        runs["kombinace"].append([a + b for a, b in zip(auto, kalk)])
        runs["serie"].append([s_month * min(1, max(0, m - s_start) / s["nabeh"]) if s_ok else 0 for m in range(1, MONTHS + 1)])
    return runs


def summarize(runs, cost):
    """Profit after costs month by month; share paying back within a year; average profit at each horizon."""
    profit = [[c - cost for c in accumulate(run)] for run in runs]
    payback = [next((m for m, p in enumerate(run, 1) if p >= 0), None) for run in profit]
    ok = sorted(p for p in payback if p is not None and p <= 12)
    return {"profit": profit, "naklady": cost, "vrati_do_roka": len(ok) / N,
            "navratnost_kdyz_vrati": ok[len(ok) // 2] if ok else None,
            "prumer_po_mesicich": [sum(run[m] for run in profit) / N for m in range(MONTHS)],
            **{f"zisk_{h}m": sum(run[h - 1] for run in profit) / N for h in HORIZONS}}


def kc(x):
    return f"{round(x, -2) + 0.0:,.0f}".replace(",", " ") + " Kč"  # + 0.0 turns -0.0 into 0.0


def proc(x):
    return f"{x * 100:.0f} %"


def lines_svg(res, width=760, height=300):
    """Average profit after costs, month 0 to 24, one line per option."""
    allv = [v for r in res.values() for v in r["prumer_po_mesicich"]] + [-r["naklady"] for r in res.values()]
    ymin, ymax = 20_000 * math.floor(min(allv) / 20_000), 20_000 * math.ceil(max(allv) / 20_000)
    xs = lambda m: 50 + (width - 60) * m / MONTHS  # noqa: E731
    ys = lambda v: 20 + (height - 50) * (ymax - v) / (ymax - ymin)  # noqa: E731
    out = [f'<line x1="50" y1="{ys(0):.1f}" x2="{width - 10}" y2="{ys(0):.1f}" stroke="#202020"/>']
    for m, lab in ((12, "rok"), (24, "dva roky")):
        out.append(f'<line x1="{xs(m):.1f}" y1="20" x2="{xs(m):.1f}" y2="{height - 30}" stroke="#999" stroke-dasharray="4 4"/>'
                   f'<text x="{xs(m) - 4:.1f}" y="{height - 36}" font-size="11" text-anchor="end">{lab}</text>')
    for v in range(ymin, ymax + 1, 20_000):
        out.append(f'<text x="44" y="{ys(v) + 4:.1f}" font-size="11" text-anchor="end">{v // 1000}</text>')
    for m in (0, 6, 12, 18, 24):
        out.append(f'<text x="{xs(m):.1f}" y="{height - 10}" font-size="11" text-anchor="middle">{m}</text>')
    for name, r in res.items():
        pts = [(0, -r["naklady"])] + [(m + 1, v) for m, v in enumerate(r["prumer_po_mesicich"])]
        out.append(f'<polyline points="{" ".join(f"{xs(m):.1f},{ys(v):.1f}" for m, v in pts)}" fill="none" '
                   f'stroke="{COLORS[name]}" stroke-width="3"/>'
                   f'<text x="{xs(MONTHS) + 2:.1f}" y="{ys(pts[-1][1]) - 6:.1f}" font-size="12" text-anchor="end" '
                   f'fill="{COLORS[name]}">{html.escape(OPTIONS[name])}</text>')
    return (f'<svg viewBox="0 0 {width} {height}" width="100%" role="img" aria-label="Průměrný zisk po odečtení nákladů v čase">'
            f'{"".join(out)}</svg>')


def main():
    runs = monthly_runs(car_yearly(N, SEED), SEED + 6)
    costs = {"kombinace": (AUTO["hodiny"] + PROJECTS["kalkulacka"]["hodiny"]) * RATE, "serie": PROJECTS["serie"]["hodiny"] * RATE}
    res = {name: summarize(r, costs[name]) for name, r in runs.items()}
    lead = {h: sum(b[h - 1] > a[h - 1] for a, b in zip(res["kombinace"]["profit"], res["serie"]["profit"])) / N for h in HORIZONS}

    print(f"Ilustrační čísla, cleverpujcky.cz, {CAPACITY} hodin práce")
    for name, r in res.items():
        when = f"nejspíš za {r['navratnost_kdyz_vrati']} měsíců" if r["navratnost_kdyz_vrati"] else ""
        print(f"{OPTIONS[name]}: náklady {kc(r['naklady'])}, do roka se vrátí v {proc(r['vrati_do_roka'])} scénářů {when}; "
              f"průměrný zisk po roce {kc(r['zisk_12m'])}, po dvou letech {kc(r['zisk_24m'])}")
    print(f"Série vede po roce v {proc(lead[12])} scénářů, po dvou letech v {proc(lead[24])}.")
    print("Rozhodnutí: záleží, kdy to potřebuješ zpátky. Do roka kalkulačka + auto, na dva roky série článků.")

    rows = "".join(
        f"<tr><td style='color:{COLORS[n]}'><b>{html.escape(OPTIONS[n])}</b></td><td>{proc(r['vrati_do_roka'])}</td>"
        f"<td>{kc(r['zisk_12m'])}</td><td>{kc(r['zisk_24m'])}</td></tr>" for n, r in res.items())
    OUT.write_text(f"""<!doctype html><html lang="cs"><meta charset="utf-8"><title>40 hodin: rok, nebo dva roky?</title>
<style>body{{font-family:system-ui,sans-serif;max-width:820px;margin:32px auto;padding:0 16px;color:#1a1a1a}}
td,th{{padding:4px 10px;border-bottom:1px solid #eee;text-align:left}} .note{{color:#666;font-size:14px}}</style>
<h1>Kam dát {CAPACITY} hodin: kalkulačka + auto, nebo série článků?</h1>
<p class="note">Ilustrační čísla vymyšlená pro přednášku. Čára je průměrný zisk po odečtení nákladů ze 10 000 scénářů,
osa v tisících Kč, měsíce 0 až 24.</p>
{lines_svg(res)}
<table><tr><th>Možnost</th><th>Vrátí se do roka</th><th>Průměrný zisk po roce</th><th>Po dvou letech</th></tr>{rows}</table>
<p>Do roka vede kalkulačka + auto, za dva roky se pořadí otočí. Série vede po roce v {proc(lead[12])} scénářů,
po dvou letech v {proc(lead[24])}.</p>
<p><b>Rozhodnutí:</b> záleží, kdy to potřebuješ zpátky. Do roka kalkulačka + auto, na dva roky série článků.
Simulace nepočítá s tím, že série posílí ostatní stránky, ani s kanibalizací. To řeší krok 3, příkaz /proverit.</p>
</html>""", encoding="utf-8")
    print(f"Výstup: {OUT}")


if __name__ == "__main__":
    main()
