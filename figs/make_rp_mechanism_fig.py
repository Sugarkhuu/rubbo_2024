"""Impulse responses to a 1% risk-premium (UIP) shock, 3-sector Chile baseline rule.

Uses the IRFs saved by code/flex_gap_point.m (results/flex_gap/<regime>_<flex>.mat):
sticky model (flex=0) and its near-flexible twin (flex=1). With TFP unchanged after this shock,
y_gap (closed-economy gap) equals output's deviation, so the flexible-price gap is
x = y_gap(sticky) - y_gap(flex).
Writes figs/rp_mechanism.pdf/.png.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import scipy.io as sio

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H = 20
SHK = "eps_rp"


def load(regime, flex):
    d = sio.loadmat(os.path.join(ROOT, "results", "flex_gap", f"{regime}_{flex}.mat"),
                    squeeze_me=True, struct_as_record=False)
    return d["irfs"]


def series(ir, var):
    return 100 * getattr(ir, f"{var}_{SHK}")[:H]


REG = ["float", "managed", "peg"]
LAB = {"float": "Float", "managed": "Managed float", "peg": "Peg"}
COL = {"float": "#1f77b4", "managed": "#7f7f7f", "peg": "#d62728"}
SEC = [("PI1", "Resource", "#2ca02c"), ("PI2", "Manufacturing", "#ff7f0e"), ("PI3", "Services", "#9467bd")]

sticky = {r: load(r, 0) for r in REG}
flex = load("float", 1)  # flexible-price allocation is regime-invariant
t = range(H)

fig, ax = plt.subplots(2, 2, figsize=(10, 7), dpi=200)
for a in ax.flat:
    a.axhline(0, color="#bbbbbb", lw=0.8)
    a.spines["top"].set_visible(False)
    a.spines["right"].set_visible(False)
    a.tick_params(labelsize=8.5)
    a.set_xlabel("quarters", fontsize=9)
    a.set_xticks(range(0, H, 4))

a = ax[0, 0]
for r in REG:
    a.plot(t, series(sticky[r], "S"), color=COL[r], lw=1.8, label=LAB[r])
a.set_title("(a) Nominal exchange rate (% dev.; + = depreciation)", fontsize=10)
a.legend(fontsize=8.5, frameon=False)

a = ax[0, 1]
for r in REG:
    a.plot(t, series(sticky[r], "y_gap") - series(flex, "y_gap"), color=COL[r], lw=1.8, label=LAB[r])
a.set_title("(b) Flexible-price output gap $x_t=y_t-y_t^{flex}$ (%)", fontsize=10)
a.legend(fontsize=8.5, frameon=False)

for k, r in enumerate(["float", "peg"]):
    a = ax[1, k]
    for var, name, c in SEC:
        a.plot(t, series(sticky[r], var), color=c, lw=1.8, label=name)
    a.set_title(f"({'cd'[k]}) Sectoral inflation, {LAB[r]} (pp, quarterly)", fontsize=10)
    a.legend(fontsize=8.5, frameon=False)

fig.tight_layout()
for ext in ("pdf", "png"):
    fig.savefig(os.path.join(ROOT, "figs", f"rp_mechanism.{ext}"), bbox_inches="tight")
print("saved figs/rp_mechanism.pdf")
