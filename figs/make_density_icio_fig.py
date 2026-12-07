"""Network density and the import content of consumption across ~80 economies, 1995-2022 (OECD ICIO 2025 edition).
A: 2022 cross-section, output multiplier (density) against m (import content of household consumption);
B: output multiplier over time, cross-country median and interquartile range, Chile / Korea / Czechia;
C: the same for m.
Data: results/density/icio_panel.csv (code/density_icio.py).
Usage: python figs/make_density_icio_fig.py -> figs/density_icio.pdf/.png"""
import os

import matplotlib.pyplot as plt
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = pd.read_csv(os.path.join(ROOT, 'results', 'density', 'icio_panel.csv'))
INK, MUTED, GRID, BAND = '#2b2b2b', '#8a8984', '#e5e4e0', '#d9d8d3'
HI = [('CHL', 'Chile', '#257de0'), ('KOR', 'Korea', '#f47230'), ('CZE', 'Czechia', '#00b894')]
last = d[d.year == d.year.max()]

fig, axs = plt.subplots(1, 3, figsize=(11.5, 3.7))
a = axs[0]
a.scatter(last.mult_N, last.m_N, s=22, color=MUTED, alpha=0.55, lw=0, label='other economies')
for c, lab, col in HI:
    r = last[last.country == c].iloc[0]
    a.scatter(r.mult_N, r.m_N, s=60, color=col, edgecolor='white', lw=1.5, zorder=5)
    a.annotate(lab, (r.mult_N, r.m_N), xytext=(6, 3), textcoords='offset points', fontsize=8, color=INK)
for c in ['CHN', 'USA', 'IRL', 'LUX', 'SGP', 'VNM']:
    r = last[last.country == c]
    if len(r): a.annotate(c, (r.mult_N.iloc[0], r.m_N.iloc[0]), xytext=(4, 2), textcoords='offset points',
                          fontsize=6.5, color=MUTED)
a.set_xlabel('output multiplier (density)')
a.set_ylabel(r'import content of consumption $m$')
a.set_title(f'A. Across economies, {int(d.year.max())}', loc='left', fontsize=9.5, color=INK)

for ax, col, ttl in [(axs[1], 'mult_N', 'B. Output multiplier over time'),
                     (axs[2], 'm_N', r'C. Import content of consumption $m$ over time')]:
    q = d.groupby('year')[col].quantile([0.25, 0.5, 0.75]).unstack()
    ax.fill_between(q.index, q[0.25], q[0.75], color=BAND, lw=0, label='interquartile range')
    ax.plot(q.index, q[0.5], color=MUTED, lw=2, ls='--', label='median')
    for c, lab, colr in HI:
        s = d[d.country == c].sort_values('year')
        ax.plot(s.year, s[col], color=colr, lw=2, label=lab)
        ax.annotate(lab, (s.year.iloc[-1], s[col].iloc[-1]), xytext=(4, 0), textcoords='offset points',
                    fontsize=8, color=INK, va='center')
    ax.set_title(ttl, loc='left', fontsize=9.5, color=INK)
    ax.set_xlim(1995, 2026.5)
for ax in axs:
    ax.grid(axis='y', color=GRID, lw=0.8)
    for sp in ['top', 'right']: ax.spines[sp].set_visible(False)
h, l = axs[1].get_legend_handles_labels()
fig.legend(h[:2], l[:2], loc='lower center', ncol=2, frameon=False, fontsize=8, bbox_to_anchor=(0.67, -0.06))
fig.text(0.01, -0.05, 'OECD ICIO tables (2025 edition), 80 economies, 50 industries; gross-output weighted.',
         fontsize=7.5, color='#52514e')
fig.tight_layout()
for ext in ['pdf', 'png']:
    fig.savefig(os.path.join(ROOT, 'figs', f'density_icio.{ext}'), bbox_inches='tight', dpi=200)
print('saved figs/density_icio.pdf')
