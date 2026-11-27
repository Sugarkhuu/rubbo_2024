"""Load results/regime_campaign/regime_campaign.csv (code/regime_point.m) and provide loss(...) with ex-post
shock scaling. Every component is additive across shocks and proportional to the shock variance (order 1).
Units: x1e-4. Gap 'new' = flexible-price gap, 'old' = closed-economy gap.
Run as a script for a quick summary; import load()/loss() from other scripts."""
import os
import pandas as pd

F = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results', 'regime_campaign', 'regime_campaign.csv')
REAL = ['eps_a1', 'eps_a2', 'eps_a3', 'eps_pF', 'eps_D', 'eps_pX']
SETS = {'base': [1, 1, 1, 1, 1, 1], 'half': [4, 1.9, 1.6, 3, 1, 6], 'full': [8, 3.8, 3.2, 3, 1, 6]}


def load():
    d = pd.read_csv(F)
    d = d.drop_duplicates(subset=['scen', 'regime', 'phi_pi', 'phi_y', 'phi_s', 'rho_rp', 'shock'], keep='last')
    return d


def loss(d, scen, regime, phi_s=None, rho_rp=0.8, rp=1.0, realset='base', gap='new', phi_pi=1.5, phi_y=0.5,
         part='total', by_shock=False):
    """regime: 'float' (managed parse, phi_s=0), 'managed' (phi_s=0.3 unless given), 'peg', 'cpi_it', 'ppi_it'."""
    reg = 'managed' if regime in ('float', 'managed') else regime
    if regime == 'float': phi_s = 0.0
    if regime == 'managed' and phi_s is None: phi_s = 0.3
    e = d[(d.scen == scen) & (d.regime == reg) & ((d.rho_rp - rho_rp).abs() < 1e-6)
          & ((d.phi_pi - phi_pi).abs() < 1e-6) & ((d.phi_y - phi_y).abs() < 1e-6)]
    if reg == 'managed': e = e[(e.phi_s - phi_s).abs() < 1e-6]
    if e.empty or (e.status != 0).any(): return float('nan')
    mult = dict(zip(REAL, SETS[realset])); mult['eps_rp'] = rp
    unknown = set(e.shock) - set(mult)
    if unknown:   # full-resolution models: sectoral TFP shocks eps_a4.. only exist at the baseline (1%) size
        if realset != 'base': raise ValueError('data-based shock sets are defined for the 3-sector model only')
        mult.update({k: 1.0 for k in unknown})
    sc = e.shock.map(mult) ** 2
    if sc.isna().any(): raise ValueError('unmapped shock')
    g = e['g_' + gap]; w = e.w1 + e.w2 + e.w3
    comp = {'total': g + w, 'gap': g, 'within': w, 'w1': e.w1, 'w2': e.w2, 'w3': e.w3, 'vy3': e.vy3}[part]
    v = comp * sc * 1e4
    if by_shock: return dict(zip(e.shock, v))
    return float(v.sum())


if __name__ == '__main__':
    d = load()
    for s in d.scen.unique():
        print(s, ' '.join(f'{r}={loss(d, s, r):.2f}' for r in ['float', 'managed', 'peg', 'cpi_it', 'ppi_it']),
              '| closed:', ' '.join(f'{loss(d, s, r, gap="old"):.2f}' for r in ['float', 'managed', 'peg']))
