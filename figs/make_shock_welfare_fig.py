"""Welfare loss by shock and by component (output gap on the flexible-price gap / within-sector / cross-sector), per
regime, baseline rule, data share of imported consumption: results/regime_campaign (code/regime_point.m,
code/cross_sector_point.m). Stacked bars, units 1e-4."""
import os
import sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(os.path.dirname(HERE), "results")
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "code"))
from analysis_regime_campaign import load, loss  # noqa: E402
from cross_sector_welfare import ALPHA, OH, OF, BH, BF_TOT, ETA, phi_C_quadratic, phi_s_quadratic  # noqa: E402
_c = load(); _x = pd.read_csv(os.path.join(R, "regime_campaign", "cross_sector_cov.csv"))
_lam = BH @ np.linalg.inv(np.eye(3) - OH)
rows = []
for reg, ps in [("float", 0.0), ("managed", 0.3), ("peg", 0.0)]:
    g = loss(_c, "base", reg, part="gap", by_shock=True); w = loss(_c, "base", reg, part="within", by_shock=True)
    xx = _x[(_x.regime == ("peg" if reg == "peg" else "managed")) & ((_x.phi_s - ps).abs() < 1e-6)].set_index("shock")
    for s in g:
        r = xx.loc[s]; cov = np.array([[r.c11, r.c12, r.c13], [r.c12, r.c22, r.c23], [r.c13, r.c23, r.c33]])
        cr = 0.5 * (phi_C_quadratic(cov, (1 - BF_TOT) * BH, BF_TOT, ETA) + sum(_lam[i] * phi_s_quadratic(cov, np.array([ALPHA[i], *OH[i], OF[i]])) for i in range(3)))
        rows.append(dict(regime=reg, shock=s, w_output=g[s] / 1e4, w_within=w[s] / 1e4, w_cross=cr))
d = pd.DataFrame(rows); d["total"] = d.w_output + d.w_within + d.w_cross
d = pd.concat([d, d.groupby("regime", as_index=False)[["w_output", "w_within", "w_cross", "total"]].sum().assign(shock="all")])
shocks = ["eps_a1", "eps_a2", "eps_a3", "eps_pF", "eps_D", "eps_pX", "eps_rp"]
lab = ["TFP-R", "TFP-M", "TFP-S", "Imp.\nprice", "For.\ndem.", "Exp.\nprice", "Risk\nprem."]
comp = [("w_output", "Output gap", "#DC2626"), ("w_within", "Within-sector", "#2563EB"), ("w_cross", "Cross-sector", "#16A34A")]
regs = [("float", "Float"), ("managed", "Managed"), ("peg", "Peg")]
plt.rcParams.update({"font.size": 8, "axes.spines.top": False, "axes.spines.right": False})
fig, ax = plt.subplots(1, 3, figsize=(7.8, 3.0))
for a, (reg, nm) in zip(ax, regs):
    g = d[d.regime == reg].set_index("shock")
    bottom = np.zeros(len(shocks))
    for col, cl, c in comp:
        v = np.array([g.loc[s, col] for s in shocks]) * 1e4
        a.bar(range(len(shocks)), v, bottom=bottom, color=c, label=cl, width=0.75)
        bottom += v
    a.set_xticks(range(len(shocks)))
    a.set_xticklabels(lab, fontsize=6)
    a.set_title(f"{nm}: total {g.loc['all', 'total'] * 1e4:.1f}", fontsize=8)
ax[0].set_ylabel(r"welfare loss ($\times10^{-4}$)")
fig.legend(*ax[0].get_legend_handles_labels(), frameon=False, fontsize=7, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.07))
fig.tight_layout()
fig.savefig(os.path.join(HERE, "shock_welfare_decomp.pdf"), bbox_inches="tight")
fig.savefig(os.path.join(HERE, "shock_welfare_decomp.png"), dpi=200, bbox_inches="tight")
