function welfare_point(mode, scen, optstr, out_csv)
% WELFARE_POINT  Utility-based second-order welfare check (2026-12-07, referee comment 6).
% Evaluates household welfare E_0 sum beta^t [log C_t - L_t^(1+varphi)/(1+varphi)] at ORDER 2, conditional on
% starting at the steady state, for a set of rules, and compares it with the flexible-price twin. The welfare loss of a
% rule in consumption units is (1-beta)*(W_flex - W_rule) (log utility), x1e4 to match the quadratic loss.
% Model changes relative to open_economy_network_chile.mod (text substitution, master file untouched):
%   * Calvo price dispersion DSP_i = (1-delta_i) PI_i^eps DSP_i(-1) + delta_i PSTAR_i^(-eps) enters every factor demand
%     (labor, domestic and imported inputs) -- the nonlinear master omits it, which is harmless at order 1 only;
%   * a production subsidy that offsets the steady-state markup (MU = 1), the efficient-steady-state assumption of the
%     quadratic loss (the export-demand elasticity and incomplete markets still make the steady state inefficient);
%   * UTIL and WELF = UTIL + beta*WELF(+1).
% One call = one Dynare parse = one fresh MATLAB process (driver code/drive_welfare.sh).
%   mode : 'flex' (all reset probabilities 0.999) | 'managed' (loops the rule list) | 'peg'
%   optstr: rho [1] density dial (off-diagonal Omega^H, labor absorbs)
addpath('C:\dynare\6.3\matlab');
global oo_ M_ options_
o = struct('rho', 1);
parts = strsplit(optstr, ';');
for p = 1:numel(parts)
    if isempty(strtrim(parts{p})), continue; end
    kv = strsplit(parts{p}, '='); o.(strtrim(kv{1})) = str2double(strtrim(kv{2}));
end
txt = fileread('open_economy_network_chile.mod');
num = @(name) str2double(regexp(txt, ['(?<![A-Za-z0-9_])' name '\s*=\s*([\d.]+)\s*;'], 'tokens', 'once'));
OH = zeros(3); OF = zeros(1, 3);
for i = 1:3, OF(i) = num(sprintf('OF%d', i)); for j = 1:3, OH(i, j) = num(sprintf('OH%d%d', i, j)); end, end
OHf = diag(diag(OH)) + (OH - diag(diag(OH))) * o.rho;
ALPHA = 1 - sum(OHf, 2)' - OF;
sub = @(t, name, val) regexprep(t, ['(?<![A-Za-z0-9_])' name '\s*=\s*[\d.eE+-]+;'], sprintf('%s = %.8f;', name, val));
for i = 1:3
    txt = sub(txt, sprintf('ALPHA%d', i), ALPHA(i));
    for j = 1:3, txt = sub(txt, sprintf('OH%d%d', i, j), OHf(i, j)); end
end
reg = mode; if strcmp(mode, 'flex'), reg = 'managed'; end
txt = regexprep(txt, '@#define REGIME = "\w+"', sprintf('@#define REGIME = "%s"', reg));
if strcmp(mode, 'flex')
    for i = 1:3, txt = regexprep(txt, sprintf('(?m)^DELTA%d\\s*=\\s*[\\d.]+;', i), sprintf('DELTA%d = 0.999;', i)); end
end
% --- welfare model ---
txt = regexprep(txt, '(?m)^var\s*$', sprintf('var\n  DSP1 DSP2 DSP3 UTIL WELF'), 'once');
im = regexp(txt, '(?m)^model;', 'once'); ie = regexp(txt(im:end), '(?m)^end;', 'once') + im - 1;
mb = txt(im:ie - 1);
for i = 1:3
    n0 = numel(strfind(mb, sprintf('MC%d*Y%d', i, i)));
    if n0 < 5, error('dispersion substitution: MC%d*Y%d found %d times', i, i, n0); end
    mb = strrep(mb, sprintf('MC%d*Y%d', i, i), sprintf('MC%d*Y%d*DSP%d', i, i, i));
    pat = sprintf('PSTAR%d = (EPS/(EPS-1)) * X1_%d/X2_%d;', i, i, i);
    if numel(strfind(mb, pat)) ~= 1, error('markup pattern %d', i); end
    mb = strrep(mb, pat, sprintf('PSTAR%d = MUW * X1_%d/X2_%d;', i, i, i));
    mb = [mb sprintf('DSP%d = (1-DELTA%d)*PI%d^EPS*DSP%d(-1) + DELTA%d*PSTAR%d^(-EPS);\n', i, i, i, i, i, i)];
