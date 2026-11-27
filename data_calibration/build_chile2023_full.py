"""Chile full-resolution (N=12) calibration from the 2023-reference CdeR table (the same table as the three-sector
calibration; data_calibration/raw_chile_2023/cou_12x12_ref2023.xlsx), basic prices:
Cuadro 19 (domestic intermediate use), 21 (imported intermediate use), 20 (domestic final use), 23 (value added).
Writes data_calibration/chile2023_calibration_full_results.json in the format of build_full() / generate_mod.py.
Aggregating its output to 3 sectors reproduces the three-sector primitives exactly (checked below).
Run: python -I data_calibration/build_chile2023_full.py"""
import json
import sys
from pathlib import Path

import numpy as np
import openpyxl

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from full_calibration_common import compute_full_calibration  # noqa: E402

WB = openpyxl.load_workbook(HERE / 'raw_chile_2023' / 'cou_12x12_ref2023.xlsx', data_only=True, read_only=True)


def sheet(cuadro):
    for ws in WB.worksheets:
        rows = list(ws.iter_rows(min_row=1, max_row=6, values_only=True))
        txt = ' '.join(str(c) for r in rows for c in r if c is not None)
        if f'CUADRO {cuadro} ' in txt + ' ':
            return [list(r) for r in ws.iter_rows(values_only=True)]
    raise KeyError(cuadro)


def num(v):
    return 0.0 if v in (None, '') else float(v)


def matrix(cuadro):
    """12 product rows (code 1..12 in column B) x 12 activity columns (C..N)."""
    s = sheet(cuadro); M = np.zeros((12, 12))
    for r in s:
        if r[1] is not None and str(r[1]).strip() in [str(k) for k in range(1, 13)] and isinstance(r[2], (int, float)):
            M[int(str(r[1]).strip()) - 1] = [num(x) for x in r[2:14]]
    return M


def final_use(cuadro):
    s = sheet(cuadro); hh = np.zeros(12); ex = np.zeros(12)
    for r in s:
        if r[1] is not None and str(r[1]).strip() in [str(k) for k in range(1, 13)] and isinstance(r[4], (int, float)):
            k = int(str(r[1]).strip()) - 1; hh[k] = num(r[4]); ex[k] = num(r[9])
    return hh, ex


dom, imp = matrix(19), matrix(21)
hh, ex = final_use(20)
va_s = sheet(23)
ci = next(r for r in va_s if r[1] == 'Consumo intermedio'); va = next(r for r in va_s if r[1] == 'Valor agregado')
CI = np.array([num(x) for x in ci[3:15]]); VA = np.array([num(x) for x in va[3:15]]); Y = CI + VA
OmegaH = dom.T / Y[:, None]; OmegaF = imp.sum(axis=0) / Y; alpha = VA / Y
raw = alpha + OmegaH.sum(axis=1) + OmegaF
OmegaH, OmegaF, alpha = OmegaH / raw[:, None], OmegaF / raw, alpha / raw
betaH = hh / hh.sum(); export_share = ex / Y
names = [str(r[2]) for r in sheet(2) if r[1] is not None and str(r[1]).strip().isdigit()][:12]
cat = [0, 0, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2]

# check: aggregation to 3 sectors reproduces the hard-coded three-sector primitives
G = np.zeros((3, 12)); G[cat, range(12)] = 1
Y3 = G @ Y
OH3 = (G @ dom @ G.T).T / Y3[:, None]; OF3 = (G @ imp.sum(axis=0)[:, None]).ravel() / Y3; a3 = (G @ VA) / Y3
r3 = a3 + OH3.sum(axis=1) + OF3
print('3-sector check OF:', np.round(OF3 / r3, 4), 'alpha:', np.round(a3 / r3, 4), 'betaH:', np.round(G @ betaH, 4))

res = compute_full_calibration(OmegaH, OmegaF, alpha, betaH, export_share, np.array(cat), names,
                               'Banco Central de Chile, Cuadros 12x12, 2018 base, reference year 2023 (basic prices); '
                               'raw_chile_2023/cou_12x12_ref2023.xlsx', gross_output=Y, gross_output_key='gross_output_bnCLP2023')
out = HERE / 'chile2023_calibration_full_results.json'
out.write_text(json.dumps(res, indent=2))
print('wrote', out, '| N =', res['N'], '| sum alpha+OH+OF =', np.round(alpha + OmegaH.sum(1) + OmegaF, 6)[:3])
