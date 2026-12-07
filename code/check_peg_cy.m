function check_peg_cy(regime)
% Risk-premium shock under the float or the peg: consumption, labor and the Domar-weighted output measure y_gap,
% order 1, baseline rule. Prints the impact responses and the sums of squares (used to interpret the gap between the
% utility-based and the quadratic welfare loss, 2026-12-07). One call = one fresh MATLAB process.
addpath('C:\dynare\6.3\matlab');
global oo_ M_ options_
txt = fileread('open_economy_network_chile.mod');
txt = regexprep(txt, '@#define REGIME = "\w+"', sprintf('@#define REGIME = "%s"', regime));
txt = regexprep(txt, 'graph_format=pdf', 'nograph');
txt = regexprep(txt, '(?m)^stoch_simul\(.*$', '');
txt = [txt sprintf('\nstoch_simul(order=1, irf=200, periods=0, nomoments, nocorr, nodecomposition, noprint, nograph) C Ltot y_gap GDP BSTAR;\n')];
fid = fopen('oen_cy.mod', 'w'); fwrite(fid, txt); fclose(fid);
dynare oen_cy.mod noclearall nolog
vn = cellstr(M_.endo_names); ss = @(v) oo_.steady_state(strcmp(vn, v));
c = oo_.irfs.C_eps_rp / ss('C'); l = oo_.irfs.Ltot_eps_rp / ss('Ltot'); y = oo_.irfs.y_gap_eps_rp;
fprintf('RESULT %s impact: C %.4f L %.4f y_gap %.4f | sumsq C %.3g L %.3g y_gap %.3g\n', regime, 100*c(1), 100*l(1), 100*y(1), ...
    sum(c.^2), sum(l.^2), sum(y.^2));
end
