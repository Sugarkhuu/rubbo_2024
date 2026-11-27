function cross_sector_point(mode, out_csv, srcmod)
% CROSS_SECTOR_POINT  Shock-by-shock covariance of the sectoral log markup gaps mu_i = log(P_i/MC_i) - log(MU) at the
% baseline rule (3-sector Chile, data share of imported consumption), for the cross-sector term of the welfare loss
% (code/cross_sector_welfare_flex.py). mu_i's IRF = IRF(P_i)/P_i_ss - IRF(MC_i)/MC_i_ss (order 1).
%   mode : 'managed' (phi_s = 0 -> float, 0.3 -> managed) | 'peg'
addpath('C:\dynare\6.3\matlab');
global oo_ M_ options_
if nargin < 3, srcmod = 'open_economy_network_chile.mod'; end
txt = fileread(srcmod);
txt = regexprep(txt, '@#define REGIME = "float"', sprintf('@#define REGIME = "%s"', mode));
txt = regexprep(txt, 'graph_format=pdf', 'nograph');
txt = regexprep(txt, '(?m)^stoch_simul\(.*$', '');
fid = fopen('oen_xs.mod', 'w'); fwrite(fid, txt); fclose(fid);
eval('dynare oen_xs.mod noclearall nolog');
en = cellstr(M_.exo_names); vn = cellstr(M_.endo_names);
H = 1500;
options_.order = 1; options_.irf = H; options_.periods = 0; options_.nograph = 1; options_.nomoments = 1;
options_.nodecomposition = 1; options_.nocorr = 1; options_.noprint = 1;
vl = {'P1'; 'P2'; 'P3'; 'MC1'; 'MC2'; 'MC3'};
ss = cellfun(@(v) oo_.steady_state(strcmp(vn, v)), vl);
if strcmp(mode, 'managed'), phis = [0 0.3]; else, phis = 0; end
pn = cellstr(M_.param_names); ip = @(n) find(strcmp(pn, n), 1);
newf = ~exist(out_csv, 'file'); fid = fopen(out_csv, 'a');
if newf, fprintf(fid, 'regime,phi_s,shock,c11,c22,c33,c12,c13,c23\n'); end
for q = 1:numel(phis)
    if strcmp(mode, 'managed'), M_.params(ip('PHI_S')) = phis(q); end
    [info, oo_, options_, M_] = stoch_simul(M_, options_, oo_, vl);
    if info(1) ~= 0, error('solve failed'); end
    for k = 1:numel(en)
        g = @(v) local_get(oo_.irfs, [v '_' en{k}], H);
        mu = [g('P1') / ss(1) - g('MC1') / ss(4), g('P2') / ss(2) - g('MC2') / ss(5), g('P3') / ss(3) - g('MC3') / ss(6)];
        C = mu' * mu;
        fprintf(fid, '%s,%.2f,%s,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g\n', mode, phis(q), en{k}, C(1,1), C(2,2), C(3,3), C(1,2), C(1,3), C(2,3));
    end
end
fclose(fid); fprintf('OK xs %s\n', mode);
end

function x = local_get(irfs, f, H)
if isfield(irfs, f), x = irfs.(f)(:); x = [x; zeros(H - numel(x), 1)]; else, x = zeros(H, 1); end
end
