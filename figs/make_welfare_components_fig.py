"""Headline welfare loss by regime split into output gap / within-sector / cross-sector
(results/shock_welfare_decomp.csv, 'all' rows). Units 1e-4."""
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(os.path.dirname(HERE), "results")
d = pd.read_csv(os.path.join(R, "shock_welfare_decomp.csv"))
a = d[d.shock == "all"].set_index("regime").drop(columns="shock") * 1e4
regs = [("managed", "Managed"), ("float", "Float"), ("peg", "Peg")]
comp = [("w_output", "Output gap", "#DC2626"), ("w_within", "Within-sector", "#2563EB"), ("w_cross", "Cross-sector", "#16A34A")]
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
fig, ax = plt.subplots(figsize=(6.4, 2.6))
left = np.zeros(3)
for col, lab, c in comp:
    v = np.array([a.loc[r, col] for r, _ in regs])
    ax.barh(range(3), v, left=left, color=c, label=lab, height=0.6)
    for i, (x, w) in enumerate(zip(left, v)):
        if w > 6:
            ax.text(x + w / 2, i, f"{w:.1f}", ha="center", va="center", color="white", fontsize=8)
    left += v
for i, (r, _) in enumerate(regs):
    ax.text(left[i] + 1.5, i, f"{left[i]:.1f}", va="center", fontsize=9, fontweight="bold")
ax.set_yticks(range(3))
ax.set_yticklabels([n for _, n in regs])
ax.set_xlabel(r"welfare loss ($\times10^{-4}$)")
ax.set_xlim(0, 122)
ax.legend(frameon=False, fontsize=8, loc="lower right")
fig.tight_layout()
fig.savefig(os.path.join(HERE, "welfare_components.pdf"), bbox_inches="tight")
fig.savefig(os.path.join(HERE, "welfare_components.png"), dpi=200, bbox_inches="tight")