end
mb = [mb sprintf('UTIL = log(C) - Ltot^(1+VARPHI)/(1+VARPHI);\nWELF = UTIL + BETA*WELF(+1);\n')];
txt = [txt(1:im - 1) sprintf('parameters MUW;\nMUW = 1;\n') mb txt(ie:end)];
if numel(strfind(txt, 'MU = EPS/(EPS-1);')) ~= 1, error('MU line'); end
txt = strrep(txt, 'MU = EPS/(EPS-1);', 'MU = MUW;');
txt = strrep(txt, sprintf('I = 1/BETA;'), sprintf('DSP1 = 1; DSP2 = 1; DSP3 = 1;\nUTIL = log(C) - Ltot^(1+VARPHI)/(1+VARPHI); WELF = UTIL/(1-BETA);\nI = 1/BETA;'));
txt = regexprep(txt, 'graph_format=pdf', 'nograph');
txt = regexprep(txt, '(?m)^stoch_simul\(.*$', '');
txt = [txt sprintf('\nstoch_simul(order=2, irf=0, periods=0, nomoments, nocorr, nodecomposition, noprint, nograph) WELF;\n')];
fname = sprintf('oen_wf_%s', mode);
fid = fopen([fname '.mod'], 'w'); fwrite(fid, txt); fclose(fid);
eval(sprintf('dynare %s.mod noclearall nolog', fname));

pn = cellstr(M_.param_names); vn = cellstr(M_.endo_names);
ip = @(n) find(strcmp(pn, n), 1); gp = @(n) M_.params(ip(n));
if abs(gp('GAMMA') - 1) > 1e-9, error('log utility assumed'); end
if abs(gp('ALPHA3') - ALPHA(3)) > 1e-6, error('density substitution failed'); end
M_.params(ip('RHO_RP')) = 0.8;
iW = find(strcmp(vn, 'WELF'));
options_.order = 2; options_.irf = 0; options_.periods = 0; options_.nograph = 1; options_.nomoments = 1;
options_.nodecomposition = 1; options_.nocorr = 1; options_.noprint = 1;
if strcmp(mode, 'managed')
    [b, a] = ndgrid([0 0.1 0.2 0.3 0.5 1], 1:4); R0 = [1.5 0.5; 5 1; 20 0; 50 0];
    rules = [R0(a(:), :), b(:)];
else
    rules = [1.5 0.5 0];
end
newf = ~exist(out_csv, 'file'); f = fopen(out_csv, 'a');
if newf, fprintf(f, 'scen,mode,rho,phi_pi,phi_y,phi_s,shock,status,W,Wss,beta\n'); end
en = cellstr(M_.exo_names); Sig0 = M_.Sigma_e;
for q = 1:size(rules, 1)
    M_.params(ip('PHI_PI')) = rules(q, 1); M_.params(ip('PHI_Y')) = rules(q, 2);
    if ~isempty(ip('PHI_S')), M_.params(ip('PHI_S')) = rules(q, 3); end
    for k = 0:numel(en)      % k = 0: all shocks; k > 0: that shock alone (order-2 welfare is additive in Sigma_e)
        if k == 0, M_.Sigma_e = Sig0; lab = 'all'; else, M_.Sigma_e = zeros(size(Sig0)); M_.Sigma_e(k, k) = Sig0(k, k); lab = en{k}; end
        st = 0; W = nan;
        try
            [info, oo_, options_, M_] = stoch_simul(M_, options_, oo_, {'WELF'}); st = info(1);
            if st == 0, W = oo_.dr.ys(iW) + 0.5 * oo_.dr.ghs2(oo_.dr.inv_order_var(iW)); end
        catch err, st = -1; disp(err.message);
        end
        fprintf(f, '%s,%s,%.4f,%.4f,%.4f,%.4f,%s,%d,%.12g,%.12g,%.6f\n', scen, mode, o.rho, rules(q, :), lab, st, W, oo_.dr.ys(iW), gp('BETA'));
    end
    M_.Sigma_e = Sig0;
end
fclose(f);
fprintf('OK %s %s\n', mode, scen);
end
