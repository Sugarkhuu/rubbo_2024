"""Flexible-price output-gap check (literature check 2026-11-19: Itskhoki-Mukhin, QWXZ).

The model's y_gap = sum_i lambda_i [log Y_i/Ybar_i - log A_i] measures output against TFP only
(Rubbo's closed-economy natural output). In the open economy the welfare-relevant gap is y - y_flex,
where y_flex is output under flexible prices facing the same shocks. With order=1 and independent
shocks, Var(y - y_flex) = sum_shock sum_h (irf_sticky_h - irf_flex_h)^2 (Dynare IRFs are 1-s.d.).

Inputs: results/flex_gap/{regime}_{0|1}.mat from code/flex_gap_point.m (drive_flex_gap.sh).
Outputs: results/flex_gap_welfare.csv, results/flex_gap_by_shock.csv. Prints a summary.
Run: C:\\Users\\sugarkhuu\\anaconda3\\python.exe code/analysis_flex_gap.py
"""
import os
import numpy as np
import pandas as pd
from scipy.io import loadmat

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "results", "flex_gap")
SHOCKS = ["eps_a1", "eps_a2", "eps_a3", "eps_pF", "eps_D", "eps_pX", "eps_rp"]
GROUP = {"eps_a1": "TFP", "eps_a2": "TFP", "eps_a3": "TFP", "eps_pF": "Import price",
         "eps_D": "Foreign demand", "eps_pX": "Export price", "eps_rp": "Risk premium"}
GAMMA, VARPHI, EPS = 1.0, 2.0, 8.0


def load(regime, flex):
    m = loadmat(os.path.join(D, f"{regime}_{flex}.mat"), squeeze_me=True, struct_as_record=False)
    irfs = m["irfs"]
    out = {}
    for f in irfs._fieldnames:
        out[f] = np.asarray(getattr(irfs, f), dtype=float)
    pnames = [str(p).strip() for p in np.atleast_1d(m["param_names"])]
    params = dict(zip(pnames, np.atleast_1d(m["params"]).astype(float)))
    return out, params


def irf(d, var, shock):
    return d.get(f"{var}_{shock}", np.zeros(1500))


def main():
    rows, byshock = [], []
    flexd = {}
    for reg in ["float", "managed", "peg"]:
        p1 = os.path.join(D, f"{reg}_1.mat")
        if os.path.exists(p1):
            flexd[reg], _ = load(reg, 1)
    # natural allocation should not depend on the regime under flexible prices: report the spread
    ref = flexd.get("float")
    for reg in ["float", "managed", "peg"]:
        if not os.path.exists(os.path.join(D, f"{reg}_0.mat")):
            continue
        st, prm = load(reg, 0)
        lam = np.array([prm[f"LAMBDA_D{i}"] for i in (1, 2, 3)])
        dhat = np.array([prm[f"DHAT{i}"] for i in (1, 2, 3)])
        kappa = lam * EPS * (1 - dhat) / dhat
        fx = flexd.get(reg, ref)
        v_old = v_new = v_pi = 0.0
        for s in SHOCKS:
            a = irf(st, "y_gap", s)
            b = irf(fx, "y_gap", s)
            n = min(len(a), len(b))
            vo = np.sum(a ** 2)
            vn = np.sum((a[:n] - b[:n]) ** 2)
            vp = sum(kappa[i] * np.sum(irf(st, f"PI{i+1}", s) ** 2) for i in range(3))
            v_old += vo; v_new += vn; v_pi += vp
            byshock.append({"regime": reg, "shock": s, "group": GROUP[s],
                            "W_gap_old": 0.5 * (GAMMA + VARPHI) * vo * 1e4,
                            "W_gap_new": 0.5 * (GAMMA + VARPHI) * vn * 1e4,
                            "W_within": 0.5 * vp * 1e4})
        rows.append({"regime": reg,
                     "W_gap_old": 0.5 * (GAMMA + VARPHI) * v_old * 1e4,
                     "W_gap_new": 0.5 * (GAMMA + VARPHI) * v_new * 1e4,
                     "W_within": 0.5 * v_pi * 1e4})
    w = pd.DataFrame(rows).set_index("regime")
    w["total_old"] = w.W_gap_old + w.W_within
    w["total_new"] = w.W_gap_new + w.W_within
    w["rel_old"] = w.total_old / w.total_old.min()
    w["rel_new"] = w.total_new / w.total_new.min()
    w.round(3).to_csv(os.path.join(ROOT, "results", "flex_gap_welfare.csv"))
    b = pd.DataFrame(byshock)
    b.round(4).to_csv(os.path.join(ROOT, "results", "flex_gap_by_shock.csv"), index=False)
    print("=== Welfare (x1e-4): output gap vs TFP-only natural output (old) and vs flexible-price output (new) ===")
    print(w.round(2).to_string())
    print("\n=== By shock group ===")
    print(b.groupby(["regime", "group"])[["W_gap_old", "W_gap_new", "W_within"]].sum().round(2).to_string())
    # regime-invariance of the flexible-price allocation
    if len(flexd) > 1:
        print("\n=== Flex-price y_gap variance by regime (should be ~equal) ===")
        for reg, d in flexd.items():
            print(reg, round(sum(np.sum(irf(d, 'y_gap', s) ** 2) for s in SHOCKS) * 1e4, 4))


if __name__ == "__main__":
    main()
