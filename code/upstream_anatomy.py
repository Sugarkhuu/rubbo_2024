"""Analytic objects for the upstreamness exercise (code/drive_flexgap_upstream.sh).
Total import intensity m = lambda'OF held at baseline; share theta on Resource+Manufacturing (upstream),
1-theta on Services (downstream). Reports import shares, impact loading Gamma, long-run import
centrality (I-OH)^{-1} OF and its inherited share, the DC-weighted loading phi'Gamma (= mtilde, fixed),
and the stickiness-weighted long-run exposure. Writes results/upstream_anatomy.csv."""
import numpy as np, pandas as pd
OH = np.array([[0.0750, 0.1526, 0.1932], [0.0991, 0.2022, 0.1453], [0.0018, 0.0581, 0.2661]])
OF0 = np.array([0.0767, 0.1945, 0.0704]); beta = np.array([0.0265, 0.2294, 0.7441]); wc = 1 - 0.2236
I = np.eye(3); L = np.linalg.inv(I - OH); lam = beta @ L; m0 = lam @ OF0; up0 = lam[:2] @ OF0[:2]
# upstreamness (Antras-Chor): share of output sold to firms, average distance to final demand
Dsales = (OH.T * lam[None, :]) / lam[:, None]
U = np.linalg.solve(I - Dsales, np.ones(3))
print('sales to firms', Dsales.sum(1).round(3), 'upstreamness', U.round(3), 'theta_base', round(up0 / m0, 4))
rows = []
for dm, delta in [('base', np.array([0.90, 0.31, 0.16])), ('uniform', np.array([0.23] * 3))]:
    dh = delta * (1 - 0.99 * (1 - delta)) / (1 - 0.99 * delta * (1 - delta)); D = np.diag(dh)
    for th in [0, 0.25, 0.5056, 0.75, 1]:
        OF = np.r_[OF0[:2] * th * m0 / up0, (1 - th) * m0 / lam[2]]
        alpha = 1 - OH.sum(1) - OF
        M = I - D @ OH - wc * D @ np.outer(alpha, beta); Mi = np.linalg.inv(M)
        Gam = Mi @ D @ (OF + (1 - wc) * alpha)
        cent = L @ OF                              # long-run import centrality
        inh = 1 - OF / cent                        # inherited share
        phi = lam @ np.linalg.inv(D) @ M
        rows.append(dict(delta=dm, theta=th, OF1=OF[0], OF2=OF[1], OF3=OF[2], m=lam @ OF,
                         mtilde=1 - wc * lam @ alpha, G1=Gam[0], G2=Gam[1], G3=Gam[2],
                         cent1=cent[0], cent2=cent[1], cent3=cent[2], inh3=inh[2],
                         lamGamma=lam @ Gam, phiGamma=phi @ Gam / phi.sum()))
out = pd.DataFrame(rows); out.to_csv('results/upstream_anatomy.csv', index=False, float_format='%.4g')
pd.set_option('display.width', 250); print(out.round(4).to_string(index=False))
