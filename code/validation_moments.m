function validation_moments(regime, out_csv)
% Model-implied (unconditional) moments for the empirical validation exercise
% (Section "Empirical validation"): s.d. of quarterly CPI inflation, depreciation
% and the policy rate, and the unconditional exchange-rate pass-through to CPI
%   PT(h) = sum_{j=0..h} Cov(pi_{t+j}, dS_t) / Var(dS_t),
% the population analogue of the local-projection slope estimated on Chilean
% data in data_estimation/validate.py. Evaluated on a grid of risk-premium
% shock scales / persistence so the comparison can be read at estimated values.
% One regime per fresh MATLAB process; Dynare parses once.
addpath('C:\dynare\6.3\matlab');
global oo_ M_ options_

txt = fileread('open_economy_network_chile.mod');
txt = regexprep(txt, '@#define REGIME = "float"', sprintf('@#define REGIME = "%s"', regime));
txt = regexprep(txt, 'graph_format=pdf', 'nograph');
txt = regexprep(txt, 'irf=40', 'irf=0');
fname = sprintf('oen_valid_%s', regime);
fid = fopen([fname '.mod'], 'w'); fwrite(fid, txt); fclose(fid);
eval(sprintf('dynare %s.mod', fname));

pn = cellstr(M_.param_names);
ip = @(n) find(strcmp(pn, n), 1);
en = cellstr(M_.exo_names);
Sig0 = M_.Sigma_e;
irp = find(strcmp(en, 'eps_rp'), 1);

var_list = {'PIC'; 'S'; 'I'; 'y_gap'};
H = 9;
options_.order = 1; options_.irf = 0; options_.periods = 0; options_.ar = H + 2;
options_.nograph = 1; options_.nomoments = 0; options_.nodecomposition = 1;
options_.nocorr = 1; options_.noprint = 1;

scales = [0 0.1 0.25 0.5 1 2 5];
rhos = [0.80 0.90];

if ~exist(out_csv, 'file')
    fid = fopen(out_csv, 'w');
    fprintf(fid, 'regime,rp_scale,rho_rp,sd_pic,sd_dS,sd_i,corr_pic_dS,pt0,pt1,pt2,pt4,pt8\n');
    fclose(fid);
end
fid = fopen(out_csv, 'a');
for rr = rhos
  for sc = scales
    M_.params(ip('RHO_RP')) = rr;
    Sig = Sig0; Sig(irp, irp) = Sig0(irp, irp) * sc^2; M_.Sigma_e = Sig;
    out = nan(1, 9);
    try
      [info, oo_, options_, M_] = stoch_simul(M_, options_, oo_, var_list);
      if info(1) == 0
          vn = cellstr(oo_.var_list);
          ix = @(n) find(strcmp(vn, n), 1);
          iP = ix('PIC'); iS = ix('S'); iI = ix('I');
          G = oo_.gamma_y;      % G{1} = covariance matrix; G{k+1}(i,j) = corr(y_i,t, y_j,t-k)
          sdv = sqrt(diag(G{1}));
          g = @(i, j, k) (k == 0) * G{1}(i, j) + (k > 0) * G{max(k, 1) + 1}(i, j) * sdv(i) * sdv(j);
          varS = G{1}(iS, iS); varP = G{1}(iP, iP); varI = G{1}(iI, iI);
          vdS = 2 * (varS - g(iS, iS, 1));
          % Cov(pi_{t+j}, dS_t) = E[pi_{t+j} S_t] - E[pi_{t+j} S_{t-1}]
          cv = @(j) g(iP, iS, j) - g(iP, iS, j + 1);
          cum = cumsum(arrayfun(cv, 0:8));
          pt = cum / vdS;
          out = [sqrt(varP) sqrt(vdS) sqrt(varI) cv(0)/sqrt(varP*vdS) pt(1) pt(2) pt(3) pt(5) pt(9)];
      end
    catch
    end
    fprintf(fid, '%s,%.4f,%.2f,%.8f,%.8f,%.8f,%.6f,%.6f,%.6f,%.6f,%.6f,%.6f\n', regime, sc, rr, out);
  end
end
fclose(fid);
fprintf('OK: %s done\n', regime);
end
