"""Figure for Section 7: value of the exchange-rate term against network density, flexible-price gap
(results/flexgap_rule_summary.csv). Left: optimized rule; right: moderate inflation response (phi_pi=5, phi_y=1).
Dashed: the same optimized-rule comparison with the closed-economy gap, real shocks only."""
import os
import pandas as pd
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
s = pd.read_csv(os.path.join(HERE, '..', 'results', 'flexgap_rule_summary.csv'))
real, base = s[s.rp_scale == 0], s[s.rp_scale == 1]
BLUE, ORANGE, GREY = '#2a78d6', '#eb6834', '#52514e'
plt.rcParams.update({'font.size': 10, 'axes.spines.top': False, 'axes.spines.right': False})
fig, ax = plt.subplots(1, 2, figsize=(9.5, 3.6), sharey=False)

a = ax[0]
a.plot(base.rho, base.float_over_managed_new_pct, '-o', color=BLUE, lw=2, ms=6, label='with the financial shock')
a.plot(real.rho, real.float_over_managed_new_pct, '-o', color=ORANGE, lw=2, ms=6, label='real shocks only')
a.plot(real.rho, real.float_over_managed_old_pct, '--s', color=GREY, lw=1.5, ms=5,
       label='closed-economy gap, real shocks only')
a.set_title('Optimized rule', fontsize=10)
a.set_ylabel('value of the exchange-rate term (% of loss)')

b = ax[1]
b.plot(base.rho, base.value_pi5_new, '-o', color=BLUE, lw=2, ms=6, label='with the financial shock')
b.plot(real.rho, real.value_pi5_new, '-o', color=ORANGE, lw=2, ms=6, label='real shocks only')
b.set_title(r'Moderate inflation response ($\phi_\pi=5$, $\phi_y=1$)', fontsize=10)

import sys
DIAL = sys.argv[1] if len(sys.argv) > 1 else r'\rho'   # 'd' -> version for the working draft and slides
for x in ax:
    x.set_xlabel(r'network density $%s$ (1 = Chile)' % DIAL)
    x.set_xticks([0, 0.5, 1, 1.5])
    x.grid(axis='y', color='#e5e4e0', lw=0.8)
    x.set_ylim(bottom=-0.5)
ax[0].legend(frameon=False, fontsize=8.5, loc='upper left')
ax[1].legend(frameon=False, fontsize=8.5, loc='upper left')
fig.tight_layout()
suffix = '_d' if DIAL == 'd' else ''
fig.savefig(os.path.join(HERE, f'flexgap_value_network{suffix}.pdf'))
fig.savefig(os.path.join(HERE, f'flexgap_value_network{suffix}.png'), dpi=200)
print('saved')
