"""Summarize results/flexgap_struct_grid.csv (code/drive_flexgap_struct.sh): value of the exchange-rate term
with the flexible-price output gap, for the Section-7 ablations and data-based shock sizes.

Metrics per scenario (loss = output-gap term with the flexible-price gap + within-sector term):
  best_managed : min loss over the full (phi_pi, phi_y, phi_s) grid
  best_plain   : min loss over rules with phi_s = 0
  value_opt    : 100 * (1 - best_managed / best_plain)   [% loss reduction, same definition as value_pi5]
  value_pi5    : at phi_pi=5, phi_y=1: 100 * (1 - min_phis loss / loss(phi_s=0))  [% loss reduction]
  same for the closed-economy (old) gap, for comparison.
Writes results/flexgap_struct_summary.csv
"""
import pandas as pd

g = pd.read_csv('results/flexgap_struct_grid.csv')
g = g[g.status == 0]
rows = []
for scen, d in g.groupby('scen', sort=False):
    r = {'scen': scen, 'rho': d.rho.iloc[0], 'realset': d.realset.iloc[0], 'rp_scale': d.rp_scale.iloc[0]}
    for tag, col in [('new', 'total_new'), ('old', 'total_old')]:
        i = d[col].idxmin()
        bm = d.loc[i, col]
        bp = d[d.phi_s == 0][col].min()
        r[f'best_managed_{tag}'] = 1e4 * bm
        r[f'best_rule_{tag}'] = f"({d.loc[i, 'phi_pi']:g},{d.loc[i, 'phi_y']:g},{d.loc[i, 'phi_s']:g})"
        r[f'value_opt_{tag}'] = 100 * (1 - bm / bp)
        for pp, py, lab in [(5, 1, 'pi5'), (20, 1, 'pi20')]:
            s = d[(d.phi_pi == pp) & (d.phi_y == py)]
            j = s[col].idxmin()
            base = s[s.phi_s == 0][col].iloc[0]
            r[f'value_{lab}_{tag}'] = 100 * (1 - s.loc[j, col] / base)
            r[f'phis_{lab}_{tag}'] = s.loc[j, 'phi_s']
    rows.append(r)
out = pd.DataFrame(rows)
out.to_csv('results/flexgap_struct_summary.csv', index=False, float_format='%.4g')
pd.set_option('display.width', 250)
print(out[['scen', 'best_managed_new', 'best_rule_new', 'value_opt_new', 'value_pi5_new', 'phis_pi5_new',
           'value_pi20_new', 'value_pi20_old', 'value_pi5_old']].round(2).to_string(index=False))
