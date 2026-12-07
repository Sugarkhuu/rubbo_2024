"""Network density, openness and development: ICIO panel (80 economies, 1995-2022) merged with GDP per capita.

GDP per capita: World Bank WDI NY.GDP.PCAP.PP.KD (PPP, constant 2021 international $), downloaded 2026-12-07 from the
public API into data_calibration/wdi/gdppc_ppp_kd.json (Taiwan is not in WDI and drops out).
Panel: results/density/icio_panel.csv (code/density_icio.py).
Reports:
  - 2022 cross-section: rank correlations of density / import measures with log GDP per capita; by income tercile.
  - Pooled regressions (year fixed effects) of the output multiplier and m on log GDP per capita (+ square), log economy
    size (gross output) and, for the multiplier, the direct imported-input share; standard errors clustered by economy.
  - Within-economy regressions (economy + year fixed effects): how density and m change as an economy grows richer.
Output: results/density/icio_development.csv (merged panel), results/density/icio_development_summary.txt,
        figure via figs/make_density_dev_fig.py."""
import json
import os

import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = os.path.join(ROOT, 'results', 'density')
raw = json.load(open(os.path.join(ROOT, 'data_calibration', 'wdi', 'gdppc_ppp_kd.json'), encoding='utf-8'))[1]
g = pd.DataFrame([dict(country=r['countryiso3code'], year=int(r['date']), gdppc=r['value']) for r in raw
                  if r['value'] is not None and r['countryiso3code']])
p = pd.read_csv(os.path.join(R, 'icio_panel.csv'))
d = p.merge(g, on=['country', 'year'], how='left')
missing = sorted(d[d.gdppc.isna()].country.unique())
d = d.dropna(subset=['gdppc']).copy()
d['lgdp'] = np.log(d.gdppc)
d['lsize'] = np.log(d.x_total)
d.to_csv(os.path.join(R, 'icio_development.csv'), index=False)
out = []
pr = lambda *a: out.append(' '.join(str(x) for x in a))
pr(f'merged: {d.country.nunique()} economies, {len(d)} economy-years; no GDP per capita for {missing}')


def ols(y, X, cl):
    """OLS with standard errors clustered by cl."""
    X = np.asarray(X, float); y = np.asarray(y, float)
    XtX = np.linalg.inv(X.T @ X); b = XtX @ X.T @ y; e = y - X @ b
    meat = np.zeros((X.shape[1], X.shape[1]))
    for c in np.unique(cl):
        s = X[cl == c].T @ e[cl == c]; meat += np.outer(s, s)
    G = len(np.unique(cl)); n, k = X.shape
    V = XtX @ meat @ XtX * G / (G - 1) * (n - 1) / (n - k)
    return b, np.sqrt(np.diag(V))


def demean(df, cols, by):
    z = df[cols].copy()
    for b in by:
        z = z - z.groupby(df[b]).transform('mean') + z.mean()
    return z


Y = [('mult_N', 'output multiplier'), ('m_N', 'import content of consumption m'),
     ('imp_int_N', 'direct imported-input share'), ('inherit_N', 'inherited share of import content')]

# 1. cross-section 2022
z = d[d.year == 2022].copy()
pr('\n== 2022 cross-section: Spearman rank correlation with log GDP per capita')
for c, lab in Y + [('lsize', 'log size (gross output)'), ('bf', 'imported share of household consumption')]:
    pr(f'  {lab:42s} {z.lgdp.corr(z[c], method="spearman"):+.2f}')
z['tercile'] = pd.qcut(z.gdppc, 3, labels=['low', 'middle', 'high'])
pr('\n== 2022 medians by income tercile')
pr(z.groupby('tercile', observed=True)[['gdppc', 'mult_N', 'm_N', 'imp_int_N', 'inherit_N', 'bf']].median().round(3).to_string())
z0 = d[d.year == 1995].copy(); z0['tercile'] = pd.qcut(z0.gdppc, 3, labels=['low', 'middle', 'high'])
pr('\n== 1995 medians by income tercile')
pr(z0.groupby('tercile', observed=True)[['gdppc', 'mult_N', 'm_N', 'imp_int_N']].median().round(3).to_string())

