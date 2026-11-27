"""LaTeX rows for the regime tables of Section 6 (flexible-price gap) from results/flex_gap_by_shock.csv
(code/analysis_flex_gap.py). Prints: shock x component table, shares table, totals, closed-vs-flex gap table."""
import pandas as pd

b = pd.read_csv('results/flex_gap_by_shock.csv')
names = {'eps_a1': 'TFP, Resource', 'eps_a2': 'TFP, Manufacturing', 'eps_a3': 'TFP, Services', 'eps_pF': 'Import price',
         'eps_D': 'Foreign demand', 'eps_pX': 'Export price (ToT)', 'eps_rp': 'Risk premium (UIP)'}
regs = ['float', 'managed', 'peg']
E = r' \\'
tot = {r: (b[b.regime == r].W_gap_new + b[b.regime == r].W_within).sum() for r in regs}
one = lambda r, s: b[(b.regime == r) & (b.shock == s)].iloc[0]
print('--- shock x component (G, W, G+W)')
for s, n in names.items():
    row = [n]
    for r in regs:
        d = one(r, s); row += [f'{d.W_gap_new:.2f}', f'{d.W_within:.2f}', f'{d.W_gap_new + d.W_within:.2f}']
    print(' & '.join(row) + E)
row = [r'\textbf{All shocks}']
for r in regs:
    d = b[b.regime == r]; row += [rf'\textbf{{{d.W_gap_new.sum():.2f}}}', rf'\textbf{{{d.W_within.sum():.2f}}}', rf'\textbf{{{tot[r]:.2f}}}']
print(' & '.join(row) + E)
print('--- shares (%)')
for s, n in names.items():
    print(' & '.join([n] + [f'{100 * (one(r, s).W_gap_new + one(r, s).W_within) / tot[r]:.1f}' for r in regs]) + E)
print('--- totals')
for r in regs:
    d = b[b.regime == r]
    print(r, 'G %.2f W %.2f tot %.2f | closed G %.2f tot %.2f | no-RP tot %.2f (closed %.2f)' % (
        d.W_gap_new.sum(), d.W_within.sum(), tot[r], d.W_gap_old.sum(), d.W_gap_old.sum() + d.W_within.sum(),
        (d[d.shock != 'eps_rp'].W_gap_new + d[d.shock != 'eps_rp'].W_within).sum(),
        (d[d.shock != 'eps_rp'].W_gap_old + d[d.shock != 'eps_rp'].W_within).sum()))
print('--- closed vs flex output-gap term by group')
grp = {'Sectoral TFP (3 shocks)': ['eps_a1', 'eps_a2', 'eps_a3'], 'Import price': ['eps_pF'],
       'Foreign demand + export price': ['eps_D', 'eps_pX'], 'Risk premium': ['eps_rp']}
for g, ss in grp.items():
    row = [g]
    for r in regs:
        d = b[(b.regime == r) & (b.shock.isin(ss))]; row += [f'{d.W_gap_old.sum():.2f}', f'{d.W_gap_new.sum():.2f}']
    print(' & '.join(row) + E)
row = ['All shocks']
for r in regs:
    d = b[b.regime == r]; row += [f'{d.W_gap_old.sum():.2f}', f'{d.W_gap_new.sum():.2f}']
print(' & '.join(row) + E)
