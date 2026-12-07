"""Impulse responses to each shock (1 s.d. = 1%), baseline rule, float and peg as lines; one 2x3 grid per shock:
nominal exchange rate, policy rate, CPI inflation, Services and Manufacturing inflation, flexible-price output gap.
Legend reports each regime's FULL welfare loss from that shock (output gap + within-sector from results/flex_gap_by_shock.csv
+ cross-sector term from results/regime_campaign/cross_sector_cov.csv, as code/cross_sector_by_shock.py; x1e-4).
Inputs: results/flex_gap/{regime}_{0|1}.mat from code/flex_gap_point.m. Writes figs/irf_<shock>.pdf/.png."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import scipy.io as sio
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H = 20
REG = ["float", "peg"]   # managed float (phi_s>0) is discussed in Results II, not in the IRFs
LAB = {"float": "Float", "managed": "Managed float", "peg": "Peg"}
COL = {"float": "#1f5aa0", "managed": "#000000", "peg": "#b2182b"}   # float = slide accent blue
LS = {"float": "-", "managed": "--", "peg": "-"}
SHOCKS = {"eps_a3": "Services productivity", "eps_a2": "Manufacturing productivity", "eps_a1": "Resource productivity",
          "eps_pF": "Import price (foreign currency)", "eps_D": "Export demand (shifter 2, persistence 0.80)", "eps_pX": "Export demand (shifter 1, persistence 0.85)",
          "eps_rp": "Risk premium"}
PANELS = [("S", "Exchange rate (%, + = depreciation)", 1),
          ("I", "Policy rate (pp, annualized)", 4),
          ("PIC", "CPI inflation (pp, ann.)", 4),
          ("PI3", "Services inflation (pp, ann.)", 4),
          ("PI2", "Manufacturing inflation (pp, ann.)", 4),
          ("x", "Output gap $y-y^{flex}$ (%)", 1)]


def load(regime, flex):
    d = sio.loadmat(os.path.join(ROOT, "results", "flex_gap", f"{regime}_{flex}.mat"), squeeze_me=True, struct_as_record=False)
    return d["irfs"]


def get(ir, var, shk):
    f = f"{var}_{shk}"
    return 100 * getattr(ir, f)[:H] if f in ir._fieldnames else [0.0] * H


sticky = {r: load(r, 0) for r in REG}
flex = load("float", 1)
b = pd.read_csv(os.path.join(ROOT, "results", "flex_gap_by_shock.csv"))
sys.path.insert(0, os.path.join(ROOT, "code"))
from cross_sector_welfare import ALPHA, OH, OF, BH, BF_TOT, ETA, phi_C_quadratic, phi_s_quadratic  # noqa: E402
_c = pd.read_csv(os.path.join(ROOT, "results", "regime_campaign", "cross_sector_cov.csv"))
_lam = BH @ np.linalg.inv(np.eye(3) - OH)


def xsec(regime, shk):
    e = _c[(_c.regime == ("peg" if regime == "peg" else "managed")) & (_c.phi_s.abs() < 1e-6) & (_c.shock == shk)]
    r = e.iloc[-1]
    cov = np.array([[r.c11, r.c12, r.c13], [r.c12, r.c22, r.c23], [r.c13, r.c23, r.c33]])
    x = phi_C_quadratic(cov, (1 - BF_TOT) * BH, BF_TOT, ETA) + sum(
        _lam[i] * phi_s_quadratic(cov, np.array([ALPHA[i], *OH[i], OF[i]])) for i in range(3))
    return 0.5e4 * x


plt.rcParams.update({"font.size": 8.5})
for shk, name in SHOCKS.items():
    fig, ax = plt.subplots(2, 3, figsize=(7.2, 3.9), dpi=200)
    for a, (var, title, sc) in zip(ax.flat, PANELS):
        a.axhline(0, color="#bbbbbb", lw=0.8)
        for r in REG:
            if var == "x":
                y = [s - f for s, f in zip(get(sticky[r], "y_gap", shk), get(flex, "y_gap", shk))]
            else:
                y = [sc * v for v in get(sticky[r], var, shk)]
            row = b[(b.regime == r) & (b.shock == shk)].iloc[0]
            a.plot(range(H), y, color=COL[r], ls=LS[r], lw=1.7, label=f"{LAB[r]} (loss {row.W_gap_new + row.W_within + xsec(r, shk):.1f})")
        a.set_title(title, fontsize=8.5)
        a.spines["top"].set_visible(False); a.spines["right"].set_visible(False)
        a.set_xticks(range(0, H, 4)); a.tick_params(labelsize=7.5)
    for a in ax[1]: a.set_xlabel("quarters", fontsize=8)
    h, l = ax[0, 0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=2, frameon=False, fontsize=9, bbox_to_anchor=(0.5, 1.04))
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    for ext in ("pdf", "png"):
        fig.savefig(os.path.join(ROOT, "figs", f"irf_{shk}.{ext}"), bbox_inches="tight")
    plt.close(fig)
print("saved figs/irf_*.pdf")
