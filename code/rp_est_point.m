function rp_est_point(regime, out_csv)
% Regime welfare on the 3-sector Chile calibration over a grid of
% (risk-premium shock scale, risk-premium persistence), so the headline can be
% re-evaluated at ESTIMATED values of the risk-premium process
% (data_estimation/est_rp.py). Also reports the model-implied s.d. of the
% quarterly depreciation, used to bound sigma_RP by matching the observed one.
%
% regime : 'float' | 'managed' | 'peg'  (baseline rule 1.5 / 0.5 / 0.3)
% One regime per fresh MATLAB process; Dynare parses once, the grid reruns
% stoch_simul after changing M_.params(RHO_RP) / M_.Sigma_e (neither enters
% the steady state). Welfare = code/analysis.py:compute_welfare formula.
addpath('C:\dynare\6.3\matlab');
global oo_ M_ options_

txt = fileread('open_economy_network_chile.mod');
txt = regexprep(txt, '@#define REGIME = "float"', sprintf('@#define REGIME = "%s"', regime));
txt = regexprep(txt, 'graph_format=pdf', 'nograph');
txt = regexprep(txt, 'irf=40', 'irf=0');
fname = sprintf('oen_rpest_%s', regime);
fid = fopen([fname '.mod'], 'w'); fwrite(fid, txt); fclose(fid);
eval(sprintf('dynare %s.mod', fname));

pn = cellstr(M_.param_names);
gp = @(n) M_.params(find(strcmp(pn, n), 1));
ip = @(n) find(strcmp(pn, n), 1);
GAMMA = gp('GAMMA'); VARPHI = gp('VARPHI'); EPS = gp('EPS');
lam = [gp('LAMBDA_D1') gp('LAMBDA_D2') gp('LAMBDA_D3')];
dh  = [gp('DHAT1') gp('DHAT2') gp('DHAT3')];

en = cellstr(M_.exo_names);
Sig0 = M_.Sigma_e;
irp = find(strcmp(en, 'eps_rp'), 1);

var_list = {'piDC'; 'PIC'; 'y_gap'; 'PI1'; 'PI2'; 'PI3'; 'I'; 'S'; 'BSTAR'};
options_.order = 1; options_.irf = 0; options_.periods = 0; options_.ar = 1;
options_.nograph = 1; options_.nomoments = 0; options_.nodecomposition = 1;
options_.nocorr = 1; options_.noprint = 1;

scales = [0 0.05 0.1 0.25 0.5 1 2 3 5];
rhos = [0.80 0.90];

if ~exist(out_csv, 'file')
    fid = fopen(out_csv, 'w');
    fprintf(fid, 'regime,rp_scale,rho_rp,status,var_ygap,var_pic,var_pidc,var_i,var_s,ac_s,sd_dS,w_output,w_pi,total\n');
    fclose(fid);
end
fid = fopen(out_csv, 'a');
for rr = rhos
  for sc = scales
    M_.params(ip('RHO_RP')) = rr;
    Sig = Sig0; Sig(irp, irp) = Sig0(irp, irp) * sc^2; M_.Sigma_e = Sig;
    status = 0; v = nan(1, 9); acs = NaN;
    try
      [info, oo_, options_, M_] = stoch_simul(M_, options_, oo_, var_list);
      if info(1) ~= 0
          status = info(1);
      else
          vn = cellstr(oo_.var_list);
          ix = @(n) find(strcmp(vn, n), 1);
          d = @(n) oo_.var(ix(n), ix(n));
          v = [d('y_gap') d('PIC') d('piDC') d('I') d('S') d('BSTAR') d('PI1') d('PI2') d('PI3')];
          acs = oo_.autocorr{1}(ix('S'), ix('S'));
      end
    catch
      status = -1;
    end
    wo = 0.5 * (GAMMA + VARPHI) * v(1);
    wp = 0.5 * sum(lam .* EPS .* (1 - dh) ./ dh .* v(7:9));
    sddS = sqrt(2 * v(5) * (1 - acs));
    fprintf(fid, '%s,%.4f,%.2f,%d,%.10g,%.10g,%.10g,%.10g,%.10g,%.6f,%.8f,%.10g,%.10g,%.10g\n', ...
        regime, sc, rr, status, v(1), v(2), v(3), v(4), v(5), acs, sddS, wo, wp, wo + wp);
  end
end
fclose(fid);
fprintf('OK: %s done\n', regime);
end
