"""Welfare loss by regime vs risk-premium shock scale, for three real-shock sets
(results/shock_scen_grid.csv); estimated risk-premium points marked (data_estimation/est_rp.py)."""
import os
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(os.path.dirname(HERE), "results")
d = pd.read_csv(os.path.join(R, "shock_scen_grid.csv")); d["L"] = d.total * 1e4
C = {"float": "#2563EB", "managed": "#16A34A", "peg": "#DC2626"}
lab = {"base": "baseline shocks (all 1%)", "half": "data-disciplined, TFP at half of LP-implied",
       "full": "data-disciplined, TFP at LP-implied"}
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
fig, ax = plt.subplots(1, 3, figsize=(7.6, 3.0), sharey=True)
for a, rs in zip(ax, ["base", "half", "full"]):
    for reg in ["float", "managed", "peg"]:
        g = d[(d.realset == rs) & (d.regime == reg)].sort_values("rp_scale")
        a.plot(g.rp_scale, g.L, marker="o", ms=3, color=C[reg], label=reg.capitalize())
    a.axvspan(1.1, 1.45, color="#9CA3AF", alpha=0.35, lw=0)     # FX-volatility-matched range
    a.axvline(0.1, color="#6B7280", ls=":", lw=1)                # sovereign-spread estimate
    a.set_yscale("log"); a.set_title(lab[rs], fontsize=8)
    a.set_xlabel(r"RP shock s.d. (x 1%)")
ax[0].set_ylabel(r"welfare loss ($\times10^{-4}$, log scale)")
ax[0].legend(frameon=False, fontsize=8, loc="upper left")
fig.text(0.5, -0.02, "dotted: sovereign-spread estimate (0.1); shaded: FX-volatility-matched range (1.1-1.4)",
         ha="center", fontsize=8)
fig.tight_layout(); fig.savefig(os.path.join(HERE, "rp_est_regimes.pdf"), bbox_inches="tight")
fig.savefig(os.path.join(HERE, "rp_est_regimes.png"), dpi=200, bbox_inches="tight")
