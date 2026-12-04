"""Structural metrics of the density-feature scenarios (code/drive_density_features.sh) and of the density dial.
For each scenario (Chile 3-sector model with Omega^H / Omega^F modified as in code/density_rule_point.m):
  mult   output multiplier w'(I-OH)^-1 1 (Chile gross-output weights)
  dom_int, offdiag  domestic intermediate share, of which cross-sector
  m      lambda'OF, lambda' = betaH'(I-OH)^-1: import content of consumption (theory: the index residual
         m~ = (1-wc) + wc m, Prop. 2, so m is the only network statistic in the exchange-rate cost-push of the
         divine-coincidence index)
  inherit  share of m that is inherited through the domestic network = 1 - betaH'OF / m
  Gamma  import-price loading of each sector's Phillips curve (Prop. 1)
Output: results/density/features_metrics.csv"""
import os
import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys; sys.path.insert(0, os.path.join(ROOT, 'code'))
from density_across_countries import mod_params  # noqa: E402  (runs that script's prints too)

W = pd.read_csv(os.path.join(ROOT, 'results', 'density', 'density_across_countries.csv'))
OHc, OFc, BH, BF = mod_params(os.path.join(ROOT, 'open_economy_network_chile_managed.mod'))
OHk, OFk, _, _ = mod_params(os.path.join(ROOT, 'open_economy_network_korea_managed.mod'))
OHz, OFz, _, _ = mod_params(os.path.join(ROOT, 'open_economy_network_czechia_managed.mod'))
# Chile gross-output weights at 3 sectors (as in density_across_countries.py)
import json
d = json.load(open(os.path.join(ROOT, 'data_calibration', 'chile2023_calibration_full_results.json')))
go = d['gross_output_bnCLP2023']; go = np.array([go[s] for s in d['sector_names']]) if isinstance(go, dict) else np.array(go)
cat = np.array(d['category_of_sector']); w = np.array([go[cat == c].sum() for c in range(3)]); w = w / w.sum()

delta = np.array([0.90, 0.31, 0.16]); disc = 0.99
dh = delta * (1 - disc * (1 - delta)) / (1 - disc * delta * (1 - delta)); D = np.diag(dh); I = np.eye(3)
wc = 1 - BF


def scale(OH, diag=1.0, rho=1.0, links=()):
    X = np.diag(np.diag(OH)) * diag + (OH - np.diag(np.diag(OH))) * rho
    for (i, j, v) in links: X[i - 1, j - 1] *= v
    return X


S = [('chile_d1', 'data (d=1)', OHc, OFc)]
for dd in [0, 0.5, 1.5, 2]: S.append((f'chile_d{dd:g}', f'dial d={dd:g}', scale(OHc, rho=dd), OFc))
S += [('chile_diag0', 'no own-sector use', scale(OHc, diag=0), OFc),
      ('chile_diag2', 'own-sector use x2', scale(OHc, diag=2), OFc),
      ('chile_svcfrom0', 'Services buys no goods', scale(OHc, links=[(3, 1, 0), (3, 2, 0)]), OFc),
      ('chile_tosvc0', 'goods buy no Services', scale(OHc, links=[(1, 3, 0), (2, 3, 0)]), OFc),
      ('chile_goods0', 'no Resource-Manuf. links', scale(OHc, links=[(1, 2, 0), (2, 1, 0)]), OFc),
      ('chile_ohKR', "Korea's Omega^H", OHk, OFc), ('chile_ofKR', "Korea's Omega^F", OHc, OFk),
      ('chile_ohCZ', "Czechia's Omega^H", OHz, OFc), ('chile_ofCZ', "Czechia's Omega^F", OHc, OFz)]
rows = []
for scen, lab, OH, OF in S:
    L = np.linalg.inv(I - OH); lam = BH @ L; alpha = 1 - OH.sum(1) - OF
    M = I - D @ OH - wc * D @ np.outer(alpha, BH)
    Gam = np.linalg.inv(M) @ D @ (OF + (1 - wc) * alpha)
    m = lam @ OF
    rows.append(dict(scen=scen, label=lab, mult=w @ L @ np.ones(3), dom_int=w @ OH.sum(1),
                     offdiag=w @ (OH.sum(1) - np.diag(OH)), m=m, mtilde=(1 - wc) + wc * m,
                     inherit=1 - BH @ OF / m, G1=Gam[0], G2=Gam[1], G3=Gam[2]))
df = pd.DataFrame(rows)
df.to_csv(os.path.join(ROOT, 'results', 'density', 'features_metrics.csv'), index=False)
print('\n== density features: structural metrics'); print(df.round(3).to_string(index=False))
