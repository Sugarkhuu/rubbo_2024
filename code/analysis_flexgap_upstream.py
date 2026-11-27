"""Summarize results/flexgap_upstream_grid.csv (code/drive_flexgap_upstream.sh): where imported inputs sit in
the supply chain, holding total import intensity fixed. Same metrics as code/analysis_flexgap_struct.py, plus the
baseline rule (phi_pi=1.5, phi_y=0.5): float (phi_s=0) and managed (phi_s=0.3) losses.
Merges the analytic objects of results/upstream_anatomy.csv. Writes results/flexgap_upstream_summary.csv."""
import pandas as pd
g = pd.read_csv('results/flexgap_upstream_grid.csv'); g = g[g.status == 0]
an = pd.read_csv('results/upstream_anatomy.csv')
rows = []
for scen, d in g.groupby('scen', sort=False):
    dm, th = scen.split('_')[1], float(scen.split('_t')[1])
    col = 'total_new'
    i = d[col].idxmin(); bm = d.loc[i, col]; bp = d[d.phi_s == 0][col].min()
    r = dict(scen=scen, delta=dm, theta=th, best_managed=1e4 * bm, best_plain=1e4 * bp,
             best_rule=f"({d.loc[i,'phi_pi']:g},{d.loc[i,'phi_y']:g},{d.loc[i,'phi_s']:g})",
             value_opt=100 * (bp / bm - 1))
    for pp, py, lab in [(5, 1, 'pi5'), (5, 0, 'pi5y0'), (20, 0, 'pi20y0')]:
        s = d[(d.phi_pi == pp) & (d.phi_y == py)]; j = s[col].idxmin(); base = s[s.phi_s == 0][col].iloc[0]
        r[f'value_{lab}'] = 100 * (1 - s.loc[j, col] / base); r[f'phis_{lab}'] = s.loc[j, 'phi_s']
    b = d[(d.phi_pi == 1.5) & (d.phi_y == 0.5)]
    r['float_base'] = 1e4 * b[b.phi_s == 0][col].iloc[0]; r['managed_base'] = 1e4 * b[b.phi_s == 0.3][col].iloc[0]
    r['gain_base'] = 100 * (1 - r['managed_base'] / r['float_base'])
    rows.append(r)
out = pd.DataFrame(rows)
an['theta'] = an['theta'].round(4); out['theta'] = out['theta'].round(4)
out = out.merge(an[['delta', 'theta', 'OF1', 'OF2', 'OF3', 'G1', 'G2', 'G3', 'inh3', 'lamGamma']], on=['delta', 'theta'], how='left')
out.to_csv('results/flexgap_upstream_summary.csv', index=False, float_format='%.4g')
pd.set_option('display.width', 250); print(out.round(3).to_string(index=False))
