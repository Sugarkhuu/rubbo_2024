function shock_scen_point(regime, out_csv)
% Regime welfare on the 3-sector Chile calibration when the shock set is
% DISCIPLINED BY DATA instead of "all s.d. = 1%". Shock multipliers (relative to
% the 1% baseline) come from data_estimation/*.py:
%   realset 'base' : all 1 (paper baseline)
%   realset 'half' : TFP s.d. = half of the GGDC labour-productivity-implied
%                    value (labour productivity overstates TFP volatility),
%                    pF = 3 (US import-price innovation 2.8-3.0%/qtr),
%                    pX = 6 (copper innovation 12% x ~0.5 export share)
%   realset 'full' : TFP s.d. = GGDC labour-productivity-implied [8 3.8 3.2],
%                    pF = 3, pX = 6
% crossed with risk-premium scale (rp) at the ESTIMATED persistence 0.90.
% One regime per fresh MATLAB process; Dynare parses once.
addpath('C:\dynare\6.3\matlab');
global oo_ M_ options_

txt = fileread('open_economy_network_chile.mod');
txt = regexprep(txt, '@#define REGIME = "float"', sprintf('@#define REGIME = "%s"', regime));
txt = regexprep(txt, 'graph_format=pdf', 'nograph');
txt = regexprep(txt, 'irf=40', 'irf=0');
fname = sprintf('oen_shk_%s', regime);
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
iname = @(n) find(strcmp(en, n), 1);
order = {'eps_a1', 'eps_a2', 'eps_a3', 'eps_pF', 'eps_D', 'eps_pX'};

sets = {'base', [1 1 1 1 1 1]; ...
        'half', [4 1.9 1.6 3 1 6]; ...
        'full', [8 3.8 3.2 3 1 6]};
rps = [0 0.1 0.25 0.5 1 1.5 2 3];

var_list = {'piDC'; 'PIC'; 'y_gap'; 'PI1'; 'PI2'; 'PI3'; 'I'; 'S'; 'BSTAR'};
options_.order = 1; options_.irf = 0; options_.periods = 0; options_.ar = 1;
options_.nograph = 1; options_.nomoments = 0; options_.nodecomposition = 1;
options_.nocorr = 1; options_.noprint = 1;

if ~exist(out_csv, 'file')
    fid = fopen(out_csv, 'w');
    fprintf(fid, 'regime,realset,rp_scale,status,var_ygap,var_pic,var_pidc,var_i,var_s,ac_s,sd_dS,w_output,w_pi,total\n');
    fclose(fid);
end
fid = fopen(out_csv, 'a');
M_.params(ip('RHO_RP')) = 0.90;
for k = 1:size(sets, 1)
  for rp = rps
    Sig = Sig0;
    for q = 1:numel(order)
        j = iname(order{q}); Sig(j, j) = Sig0(j, j) * sets{k, 2}(q)^2;
    end
    j = iname('eps_rp'); Sig(j, j) = Sig0(j, j) * rp^2;
    M_.Sigma_e = Sig;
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
    fprintf(fid, '%s,%s,%.3f,%d,%.10g,%.10g,%.10g,%.10g,%.10g,%.6f,%.8f,%.10g,%.10g,%.10g\n', ...
        regime, sets{k, 1}, rp, status, v(1), v(2), v(3), v(4), v(5), acs, sqrt(2 * v(5) * (1 - acs)), wo, wp, wo + wp);
  end
end
fclose(fid);
fprintf('OK: %s done\n', regime);
end
