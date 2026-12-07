"""Which features of density matter (2026-12-04): best phi_s (moderate rule) and value of the FX term (moderate rule
(5,1) and strong rule (20,0)) against the import content of consumption m = lambda'OF, for the Chile density dial
(line) and the feature scenarios (markers): own-sector use x0 / x2, groups of cross-sector links removed, Korea's /
Czechia's Omega^H or Omega^F swapped into the Chile model. Full loss.
Data: results/density/features_summary.csv (code/analysis_density_features.py).
Usage: python figs/make_density_features_fig.py -> figs/density_features.pdf/.png"""
import os
import matplotlib.pyplot as plt
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = pd.read_csv(os.path.join(ROOT, 'results', 'density', 'features_summary.csv'))
dial = d[d.scen.str.match(r'chile_d[\d.]+$')].sort_values('m')
BLUE, ORANGE, GREEN, PURPLE, RED, INK, GRID = '#257de0', '#f47230', '#2a9d5c', '#7b4fc9', '#b8336a', '#2b2b2b', '#e5e4e0'
grp = [('chile_diag0', 'no own-sector use', ORANGE, 'v'), ('chile_diag2', 'own-sector use x2', ORANGE, '^'),
       ('chile_svcfrom0', 'Services buys no goods', GREEN, 'D'), ('chile_tosvc0', 'goods buy no Services', GREEN, 'o'),
       ('chile_goods0', 'no Resource–Manuf. links', GREEN, 'p'),
       ('chile_ohKR', r"Korea's network $\Omega^H$", PURPLE, 'D'), ('chile_ofKR', r"Korea's import shares $\Omega^F$", PURPLE, 's'),
       ('chile_ohCZ', r"Czechia's network $\Omega^H$", RED, 'D'), ('chile_ofCZ', r"Czechia's import shares $\Omega^F$", RED, 's')]
plt.rcParams.update({'font.size': 12, 'xtick.labelsize': 11, 'ytick.labelsize': 11, 'axes.labelsize': 12})
fig, axs = plt.subplots(1, 3, figsize=(11, 3.6))
for ax, col, ttl in [(axs[0], 'phis_mod', r'A. Best $\phi_s$, moderate rule'),
                     (axs[1], 'val_mod', 'B. Value of FX term, moderate rule (%)'),
                     (axs[2], 'val_pi20', 'C. Value of FX term, strong rule (%)')]:
    ax.plot(dial.m, dial[col], '-o', color=BLUE, lw=2, ms=5, label='Chile, density dial (0 to 2)', zorder=3)
    for s, lab, c, mm in grp:
        r = d[d.scen == s].iloc[0]
        ax.plot(r.m, r[col], mm, mfc='white', mec=c, mew=2, ms=7, zorder=5, label=lab)
    ax.set_xlabel(r"import content of consumption $m$")
    ax.set_title(ttl, loc='left', fontsize=13.3, color=INK)
    ax.grid(axis='y', color=GRID, lw=0.8)
    for sp in ['top', 'right']: ax.spines[sp].set_visible(False)
h, l = axs[0].get_legend_handles_labels()
fig.legend(h, l, loc='lower center', ncol=4, frameon=False, fontsize=10.5, bbox_to_anchor=(0.5, -0.26))
fig.tight_layout()
for ext in ['pdf', 'png']:
    fig.savefig(os.path.join(ROOT, 'figs', f'density_features.{ext}'), bbox_inches='tight', dpi=200)
print('saved figs/density_features.pdf')
