"""Section-7 results re-evaluated with the flexible-price output gap.

Input: results/flexgap_rule_grid.csv (code/flexgap_rule_point.m via code/drive_flexgap_rule.sh).
For each (rho, rp_scale) and each gap definition (old = TFP-based, new = flexible-price):
  - value of the FX term at the near-optimal slice phi_pi=20, phi_y=1:
        100 * (L(phi_s=0) - min_phi_s L) / L(phi_s=0), and the minimizing phi_s
  - same at phi_pi=5, phi_y=1 (weak inflation response)
  - best rule over the whole grid, and Managed-vs-Float gap at optimized rules
Output: results/flexgap_rule_summary.csv
Run: C:\\Users\\sugarkhuu\\anaconda3\\python.exe code/analysis_flexgap_rule.py
"""
import os
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = pd.read_csv(os.path.join(ROOT, "results", "flexgap_rule_grid.csv"))
d = d[d.status == 0].copy()
for c in ["total_old", "total_new", "w_gap_old", "w_gap_new", "w_pi"]:
    d[c] = d[c] * 1e4

rows = []
for (rho, rp), g in d.groupby(["rho", "rp_scale"]):
    r = {"rho": rho, "rp_scale": rp}
    for tag in ["old", "new"]:
        col = f"total_{tag}"
        for pp in [20, 5]:
            s = g[(g.phi_pi.round(2) == pp) & (g.phi_y.round(2) == 1.0)].sort_values("phi_s")
            if len(s) == 0:
                continue
            l0 = s.loc[s.phi_s == 0, col].iloc[0]
            best = s.loc[s[col].idxmin()]
            r[f"value_pi{pp}_{tag}"] = 100 * (l0 - best[col]) / l0
            r[f"phis_pi{pp}_{tag}"] = best.phi_s
        bm = g.loc[g[col].idxmin()]
        bf = g[g.phi_s == 0]
        bf = bf.loc[bf[col].idxmin()]
        r[f"best_managed_{tag}"] = bm[col]
        r[f"best_rule_{tag}"] = f"({bm.phi_pi:g},{bm.phi_y:g},{bm.phi_s:g})"
        r[f"best_float_{tag}"] = bf[col]
        r[f"float_over_managed_{tag}_pct"] = 100 * (1 - bm[col] / bf[col])   # % loss reduction, as value_pi*
        base = g[(g.phi_pi.round(2) == 1.5) & (g.phi_y.round(2) == 0.5)]
        r[f"baseline_managed_{tag}"] = base.loc[base.phi_s.round(2) == 0.3, col].iloc[0]
        r[f"baseline_float_{tag}"] = base.loc[base.phi_s == 0, col].iloc[0]
    rows.append(r)

out = pd.DataFrame(rows)
out.round(3).to_csv(os.path.join(ROOT, "results", "flexgap_rule_summary.csv"), index=False)
pd.set_option("display.width", 250)
show = ["rho", "rp_scale", "value_pi20_old", "phis_pi20_old", "value_pi20_new", "phis_pi20_new",
        "value_pi5_old", "value_pi5_new"]
print(out[[c for c in show if c in out]].round(2).to_string(index=False))
show2 = ["rho", "rp_scale", "best_rule_old", "best_managed_old", "float_over_managed_old_pct",
         "best_rule_new", "best_managed_new", "float_over_managed_new_pct",
         "baseline_float_new", "baseline_managed_new"]
print()
print(out[[c for c in show2 if c in out]].round(2).to_string(index=False))
