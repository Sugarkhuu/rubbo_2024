function check_pc_flex(mode, regime)
% Saves order-1 IRFs (all shocks, 1%) of piDC, y_gap, PFH, P1..P3 for the sticky model (mode 'sticky', given regime)
% or its flexible-price twin (mode 'flex', all reset probabilities 0.999), plus the parameters needed to evaluate the
% flex-gap Phillips curve of the DC index (Proposition dc_flex) residual in code/check_pc_flex.py.
% One call = one fresh MATLAB process.
addpath('C:\dynare\6.3\matlab');
global oo_ M_ options_
txt = fileread('open_economy_network_chile.mod');
txt = regexprep(txt, '@#define REGIME = "\w+"', sprintf('@#define REGIME = "%s"', regime));
if strcmp(mode, 'flex')
    for i = 1:3, txt = regexprep(txt, sprintf('(?m)^DELTA%d\\s*=\\s*[\\d.]+;', i), sprintf('DELTA%d = 0.999;', i)); end
end
txt = regexprep(txt, 'graph_format=pdf', 'nograph');
txt = regexprep(txt, '(?m)^stoch_simul\(.*$', '');
txt = [txt sprintf('\nstoch_simul(order=1, irf=400, periods=0, nomoments, nocorr, nodecomposition, noprint, nograph) piDC y_gap PFH P1 P2 P3 PI1 PI2 PI3 C Ltot W PC MC1 MC2 MC3 S;\n')];
fid = fopen('oen_pc.mod', 'w'); fwrite(fid, txt); fclose(fid);
dynare oen_pc.mod noclearall nolog
vn = cellstr(M_.endo_names); pn = cellstr(M_.param_names);
ss = struct(); for v = {'PFH', 'P1', 'P2', 'P3', 'C', 'Ltot', 'W', 'PC', 'MC1', 'MC2', 'MC3', 'S'}, ss.(v{1}) = oo_.steady_state(strcmp(vn, v{1})); end
par = struct(); for v = {'BETA', 'GAMMA', 'VARPHI', 'OMEGA', 'BH1', 'BH2', 'BH3', 'OF1', 'OF2', 'OF3', 'LAMBDA_D1', ...
        'LAMBDA_D2', 'LAMBDA_D3', 'DHAT1', 'DHAT2', 'DHAT3', 'WDC1', 'WDC2', 'WDC3'}
    par.(v{1}) = M_.params(strcmp(pn, v{1}));
end
irfs = oo_.irfs; en = cellstr(M_.exo_names);
if ~exist('results/pccheck', 'dir'), mkdir('results/pccheck'); end
save(sprintf('results/pccheck/%s_%s.mat', mode, regime), 'irfs', 'ss', 'par', 'en');
fprintf('OK %s %s\n', mode, regime);
end
