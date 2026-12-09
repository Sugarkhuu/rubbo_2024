"""Openness vs density: two forces behind the best exchange-rate coefficient (2026-12-09).

Step 1 (model). Fit the best phi_s of the moderate rule (phi_pi=5, phi_y=1) across Chile-model runs that move density
and openness separately:
    phi_s ~ a + b_f * bf + b_m * m + c * d
  bf                      imported share of household consumption (openness of consumption)
  m                       import content of domestic consumption, betaH'(I-OH)^-1 OF (imported INPUTS, carried
                          through the network; the theory's m, Prop. 2/3)
  d                       density on the Chile dial, matched on the 3-sector output multiplier (d_mult)
  (A one-index version with mt = bf + (1-bf) m, the theory's m~, fits worse (R2 0.92) and misses Korea/Czechia out of
  sample (0.27 vs 0.40): imported inputs and imported consumption do not act alike. It is printed for reference.)
  runs: density dial d=0..2 (5 points; m rises with d), dial with m held at 0.158 (d=0, 2), lower openness
  (imported inputs AND consumption x0.5, x0.25 at d=1), 9 network variants (own-sector use, link removals, Korea /
  Czechia matrices).  c is the effect of density BEYOND m: density also raises m, which enters through b.
  Out of sample: the Korea and Czechia models at their own data (best phi_s 0.40 both).
Step 2 (data). For every economy in the OECD ICIO panel, split the change in the fitted phi_s between two years:
    d phi = b_f * d bf + b_m * d m + c * d d
    m = imp_int * A * k:  imp_int = x-weighted direct imported-input share (openness of production),
                          A = imp_tot / imp_int = network amplification of imported inputs (density),
                          k = m / imp_tot = household vs output weighting (consumption mix)
    d m split by log-mean (LMDI) weights: exact.
  Openness = bf + imp_int terms; density = A term + c * d d; mix = k term.
Input: results/density/{features_summary,summary_fine,sens_summary,icio_panel,density_dial_chile}.csv
Output: results/density/two_forces_fit.txt, two_forces_panel.csv (economy x period decomposition), printed tables.
"""
import os

import numpy as np
import pandas as pd

R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results', 'density')
BF = 0.2236                                                     # Chile household import share (BF_TOT)
dial = pd.read_csv(os.path.join(R, 'density_dial_chile.csv'))


def d_of(mult):
    d, m = dial.d.to_numpy(), dial.mult.to_numpy()
    if mult < m[0]: return float(d[0] + (mult - m[0]) * (d[1] - d[0]) / (m[1] - m[0]))
    if mult <= m[-1]: return float(np.interp(mult, m, d))
    return float(d[-1] + (mult - m[-1]) * (d[-1] - d[-2]) / (m[-1] - m[-2]))


# ---------- step 1: model runs ----------
f = pd.read_csv(os.path.join(R, 'features_summary.csv'))
runs = pd.DataFrame(dict(scen=f.scen, label=f.label, m=f.m, bf=BF, d=[d_of(x) for x in f.mult], phis=f.phis_mod))
sf = pd.read_csv(os.path.join(R, 'summary_fine.csv')).set_index('scen')
m_data = float(f.set_index('scen').loc['chile_d1', 'm'])
for s, d in [('chile_d0_mfix', 0.0), ('chile_d2_mfix', 2.0)]:
    runs.loc[len(runs)] = [s, f'dial d={d:g}, m fixed', m_data, BF, d, sf.loc[s, 'phis_mod']]
ss = pd.read_csv(os.path.join(R, 'sens_summary.csv'))
ss = ss[ss.variant == 'base'].set_index('scen')
for s, k in [('sens_d1_pt50', 0.5), ('sens_d1_pt25', 0.25)]:       # OF and bf both scaled by k (m linear in OF)
    runs.loc[len(runs)] = [s, f'imports x{k:g}', k * m_data, k * BF, 1.0, ss.loc[s, 'phis_mod']]
runs['mt'] = runs.bf + (1 - runs.bf) * runs.m
X1 = np.column_stack([np.ones(len(runs)), runs.mt, runs.d])
c1, *_ = np.linalg.lstsq(X1, runs.phis, rcond=None)
r2_mt = 1 - ((runs.phis - X1 @ c1) ** 2).sum() / ((runs.phis - runs.phis.mean()) ** 2).sum()
X = np.column_stack([np.ones(len(runs)), runs.bf, runs.m, runs.d])
coef, *_ = np.linalg.lstsq(X, runs.phis, rcond=None)
a, bf_, bm, c = coef
runs['fit'] = X @ coef
r2 = 1 - ((runs.phis - runs.fit) ** 2).sum() / ((runs.phis - runs.phis.mean()) ** 2).sum()
b1, a1 = np.polyfit(runs.mt, runs.phis, 1)
r2_1 = np.corrcoef(runs.mt, runs.phis)[0, 1] ** 2
# out of sample: Korea (BF 0.10 assumed, m .213, multiplier-matched d 1.5), Czechia (BF .1525, m .281, d 1.07)
oos = pd.DataFrame(dict(country=['Korea', 'Czechia'], bf=[0.10, 0.1525], m=[0.213, 0.281], d=[1.5, 1.07],
                        model=[0.40, 0.40]))
