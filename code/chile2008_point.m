function chile2008_point(regime, out_csv)
% Baseline regime welfare on the 3-sector Chile calibration when the IO primitives
% are replaced by the ones that data_calibration/build_chile_calibration.py now
% produces from the 2008-vintage CdeR table supplied on 2026-08-02
% (data_calibration/chile_calibration_results.json), instead of the primitives
% hard-coded in open_economy_network_chile.mod (earlier table vintage).
% Everything else (shocks 1%, rule 1.5/0.5/0.3, parameters) is the paper baseline.
% One regime per fresh MATLAB process.
addpath('C:\dynare\6.3\matlab');
global oo_ M_ options_

J = jsondecode(fileread('data_calibration/chile_calibration_results.json'));
txt = fileread('open_economy_network_chile.mod');
txt = regexprep(txt, '@#define REGIME = "float"', sprintf('@#define REGIME = "%s"', regime));
sub = @(t, name, val) regexprep(t, ['(?<![A-Z0-9_])' name '\s*=\s*[\d.]+;'], sprintf('%s = %.10f;', name, val));
for i = 1:3
    txt = sub(txt, sprintf('ALPHA%d', i), J.alpha(i));
    txt = sub(txt, sprintf('OF%d', i), J.OmegaF(i));
    txt = sub(txt, sprintf('BH%d', i), J.betaH(i));
    for j = 1:3
        txt = sub(txt, sprintf('OH%d%d', i, j), J.OmegaH(i, j));
    end
end
txt = regexprep(txt, 'graph_format=pdf', 'nograph');
txt = regexprep(txt, 'irf=40', 'irf=0');
fname = sprintf('oen_c08_%s', regime);
fid = fopen([fname '.mod'], 'w'); fwrite(fid, txt); fclose(fid);
eval(sprintf('dynare %s.mod', fname));

pn = cellstr(M_.param_names);
gp = @(n) M_.params(find(strcmp(pn, n), 1));
GAMMA = gp('GAMMA'); VARPHI = gp('VARPHI'); EPS = gp('EPS');
lam = [gp('LAMBDA_D1') gp('LAMBDA_D2') gp('LAMBDA_D3')];
dh  = [gp('DHAT1') gp('DHAT2') gp('DHAT3')];

var_list = {'piDC'; 'PIC'; 'y_gap'; 'PI1'; 'PI2'; 'PI3'; 'I'; 'S'; 'BSTAR'};
options_.order = 1; options_.irf = 0; options_.periods = 0;
options_.nograph = 1; options_.nomoments = 0; options_.nodecomposition = 1;
options_.nocorr = 1; options_.noprint = 1;
[info, oo_, options_, M_] = stoch_simul(M_, options_, oo_, var_list);
vn = cellstr(oo_.var_list);
d = @(n) oo_.var(find(strcmp(vn, n), 1), find(strcmp(vn, n), 1));
v = [d('y_gap') d('PI1') d('PI2') d('PI3')];
wo = 0.5 * (GAMMA + VARPHI) * v(1);
wp = 0.5 * sum(lam .* EPS .* (1 - dh) ./ dh .* v(2:4));
if ~exist(out_csv, 'file')
    fid = fopen(out_csv, 'w'); fprintf(fid, 'regime,lam1,lam2,lam3,w_output,w_pi,total\n'); fclose(fid);
end
fid = fopen(out_csv, 'a');
fprintf(fid, '%s,%.6f,%.6f,%.6f,%.10g,%.10g,%.10g\n', regime, lam, wo, wp, wo + wp);
fclose(fid);
fprintf('OK: %s done\n', regime);
end
