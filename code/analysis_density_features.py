"""Which features of density matter (2026-12-04): merges results/density/summary_fine.csv (from
code/analysis_density_rule.py, full loss) with the structural metrics of code/density_features_metrics.py.
Writes results/density/features_summary.csv and prints the table used in the paper (Sec 8.3)."""
import os
import pandas as pd

R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results', 'density')
s = pd.read_csv(os.path.join(R, 'summary_fine.csv'))
m = pd.read_csv(os.path.join(R, 'features_metrics.csv'))
df = m.merge(s, on='scen', how='left')
cols = ['scen', 'label', 'mult', 'offdiag', 'm', 'inherit', 'G1', 'G3', 'phis_mod', 'val_mod', 'phis_pi20', 'val_pi20',
        'best_sg', 'val_opt_sg', 'W_best_sg', 'W_float_base']
df[cols].to_csv(os.path.join(R, 'features_summary.csv'), index=False)
pd.set_option('display.width', 250)
print(df[cols].round(3).to_string(index=False))
