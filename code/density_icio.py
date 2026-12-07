"""Network density and the import content of consumption for ~80 economies, 1995-2022 (OECD ICIO, 2025 edition).

Supervisor comment (Christian, Dec 2 2026): how does density differ across countries (and, here, over time)?
Input: the OECD ICIO 2025 edition, "SML" CSV files, one per year, saved by hand (OECD blocks automated downloads) as
  data_calibration/<period>_SML/<year>_SML.csv      (periods 1995-2000, 2001-2005, 2006-2010, 2011-2015, 2016-2022)
Layout: first column = row labels; industry rows/columns <CTRY>_<IND> (50 ISIC Rev.4 industries, 80 economies + ROW;
China and Mexico not split in SML); final-demand columns <CTRY>_<HFCE|NPISH|GGFC|GFCF|INVNT|DPABR>; rows TLS, VA, OUT.

For every economy c and year, with Z = intermediate flows (row = seller, column = buyer) and x = gross output (OUT):
  OH_c[i,j] = Z[c_j -> c_i] / x_i   (buyer i's cost share on domestic seller j; model convention)
  OF_c[i]   = sum over foreign sellers of Z[. -> c_i] / x_i
  betaH     = domestic household consumption (HFCE) by industry, normalized;  1 - wc = imported share of HFCE
Measures, at the ICIO resolution (suffix _N) and at the model's 3-sector aggregation (suffix _3; Resource = A01-B09,
Manufacturing = C10-C33, Services = D-T, as the Chile calibration in data_calibration/raw_chile_2023/):
  dom_int   x-weighted domestic intermediate share   w'OH1                      (aggregation-invariant)
  offdiag   cross-sector part of dom_int (3-sector only; the model's density dial scales these entries)
  own       own-sector part of dom_int (3-sector only)
  mult      output multiplier w'(I-OH)^-1 1
  imp_int   direct imported-input share w'OF;  imp_tot = w'(I-OH)^-1 OF;  inherit = 1 - imp_int/imp_tot
  m         import content of household consumption betaH'(I-OH)^-1 OF  (the theory's m, Prop. 2/3)
  d_mult    density-dial d at which the 3-sector Chile model has the same 3-sector multiplier (interpolated on
            results/density/density_dial_chile.csv; linear extrapolation outside d in [0, 2])
  bf        imported share of household consumption (model's BF_TOT, 1 - wc)
Output: results/density/icio_panel.csv (one row per economy-year; resumes: years already there are skipped).
Usage: python code/density_icio.py [years...]       (default: all years found; e.g. `python code/density_icio.py 2022`)
"""
import glob
import os
import re
import sys
import time

import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DC = os.path.join(ROOT, 'data_calibration')
OUT = os.path.join(ROOT, 'results', 'density', 'icio_panel.csv')
FD = {'HFCE', 'NPISH', 'GGFC', 'GFCF', 'INVNT', 'DPABR', 'NONRES', 'P33', 'DISC'}

files = {int(re.search(r'(\d{4})_SML\.csv$', f).group(1)): f
         for f in glob.glob(os.path.join(DC, '*_SML', '*_SML.csv'))}
years = [int(y) for y in sys.argv[1:]] or sorted(files)

dial = pd.read_csv(os.path.join(ROOT, 'results', 'density', 'density_dial_chile.csv'))


def d_of(mult):
    d, m = dial.d.to_numpy(), dial.mult.to_numpy()
    if mult < m[0]: return float(d[0] + (mult - m[0]) * (d[1] - d[0]) / (m[1] - m[0]))
    if mult <= m[-1]: return float(np.interp(mult, m, d))
    return float(d[-1] + (mult - m[-1]) * (d[-1] - d[-2]) / (m[-1] - m[-2]))


def sector3(ind):
    return 0 if ind[0] in 'AB' else (1 if ind[0] == 'C' else 2)


