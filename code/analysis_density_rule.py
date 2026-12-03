"""Best rule vs network density (Christian, Dec 2 2026). Reads results/density/rule_grid_<grid>.csv from
code/density_rule_point.m, adds the cross-sector term with each scenario's own shares (quadratic forms of
code/cross_sector_welfare.py), and reports per scenario (losses x1e-4, FULL loss = flex gap + within + cross-sector):
  best rule overall; best plain rule (phi_s=0); value of the FX term = 1 - W(best)/W(best plain);
  best phi_s and value at fixed (phi_pi, phi_y): baseline (1.5, 0.5), moderate (5, 1), (20, 0);
  baseline-rule float loss (phi_s=0).
Usage: python code/analysis_density_rule.py [fine|full|test]   (test = results/density/test_full.csv)
Writes results/density/summary_<grid>.csv"""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cross_sector_welfare import phi_C_quadratic, phi_s_quadratic  # noqa: E402

R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results', 'density')
K = ['phi_pi', 'phi_y', 'phi_s']


def xs_term(r, s):
    cov = np.array([[r.c11, r.c12, r.c13], [r.c12, r.c22, r.c23], [r.c13, r.c23, r.c33]])
    oh = np.array([[s.oh11, s.oh12, s.oh13], [s.oh21, s.oh22, s.oh23], [s.oh31, s.oh32, s.oh33]])
    bh = np.array([s.bh1, s.bh2, s.bh3])
    lam = bh @ np.linalg.inv(np.eye(3) - oh)
    a, of = [s.a1, s.a2, s.a3], [s.of1, s.of2, s.of3]
    x = phi_C_quadratic(cov, (1 - s.bf_tot) * bh, s.bf_tot, s.eta) + sum(
        lam[i] * phi_s_quadratic(cov, np.array([a[i], *oh[i], of[i]])) for i in range(3))
    return 0.5 * 1e4 * x


def load(grid):
    f = os.path.join(R, 'test_full.csv' if grid == 'test' else f'rule_grid_{grid}.csv')
    g = pd.read_csv(f)
    p = pd.read_csv(f[:-4] + '_params.csv').drop_duplicates('scen', keep='last').set_index('scen')
    g = g[g.status == 0].copy()
    for k in K: g[k] = g[k].round(4)
    g['xs'] = [xs_term(r, p.loc[r.scen]) for r in g.itertuples()]
    g['W2'] = (g.w_gap_new + g.w_pi) * 1e4
    g['W3'] = g['W2'] + g['xs']
    return g


def at(e, pi, y):
    return e[(e.phi_pi == pi) & (e.phi_y == y)]


def summarize(g, col='W3'):
    rows = []
    for scen, e in g.groupby('scen', sort=False):
        b = e.loc[e[col].idxmin()]
        bp = e[e.phi_s == 0].loc[e[e.phi_s == 0][col].idxmin()]
        r = dict(scen=scen, country=e.country.iloc[0], d=e.rho.iloc[0],
                 W_best=b[col], best=f'({b.phi_pi:g},{b.phi_y:g},{b.phi_s:g})',
                 W_plain=bp[col], best_plain=f'({bp.phi_pi:g},{bp.phi_y:g})',
                 val_opt=100 * (1 - b[col] / bp[col]))
        e50 = e[e.phi_pi <= 50]                      # slide convention: phi_pi capped at 50
        b5 = e50.loc[e50[col].idxmin()]
        r['best50'] = f'({b5.phi_pi:g},{b5.phi_y:g},{b5.phi_s:g})'
        r['val_opt50'] = 100 * (1 - b5[col] / e50[e50.phi_s == 0][col].min())
        # optimized rule on the SLIDE grid (Section 7 / xs_cov_point 'full'): phi_pi<=50, phi_y in {0,.5,1,2},
        # phi_s in {0,.05,.1,.2,.3,.5,.75,1,1.5,2} -- the main-text convention, so Sections 7 and 8 agree
        sg = e[(e.phi_pi <= 50) & e.phi_y.isin([0, 0.5, 1, 2]) &
               e.phi_s.isin([0, 0.05, 0.1, 0.2, 0.3, 0.5, 0.75, 1, 1.5, 2])]
        bs = sg.loc[sg[col].idxmin()]
        r['best_sg'] = f'({bs.phi_pi:g},{bs.phi_y:g},{bs.phi_s:g})'
        r['W_best_sg'] = bs[col]
        r['val_opt_sg'] = 100 * (1 - bs[col] / sg[sg.phi_s == 0][col].min())
        for lab, pi, y in [('base', 1.5, 0.5), ('mod', 5, 1), ('pi20', 20, 0)]:
            s = at(e, pi, y)
            if len(s) == 0 or (s.phi_s == 0).sum() == 0: continue
            w0 = s[s.phi_s == 0][col].iloc[0]; sb = s.loc[s[col].idxmin()]
            r[f'phis_{lab}'] = sb.phi_s; r[f'val_{lab}'] = 100 * (1 - sb[col] / w0)
            if lab == 'base': r['W_float_base'] = w0; r['W_managed03'] = s[s.phi_s == 0.3][col].min()
        rows.append(r)
    return pd.DataFrame(rows)


if __name__ == '__main__':
    grid = sys.argv[1] if len(sys.argv) > 1 else 'fine'
    g = load(grid)
    pd.set_option('display.width', 250)
    for col in ['W2', 'W3']:
        s = summarize(g, col)
        print(f'== {col} ({"two-part" if col == "W2" else "full loss incl. cross-sector"})')
        print(s.round(3).to_string(index=False))
        if col == 'W3' and grid != 'test':
            s.to_csv(os.path.join(R, f'summary_{grid}.csv'), index=False)