# 2. pooled with year FE (demean by year), clustered by economy
res = []
pr('\n== Pooled, year fixed effects, SE clustered by economy (coef (se))')
for yv, lab in Y[:2]:
    cols = [yv, 'lgdp', 'lsize', 'imp_int_N']
    d['lgdp2'] = (d.lgdp - d.lgdp.mean()) ** 2
    for spec, xs in [('gdp', ['lgdp']), ('gdp+sq', ['lgdp', 'lgdp2']), ('gdp+size', ['lgdp', 'lsize']),
                     ('gdp+size+imp', ['lgdp', 'lsize', 'imp_int_N'])]:
        if yv == 'imp_int_N' and 'imp_int_N' in xs: continue
        if yv == 'm_N' and 'imp_int_N' in xs: continue
        w = demean(d, [yv] + xs, ['year'])
        b, se = ols(w[yv], np.c_[np.ones(len(w)), w[xs]], d.country.to_numpy())
        pr(f'  {lab:32s} {spec:14s} ' + '  '.join(f'{x} {b[i+1]:+.3f} ({se[i+1]:.3f})' for i, x in enumerate(xs)))
        res.append(dict(y=yv, spec='pooled_' + spec, **{f'b_{x}': b[i + 1] for i, x in enumerate(xs)},
                        **{f'se_{x}': se[i + 1] for i, x in enumerate(xs)}))
# 3. within economy (economy + year FE)
pr('\n== Within economy (economy and year fixed effects), SE clustered by economy')
for yv, lab in Y:
    w = demean(d, [yv, 'lgdp'], ['country', 'year'])
    for _ in range(5): w = demean(pd.concat([w, d[['country', 'year']]], axis=1), [yv, 'lgdp'], ['country', 'year'])
    b, se = ols(w[yv], np.c_[np.ones(len(w)), w.lgdp], d.country.to_numpy())
    pr(f'  {lab:42s} log GDP pc {b[1]:+.3f} ({se[1]:.3f})')
    res.append(dict(y=yv, spec='within', b_lgdp=b[1], se_lgdp=se[1]))
# 4. long differences 1995-2022 (one observation per economy)
a = d[d.year == 1995].set_index('country'); e = d[d.year == 2022].set_index('country')
k = a.index.intersection(e.index)
dl = pd.DataFrame({'dgdp': e.loc[k, 'lgdp'] - a.loc[k, 'lgdp'], 'dmult': e.loc[k, 'mult_N'] - a.loc[k, 'mult_N'],
                   'dm': e.loc[k, 'm_N'] - a.loc[k, 'm_N'], 'g0': a.loc[k, 'lgdp']})
pr('\n== Long differences 1995-2022 (Spearman): growth of log GDP pc with change in multiplier '
   f'{dl.dgdp.corr(dl.dmult, method="spearman"):+.2f}, with change in m {dl.dgdp.corr(dl.dm, method="spearman"):+.2f}; '
   f'initial income with change in multiplier {dl.g0.corr(dl.dmult, method="spearman"):+.2f}')
fast = dl.sort_values('dgdp', ascending=False).head(10)
pr('  ten fastest-growing economies: median change in multiplier '
   f'{fast.dmult.median():+.3f} (all: {dl.dmult.median():+.3f}); in m {fast.dm.median():+.3f} (all: {dl.dm.median():+.3f}); '
   f'{", ".join(fast.index)}')
pd.DataFrame(res).to_csv(os.path.join(R, 'icio_development_regs.csv'), index=False)
txt = '\n'.join(out)
open(os.path.join(R, 'icio_development_summary.txt'), 'w', encoding='utf-8').write(txt + '\n')
print(txt)
