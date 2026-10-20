function opt_rule_point_data(scen, rho, realset, rp_scale, delta_mode, of_mode, out_csv)
% Value of the exchange-rate term in the managed-float rule at DATA-BASED shock
% sizes (Section "Empirical Discipline and Validation"), for ONE structural scenario.
% Same structure as opt_rule_point_slice.m (one parse, grid over phi_s on a plain
% near-optimal rule), but with
%   realset  : 'base' (all 1%), 'half' or 'full' real-shock sizes (multipliers on 1%
%              for [TFP-R TFP-M TFP-S import-price foreign-demand export-price]:
%              half = [4 1.9 1.6 3 1 6], full = [8 3.8 3.2 3 1 6])
%   rp_scale : risk-premium s.d. as a multiple of 1% (0 = off, 0.1 = sovereign spread,
%              1.23 etc. = volatility-matched), with persistence rho_RP = 0.90
%   rho      : domestic-network density (0 = no cross-sector network, 1 = Chile data)
%   delta_mode : 'base' | 'uniform';  of_mode : 'base' | 'uniform' | 'zero'
% Rules: (phi_pi, phi_y) in {(20,1), (5,1)}, phi_s on a grid.
addpath('C:\dynare\6.3\matlab');
global oo_ M_ options_

OH_diag = [0.0750, 0.2022, 0.2661];
OH_off = [0.1526, 0.1932; 0.0991, 0.1453; 0.0018, 0.0581];
OF_base = [0.0767, 0.1945, 0.0704];
switch of_mode
    case 'base',    OF_k = OF_base;
    case 'uniform', OF_k = [0.10 0.10 0.10];
    case 'zero',    OF_k = [0 0 0];
    otherwise, error('bad of_mode');
end
OH_k = rho * OH_off;
ALPHA_k = 1 - OH_diag - rho * sum(OH_off, 2)' - OF_k;
if any(ALPHA_k <= 0), error('Infeasible shares'); end

txt = fileread('open_economy_network_chile_managed.mod');
sub = @(t, name, val) regexprep(t, [name '\s*=\s*[\d.]+;'], sprintf('%s = %.6f;', name, val));
for i = 1:3
    txt = sub(txt, sprintf('ALPHA%d', i), ALPHA_k(i));
    txt = sub(txt, sprintf('OF%d', i), OF_k(i));
end
txt = sub(txt, 'OH12', OH_k(1,1)); txt = sub(txt, 'OH13', OH_k(1,2));
txt = sub(txt, 'OH21', OH_k(2,1)); txt = sub(txt, 'OH23', OH_k(2,2));
txt = sub(txt, 'OH31', OH_k(3,1)); txt = sub(txt, 'OH32', OH_k(3,2));
if strcmp(delta_mode, 'uniform')
    for i = 1:3, txt = sub(txt, sprintf('DELTA%d', i), 0.23); end
end
txt = regexprep(txt, 'graph_format=pdf', 'nograph');
txt = regexprep(txt, 'irf=40', 'irf=0');

fname = sprintf('oen_optdata_%s', regexprep(scen, '[^A-Za-z0-9]', ''));
fid = fopen([fname '.mod'], 'w'); fwrite(fid, txt); fclose(fid);
eval(sprintf('dynare %s.mod', fname));

pn = cellstr(M_.param_names);
gp = @(n) M_.params(find(strcmp(pn, n), 1));
ip = @(n) find(strcmp(pn, n), 1);
GAMMA = gp('GAMMA'); VARPHI = gp('VARPHI'); EPS = gp('EPS');
lam = [gp('LAMBDA_D1') gp('LAMBDA_D2') gp('LAMBDA_D3')];
dh  = [gp('DHAT1') gp('DHAT2') gp('DHAT3')];

switch realset
    case 'base', mult = [1 1 1 1 1 1];
    case 'half', mult = [4 1.9 1.6 3 1 6];
    case 'full', mult = [8 3.8 3.2 3 1 6];
    otherwise, error('bad realset');
end
order = {'eps_a1', 'eps_a2', 'eps_a3', 'eps_pF', 'eps_D', 'eps_pX'};
en = cellstr(M_.exo_names);
Sig = M_.Sigma_e;
for q = 1:numel(order)
    j = find(strcmp(en, order{q}), 1); Sig(j, j) = Sig(j, j) * mult(q)^2;
end
irp = find(strcmp(en, 'eps_rp'), 1);
Sig(irp, irp) = Sig(irp, irp) * rp_scale^2;
M_.Sigma_e = Sig;
M_.params(ip('RHO_RP')) = 0.90;

var_list = {'piDC'; 'PIC'; 'y_gap'; 'PI1'; 'PI2'; 'PI3'; 'I'; 'S'; 'BSTAR'};
options_.order = 1; options_.irf = 0; options_.periods = 0;
options_.nograph = 1; options_.nomoments = 0; options_.nodecomposition = 1;
options_.nocorr = 1; options_.noprint = 1;

rules = [20 1; 5 1];
phi_s_g = [0 0.05 0.1 0.2 0.3 0.4 0.5 0.75 1 1.5 2 3];

if ~exist(out_csv, 'file')
    fid = fopen(out_csv, 'w');
    fprintf(fid, 'scen,rho,realset,rp_scale,phi_pi,phi_y,phi_s,status,var_ygap,var_s,w_output,w_pi,total\n');
    fclose(fid);
end
fid = fopen(out_csv, 'a');
for r = 1:size(rules, 1)
  for c = phi_s_g
    M_.params(ip('PHI_PI')) = rules(r, 1); M_.params(ip('PHI_Y')) = rules(r, 2); M_.params(ip('PHI_S')) = c;
    status = 0; v = nan(1, 6);
    try
      [info, oo_, options_, M_] = stoch_simul(M_, options_, oo_, var_list);
      if info(1) ~= 0
          status = info(1);
      else
          vn = cellstr(oo_.var_list);
          d = @(n) oo_.var(find(strcmp(vn, n), 1), find(strcmp(vn, n), 1));
          v = [d('y_gap') d('S') d('PI1') d('PI2') d('PI3') 0];
      end
    catch
      status = -1;
    end
    wo = 0.5 * (GAMMA + VARPHI) * v(1);
    wp = 0.5 * sum(lam .* EPS .* (1 - dh) ./ dh .* v(3:5));
    fprintf(fid, '%s,%.4f,%s,%.4f,%.4f,%.4f,%.4f,%d,%.10g,%.10g,%.10g,%.10g,%.10g\n', ...
        scen, rho, realset, rp_scale, rules(r, 1), rules(r, 2), c, status, v(1), v(2), wo, wp, wo + wp);
  end
end
fclose(fid);
fprintf('OK: %s done\n', scen);
end
