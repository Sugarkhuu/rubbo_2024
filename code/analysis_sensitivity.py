"""Calibration sensitivity of the best FX rule (2026-12-07). Reads results/density/sens_grid_long.csv (per rule and
per shock, unit 1% shocks) from code/density_rule_point.m (long=1, driver code/drive_sensitivity.sh) and reports, per
scenario and variant, the FULL loss (flex gap + within + cross-sector, x1e-4):
  best phi_s and the value of the FX term (1 - W(best phi_s)/W(phi_s=0)) at the baseline (1.5,.5), moderate (5,1),
  moderate without gap response (5,0) and strong (20,0) rules, and for the optimized rule on the slide grid;
  the float loss at the baseline rule; the impact pass-through PT(0) = Cov(pi_C, dS)/Var(dS) at the baseline float.
Variants:
  base        1% shocks
  half, full  data-based shock sizes (code/analysis_regime_campaign.py SETS; RP 1.51 / 1.37; needs rho_RP 0.9 scenarios)
  pen<x>      loss + x * 0.5 * Var(policy rate) (quarterly log points), optimized over the WHOLE fine grid
  expw        within-sector weights scaled by total sales / sales to domestic households (export-inclusive Domar)
Writes results/density/sens_summary.csv and prints it."""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from analysis_density_rule import xs_term  # noqa: E402

R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results', 'density')
K = ['phi_pi', 'phi_y', 'phi_s']
REAL = ['eps_a1', 'eps_a2', 'eps_a3', 'eps_pF', 'eps_D', 'eps_pX']
SETS = {'base': ([1] * 6, 1.0), 'half': ([4, 1.9, 1.6, 3, 1, 6], 1.51), 'full': ([8, 3.8, 3.2, 3, 1, 6], 1.37)}
SLIDE_PHIS = [0, 0.05, 0.1, 0.2, 0.3, 0.5, 0.75, 1, 1.5, 2]
CC = ['c11', 'c22', 'c33', 'c12', 'c13', 'c23']


def load():
    lg = pd.read_csv(os.path.join(R, 'sens_grid_long.csv'))
    lg = lg.drop_duplicates(['scen', *K, 'shock'], keep='last')
    for k in K: lg[k] = lg[k].round(4)
    p = pd.read_csv(os.path.join(R, 'sens_grid_params.csv')).drop_duplicates('scen', keep='last').set_index('scen')
    ss = pd.read_csv(os.path.join(R, 'sens_grid_ss.csv')).drop_duplicates('scen', keep='last').set_index('scen')
    return lg, p, ss


def losses(e, par, ss, setname='base', expw=False):
    """e: long rows of one scenario. Returns one row per rule with W (full loss), vi, PT0 at this shock set."""
    mult, rp = SETS[setname]
    m = dict(zip(REAL, mult)); m['eps_rp'] = rp
    e = e.copy(); e['m2'] = e.shock.map(m) ** 2
    r = np.ones(3)
    if expw: r = np.array([ss[f'py{i}'] / (ss[f'lam{i}'] * ss.ph_ch) for i in (1, 2, 3)])
    e['two'] = e.g_new + r[0] * e.w1 + r[1] * e.w2 + r[2] * e.w3
    cols = ['two', 'vi', 'pis', 'ds2', *CC]
    for c in cols: e[c] = e[c] * e.m2
    g = e.groupby(K)[cols + ['status']].sum().reset_index()
    g = g[g.status == 0].copy()
    g['xsec'] = [xs_term(row, par) for row in g.itertuples()]
    g['W'] = g.two * 1e4 + g.xsec
    g['vi4'] = g.vi * 1e4
    g['pt0'] = g.pis / g.ds2
    return g


def fixed_rule(g, pi, y, col='W'):
    s = g[(g.phi_pi == pi) & (g.phi_y == y)]
    if s.empty or (s.phi_s == 0).sum() == 0: return np.nan, np.nan, np.nan
    w0 = s[s.phi_s == 0][col].iloc[0]; b = s.loc[s[col].idxmin()]
    return b.phi_s, 100 * (1 - b[col] / w0), w0


def optimized(g, col='W', slide=True):
    sg = g
    if slide:
        sg = g[(g.phi_pi <= 50) & g.phi_y.isin([0, 0.5, 1, 2]) & g.phi_s.isin(SLIDE_PHIS)]
    b = sg.loc[sg[col].idxmin()]
    w0 = sg[sg.phi_s == 0][col].min()
    return b, 100 * (1 - b[col] / w0)


def summarize():
    lg, P, SS = load()
    rows = []
    for scen, e in lg.groupby('scen', sort=False):
        variants = ['base', 'expw']
        if scen.endswith('_rp9'): variants = ['half', 'full']
        for v in variants:
            g = losses(e, P.loc[scen], SS.loc[scen], 'base' if v == 'expw' else v, expw=(v == 'expw'))
            r = dict(scen=scen, variant=v)
            for lab, pi, y in [('base', 1.5, 0.5), ('mod', 5, 1), ('mod0', 5, 0), ('pi20', 20, 0)]:
                ps, val, w0 = fixed_rule(g, pi, y)
                r[f'phis_{lab}'] = ps; r[f'val_{lab}'] = val
                if lab == 'base': r['W_float_base'] = w0
            b, val = optimized(g)
            r['opt'] = f'({b.phi_pi:g},{b.phi_y:g},{b.phi_s:g})'; r['val_opt'] = val; r['W_opt'] = b.W
            fl = g[(g.phi_pi == 1.5) & (g.phi_y == 0.5) & (g.phi_s == 0)].iloc[0]
            r['pt0_float'] = fl.pt0; r['sd_i_float'] = np.sqrt(fl.vi4) / 1e2 * 4 * 100   # annualized pp
            rows.append(r)
            if v == 'base':
                for lam in [0.5, 2, 10, 50]:
                    g['L'] = g.W + lam * 0.5 * g.vi4
                    b, val = optimized(g, 'L', slide=False)
                    rows.append(dict(scen=scen, variant=f'pen{lam:g}', opt=f'({b.phi_pi:g},{b.phi_y:g},{b.phi_s:g})',
                                     val_opt=val, W_opt=b.W, phis_base=np.nan,
                                     sd_i_float=np.sqrt(b.vi4) / 1e2 * 4 * 100))
    out = pd.DataFrame(rows)
    out.to_csv(os.path.join(R, 'sens_summary.csv'), index=False)
    return out


if __name__ == '__main__':
    pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30)
    print(summarize().round(3).to_string(index=False))