oos['mt'] = oos.bf + (1 - oos.bf) * oos.m
oos['fit'] = a + bf_ * oos.bf + bm * oos.m + c * oos.d
oos['fit_mt'] = c1[0] + c1[1] * oos.mt + c1[2] * oos.d
lines = [f'fit over {len(runs)} Chile-model runs: phi_s = {a:.3f} {bf_:+.3f} bf {bm:+.3f} m {c:+.3f} d   (R2 {r2:.2f})',
         f'  one index: phi_s = {c1[0]:.3f} + {c1[1]:.3f} mt + {c1[2]:.3f} d (R2 {r2_mt:.2f}; out of sample '
         + ', '.join(f'{r.country} {r.fit_mt:.2f}' for r in oos.itertuples()) + ')',
         f'  mt alone: phi_s = {a1:.3f} + {b1:.3f} mt (R2 {r2_1:.2f});  m range [{runs.m.min():.3f}, '
         f'{runs.m.max():.3f}], bf range [{runs.bf.min():.3f}, {runs.bf.max():.3f}], d range [{runs.d.min():.2f}, {runs.d.max():.2f}]',
         '  out of sample: ' + '; '.join(f'{r.country} fit {r.fit:.2f} vs model {r.model:.2f} (mt {r.mt:.3f}, d {r.d:.2f})'
                                       for r in oos.itertuples()),
         '  runs:', runs[['label', 'bf', 'm', 'mt', 'd', 'phis', 'fit']].round(3).to_string(index=False)]

# ---------- step 2: ICIO panel ----------
p = pd.read_csv(os.path.join(R, 'icio_panel.csv'))
p = p.assign(mt=p.bf + (1 - p.bf) * p.m_3, A=p.imp_tot_3 / p.imp_int_3, k=p.m_3 / p.imp_tot_3)
p['phis'] = a + bf_ * p.bf + bm * p.m_3 + c * p.d_mult_3


def logmean(x, y):
    return np.where(np.isclose(x, y), x, (x - y) / (np.log(x) - np.log(y)))


def decompose(y0, y1):
    s0 = p[p.year == y0].set_index('country')
    s1 = p[p.year == y1].set_index('country')
    s0, s1 = s0.loc[s0.index.intersection(s1.index)], s1.loc[s0.index.intersection(s1.index)]
    L = logmean(s1.m_3, s0.m_3)
    dm = {k: L * np.log(s1[k] / s0[k]) for k in ['imp_int_3', 'A', 'k']}
    out = pd.DataFrame(index=s0.index)
    out['period'] = f'{y0}-{y1}'
    out['phis0'], out['phis1'] = s0.phis, s1.phis
    out['bf0'], out['bf1'], out['m0'], out['m1'] = s0.bf, s1.bf, s0.m_3, s1.m_3
    out['mult0'], out['mult1'], out['d0'], out['d1'] = s0.mult_3, s1.mult_3, s0.d_mult_3, s1.d_mult_3
    out['open_cons'] = bf_ * (s1.bf - s0.bf)
    out['open_inputs'] = bm * dm['imp_int_3']
    out['dens_via_m'] = bm * dm['A']
    out['dens_beyond_m'] = c * (s1.d_mult_3 - s0.d_mult_3)
    out['mix'] = bm * dm['k']
    out['openness'] = out.open_cons + out.open_inputs
    out['density'] = out.dens_via_m + out.dens_beyond_m
    out['total'] = out.openness + out.density + out.mix
    assert np.allclose(out.total, out.phis1 - out.phis0), 'decomposition not exact'
    return out


dec = pd.concat([decompose(1995, 2019), decompose(1995, 2022), decompose(2008, 2019)])
dec.reset_index().to_csv(os.path.join(R, 'two_forces_panel.csv'), index=False)
cols = ['openness', 'open_cons', 'open_inputs', 'density', 'dens_via_m', 'dens_beyond_m', 'mix', 'total']
for per, g in dec.groupby('period'):
    lines.append(f'\n== {per}: {len(g)} economies; median phi_s {g.phis0.median():.2f} -> {g.phis1.median():.2f}')
    lines.append('  median of each term: ' + ', '.join(f'{k} {g[k].median():+.3f}' for k in cols))
    lines.append('  mean   of each term: ' + ', '.join(f'{k} {g[k].mean():+.3f}' for k in cols))
    lines.append(f'  openness raised phi_s in {(g.openness > 0).mean():.0%}, density lowered it in '
                 f'{(g.density < 0).mean():.0%}; forces opposed in {((g.openness > 0) & (g.density < 0)).mean():.0%}; '
                 f'|openness| > |density| in {(g.openness.abs() > g.density.abs()).mean():.0%}; total up in '
                 f'{(g.total > 0).mean():.0%}')
    lines.append(f'  density raised phi_s in {(g.density > 0).mean():.0%} of economies')
    sel = ['CHL', 'KOR', 'CZE', 'MEX', 'BRA', 'COL', 'PER', 'POL', 'HUN', 'TUR', 'IND', 'CHN', 'VNM', 'USA', 'DEU',
           'JPN', 'AUS', 'NZL']
    lines.append(g.loc[g.index.intersection(sel), ['phis0', 'phis1', 'mult0', 'mult1', 'bf0', 'bf1', 'm0', 'm1'] + cols]
                 .reindex([s for s in sel if s in g.index]).round(3).to_string())
txt = '\n'.join(lines)
print(txt)
open(os.path.join(R, 'two_forces_fit.txt'), 'w').write(txt + '\n')
