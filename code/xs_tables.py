"""Slide tables with the FULL welfare loss (output gap + within-sector + cross-sector term).
Two-part losses from the existing grids / regime campaign; cross-sector term from results/xs/{grid,regime}_xs.csv
(code/drive_xs.sh). Prints every table of draft_slides.tex Results I-II (x1e-4) and the old values for comparison.
Run: python code/xs_tables.py"""
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from analysis_regime_campaign import load, loss  # noqa: E402

R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results')
K = ['phi_pi', 'phi_y', 'phi_s']


def r4(df):
    for k in K: df[k] = df[k].round(4)
    return df


xs = r4(pd.read_csv(os.path.join(R, 'xs', 'grid_xs.csv')))
rule = r4(pd.read_csv(os.path.join(R, 'flexgap_rule_grid.csv')))
rule = rule[rule.rp_scale.isin([0, 1])]
rule['scen'] = 'rule_r' + rule.rho.map(lambda x: f'{x:g}') + '_rp' + rule.rp_scale.map(lambda x: f'{x:g}')
st = r4(pd.concat([pd.read_csv(os.path.join(R, 'flexgap_struct_grid.csv')),
                   pd.read_csv(os.path.join(R, 'flexgap_upstream_grid.csv'))]))
st['scen'] = st.scen.replace({'up_base_t0': 'up_t0', 'up_base_t1': 'up_t1'})
g = pd.concat([rule, st[st.scen.isin(['abl_zeroof', 'abl_unifdelta', 'up_t0', 'up_t1'])]])
g = g.merge(xs[['scen'] + K + ['xs']], on=['scen'] + K, how='inner')
g = g[g.status == 0]
g['W2'] = g.total_new * 1e4            # old: output gap (flex) + within
g['W3'] = g.W2 + g['xs']                 # new: + cross-sector
g['C2'] = g.total_old * 1e4           # closed-economy gap versions
g['C3'] = g.C2 + g['xs']

rg = pd.read_csv(os.path.join(R, 'xs', 'regime_xs.csv')).drop_duplicates(['scen', 'regime'], keep='last')
xs_reg = {(r.scen, r.regime): r.xs for r in rg.itertuples()}
peg_base = None


def cut(d, col, scen):
    e = d[d.scen == scen]
    return e[e.phi_s == 0][col].min(), e[col].min()


# ---------------- network x stickiness (slide 17) ----------------
d = load()
camp = {('0.16', 0): 'dens_r0', ('0.16', 1): 'base', ('0.16', 2): 'dens_r2'}
print('== Network x stickiness: float / peg / peg-float (old two-part -> full)')
for d3 in ['0.05', '0.16', '0.40']:
    for rho in [0, 1, 2]:
        cs = camp.get((d3, rho), f'd3_{d3}_r{rho}')
        k = f'd3_{d3}_r{rho}'
        f2, p2 = loss(d, cs, 'float'), loss(d, cs, 'peg')
        f3, p3 = f2 + xs_reg[(k, 'managed')], p2 + xs_reg[(k, 'peg')]
        if d3 == '0.16' and rho == 1: peg_base = p3
        print(f'  d3={d3} d={rho}: float {f2:6.1f} -> {f3:6.1f} | peg {p2:6.1f} -> {p3:6.1f} | P/F {p2 / f2:5.1f} -> {p3 / f3:5.1f}')

# ---------------- phi_s table (slide 18) ----------------
print('\n== phi_s table (d=1, all shocks), full loss; peg', round(peg_base, 1))
e = g[g.scen == 'rule_r1_rp1']
for lab, pp, py in [('Baseline', 1.5, 0.5), ('Moderate', 5, 1), ('Strong', 20, 0), ('Optimized', None, None)]:
    row, old = [], []
    for s in [0, 0.1, 0.2, 0.3, 0.5, 1, 2]:
        es = e[e.phi_s == s]
        if pp is not None: es = es[(es.phi_pi == pp) & (es.phi_y == py)]
        row.append(es.W3.min()); old.append(es.W2.min())
    ee = e if pp is None else e[(e.phi_pi == pp) & (e.phi_y == py)]
    b = ee.loc[ee.W3.idxmin()]
    c3 = 100 * (1 - ee.W3.min() / ee[ee.phi_s == 0].W3.min()); c2 = 100 * (1 - ee.W2.min() / ee[ee.phi_s == 0].W2.min())
    print(f'  {lab:9s} ' + ' '.join(f'{x:6.2f}' for x in row) + f' | cut {c2:4.1f} -> {c3:4.1f}% | best ({b.phi_pi:g},{b.phi_y:g},{b.phi_s:g})')
    print(f'  {"  (old)":9s} ' + ' '.join(f'{x:6.2f}' for x in old))

# ---------------- structural features (slide 19) ----------------
print('\n== Structural features: moderate no FX / best FX / cut | optimized no FX / best FX / cut (full loss)')
for lab, sc in [('Reference', 'rule_r1_rp1'), ('No network', 'rule_r0_rp1'), ('No imported inputs', 'abl_zeroof'),
                ('Uniform stickiness', 'abl_unifdelta'), ('All downstream', 'up_t0'), ('All upstream', 'up_t1')]:
    e = g[g.scen == sc]; m = e[(e.phi_pi == 5) & (e.phi_y == 1)]
    m0, mb = m[m.phi_s == 0].W3.iloc[0], m.W3.min()
    o0, ob = e[e.phi_s == 0].W3.min(), e.W3.min()
    m2 = 100 * (1 - m.W2.min() / m[m.phi_s == 0].W2.iloc[0]); o2 = 100 * (1 - e.W2.min() / e[e.phi_s == 0].W2.min())
    print(f'  {lab:20s} {m0:5.1f} {mb:5.1f} {100 * (1 - mb / m0):5.1f}% (old {m2:4.1f}) | {o0:5.2f} {ob:5.2f} {100 * (1 - ob / o0):4.1f}% (old {o2:4.1f})')

# ---------------- wrong gap (slide 20) ----------------
print('\n== Wrong gap: optimized-rule loss cut, closed vs flex gap (full loss; old in brackets)')
for rp, lab in [(0, 'Real only'), (1, 'All shocks')]:
    for gap, c3, c2 in [('closed', 'C3', 'C2'), ('flex', 'W3', 'W2')]:
        out = []
        for rho in ['0', '0.5', '1', '1.5']:
            e = g[g.scen == f'rule_r{rho}_rp{rp}']
            n = 100 * (1 - e[c3].min() / e[e.phi_s == 0][c3].min()); o = 100 * (1 - e[c2].min() / e[e.phi_s == 0][c2].min())
            out.append(f'{n:4.1f} ({o:4.1f})')
        print(f'  {lab:10s} {gap:6s} ' + '  '.join(out))

# ---------------- density table (backup) and conclusion range ----------------
print('\n== FX-term loss cut by density (full loss; old in brackets)')
for lab, pp, py in [('Optimized', None, None), ('Moderate', 5, 1)]:
    for rp in [0, 1]:
        out = []
        for rho in ['0', '0.5', '1', '1.5']:
            e = g[g.scen == f'rule_r{rho}_rp{rp}']
            if pp is not None: e = e[(e.phi_pi == pp) & (e.phi_y == py)]
            n = 100 * (1 - e.W3.min() / e[e.phi_s == 0].W3.min()); o = 100 * (1 - e.W2.min() / e[e.phi_s == 0].W2.min())
            out.append(f'{n:4.1f} ({o:4.1f})')
        print(f'  {lab:9s} rp={rp} ' + '  '.join(out))
