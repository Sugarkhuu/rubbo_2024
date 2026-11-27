"""Upstreamness exercise (results/flexgap_upstream_summary.csv): value of the exchange-rate term against the share
theta of total import intensity placed on the upstream sectors (Resource, Manufacturing); 1 - theta on Services.
Total import intensity m = lambda'OF fixed. Left: optimized rule; middle: phi_pi=20, phi_y=0; right: optimized loss."""
import os
import pandas as pd
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
s = pd.read_csv(os.path.join(HERE, '..', 'results', 'flexgap_upstream_summary.csv'))
het, uni = s[s.delta == 'base'], s[s.delta == 'uniform']
BLUE, ORANGE = '#2a78d6', '#eb6834'
plt.rcParams.update({'font.size': 10, 'axes.spines.top': False, 'axes.spines.right': False})
fig, ax = plt.subplots(1, 3, figsize=(11, 3.5))
panels = [('value_opt', 'Value of FX term, optimized rule (%)'),
          ('value_pi20y0', r'Value of FX term, $\phi_\pi=20,\ \phi_y=0$ (%)'),
          ('best_managed', r'Loss of the optimized rule ($\times10^{-4}$)')]
for a, (col, title) in zip(ax, panels):
    a.plot(het.theta, het[col], '-o', color=BLUE, lw=2, ms=6, label='data stickiness')
    a.plot(uni.theta, uni[col], '-o', color=ORANGE, lw=2, ms=6, label='uniform stickiness')
    a.axvline(0.5056, color='#9a9994', lw=1, ls=':')
    a.set_title(title, fontsize=9.5)
    a.set_xlabel('share of imported inputs upstream')
    a.set_xticks([0, 0.25, 0.5, 0.75, 1])
    a.set_xticklabels(['0\n(all Services)', '0.25', '0.5', '0.75', '1\n(Res.+Man.)'])
    a.grid(axis='y', color='#e5e4e0', lw=0.8)
ax[0].set_ylim(bottom=0); ax[1].set_ylim(bottom=0)
ax[0].text(0.52, 0.3, 'data', color='#52514e', fontsize=8)
ax[0].legend(frameon=False, fontsize=8.5, loc='upper left')
fig.tight_layout()
fig.savefig(os.path.join(HERE, 'upstream_value.pdf'))
fig.savefig(os.path.join(HERE, 'upstream_value.png'), dpi=200)
print('saved')