def measures(OH, OF, x, bh):
    n = len(x)
    w = x / x.sum()
    L = np.linalg.inv(np.eye(n) - OH)
    imp, tot = float(w @ OF), float(w @ L @ OF)
    return dict(dom_int=float(w @ OH.sum(1)), mult=float(w @ L @ np.ones(n)), imp_int=imp, imp_tot=tot,
                inherit=1 - imp / tot if tot > 0 else np.nan, m=float(bh @ L @ OF))


def one_year(year):
    t0 = time.time()
    raw = pd.read_csv(files[year], index_col=0)
    lab = [c for c in raw.columns if '_' in c and c.split('_', 1)[1] not in FD]
    lab = [c for c in lab if c in raw.index]
    Z = raw.loc[lab, lab].to_numpy(float)
    x = raw.loc['OUT', lab].to_numpy(float)
    ctry = np.array([c.split('_', 1)[0] for c in lab])
    ind = [c.split('_', 1)[1] for c in lab]
    rows = []
    for c in sorted(set(ctry) - {'ROW'}):
        i = ctry == c
        hcol = f'{c}_HFCE'
        hh = raw.loc[lab, hcol].to_numpy(float).clip(min=0) if hcol in raw.columns else np.zeros(len(lab))
        hd, hf = hh[i], hh[~i].sum()
        keep_c = x[i] > 1e-6                                  # drop industries with no output in c
        idx = np.where(i)[0][keep_c]
        xc = x[idx]
        Zd = Z[np.ix_(idx, idx)]                              # seller (row) -> buyer (column), domestic
        OH = (Zd / xc[None, :]).T                             # rows = buyer
        OF = Z[np.ix_(~i, idx)].sum(0) / xc
        bh = hd[keep_c] / hd[keep_c].sum()
        r = dict(country=c, year=year, N=len(idx), bf=hf / (hf + hd.sum()), x_total=xc.sum())
        r.update({f'{k}_N': v for k, v in measures(OH, OF, xc, bh).items()})
        # 3-sector aggregation (flows summed, shares over aggregated gross output)
        g = np.array([sector3(ind[k]) for k in idx])
        A = np.zeros((3, len(idx))); A[g, np.arange(len(idx))] = 1
        x3 = A @ xc
        Zd3 = A @ Zd @ A.T                                    # seller-sector x buyer-sector
        OH3 = (Zd3 / x3[None, :]).T
        OF3 = (A @ (OF * xc)) / x3
        bh3 = A @ bh
        m3 = measures(OH3, OF3, x3, bh3)
        w3 = x3 / x3.sum()
        m3.update(offdiag=float(w3 @ (OH3.sum(1) - np.diag(OH3))), own=float(w3 @ np.diag(OH3)),
                  d_mult=d_of(m3['mult']), w_res=w3[0], w_man=w3[1], w_svc=w3[2],
                  of_res=OF3[0], of_man=OF3[1], of_svc=OF3[2], own_man=OH3[1, 1])
        r.update({f'{k}_3': v for k, v in m3.items()})
        rows.append(r)
    print(f'{year}: {len(rows)} economies, {time.time() - t0:.0f}s', flush=True)
    return pd.DataFrame(rows)


if __name__ == '__main__':
    done = pd.read_csv(OUT) if os.path.exists(OUT) else pd.DataFrame(columns=['year'])
    for y in years:
        if y in set(done.year.astype(int)):
            print(f'{y}: already in {os.path.relpath(OUT, ROOT)}'); continue
        if y not in files:
            print(f'{y}: no file'); continue
        done = pd.concat([done, one_year(y)], ignore_index=True)
        done.sort_values(['year', 'country']).to_csv(OUT, index=False)
    pd.set_option('display.width', 220)
    last = done[done.year == done.year.max()]
    cols = ['country', 'dom_int_N', 'mult_N', 'mult_3', 'd_mult_3', 'offdiag_3', 'own_3', 'imp_tot_N', 'm_N', 'm_3', 'bf']
    print(f'\n== {int(done.year.max())}, sorted by the 3-sector multiplier')
    print(last.sort_values('mult_3', ascending=False)[cols].round(3).to_string(index=False))
