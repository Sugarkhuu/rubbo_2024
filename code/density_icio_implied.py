"""Model-implied best exchange-rate coefficient for every economy-year of the ICIO panel (2026-12-07).

Mapping: across the 14 variants of the Chilean model in results/density/features_summary.csv (density dial, own-sector
use, link removals, country swaps), the best phi_s of the moderate rule (phi_pi=5, phi_y=1) is close to linear in the
import content of household consumption m (Sec 8.4): phi_s ~ a + b m (OLS on the 14 variants). The mapping holds
everything except m at Chile's values (stickiness, shocks, household import share), so it is indicative; it is applied
only inside the range of m the variants span (in_support), and clipped at 0. The ICIO m is the 3-sector m_3 (the
model's aggregation).
Input: results/density/icio_panel.csv (code/density_icio.py), results/density/features_summary.csv.
Output: results/density/icio_implied.csv (+ printed summary used in the paper)."""
import os

import numpy as np
import pandas as pd

R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results', 'density')
f = pd.read_csv(os.path.join(R, 'features_summary.csv'))
p = pd.read_csv(os.path.join(R, 'icio_panel.csv'))
b, a = np.polyfit(f.m, f.phis_mod, 1)
r2 = np.corrcoef(f.m, f.phis_mod)[0, 1] ** 2
lo, hi = f.m.min(), f.m.max()
p['phis_impl'] = np.clip(a + b * p.m_3, 0, None)
p['in_support'] = p.m_3.between(lo, hi)
p[['country', 'year', 'm_3', 'm_N', 'mult_N', 'd_mult_3', 'phis_impl', 'in_support']].to_csv(
    os.path.join(R, 'icio_implied.csv'), index=False)

print(f'fit: phi_s = {a:.3f} + {b:.2f} m  (R2 {r2:.2f}, 14 variants, m in [{lo:.3f}, {hi:.3f}])')
y = p[p.year == 2022]
print(f'2022: {y.in_support.sum()} of {len(y)} economies inside the support; below {(y.m_3 < lo).sum()}, above {(y.m_3 > hi).sum()}')
for yr in [1995, 2008, 2019, 2022]:
    z = p[p.year == yr]
    print(f'{yr}: median m_3 {z.m_3.median():.3f}; median implied phi_s {z.phis_impl.median():.2f}; '
          f'share of economies with implied phi_s >= Chile-model 0.20: {(z.phis_impl >= 0.2).mean():.2f}; '
          f'inside support {z.in_support.mean():.2f}')
for c in ['CHL', 'KOR', 'CZE']:
    s = p[p.country == c].set_index('year')
    print(c, ' '.join(f'{yr}:{s.loc[yr, "phis_impl"]:.2f}{"" if s.loc[yr, "in_support"] else "*"}' for yr in [1995, 2000, 2008, 2015, 2019, 2022]))
print('(* = outside the support of the mapping)')
