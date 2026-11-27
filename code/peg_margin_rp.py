"""Peg's margin vs risk-premium volatility, from the shock-by-shock decomposition (order 1, independent shocks:
each shock's loss scales with its variance).
(a) common RP s.d. scaled by k in all regimes; (b) regime-dependent premium: Peg's RP s.d. = k x the floats' s.d.
Input: results/flex_gap_by_shock.csv (code/analysis_flex_gap.py). Usage: python code/peg_margin_rp.py [csv]
Prints both the flexible-price-gap ('new') and closed-economy-gap ('old') versions."""
import sys
import pandas as pd

f = sys.argv[1] if len(sys.argv) > 1 else 'results/flex_gap_by_shock.csv'
b = pd.read_csv(f)
for gap in ['new', 'old']:
    b['tot'] = b[f'W_gap_{gap}'] + b['W_within']
    rp = b[b.group == 'Risk premium'].groupby('regime').tot.sum()
    other = b[b.group != 'Risk premium'].groupby('regime').tot.sum()
    L = lambda reg, k: other[reg] + k ** 2 * rp[reg]
    print(f'--- {gap} gap: totals F/M/P = {L("float",1):.2f} {L("managed",1):.2f} {L("peg",1):.2f}; '
          f'RP share of peg {rp["peg"]/L("peg",1):.2f}')
    print('(a) common RP scale k:   ' + '  '.join(
        f'k={k}: P/F {L("peg",k)/L("float",k):.2f} P/M {L("peg",k)/L("managed",k):.2f}' for k in [0, 0.5, 1, 3]))
    print('(b) Peg RP s.d. = k x:   ' + '  '.join(
        f'k={k}: P/F {L("peg",k)/L("float",1):.2f} P/M {L("peg",k)/L("managed",1):.2f}' for k in [1, 0.5, 0.25, 0]))
