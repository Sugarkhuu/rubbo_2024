"""Best FX rule vs network density (Christian, Dec 2 2026 seminar).
Panel A: best phi_s at a given (phi_pi, phi_y); Panel B: share of the plain rule's loss the FX term removes.
Chile 3-sector model along the density dial d (lines, rule strength = one blue ramp, light = weak rule);
Korea / Czechia 3-sector models at their data, placed at their multiplier-equivalent d (hollow markers, moderate rule).
Full loss (flex gap + within + cross-sector). Data: results/density/summary_fine.csv (code/analysis_density_rule.py),
results/density/density_across_countries.csv (code/density_across_countries.py).
Usage: python figs/make_density_rule_fig.py [rho]  -> figs/density_rule[_paper].pdf/.png"""
import os
import sys

import matplotlib.pyplot as plt
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIAL = sys.argv[1] if len(sys.argv) > 1 else 'd'   # 'rho' -> paper version (figs/density_rule_paper.*)
SYM, OUT = (r'\rho', 'density_rule_paper') if DIAL == 'rho' else ('d', 'density_rule')
s = pd.read_csv(os.path.join(ROOT, 'results', 'density', 'summary_fine.csv'))
dens = pd.read_csv(os.path.join(ROOT, 'results', 'density', 'density_across_countries.csv'))
dm = dens[dens.resolution == '3-sector'].set_index('country').d_mult
ch = s[s.country == 'chile'].sort_values('d')
ctry = s[(s.country != 'chile') & (s.d == 1)].set_index('country')

RAMP = ['#a9cdf4', '#6aa8ea', '#257de0', '#0f3f78']           # weak -> strong rule
ORANGE, INK, GRID = '#f47230', '#2b2b2b', '#e5e4e0'
series_a = [('phis_base', r'baseline $(1.5,\,0.5)$', RAMP[0]), ('phis_mod', r'moderate $(5,\,1)$', RAMP[1]),
            ('phis_pi20', r'strong $(20,\,0)$', RAMP[2])]
series_b = [('val_mod', r'moderate $(5,\,1)$', RAMP[1]), ('val_pi20', r'strong $(20,\,0)$', RAMP[2]),
            ('val_opt_sg', r'optimized ($\phi_\pi\leq 50$)', RAMP[3])]

fig, (a, b) = plt.subplots(1, 2, figsize=(9.6, 3.7))
for col, lab, c in series_a:
    a.plot(ch.d, ch[col], '-o', color=c, lw=2, ms=5, label=lab)
a.set_ylabel(r'best $\phi_s$')
a.set_title(r'A. Best FX coefficient $\phi_s$', loc='left', fontsize=10, color=INK)
for col, lab, c in series_b:
    b.plot(ch.d, ch[col], '-o', color=c, lw=2, ms=5, label=lab)
b.set_ylabel('loss removed by the FX term (%)')
b.set_title('B. Value of the FX term', loc='left', fontsize=10, color=INK)
for x, col in [(a, 'phis_mod'), (b, 'val_mod')]:
    for cty in ['korea', 'czechia']:
        x.plot(dm[cty], ctry.loc[cty, col], 'o', mfc='white', mec=ORANGE, mew=2, ms=8, zorder=5)
        x.annotate(cty.capitalize(), (dm[cty], ctry.loc[cty, col]), xytext=(6, 4), textcoords='offset points',
                   fontsize=8, color=INK)
for x in (a, b):
    x.set_xlabel(rf'network density ${SYM}$ (Chile data $=1$)')
    x.axvline(1, color=GRID, lw=1, zorder=0)
    x.grid(axis='y', color=GRID, lw=0.8)
    for sp in ['top', 'right']: x.spines[sp].set_visible(False)
    x.legend(frameon=False, fontsize=8, loc='upper left')
fig.text(0.01, -0.02, 'Lines: Chile model along the density dial. Hollow markers: Korea / Czechia models at their own '
         'data (moderate rule), placed at the density with the same output multiplier.', fontsize=7.5, color='#52514e')
fig.tight_layout()
for ext in ['pdf', 'png']:
    fig.savefig(os.path.join(ROOT, 'figs', f'{OUT}.{ext}'), bbox_inches='tight', dpi=200)
print(f'saved figs/{OUT}.pdf')
