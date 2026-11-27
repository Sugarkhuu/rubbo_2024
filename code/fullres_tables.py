"""Full-resolution tables (Section 6, cross-country/full resolution): shock-group shares of the output-gap term
(closed-economy and flexible-price gap), TFP share of the dispersion term, peg output-gap terms.
Run: python code/fullres_tables.py"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from analysis_regime_campaign import load, loss  # noqa: E402

d = load()
G = {'TFP': lambda k: k.startswith('eps_a'), 'Import price': lambda k: k == 'eps_pF', 'Foreign demand': lambda k: k == 'eps_D',
     'Export price': lambda k: k == 'eps_pX', 'Risk premium': lambda k: k == 'eps_rp'}
for c in ['chile', 'korea', 'czechia']:
    s = f'{c}_full'
    for gap in ['old', 'new']:
        for r in ['float', 'managed', 'peg']:
            g = loss(d, s, r, part='gap', gap=gap, by_shock=True); t = sum(g.values())
            print(f'{c:8s} {gap} {r:8s} ' + ' & '.join(f'{100 * sum(v for k, v in g.items() if f(k)) / t:.1f}' for f in G.values()),
                  f'| gap term {t:.2f}')
    for r in ['float', 'managed']:
        w = loss(d, s, r, part='within', by_shock=True)
        print(f'  {c} {r} TFP share of dispersion: {100 * sum(v for k, v in w.items() if k.startswith("eps_a")) / sum(w.values()):.0f}%')
