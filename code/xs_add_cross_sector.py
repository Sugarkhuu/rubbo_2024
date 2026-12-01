"""Cross-sector term of the welfare loss from the markup-gap covariances of code/xs_cov_point.m, with each scenario's
own shares (<csv>_params.csv), using the quadratic forms of code/cross_sector_welfare.py (as in
code/cross_sector_welfare_flex.py). Adds a column `xs` (x1e-4) to the covariance file.
Usage: python code/xs_add_cross_sector.py results/xs/<file>.csv   -> writes results/xs/<file>_xs.csv"""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cross_sector_welfare import BH, BF_TOT, ETA, phi_C_quadratic, phi_s_quadratic  # noqa: E402


def xs_term(cov, alpha, oh, of):
    lam = BH @ np.linalg.inv(np.eye(3) - oh)
    x = phi_C_quadratic(cov, (1 - BF_TOT) * BH, BF_TOT, ETA) + sum(
        lam[i] * phi_s_quadratic(cov, np.array([alpha[i], *oh[i], of[i]])) for i in range(3))
    return 0.5 * 1e4 * x


def add(path):
    c = pd.read_csv(path)
    p = pd.read_csv(path[:-4] + '_params.csv').drop_duplicates('scen', keep='last').set_index('scen')
    out = []
    for _, r in c.iterrows():
        if r.status != 0:
            out.append(np.nan); continue
        s = p.loc[r.scen]
        cov = np.array([[r.c11, r.c12, r.c13], [r.c12, r.c22, r.c23], [r.c13, r.c23, r.c33]])
        oh = np.array([[s.oh11, s.oh12, s.oh13], [s.oh21, s.oh22, s.oh23], [s.oh31, s.oh32, s.oh33]])
        out.append(xs_term(cov, [s.a1, s.a2, s.a3], oh, [s.of1, s.of2, s.of3]))
    c['xs'] = out
    c.to_csv(path[:-4] + '_xs.csv', index=False)
    return c


if __name__ == '__main__':
    print(add(sys.argv[1])[['scen', 'regime', 'phi_pi', 'phi_y', 'phi_s', 'xs']].head(12).to_string(index=False))
