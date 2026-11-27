"""Cross-sector term of the welfare loss at the baseline rule (data share of imported consumption), from the
shock-by-shock markup-gap covariances of code/cross_sector_point.m (results/regime_campaign/cross_sector_cov.csv),
using the quadratic forms of code/cross_sector_welfare.py. Compared with the output-gap + within-sector totals of the
regime campaign (flexible-price and closed-economy gap). Run: python code/cross_sector_welfare_flex.py"""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cross_sector_welfare import ALPHA, OH, OF, BH, BF_TOT, ETA, phi_C_quadratic, phi_s_quadratic  # noqa: E402
from analysis_regime_campaign import load, loss  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
c = pd.read_csv(os.path.join(ROOT, 'results', 'regime_campaign', 'cross_sector_cov.csv'))
lam = BH @ np.linalg.inv(np.eye(3) - OH)
d = load()
for reg, ps in [('float', 0.0), ('managed', 0.3), ('peg', 0.0)]:
    e = c[(c.regime == ('peg' if reg == 'peg' else 'managed')) & ((c.phi_s - ps).abs() < 1e-6)]
    s = e[['c11', 'c22', 'c33', 'c12', 'c13', 'c23']].sum()
    cov = np.array([[s.c11, s.c12, s.c13], [s.c12, s.c22, s.c23], [s.c13, s.c23, s.c33]])
    x = phi_C_quadratic(cov, (1 - BF_TOT) * BH, BF_TOT, ETA) + sum(lam[i] * phi_s_quadratic(cov, np.array([ALPHA[i], *OH[i], OF[i]])) for i in range(3))
    x *= 0.5 * 1e4   # 0.5: the overall 1/2 in front of the welfare bracket (as in cross_sector_welfare.py)
    tn, to = loss(d, 'base', reg), loss(d, 'base', reg, gap='old')
    print(f'{reg:8s} cross-sector term {x:.2f}  | +{100 * x / tn:.1f}% of flex total {tn:.2f}, +{100 * x / to:.1f}% of closed total {to:.2f}')
