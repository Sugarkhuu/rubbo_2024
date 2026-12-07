"""Utility-based second-order welfare (code/welfare_point.m, results/welfare2/welfare.csv) against the quadratic loss
(results/density/sens_grid_long.csv, full loss). Utility-based loss of a rule = (1-beta)*(W_flex - W_rule)*1e4, in the
same units as the quadratic loss (x1e-4 of steady-state consumption per quarter). Per shock and total; writes
results/welfare2/compare.csv and prints the main comparison."""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from analysis_sensitivity import load as sload, losses  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
w = pd.read_csv(os.path.join(ROOT, 'results', 'welfare2', 'welfare.csv'))
GROUP = {'eps_a1': 'prod', 'eps_a2': 'prod', 'eps_a3': 'prod', 'eps_pF': 'imp', 'eps_D': 'exp', 'eps_pX': 'exp',
         'eps_rp': 'rp', 'all': 'all'}
w['grp'] = w.shock.map(GROUP)
rows = []
lg, P, SS = sload()
PEG_Q = {0: 74.6, 1: 106.0, 2: 195.6}     # full loss at the baseline rule (Table netstick)
for d in (0, 1, 2):
    e = w[(w.scen == f'd{d}')]
    fl = e[e['mode'] == 'flex'].set_index('shock').W
    beta = e.beta.iloc[0]
    u = e[e['mode'] != 'flex'].copy()
    u['U'] = [(1 - beta) * (fl[s] - x) * 1e4 for s, x in zip(u.shock, u.W)]
    ug = u.groupby(['mode', 'phi_pi', 'phi_y', 'phi_s', 'grp']).U.sum().unstack('grp')
    ug['all'] = u[u.shock == 'all'].set_index(['mode', 'phi_pi', 'phi_y', 'phi_s']).U
    q = losses(lg[lg.scen == f'sens_d{d}'], P.loc[f'sens_d{d}'], SS.loc[f'sens_d{d}'])
    q = q.set_index(['phi_pi', 'phi_y', 'phi_s']).W
    for (mode, pi, y, ps), r in ug.iterrows():
        Q = PEG_Q[d] if mode == 'peg' else q.get((round(pi, 4), round(y, 4), round(ps, 4)), np.nan)
        rows.append(dict(d=d, mode=mode, phi_pi=pi, phi_y=y, phi_s=ps, U=r['all'], U_prod=r.get('prod'),
                         U_imp=r.get('imp'), U_exp=r.get('exp'), U_rp=r.get('rp'), Q=Q))
c = pd.DataFrame(rows)
c.to_csv(os.path.join(ROOT, 'results', 'welfare2', 'compare.csv'), index=False)
pd.set_option('display.width', 200)
print(c.round(2).to_string(index=False))
print('\nSummary (utility U vs quadratic Q):')
for d in (0, 1, 2):
    e = c[c.d == d]
    fl = e[(e['mode'] == 'managed') & (e.phi_pi == 1.5) & (e.phi_s == 0)].iloc[0]
    pg = e[e['mode'] == 'peg'].iloc[0]
    out = [f'd={d}: peg/float U {pg.U / fl.U:.2f} (Q {pg.Q / fl.Q:.2f})']
    for pi, y in [(1.5, 0.5), (5, 1), (20, 0), (50, 0)]:
        s = e[(e['mode'] == 'managed') & (e.phi_pi == pi) & (e.phi_y == y)]
        bu = s.loc[s.U.idxmin()]; bq = s.loc[s.Q.idxmin()]
        u0 = s[s.phi_s == 0].U.iloc[0]; q0 = s[s.phi_s == 0].Q.iloc[0]
        out.append(f'({pi:g},{y:g}): best phi_s U {bu.phi_s:g} gain {u0 - bu.U:.2f} [{u0:.2f}->{bu.U:.2f}] | '
                   f'Q {bq.phi_s:g} gain {q0 - bq.Q:.2f} [{q0:.2f}->{bq.Q:.2f}]')
    print('\n  '.join(out))
