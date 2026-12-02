"""Network density for ~76 countries from the OECD ICIO tables (supervisor comment, Dec 2 2026).

The OECD site blocks automated downloads: download one year by hand from http://oe.cd/icio (CSV edition, e.g. the
2023 release, file like 2020.csv inside the 2016-2020 zip) and save it as data_calibration/icio/<year>.csv.
UNTESTED against the real file (written without it): the parser assumes the ICIO CSV layout -- first column holds
row labels, intermediate rows/columns are labelled <CTRY>_<INDUSTRY> (e.g. CHL_C10T12), the gross-output row is
'OUT', final-demand columns are <CTRY>_<HFCE|NPISH|GGFC|GFCF|INVNT|DPABR|...>. Check the printed counts first.

For every country c, with its own N industries (Z = intermediate flows, x = gross output):
  OH_c = Z[c->c] / x_c (buyer's cost shares from domestic sellers), OF_c = sum over foreign sellers / x_c
  dom_int  = x-weighted domestic intermediate share  (same definition as code/density_across_countries.py)
  imp_int, imp_tot = w'(I-OH)^-1 OF, inherit = 1 - imp_int/imp_tot, mult = w'(I-OH)^-1 1
  d_mult   = density-dial value d at which the 3-sector Chile model has the same output multiplier
             (interpolated on results/density/density_dial_chile.csv; extrapolated linearly beyond d=2)
Output: results/density/density_icio_<year>.csv (+ a ranked print).
Usage: python code/density_icio.py 2020
"""
import os
import sys

import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD = {'HFCE', 'NPISH', 'GGFC', 'GFCF', 'INVNT', 'DPABR', 'NONRES', 'FD', 'P33', 'DISC'}

year = sys.argv[1] if len(sys.argv) > 1 else '2020'
raw = pd.read_csv(os.path.join(ROOT, 'data_calibration', 'icio', f'{year}.csv'), index_col=0)
lab = [c for c in raw.columns if '_' in c and c.split('_', 1)[1] not in FD and c.split('_', 1)[0] != 'OUT']
lab = [c for c in lab if c in raw.index]
print(f'{len(lab)} country-industry pairs, {len({c.split("_")[0] for c in lab})} countries')
Z = raw.loc[lab, lab].to_numpy(float)
x = raw.loc['OUT', lab].to_numpy(float)
ctry = np.array([c.split('_', 1)[0] for c in lab])

dial = pd.read_csv(os.path.join(ROOT, 'results', 'density', 'density_dial_chile.csv'))


def d_of(mult):
    d, m = dial.d.to_numpy(), dial.mult.to_numpy()
    if mult <= m[-1]: return float(np.interp(mult, m, d))
    return float(d[-1] + (mult - m[-1]) * (d[-1] - d[-2]) / (m[-1] - m[-2]))


rows = []
for c in sorted(set(ctry)):
    if c in ('ROW',): continue
    i = ctry == c
    keep = i & (x > 1e-6)
    xc = x[keep]
    OH = Z[np.ix_(keep, keep)] / xc[None, :]          # column = buyer: cost share of buyer j on seller i
    OH = OH.T                                         # rows = buyer (model convention OH_ij = buyer i, seller j)
    OF = Z[np.ix_(~i, keep)].sum(0) / xc
    w = xc / xc.sum()
    L = np.linalg.inv(np.eye(len(xc)) - OH)
    imp = float(w @ OF); tot = float(w @ L @ OF); mult = float(w @ L @ np.ones(len(xc)))
    rows.append(dict(country=c, N=int(keep.sum()), dom_int=float(w @ OH.sum(1)), imp_int=imp, imp_tot=tot,
                     inherit=1 - imp / tot, mult=mult, d_mult=d_of(mult)))
df = pd.DataFrame(rows).sort_values('dom_int')
out = os.path.join(ROOT, 'results', 'density'); os.makedirs(out, exist_ok=True)
df.to_csv(os.path.join(out, f'density_icio_{year}.csv'), index=False)
print(df.round(3).to_string(index=False))
