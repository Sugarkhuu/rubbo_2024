"""Full welfare decomposition at the baseline rule (draft_slides, Results I): output gap + within-sector (results/flex_gap_by_shock.csv)
+ cross-sector term (results/regime_campaign/cross_sector_cov.csv), by shock group and regime. Run: python code/cross_sector_by_shock.py"""
import os, sys
import numpy as np, pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT + '/code')
from cross_sector_welfare import ALPHA, OH, OF, BH, BF_TOT, ETA, phi_C_quadratic, phi_s_quadratic
c = pd.read_csv(ROOT + '/results/regime_campaign/cross_sector_cov.csv')
w = pd.read_csv(ROOT + '/results/flex_gap_by_shock.csv')
lam = BH @ np.linalg.inv(np.eye(3) - OH)
grp = {'eps_a1': 'Prod', 'eps_a2': 'Prod', 'eps_a3': 'Prod', 'eps_pF': 'Imp', 'eps_D': 'XD', 'eps_pX': 'XD', 'eps_rp': 'RP'}
for reg, ps in [('float', 0.0), ('managed', 0.3), ('peg', 0.0)]:
    e = c[(c.regime == ('peg' if reg == 'peg' else 'managed')) & ((c.phi_s - ps).abs() < 1e-6)]
    out = {}
    for _, r in e.iterrows():
        cov = np.array([[r.c11, r.c12, r.c13], [r.c12, r.c22, r.c23], [r.c13, r.c23, r.c33]])
        x = phi_C_quadratic(cov, (1 - BF_TOT) * BH, BF_TOT, ETA) + sum(lam[i] * phi_s_quadratic(cov, np.array([ALPHA[i], *OH[i], OF[i]])) for i in range(3))
        out[r.shock] = 0.5e4 * x
    ww = w[w.regime == reg].set_index('shock')
    tot = {}
    for k, g in grp.items():
        tot.setdefault(g, [0, 0, 0])
        tot[g][0] += ww.loc[k, 'W_gap_new']; tot[g][1] += ww.loc[k, 'W_within']; tot[g][2] += out[k]
    print(reg)
    for g, v in tot.items():
        print(f'  {g:5s} gap {v[0]:7.2f} within {v[1]:7.2f} cross {v[2]:6.2f}  sum {sum(v):7.2f}')
    T = np.sum(list(tot.values()), axis=0)
    print(f'  TOTAL gap {T[0]:7.2f} within {T[1]:7.2f} cross {T[2]:6.2f}  sum {T.sum():7.2f}')
