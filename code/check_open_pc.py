"""Numerical check of the open-economy sectoral Phillips curve derivation (Appendix A, Prop. pc_open / dc_breakdown).

Derivation (log-linear, Calvo):  pi = Delta (mc - p_{-1}) + rho (I - Delta) E pi'
  mc = alpha w + OH p + OF s - a,   s = e + p*  (domestic-currency import price)
  w  = wc beta'p + (1-wc) s + (gamma+varphi) ytilde + lambda'a     (labor supply, CPI deflator, closed-economy gap)
=> M pi = Delta alpha (g+f) y + Delta G chi + Delta z s + rho (I-Delta) E pi'
   M = I - Delta OH - wc Delta alpha beta',  G = wc alpha beta' + OH - I,  z = OF + (1-wc) alpha,
   chi = (I-OH)^{-1} a + p_{-1},  and G 1 = -z.
=> pi = rho (I - V) E pi' + B (g+f) y - V chi + Gamma s,
   V = -M^{-1} Delta G,  B = M^{-1} Delta alpha,  Gamma = M^{-1} Delta z = V 1.
Checks below: identities, the singularity condition for a cost-push-free index, the residual of the
index psi ~ lambda, and the decomposition Gamma = A~ z + B (wc beta' A~ z).
"""
import numpy as np

OH = np.array([[0.0750, 0.1526, 0.1932], [0.0991, 0.2022, 0.1453], [0.0018, 0.0581, 0.2661]])
OF = np.array([0.0767, 0.1945, 0.0704])
beta = np.array([0.0265, 0.2294, 0.7441])
alpha = 1 - OH.sum(1) - OF
delta = np.array([0.90, 0.31, 0.16]); disc = 0.99
dh = delta * (1 - disc * (1 - delta)) / (1 - disc * delta * (1 - delta))
D = np.diag(dh); I = np.eye(3); one = np.ones(3)
lam = beta @ np.linalg.inv(I - OH)

for wc in [1.0, 1 - 0.2236]:
    M = I - D @ OH - wc * D @ np.outer(alpha, beta)
    G = wc * np.outer(alpha, beta) + OH - I
    z = OF + (1 - wc) * alpha
    Mi = np.linalg.inv(M)
    V = -Mi @ D @ G; B = Mi @ D @ alpha; Gam = Mi @ D @ z
    At = D @ np.linalg.inv(I - OH @ D)
    kap = 1 - wc * beta @ At @ alpha
    print(f'--- wc = {wc}')
    print('G1 = -z:', np.allclose(G @ one, -z), '| Gamma = V1:', np.allclose(V @ one, Gam))
    print('I-V = M^-1(I-Delta):', np.allclose(I - V, Mi @ (I - D)))
    print('B = A~alpha/kappa:', np.allclose(B, At @ alpha / kap))
    print('Gamma = A~z + B*(wc beta A~ z):', np.allclose(Gam, At @ z + B * (wc * beta @ At @ z)))
    print('Gamma =', Gam.round(4), ' A~ OF =', (At @ OF).round(4), ' B =', B.round(4))
    print('det G =', np.linalg.det(G), '  wc*lambda.alpha =', wc * lam @ alpha, '  m (lambda.OF) =', lam @ OF)
    # index psi ~ lambda: phi' = lambda' Delta^{-1} M ; residual on chi - 1 s is -mtilde * beta'
    phi = lam @ np.linalg.inv(D) @ M
    mt = 1 - wc * lam @ alpha
    print('phi =', (phi / phi.sum()).round(4), ' closed-DC weights =', ((lam * (1 - dh) / dh) / (lam * (1 - dh) / dh).sum()).round(4))
    print('phi V = mtilde beta  :', np.allclose(phi @ V, mt * beta), ' mtilde =', round(mt, 4))
    print('phi Gamma = mtilde   :', np.isclose(phi @ Gam, mt), '| phi B = wc*lambda.alpha:', np.isclose(phi @ B, 1 - mt))
    xi = (phi @ Gam) / (phi @ B)
    print('xi = phi Gamma / phi B =', round(xi, 4))
    # productivity term: labor supply w = ... + lambda'a puts (alpha lambda' - I) a in marginal cost, so the
    # Phillips-curve productivity loading is -V^A with V^A = -M^{-1} Delta (alpha lambda' - I). It equals
    # V (I-OH)^{-1} (the closed-economy chi form) only when wc = 1.
    VA = -Mi @ D @ (np.outer(alpha, lam) - I)
    m = lam @ OF
    print('V^A = V (I-OH)^{-1}  :', np.allclose(VA, V @ np.linalg.inv(I - OH)))
    print('phi (-V^A) = -m lambda:', np.allclose(-phi @ VA, -m * lam))
    print('phi = lambda(D^-1 - I) + mtilde beta:', np.allclose(phi, lam @ (np.linalg.inv(D) - I) + mt * beta))
    # indirect share of Services' import exposure in Gamma (A~ OF part) vs direct
    print('Services: direct share of (A~ OF)_3 =', round((D @ OF)[2] / (At @ OF)[2], 3))
