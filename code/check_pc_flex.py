"""Numerical check of the flexible-price-gap Phillips curve of the DC index (Proposition dc_flex, referee comment 5):
  K (pi^DC_t - rho E_t pi^DC_{t+1}) = (1-m)(gamma+varphi) x_t + mtilde (q_t - q^flex_t),
on the impulse responses of the nonlinear model solved at order 1 (code/check_pc_flex.m -> results/pccheck/*.mat).
Along an impulse response E_t pi_{t+1} = pi_{t+1}; tildes are deviations from the flexible-price twin.
The proof has three steps, checked one at a time (share of the variance of the left side left unexplained):
  (1) Calvo:        mu_i = -((1-dhat_i)/dhat_i)(pi_i - rho pi_i')              -> -lam'mu = K(pi^DC - rho pi^DC')
  (2) price block + labor supply, exact in the model:
                    -lam'mu = (1-m)(gamma c~ + varphi l~) + mtilde q~,  q = log PFH - beta_H' log P
  (3) the maintained approximation C = Y = L: gamma c~ + varphi l~ = (gamma+varphi) x~, x = y_gap (Domar-weighted
      gross output net of productivity, the model's gap measure)."""
import os

import numpy as np
import scipy.io as sio

R = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'results', 'pccheck')


def load(name):
    d = sio.loadmat(os.path.join(R, name + '.mat'), squeeze_me=True, struct_as_record=False)
    return d['irfs'], d['ss'], d['par'], list(d['en'])


def series(ir, ss, par, shk):
    g = lambda v: np.asarray(getattr(ir, f'{v}_{shk}')) if f'{v}_{shk}' in ir._fieldnames else np.zeros(400)
    lg = lambda v: g(v) / getattr(ss, v)          # log deviation
    o = {'piDC': g('piDC'), 'y': g('y_gap'), 'c': lg('C'), 'l': lg('Ltot')}
    o['q'] = lg('PFH') - sum(getattr(par, f'BH{i}') * lg(f'P{i}') for i in (1, 2, 3))
    o['mu'] = np.array([lg(f'P{i}') - lg(f'MC{i}') for i in (1, 2, 3)])
    o['pi'] = np.array([g(f'PI{i}') for i in (1, 2, 3)])   # PI_i ss = 1: level dev = log dev
    return o


def unexpl(lhs, rhs):
    return ((lhs - rhs) ** 2).sum() / max((lhs ** 2).sum(), 1e-300)


fl_ir, fl_ss, fl_par, en = load('flex_float')
rows = []
for regime in ['float', 'peg']:
    ir, ss, par, _ = load(f'sticky_{regime}')
    lam = np.array([par.LAMBDA_D1, par.LAMBDA_D2, par.LAMBDA_D3]); dh = np.array([par.DHAT1, par.DHAT2, par.DHAT3])
    OF = np.array([par.OF1, par.OF2, par.OF3])
    K = (lam * (1 - dh) / dh).sum(); m = lam @ OF; mt = 1 - par.OMEGA * (1 - m); rho = par.BETA
    ga, vp = par.GAMMA, par.VARPHI
    print(f'--- {regime}: kx = {(1 - m) * (ga + vp) / K:.4f}, kq = {mt / K:.4f} (m = {m:.3f}, mtilde = {mt:.3f}, K = {K:.2f})')
    acc = {k: [] for k in ('L', 'R1', 'R2', 'R3', 'LM')}
    for shk in en:
        a = series(ir, ss, par, shk); f = series(fl_ir, fl_ss, fl_par, shk)
        T = 399
        lhs = K * (a['piDC'][:T] - rho * a['piDC'][1:T + 1])
        mu = a['mu'] - f['mu']
        lm = -(lam @ mu)[:T]                                            # -lam'mu
        cal = -(lam * (1 - dh) / dh) @ (a['pi'][:, :T] - rho * a['pi'][:, 1:T + 1]) * -1  # K(pi^DC - rho pi^DC')
        c, l, q, y = (a[k][:T] - f[k][:T] for k in ('c', 'l', 'q', 'y'))
        r2 = (1 - m) * (ga * c + vp * l) + mt * q
        r3 = (1 - m) * (ga + vp) * y + mt * q
        if (lhs ** 2).sum() < 1e-16: continue
        print(f'  {shk:7s} (1) Calvo {unexpl(lm, lhs):6.3f} | (2) block {unexpl(lm, r2):6.3f} | '
              f'(3) with y_gap {unexpl(lhs, r3):6.3f} | sd c~ {np.std(c):.2e} l~ {np.std(l):.2e} y~ {np.std(y):.2e}')
        for k, v in zip(('L', 'LM', 'R2', 'R3'), (lhs, lm, r2, r3)): acc[k].append(v)
    L, LM, R2, R3 = (np.concatenate(acc[k]) for k in ('L', 'LM', 'R2', 'R3'))
    print(f'  ALL (1) {unexpl(LM, L):.3f}  (2) {unexpl(LM, R2):.3f}  (3) {unexpl(L, R3):.3f}')
    rows.append((regime, unexpl(LM, L), unexpl(LM, R2), unexpl(L, R3)))
with open(os.path.join(R, 'pccheck_summary.csv'), 'w') as fh:
    fh.write('regime,calvo,block,with_ygap\n')
    for r in rows: fh.write('%s,%.4f,%.4f,%.4f\n' % r)
