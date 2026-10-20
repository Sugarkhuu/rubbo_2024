"""Value of the exchange-rate term at data-based shock sizes (results/opt_rule_data.csv).
Value = 100*(L(phi_s=0) - min_phi_s L)/L(phi_s=0) on the plain rule (phi_pi, phi_y) = (20, 1) or (5, 1).
Writes results/opt_rule_data_summary.csv and prints a wide table."""
import os
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(os.path.dirname(HERE), "results")
d = pd.read_csv(os.path.join(R, "opt_rule_data.csv"))
d = d[d.status == 0]
rows = []
for (scen, rule), g in d.groupby(["scen", d.phi_pi.astype(int).astype(str) + "_" + d.phi_y.astype(int).astype(str)]):
    g = g.sort_values("phi_s")
    L0 = g.loc[g.phi_s == 0, "total"].iloc[0]
    i = g.total.idxmin()
    Lb = g.loc[i, "total"]
    near = g[g.total <= Lb * 1.01]
    r0 = g.iloc[0]
    rows.append(dict(scen=scen, rule=rule, rho=r0.rho, realset=r0.realset, rp_scale=r0.rp_scale,
                     L0=L0 * 1e4, Lbest=Lb * 1e4, phi_s_star=g.loc[i, "phi_s"],
                     value_pct=100 * (L0 - Lb) / L0, plateau_lo=near.phi_s.min(), plateau_hi=near.phi_s.max()))
s = pd.DataFrame(rows)
s.to_csv(os.path.join(R, "opt_rule_data_summary.csv"), index=False)
pd.set_option("display.width", 200)
if __name__ == "__main__":
    a = s[(s.rule == "20_1") & s.scen.str.startswith("net_")]
    print(a.pivot_table(index=["realset", "rp_scale"], columns="rho", values="value_pct").round(1))
    print(a.pivot_table(index=["realset", "rp_scale"], columns="rho", values="phi_s_star").round(2))
    print(s[s.scen.str.startswith("abl_")][["scen", "rule", "rho", "value_pct", "phi_s_star", "Lbest"]].round(2))
