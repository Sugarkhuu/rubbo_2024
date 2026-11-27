"""All numbers for Sections 6 (why Services), 8 (robustness), 9 (data-based regimes) and the cross-country /
full-resolution comparison, from results/regime_campaign/regime_campaign.csv (flexible-price gap unless 'closed').
Run: python code/summarize_regime_campaign.py > results/regime_campaign/summary.txt"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from analysis_regime_campaign import load, loss  # noqa: E402

d = load()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R3 = ['float', 'managed', 'peg']
have = set(d.scen)


def fmp(s, **k):
    return [loss(d, s, r, **k) for r in R3]


def line(tag, s, **k):
    f, m, p = fmp(s, **k)
    print(f'  {tag:28s} F {f:7.2f}  M {m:7.2f}  P {p:7.2f}  P/F {p / f:5.2f}  P/M {p / m:5.2f}  F/M {f / m:4.2f}')


def phis_star(s, **k):
    e = d[(d.scen == s) & (d.regime == 'managed') & ((d.phi_pi - 1.5).abs() < 1e-6) & ((d.phi_y - 0.5).abs() < 1e-6)]
    grid = sorted(e.phi_s.unique())
    L = [loss(d, s, 'managed', phi_s=x, **k) for x in grid]
    i = int(np.nanargmin(L)); near = [g for g, l in zip(grid, L) if l <= 1.03 * L[i]]
    return grid[i], L[i], (min(near), max(near))


print('=== A. Baseline and network density (baseline rule, 1% shocks) ===')
for s in ['dens_r0', 'dens_r0.5', 'base', 'dens_r1.5', 'dens_r2', 'nonet']:
    if s in have: line(s, s); line(s + ' (closed)', s, gap='old')
if 'nonet' in have:
    b, n = fmp('base'), fmp('nonet')
    print('  network premium (base vs no network incl. diagonal), %:', ' '.join(f'{r} +{100 * (x / y - 1):.0f}' for r, x, y in zip(R3, b, n)))
for s in ['dens_r0', 'base', 'dens_r2']:
    if s in have:
        ps, L, rng = phis_star(s); print(f'  phi_s* {s}: {ps} (loss {L:.2f}; within 3%: {rng})')

print('\n=== B. Risk premium: volatility and regime dependence (base) ===')
oth = {r: loss(d, 'base', r, rp=0) for r in R3}; rp1 = {r: loss(d, 'base', r) - oth[r] for r in R3}
L = lambda r, k: oth[r] + k * k * rp1[r]
print('  common scale k=0/.5/1/1.5/2/3  P/F:', ' '.join(f'{L("peg", k) / L("float", k):.2f}' for k in [0, .5, 1, 1.5, 2, 3]),
      '| F/M:', ' '.join(f'{L("float", k) / L("managed", k):.2f}' for k in [0, 1, 3]))
print('  peg-only scale k=1/.5/.25/0  Peg:', ' '.join(f'{L("peg", k):.2f}' for k in [1, .5, .25, 0]),
      'P/F:', ' '.join(f'{L("peg", k) / L("float", 1):.2f}' for k in [1, .5, .25, 0]),
      'P/M:', ' '.join(f'{L("peg", k) / L("managed", 1):.2f}' for k in [1, .5, .25, 0]))
print('  RP share of peg loss:', f'{rp1["peg"] / L("peg", 1):.3f}')

print('\n=== C. Psi (rho=1 unless stated) ===')
for rho in [0, 1, 2]:
    row = []
    for p in [0.005, 0.01, 0.02, 0.04, 0.08]:
        s = ('base' if rho == 1 else f'dens_r{rho}') if p == 0.02 else f'psi{p}_r{rho}'
        if s not in have: row.append('  -  '); continue
        f, m, pg = fmp(s); sh = 1 - loss(d, s, 'peg', rp=0) / pg
        row.append(f'{p}: P/F {pg / f:.2f} (RP share {sh:.2f})')
    print(f'  rho={rho}: ' + ' | '.join(row))
pts = []
for ps, s in [(0.5, 'psi0.01_r1'), (1, 'base'), (2, 'psi0.04_r1')]:
    for rs in [0.5, 1, 2]:
        if s in have: pts.append((np.log(ps), np.log(rs), np.log(loss(d, s, 'peg', rp=rs))))
if len(pts) == 9:
    X = np.array([[1, a, b, a * b] for a, b, _ in pts]); y = np.array([c for _, _, c in pts])
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    print(f'  joint psi x sigma_RP (peg): elast psi {beta[1]:.2f}, sigma_RP {beta[2]:.2f}, interaction {beta[3]:.2f}')
    r_lo = loss(d, 'psi0.04_r1', 'peg', rp=0.5) / loss(d, 'psi0.01_r1', 'peg', rp=0.5)
    r_hi = loss(d, 'psi0.04_r1', 'peg', rp=2) / loss(d, 'psi0.01_r1', 'peg', rp=2)
    print(f'  W(psi 2x)/W(psi .5x): {r_lo:.2f} at low sigma_RP, {r_hi:.2f} at high sigma_RP')

print('\n=== D. Uniform rigidity k (scale 1-delta) x rho: F / M / P ===')
for rho in [0, 1, 2]:
    out = []
    for k in [0.5, 0.75, 1, 1.15]:
        s = ('base' if rho == 1 else f'dens_r{rho}') if k == 1 else f'rig_k{k}_r{rho}'
        if s in have: f, m, p = fmp(s); out.append(f'k{k}: {f:.1f}/{m:.1f}/{p:.1f}')
    print(f'  rho={rho}: ' + ' | '.join(out))
dl = 1 - 1.15 * 0.84; print(f'  delta3 at k=1.15: {dl:.4f}, dhat3 = {dl * (1 - .99 * (1 - dl)) / (1 - .99 * dl * (1 - dl)):.4f}')

print('\n=== E. Services delta3 x rho: F / M / P ===')
for rho in [0, 1, 2]:
    out = []
    for d3 in ['0.05', '0.10', '0.16', '0.25', '0.40', '0.60']:
        s = ('base' if rho == 1 else f'dens_r{rho}') if d3 == '0.16' else f'd3_{d3}_r{rho}'
        if s in have: f, m, p = fmp(s); out.append(f'{d3}: {f:.1f}/{m:.1f}/{p:.1f}')
    print(f'  rho={rho}: ' + ' | '.join(out))

print('\n=== F. Topology ===')
for s in ['base', 'topo_hub', 'topo_chain']:
    if s in have: line(s, s); print('    phi_s*:', phis_star(s)[0])

print('\n=== G. Regime-rule variants ===')
for rho, s in [(0, 'dens_r0_it'), (1, 'base'), (2, 'dens_r2_it')]:
    fs = 'base' if rho == 1 else f'dens_r{rho}'
    if s in have and fs in have:
        print(f'  baseline rule rho={rho}: DC float {loss(d, fs, "float"):.2f}  CPI {loss(d, s, "cpi_it"):.2f}  PPI {loss(d, s, "ppi_it"):.2f}')
for rho in [0, 1, 2]:
    s = f'rule5_r{rho}'
    if s in have:
        print(f'  phi_pi=5,phi_y=0 rho={rho}: DC {loss(d, s, "float", phi_pi=5, phi_y=0):.2f}  CPI {loss(d, s, "cpi_it", phi_pi=5, phi_y=0):.2f}'
              f'  PPI {loss(d, s, "ppi_it", phi_pi=5, phi_y=0):.2f}  (closed: DC {loss(d, s, "float", phi_pi=5, phi_y=0, gap="old"):.2f}'
              f' CPI {loss(d, s, "cpi_it", phi_pi=5, phi_y=0, gap="old"):.2f} PPI {loss(d, s, "ppi_it", phi_pi=5, phi_y=0, gap="old"):.2f})')
best = min(((loss(d, 'base', 'float', phi_pi=a, phi_y=b), a, b) for a in [1.5, 3, 5] for b in [0, 0.5, 1]))
print(f'  float coarse grid best: phi_pi={best[1]}, phi_y={best[2]}, loss {best[0]:.2f} (managed baseline {loss(d, "base", "managed"):.2f})')

print('\n=== H. Sector-specific exports ===')
for s in ['base', 'exp', 'exp_nonet']:
    if s in have: line(s, s)
if 'exp' in have:
    for s in ['base', 'exp']:
        bs = loss(d, s, 'peg', by_shock=True); print(f'  {s}: export-price shock in peg loss {bs["eps_pX"]:.2f}')
    if 'exp_nonet' in have:
        print('  network premium under sector exports %:', ' '.join(f'{r} +{100 * (loss(d, "exp", r) / loss(d, "exp_nonet", r) - 1):.0f}' for r in R3))

print('\n=== I. Data-based shock sizes (base, rho_RP 0.9, baseline rule) ===')
M = {'base': 1.83, 'half': 1.51, 'full': 1.37}
for rs in ['base', 'half', 'full']:
    for lab, rp in [('matched', M[rs]), ('spread', 0.10)]:
        f, m, p = [loss(d, 'base', r, rho_rp=0.9, rp=rp, realset=rs) for r in R3]
        sh = 1 - loss(d, 'base', 'peg', rho_rp=0.9, rp=0, realset=rs) / p
        fo, mo, po = [loss(d, 'base', r, rho_rp=0.9, rp=rp, realset=rs, gap='old') for r in R3]
        print(f'  {rs:5s} {lab:8s} rp {rp:.2f}: F {f:7.1f} M {m:7.1f} P {p:7.1f}  P/F {p / f:5.2f}  RP share {sh:4.2f}'
              f'  | closed F {fo:.1f} M {mo:.1f} P {po:.1f}')
grid_ok = all(loss(d, 'base', 'managed', rho_rp=rr, rp=k, realset=rs) < loss(d, 'base', 'float', rho_rp=rr, rp=k, realset=rs)
              < loss(d, 'base', 'peg', rho_rp=rr, rp=k, realset=rs)
              for rs in ['base', 'half', 'full'] for rr in [0.8, 0.9] for k in [0, 0.1, 0.25, 0.5, 1, 1.5, 2, 3])
print('  Managed < Float < Peg in all 48 (realset x rho_rp x rp-scale) points:', grid_ok)

print('\n=== J. Why Services: Services output-gap variance by shock (share %), Services within-sector loss ===')
for r in R3:
    v = loss(d, 'base', r, part='vy3', by_shock=True); tot = sum(v.values())
    print(f'  {r:8s} RP {100 * v["eps_rp"] / tot:4.1f}  import price {100 * v["eps_pF"] / tot:4.1f}  TFP {100 * (v["eps_a1"] + v["eps_a2"] + v["eps_a3"]) / tot:4.1f}'
          f'  export+demand {100 * (v["eps_pX"] + v["eps_D"]) / tot:4.1f}')
w3 = {r: loss(d, 'base', r, part='w3') for r in R3}
print('  Services within-sector term F/M/P:', ' '.join(f'{w3[r]:.2f}' for r in R3), f'| peg/float {w3["peg"] / w3["float"]:.2f}')
for i in [1, 2, 3]:
    print(f'  sector {i} within-sector term F/M/P:', ' '.join(f'{loss(d, "base", r, part=f"w{i}"):.2f}' for r in R3))

print('\n=== K. Cross-country and full resolution (baseline rule) ===')
lam3 = {'chile': [0.0718, 0.3820, 1.1084]}
for c in ['korea', 'czechia']:
    lam3[c] = json.load(open(os.path.join(ROOT, 'data_calibration', f'{c}_calibration_results.json')))['domar_weight']
full_json = {'chile': 'chile2023_calibration_full_results.json', 'korea': 'korea_calibration_full_results.json',
             'czechia': 'czechia_calibration_full_results.json'}
for c, s3 in [('chile', 'base'), ('korea', 'korea_3'), ('czechia', 'czechia_3')]:
    if s3 in have: line(f'{c} N=3', s3); line(f'{c} N=3 (closed)', s3, gap='old')
    sf = f'{c}_full'
    if sf in have:
        line(f'{c} full', sf); line(f'{c} full (closed)', sf, gap='old')
        lf = np.array(json.load(open(os.path.join(ROOT, 'data_calibration', full_json[c])))['domar_weight'])
        s2 = np.sum(np.square(lam3[c])) / np.sum(lf ** 2)
        print(f'    sum lambda^2 full/3-sector = {1 / s2:.2f}; TFP-rescaled (variance x {s2:.2f}):')
        e = d[d.scen == sf]
        for r in R3:
            bs = loss(d, sf, r, by_shock=True); g = loss(d, sf, r, part='gap', by_shock=True)
            tfp = sum(v for k, v in bs.items() if k.startswith('eps_a')); oth = sum(v for k, v in bs.items() if not k.startswith('eps_a'))
            gt = sum(v for k, v in g.items() if k.startswith('eps_a')); go = sum(v for k, v in g.items() if not k.startswith('eps_a'))
            print(f'      {r}: total {oth + s2 * tfp:.2f} (gap term {go + s2 * gt:.2f} vs {go + gt:.2f})')
