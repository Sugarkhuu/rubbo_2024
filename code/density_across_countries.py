"""Network density across countries (supervisor comment, Dec 2 2026).

Reads the 3-sector primitives from the country .mod files (the ones the model uses) and the full-resolution IO
calibrations from data_calibration/*_full_results.json, and reports, gross-output weighted:
  dom_int   domestic intermediate cost share  sum_i w_i sum_j OH_ij   (aggregation-invariant)
  offdiag   cross-sector domestic intermediate share sum_i w_i sum_{j!=i} OH_ij  (3-sector only)
  d_eq      offdiag / Chile's offdiag: where the country sits on the model's density dial d
            (the dial scales the off-diagonal OH entries of the Chile model)
  d_mult    d at which the Chile 3-sector model has the country's output multiplier (counts diagonal flows too)
  imp_int   direct imported-input share  sum_i w_i OF_i
  imp_tot   total (direct + network-inherited) import content  w'(I-OH)^-1 OF
  inherit   share of total import content inherited through the domestic network = 1 - imp_int/imp_tot
  mult      output multiplier  w'(I-OH)^-1 1
  m         lambda'OF with household Domar weights lambda' = betaH'(I-OH)^-1 (the theory's m; Chile 0.158)
Output: results/density/density_across_countries.csv
"""
import json, re, os
import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DC = os.path.join(ROOT, 'data_calibration')


def mod_params(path):
    txt = open(path, encoding='utf-8', errors='ignore').read()
    get = lambda n: float(re.search(r'(?<![A-Za-z0-9_])' + n + r'\s*=\s*([\d.]+)\s*;', txt).group(1))
    OH = np.array([[get(f'OH{i}{j}') for j in (1, 2, 3)] for i in (1, 2, 3)])
    OF = np.array([get(f'OF{i}') for i in (1, 2, 3)])
    BH = np.array([get(f'BH{i}') for i in (1, 2, 3)])
    return OH, OF, BH / BH.sum(), get('BF_TOT')


def metrics(OH, OF, BH, w):
    w = np.asarray(w, float) / np.sum(w)
    N = len(OF)
    L = np.linalg.inv(np.eye(N) - OH)
    dom = float(w @ OH.sum(1))
    off = float(w @ (OH.sum(1) - np.diag(OH)))
    imp = float(w @ OF)
    tot = float(w @ L @ OF)
    lam = BH @ L
    return dict(dom_int=dom, offdiag=off, imp_int=imp, imp_tot=tot, inherit=1 - imp / tot,
                mult=float(w @ L @ np.ones(N)), m=float(lam @ OF))


def full(name, gokey):
    d = json.load(open(os.path.join(DC, f'{name}_calibration_full_results.json')))
    OH = np.array(d['OmegaH']); OF = np.array(d['OmegaF']); BH = np.array(d['betaH'])
    go = d[gokey]
    go = np.array([go[s] for s in d['sector_names']]) if isinstance(go, dict) else np.array(go)
    cat = np.array(d['category_of_sector'])
    go3 = np.array([go[cat == c].sum() for c in range(3)])
    return OH, OF, BH / BH.sum(), go, go3


rows = []
# full-resolution files (also give 3-category gross-output weights for the 3-sector models)
fulls = {}
for c, key in [('chile2023', 'gross_output_bnCLP2023'), ('korea', None), ('czechia', None)]:
    jn = os.path.join(DC, f'{c}_calibration_full_results.json')
    d = json.load(open(jn))
    if key is None:
        key = [k for k in d if k.startswith('gross_output')][0]
    fulls[c] = full(c, key)

go3 = {'chile': fulls['chile2023'][4], 'korea': fulls['korea'][4], 'czechia': fulls['czechia'][4]}
for c in ['chile', 'korea', 'czechia']:
    OH, OF, BH, bf = mod_params(os.path.join(ROOT, f'open_economy_network_{c}_managed.mod'))
    r = metrics(OH, OF, BH, go3[c]); r.update(country=c, resolution='3-sector', N=3, BF_TOT=bf)
    rows.append(r)
for c, lab in [('chile2023', 'chile'), ('korea', 'korea'), ('czechia', 'czechia')]:
    OH, OF, BH, go, _ = fulls[c]
    r = metrics(OH, OF, BH, go); r.update(country=lab, resolution='full', N=len(OF), BF_TOT=np.nan)
    r['offdiag'] = np.nan
    rows.append(r)

df = pd.DataFrame(rows)
ch = df[(df.country == 'chile') & (df.resolution == '3-sector')].iloc[0]
df['d_eq'] = df.offdiag / ch.offdiag
df['dom_int_rel'] = df.dom_int / df[(df.country == 'chile') & (df.resolution == df.resolution)].dom_int.values[0]
for res in ['3-sector', 'full']:
    base = df[(df.country == 'chile') & (df.resolution == res)].dom_int.values[0]
    df.loc[df.resolution == res, 'dom_int_rel'] = df.loc[df.resolution == res, 'dom_int'] / base

# Chile model along the density dial, for reference (same primitives as flexgap_rule_point.m)
OH_diag = np.array([0.0750, 0.2022, 0.2661])
OH_off = np.array([[0, 0.1526, 0.1932], [0.0991, 0, 0.1453], [0.0018, 0.0581, 0]])
OF_k = np.array([0.0767, 0.1945, 0.0704])
OHc, _, BHc, _ = mod_params(os.path.join(ROOT, 'open_economy_network_chile_managed.mod'))
dial = []
for dd in [0, 0.5, 1, 1.5, 2]:
    r = metrics(np.diag(OH_diag) + dd * OH_off, OF_k, BHc, go3['chile']); r.update(d=dd); dial.append(r)
dial = pd.DataFrame(dial)
df['d_mult'] = np.interp(df.mult, dial.mult, dial.d)

out = os.path.join(ROOT, 'results', 'density'); os.makedirs(out, exist_ok=True)
cols = ['country', 'resolution', 'N', 'dom_int', 'dom_int_rel', 'offdiag', 'd_eq', 'd_mult', 'imp_int', 'imp_tot', 'inherit',
        'mult', 'm', 'BF_TOT']
df[cols].to_csv(os.path.join(out, 'density_across_countries.csv'), index=False)
dial[['d', 'dom_int', 'offdiag', 'imp_int', 'imp_tot', 'inherit', 'mult', 'm']].to_csv(
    os.path.join(out, 'density_dial_chile.csv'), index=False)
pd.set_option('display.width', 200)
print(df[cols].round(3).to_string(index=False))
print('\nChile model along the dial d:')
print(dial[['d', 'dom_int', 'offdiag', 'imp_tot', 'inherit', 'mult', 'm']].round(3).to_string(index=False))
