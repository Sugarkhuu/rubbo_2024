function xs_cov_point(scen, optstr, out_csv)
% XS_COV_POINT  Markup-gap covariances for the CROSS-SECTOR term of the welfare loss, over a set of rules, for one
% structural scenario (one Dynare parse per fresh MATLAB process). The cross-sector term itself is computed in
% code/xs_add_cross_sector.py from these covariances and the scenario's shares (written to <out_csv>_params.csv).
% mu_i = log(P_i/MC_i) - log markup; IRF(mu_i) = IRF(P_i)/P_i_ss - IRF(MC_i)/MC_i_ss (order 1, as in
% code/cross_sector_point.m). Covariances summed over all shocks (each IRF is for a 1 s.d. shock, so the sum is the
% unconditional covariance at the scenario's shock sizes).
%
%   optstr keys [defaults]:
%     rho [1]        network density dial on off-diagonal Omega^H
%     delta [base]   base | uniform (0.23) | d3_<x> (Services reset probability x)
%     of [base]      base | zero | tilt<theta> (upstreamness: total import intensity fixed, share theta upstream)
%     rp [1]         risk-premium s.d. multiple
%     regime [managed]  managed | peg
%     grid [full]    full: phi_pi {1.5,3,5,10,20,50} x phi_y {0,.5,1,2} x phi_s {0,.05,.1,.2,.3,.5,.75,1,1.5,2}
%                    base: the baseline rule (1.5, 0.5) with phi_s = 0 (managed) / the peg
addpath('C:\dynare\6.3\matlab');
global oo_ M_ options_
o = struct('rho', 1, 'delta', 'base', 'of', 'base', 'rp', 1, 'regime', 'managed', 'grid', 'full');
parts = strsplit(optstr, ';');
for p = 1:numel(parts)
    if isempty(strtrim(parts{p})), continue; end
    kv = strsplit(parts{p}, '='); key = strtrim(kv{1}); val = strtrim(kv{2});
    if any(strcmp(key, {'rho', 'rp'})), o.(key) = str2double(val); else, o.(key) = val; end
end

% ---------------- structure (as code/regime_point.m and code/flexgap_struct_point.m) ----------------
OH_diag = [0.0750, 0.2022, 0.2661];
OF_base = [0.0767, 0.1945, 0.0704];
TRI = [0 0.1526 0.1932; 0.0991 0 0.1453; 0.0018 0.0581 0];
OFF = o.rho * TRI;
OHf = diag(OH_diag) + OFF;
if strcmp(o.of, 'base'), OF = OF_base;
elseif strcmp(o.of, 'zero'), OF = [0 0 0];
elseif strncmp(o.of, 'tilt', 4)
    theta = str2double(o.of(5:end));
    bH = [0.0265, 0.2294, 0.7441];
    lamk = bH / (eye(3) - OHf);
    m0 = lamk * OF_base'; up0 = lamk(1:2) * OF_base(1:2)';
    OF = [OF_base(1:2) * theta * m0 / up0, (1 - theta) * m0 / lamk(3)];
else, error('bad of');
end
ALPHA = 1 - OH_diag - sum(OFF, 2)' - OF;
if any(ALPHA <= 0), error('infeasible shares'); end
dl = [0.90 0.31 0.16];
if strcmp(o.delta, 'uniform'), dl = [0.23 0.23 0.23];
elseif strncmp(o.delta, 'd3_', 3), dl(3) = str2double(o.delta(4:end));
end

txt = fileread('open_economy_network_chile.mod');
sub = @(t, name, val) regexprep(t, ['(?<![A-Za-z0-9_])' name '\s*=\s*[\d.eE+-]+;'], sprintf('%s = %.8f;', name, val));
for i = 1:3
    txt = sub(txt, sprintf('ALPHA%d', i), ALPHA(i));
    txt = sub(txt, sprintf('OF%d', i), OF(i));
    txt = sub(txt, sprintf('OH%d%d', i, i), OH_diag(i));
    for j = 1:3, if i ~= j, txt = sub(txt, sprintf('OH%d%d', i, j), OFF(i, j)); end, end
end
txt = regexprep(txt, '@#define REGIME = "float"', sprintf('@#define REGIME = "%s"', o.regime));
for i = 1:3, txt = regexprep(txt, sprintf('(?m)^DELTA%d\\s*=\\s*[\\d.]+;', i), sprintf('DELTA%d = %.6f;', i, dl(i))); end
txt = regexprep(txt, 'graph_format=pdf', 'nograph');
txt = regexprep(txt, '(?m)^stoch_simul\(.*$', '');
txt = [txt sprintf('\nstoch_simul(order=1, irf=0, periods=0, nomoments, nocorr, nodecomposition, noprint, nograph) y_gap;\n')];
fname = sprintf('oen_xs_%s', o.regime);
fid = fopen([fname '.mod'], 'w'); fwrite(fid, txt); fclose(fid);
eval(sprintf('dynare %s.mod noclearall nolog', fname));

pn = cellstr(M_.param_names); en = cellstr(M_.exo_names); vn = cellstr(M_.endo_names);
gp = @(n) M_.params(find(strcmp(pn, n), 1)); ip = @(n) find(strcmp(pn, n), 1);
if max(abs([gp('DELTA1') gp('DELTA2') gp('DELTA3')] - dl)) > 1e-6, error('DELTA substitution failed'); end
if max(abs([gp('OF1') gp('OF2') gp('OF3')] - OF)) > 1e-6, error('OF substitution failed'); end
if abs(gp('ALPHA3') - ALPHA(3)) > 1e-6, error('ALPHA substitution failed'); end
irp = find(strcmp(en, 'eps_rp'), 1);
M_.Sigma_e(irp, irp) = M_.Sigma_e(irp, irp) * o.rp^2;

% shares used by the cross-sector quadratic forms
pf = [out_csv(1:end-4) '_params.csv'];
newp = ~exist(pf, 'file'); fp = fopen(pf, 'a');
if newp, fprintf(fp, 'scen,a1,a2,a3,oh11,oh12,oh13,oh21,oh22,oh23,oh31,oh32,oh33,of1,of2,of3\n'); end
OHm = OHf;
fprintf(fp, '%s,%s\n', scen, strjoin(arrayfun(@(x) sprintf('%.8f', x), [ALPHA, reshape(OHm', 1, []), OF], 'UniformOutput', false), ','));
fclose(fp);

H = 1500;
options_.order = 1; options_.irf = H; options_.periods = 0; options_.nograph = 1; options_.nomoments = 1;
options_.nodecomposition = 1; options_.nocorr = 1; options_.noprint = 1;
vl = {'P1'; 'P2'; 'P3'; 'MC1'; 'MC2'; 'MC3'};
ss = cellfun(@(v) oo_.steady_state(strcmp(vn, v)), vl);

if strcmp(o.grid, 'full')
    [c, b, a] = ndgrid([0 0.05 0.1 0.2 0.3 0.5 0.75 1 1.5 2], [0 0.5 1 2], [1.5 3 5 10 20 50]);
    rules = [a(:), b(:), c(:)];
else
    rules = [1.5 0.5 0];
end
if strcmp(o.regime, 'peg'), rules = [1.5 0.5 0]; end

newf = ~exist(out_csv, 'file'); fid = fopen(out_csv, 'a');
if newf, fprintf(fid, 'scen,regime,phi_pi,phi_y,phi_s,status,c11,c22,c33,c12,c13,c23\n'); end
for q = 1:size(rules, 1)
    M_.params(ip('PHI_PI')) = rules(q, 1); M_.params(ip('PHI_Y')) = rules(q, 2);
    if strcmp(o.regime, 'managed'), M_.params(ip('PHI_S')) = rules(q, 3); end
    st = 0; C = nan(3);
    try
        [info, oo_, options_, M_] = stoch_simul(M_, options_, oo_, vl); st = info(1);
    catch, st = -1;
    end
    if st == 0
        C = zeros(3);
        for k = 1:numel(en)
            g = @(v) local_get(oo_.irfs, [v '_' en{k}], H);
            mu = [g('P1') / ss(1) - g('MC1') / ss(4), g('P2') / ss(2) - g('MC2') / ss(5), g('P3') / ss(3) - g('MC3') / ss(6)];
            C = C + mu' * mu;
        end
    end
    fprintf(fid, '%s,%s,%.4f,%.4f,%.4f,%d,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g\n', scen, o.regime, rules(q, :), st, ...
        C(1,1), C(2,2), C(3,3), C(1,2), C(1,3), C(2,3));
end
fclose(fid);
fprintf('OK xs %s %s\n', scen, o.regime);
end

function x = local_get(irfs, f, H)
if isfield(irfs, f), x = irfs.(f)(:); x = [x; zeros(H - numel(x), 1)]; else, x = zeros(H, 1); end
end
