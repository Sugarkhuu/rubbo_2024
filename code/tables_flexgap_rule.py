"""Numbers for Section 7.1 tables from results/flexgap_rule_grid.csv: best plain/managed rules per (rho, rp),
value-by-rule table at Chile's network (relative to the plain rule's loss, best phi_s vs phi_s=0), plain-rule losses."""
import pandas as pd

g = pd.read_csv('results/flexgap_rule_grid.csv'); g = g[g.status == 0]
for (rho, rp), d in g.groupby(['rho', 'rp_scale']):
    pl = d[d.phi_s == 0]; bp = pl.loc[pl.total_new.idxmin()]; bb = d.loc[d.total_new.idxmin()]
    print(f'rho={rho} rp={rp}: best plain ({bp.phi_pi:g},{bp.phi_y:g}) {1e4*bp.total_new:.3f} | best ({bb.phi_pi:g},{bb.phi_y:g},{bb.phi_s:g}) '
          f'{1e4*bb.total_new:.3f} | value {100*(bp.total_new-bb.total_new)/bb.total_new:.2f}%')
d = g[(g.rho == 1) & (g.rp_scale == 1)]
print('value by rule (Chile, baseline shocks), (plain-best)/plain %:')
for py in [0, 0.5, 1]:
    row = []
    for pp in [5, 10, 20, 50]:
        e = d[(d.phi_pi == pp) & (d.phi_y == py)]; plain = e[e.phi_s == 0].total_new.iloc[0]; best = e.total_new.min()
        row.append(f'{100*(plain-best)/plain:.1f}')
    print(f'phi_y={py}: ' + ' & '.join(row))
print('plain loss phi_y=0: ' + ' & '.join(f'{1e4*d[(d.phi_pi==pp)&(d.phi_y==0)&(d.phi_s==0)].total_new.iloc[0]:.2f}' for pp in [5, 10, 20, 50]))
