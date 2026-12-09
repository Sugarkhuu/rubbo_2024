"""Openness vs density as forces on the model-implied best phi_s, 1995-2019 (OECD ICIO panel).
A: each economy's openness term (x) against its density term (y); below the dashed line the net change is negative.
B: decomposition for selected economies (imported inputs, imported consumption, density via m and beyond m,
consumption mix), with the net change as a dot.
Data: results/density/two_forces_panel.csv (code/density_two_forces.py).
Usage: python figs/make_two_forces_fig.py -> figs/two_forces.pdf/.png"""
import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = pd.read_csv(os.path.join(ROOT, 'results', 'density', 'two_forces_panel.csv'))
d = d[d.period == '1995-2019'].set_index('country')
INK, MUTED, GRID = '#2b2b2b', '#8a8984', '#e5e4e0'
HI = [('CHL', 'Chile', '#257de0'), ('KOR', 'Korea', '#f47230'), ('CZE', 'Czechia', '#00b894')]
EXTRA = ['VNM', 'HUN', 'POL', 'MEX', 'TUR', 'IRL', 'LUX', 'MLT', 'AGO', 'SGP']

fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.2), gridspec_kw=dict(width_ratios=[1, 1.35]))
ax = axs[0]
ax.axhline(0, color=GRID, lw=1, zorder=0); ax.axvline(0, color=GRID, lw=1, zorder=0)
ax.plot([-0.35, 0.45], [0.35, -0.45], ls='--', color=MUTED, lw=1, zorder=0)
ax.text(0.30, -0.27, 'net change = 0', color=MUTED, fontsize=7.5, ha='left', va='center')
rest = d[~d.index.isin([c for c, _, _ in HI])]
ax.scatter(rest.openness, rest.density, s=20, color=MUTED, alpha=0.55, lw=0)
for c in EXTRA:
    if c in d.index:
        ax.annotate(c, (d.loc[c, 'openness'], d.loc[c, 'density']), xytext=(4, 2), textcoords='offset points',
                    fontsize=6.5, color=MUTED)
for c, lab, col in HI:
    ax.scatter(d.loc[c, 'openness'], d.loc[c, 'density'], s=55, color=col, edgecolor='white', lw=1.5, zorder=5)
    off, ha = {'CHL': ((-6, -12), 'right'), 'KOR': ((-4, 8), 'right')}.get(c, ((5, 3), 'left'))
    ax.annotate(lab, (d.loc[c, 'openness'], d.loc[c, 'density']), xytext=off, textcoords='offset points',
                fontsize=8, color=INK, ha=ha)
ax.set_xlim(min(-0.07, d.openness.min() - 0.01), d.openness.max() + 0.03)
ax.set_ylim(d.density.min() - 0.02, d.density.max() + 0.03)
ax.set_xlabel(r'openness term (change in best $\phi_s$)', fontsize=9)
ax.set_ylabel(r'density term (change in best $\phi_s$)', fontsize=9)
ax.set_title('A. Two forces, 80 economies, 1995-2019', fontsize=10, loc='left', color=INK)

ax = axs[1]
sel = ['CHL', 'KOR', 'CZE', 'MEX', 'POL', 'HUN', 'TUR', 'IND', 'VNM', 'DEU', 'JPN', 'USA']
parts = [('open_inputs', 'imported inputs', '#257de0'), ('open_cons', 'imported consumption', '#9cc4f0'),
         ('dens_via_m', 'density via $m$', '#f47230'), ('dens_beyond_m', 'density beyond $m$', '#f9b48c'),
         ('mix', 'consumption mix', '#c8c7c2')]
x = np.arange(len(sel))
pos, neg = np.zeros(len(sel)), np.zeros(len(sel))
for k, lab, col in parts:
    v = d.loc[sel, k].to_numpy()
    base = np.where(v >= 0, pos, neg)
    ax.bar(x, v, bottom=base, color=col, width=0.7, label=lab, lw=0)
    pos += np.clip(v, 0, None); neg += np.clip(v, None, 0)
ax.scatter(x, d.loc[sel, 'total'], color=INK, s=22, zorder=5, label='net change')
ax.axhline(0, color=INK, lw=0.8)
ax.set_xticks(x); ax.set_xticklabels(sel, fontsize=8)
ax.set_ylabel(r'change in best $\phi_s$, 1995-2019', fontsize=9)
ax.set_title('B. Decomposition, selected economies', fontsize=10, loc='left', color=INK)
ax.set_ylim(-0.33, 0.5)
ax.legend(fontsize=7, frameon=False, ncol=3, loc='upper left')
for a in axs:
    a.tick_params(labelsize=8)
    for s in ['top', 'right']: a.spines[s].set_visible(False)
fig.tight_layout()
for ext in ['pdf', 'png']:
    fig.savefig(os.path.join(ROOT, 'figs', f'two_forces.{ext}'), dpi=200)
print('figs/two_forces.pdf')
