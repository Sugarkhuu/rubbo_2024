"""Welfare loss by regime vs risk-premium shock scale, for three real-shock sets
(flexible-price gap, data share of imported consumption, rho_RP 0.9; results/regime_campaign via code/analysis_regime_campaign.py); estimated risk-premium points marked (data_estimation/est_rp.py)."""
import os
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(os.path.dirname(HERE), "results")
import sys; sys.path.insert(0, os.path.join(os.path.dirname(HERE), "code"))
from analysis_regime_campaign import load, loss
_c = load()
d = pd.DataFrame([dict(realset=rs, regime=reg, rp_scale=k, L=loss(_c, "base", reg, rho_rp=0.9, rp=k, realset=rs))
                  for rs in ["base", "half", "full"] for reg in ["float", "managed", "peg"]
                  for k in [0, 0.1, 0.25, 0.5, 0.75, 1, 1.25, 1.5, 1.75, 2, 2.5, 3]])
C = {"float": "#2563EB", "managed": "#16A34A", "peg": "#DC2626"}
lab = {"base": "baseline shocks (all 1%)", "half": "data-disciplined, TFP at half of LP-implied",
       "full": "data-disciplined, TFP at LP-implied"}
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
fig, ax = plt.subplots(1, 3, figsize=(7.6, 3.0), sharey=True)
for a, rs in zip(ax, ["base", "half", "full"]):
    for reg in ["float", "managed", "peg"]:
        g = d[(d.realset == rs) & (d.regime == reg)].sort_values("rp_scale")
        a.plot(g.rp_scale, g.L, marker="o", ms=3, color=C[reg], label=reg.capitalize())
    a.axvspan(1.37, 1.83, color="#9CA3AF", alpha=0.35, lw=0)     # FX-volatility-matched range
    a.axvline(0.1, color="#6B7280", ls=":", lw=1)                # sovereign-spread estimate
    a.set_yscale("log"); a.set_title(lab[rs], fontsize=8)
    a.set_xlabel(r"RP shock s.d. (x 1%)")
ax[0].set_ylabel(r"welfare loss ($\times10^{-4}$, log scale)")
ax[0].legend(frameon=False, fontsize=8, loc="upper left")
fig.text(0.5, -0.02, "dotted: sovereign-spread estimate (0.1); shaded: FX-volatility-matched range (1.4-1.8)",
         ha="center", fontsize=8)
fig.tight_layout(); fig.savefig(os.path.join(HERE, "rp_est_regimes.pdf"), bbox_inches="tight")
fig.savefig(os.path.join(HERE, "rp_est_regimes.png"), dpi=200, bbox_inches="tight")
