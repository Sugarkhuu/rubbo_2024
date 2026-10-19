"""Welfare loss by shock and by component (output gap / within-sector / cross-sector), per regime
(results/shock_welfare_decomp.csv; code/shock_welfare_decomp.m). Stacked bars, units 1e-4."""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(os.path.dirname(HERE), "results")
d = pd.read_csv(os.path.join(R, "shock_welfare_decomp.csv"))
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
