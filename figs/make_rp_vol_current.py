"""Risk-premium volatility sweep on the paper's CURRENT model (aggregate export block).

Replaces figs/risk_premium_volatility.pdf (built on the sector-specific-export
variant, code/analysis_risk_premium_chile.py) for the deck, so the slide matches
the paper's headline table (1x: Float 25.47, Managed 10.17, Peg 102.05).
Source: results/rp_est_grid.csv (code/drive_rp_est.sh), baseline rule,
baseline real shocks, risk-premium persistence 0.80, scale 0..3.

Run: C:\\Users\\sugarkhuu\\anaconda3\\python.exe figs/make_rp_vol_current.py
"""
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = pd.read_csv(os.path.join(ROOT, "results", "rp_est_grid.csv"))
d = d[(d.rho_rp.round(2) == 0.80) & (d.rp_scale <= 3.0) & (d.status == 0)].copy()
d["total"] = d["total"] * 1e4

REGIMES = ["float", "managed", "peg"]
LABELS = {"float": "Float", "managed": "Managed", "peg": "Peg"}
COLORS = {"float": "#16a34a", "managed": "#6b7280", "peg": "#dc2626"}

piv = d.pivot(index="rp_scale", columns="regime", values="total")
piv["peg/float"] = piv["peg"] / piv["float"]
print(piv.round(2).to_string())

SURFACE = "#fcfcfb"
fig, ax = plt.subplots(figsize=(6.8, 4.6), dpi=200)
fig.patch.set_facecolor(SURFACE)
ax.set_facecolor(SURFACE)
for r in REGIMES:
    s = d[d.regime == r].sort_values("rp_scale")
    ax.plot(s["rp_scale"], s["total"], color=COLORS[r], marker="o", markersize=4,
            linewidth=2.2, label=LABELS[r])
ax.set_yscale("log")
ax.axvline(1.0, color="#c3c2b7", linestyle="--", linewidth=1)
ax.text(1.04, 500, "baseline (s.d. = 1%)", fontsize=8.5, color="#52514e")
for x in (0.0, 0.5, 1.0, 3.0):
    ratio = piv.loc[x, "peg/float"]
    ax.annotate(f"{ratio:.1f}\u00d7", (x, piv.loc[x, "peg"]), textcoords="offset points",
                xytext=(0, 7), ha="center", fontsize=8, color=COLORS["peg"])
ax.set_xlabel(r"risk-premium shock s.d. (multiple of 1%)", fontsize=10, color="#0b0b0b")
ax.set_ylabel(r"welfare loss ($\times10^{-4}$, log scale)", fontsize=10.5, color="#52514e")
ax.legend(loc="upper left", frameon=False, fontsize=9.5, title="labels: Peg / Float",
          title_fontsize=8)
for sp in ("top", "right"):
    ax.spines[sp].set_visible(False)
for sp in ("left", "bottom"):
    ax.spines[sp].set_color("#c3c2b7")
ax.tick_params(colors="#898781", labelsize=9)
ax.yaxis.grid(True, which="both", color="#e1e0d9", linewidth=0.6, zorder=0)
ax.set_axisbelow(True)
fig.tight_layout()
for ext in ("pdf", "png"):
    fig.savefig(os.path.join(ROOT, "figs", f"risk_premium_volatility_current.{ext}"),
                facecolor=fig.get_facecolor(), bbox_inches="tight")
print("saved figs/risk_premium_volatility_current.{pdf,png}")
