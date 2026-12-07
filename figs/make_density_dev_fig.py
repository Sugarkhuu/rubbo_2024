"""Density, import content and development (ICIO 2025 edition x World Bank GDP per capita, PPP).
A: output multiplier vs GDP per capita, 2022; B: m vs GDP per capita, 2022; C: change 1995-2022 in the multiplier vs
growth of GDP per capita. Chile / Korea / Czechia highlighted.
Data: results/density/icio_development.csv (code/density_icio_development.py).
Usage: python figs/make_density_dev_fig.py -> figs/density_dev.pdf/.png"""
import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = pd.read_csv(os.path.join(ROOT, 'results', 'density', 'icio_development.csv'))
INK, MUTED, GRID = '#2b2b2b', '#8a8984', '#e5e4e0'
HI = [('CHL', 'Chile', '#257de0'), ('KOR', 'Korea', '#f47230'), ('CZE', 'Czechia', '#00b894')]
EXTRA = ['CHN', 'USA', 'VNM', 'IND', 'IRL', 'LUX']
z = d[d.year == 2022]
a0 = d[d.year == 1995].set_index('country'); e0 = d[d.year == 2022].set_index('country')
k = a0.index.intersection(e0.index)
ld = pd.DataFrame({'x': e0.loc[k, 'lgdp'] - a0.loc[k, 'lgdp'], 'y': e0.loc[k, 'mult_N'] - a0.loc[k, 'mult_N']})

fig, axs = plt.subplots(1, 3, figsize=(11.5, 3.6))
panels = [(axs[0], z.set_index('country'), 'gdppc', 'mult_N', 'A. Density and income, 2022',
           'GDP per capita (PPP, 2021 $, log scale)', 'output multiplier', True),
          (axs[1], z.set_index('country'), 'gdppc', 'm_N', r'B. Import content $m$ and income, 2022',
           'GDP per capita (PPP, 2021 $, log scale)', r'import content of consumption $m$', True),
          (axs[2], ld, 'x', 'y', 'C. Growth and change in density, 1995-2022',
           'growth of log GDP per capita', 'change in output multiplier', False)]
for ax, df, xc, yc, ttl, xl, yl, logx in panels:
    rest = df[~df.index.isin([c for c, _, _ in HI])]
    ax.scatter(rest[xc], rest[yc], s=20, color=MUTED, alpha=0.55, lw=0)
    for c in EXTRA:
        if c in df.index:
            ax.annotate(c, (df.loc[c, xc], df.loc[c, yc]), xytext=(4, 2), textcoords='offset points', fontsize=6.5,
                        color=MUTED)
    for c, lab, col in HI:
        ax.scatter(df.loc[c, xc], df.loc[c, yc], s=55, color=col, edgecolor='white', lw=1.5, zorder=5)
        ax.annotate(lab, (df.loc[c, xc], df.loc[c, yc]), xytext=(-6, -11) if c == 'CHL' else (5, 3), textcoords='offset points', fontsize=8, color=INK, ha='right' if c == 'CHL' else 'left')
    if logx: ax.set_xscale('log')
    if not logx: ax.axhline(0, color=GRID, lw=1, zorder=0)
    ax.set_title(ttl, loc='left', fontsize=9.5, color=INK)
    ax.set_xlabel(xl, fontsize=8.5); ax.set_ylabel(yl, fontsize=8.5)
    ax.grid(axis='y', color=GRID, lw=0.8)
    for sp in ['top', 'right']: ax.spines[sp].set_visible(False)
fig.text(0.01, -0.03, 'OECD ICIO tables (2025 edition, 50 industries) and World Bank GDP per capita (PPP, constant 2021 '
         'international $); 79 economies (Taiwan has no World Bank series).', fontsize=7.5, color='#52514e')
fig.tight_layout()
for ext in ['pdf', 'png']:
    fig.savefig(os.path.join(ROOT, 'figs', f'density_dev.{ext}'), bbox_inches='tight', dpi=200)
print('saved figs/density_dev.pdf')
