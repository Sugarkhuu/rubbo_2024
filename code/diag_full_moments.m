function diag_full_moments(srcmod, N)
% DIAG_FULL_MOMENTS  Closed-gap float loss (phi_s=0) of a full-resolution model computed two ways: IRF sums
% (population, as in nsector_regime_point.m) and a long simulation (periods 20000, as in run_full_regime_welfare.m),
% component by component, to explain differences between the two pipelines.
global oo_ M_ options_
txt = fileread(srcmod);
txt = regexprep(txt, '@#define REGIME = "\w+"', '@#define REGIME = "managed"');
txt = regexprep(txt, '(?m)^stoch_simul\(.*$', '');
txt = [txt sprintf('\nstoch_simul(order=1, irf=0, periods=0, nomoments, nocorr, nodecomposition, noprint, nograph) y_gap;\n')];
fid = fopen('oen_diag.mod', 'w'); fwrite(fid, txt); fclose(fid);
eval('dynare oen_diag.mod noclearall nolog');
pn = cellstr(M_.param_names); en = cellstr(M_.exo_names); gp = @(n) M_.params(find(strcmp(pn, n), 1)); ip = @(n) find(strcmp(pn, n), 1);
M_.params(ip('PHI_S')) = 0;
lam = arrayfun(@(i) gp(sprintf('LAMBDA_D%d', i)), 1:N); dh = arrayfun(@(i) gp(sprintf('DHAT%d', i)), 1:N);
kap = 0.5 * lam .* gp('EPS') .* (1 - dh) ./ dh; cg = 0.5 * (gp('GAMMA') + gp('VARPHI'));
vl = [{'y_gap'}; arrayfun(@(i) sprintf('PI%d', i), (1:N)', 'UniformOutput', false)];
H = 1500; options_.order = 1; options_.irf = H; options_.periods = 0; options_.nograph = 1; options_.nomoments = 1; options_.noprint = 1;
[~, oo_, options_, M_] = stoch_simul(M_, options_, oo_, vl);
vi = zeros(1, N + 1);
for k = 1:numel(en)
    for j = 1:N + 1
        f = [vl{j} '_' en{k}]; if isfield(oo_.irfs, f), vi(j) = vi(j) + sum(oo_.irfs.(f).^2); end
    end
end
options_.irf = 0; options_.periods = 20000; options_.nomoments = 0; options_.drop = 100;
set_dynare_seed(1);
[~, oo_, options_, M_] = stoch_simul(M_, options_, oo_, vl);
vn = cellstr(oo_.var_list); vs = zeros(1, N + 1);
for j = 1:N + 1, ix = find(strcmp(vn, vl{j})); vs(j) = oo_.var(ix, ix); end
fprintf('DIAG y_gap var: irf %.4g  sim %.4g\n', vi(1), vs(1));
fprintf('DIAG loss gap term: irf %.3f sim %.3f ; dispersion: irf %.3f sim %.3f (x1e-4)\n', 1e4 * cg * vi(1), 1e4 * cg * vs(1), ...
    1e4 * sum(kap .* vi(2:end)), 1e4 * sum(kap .* vs(2:end)));
[~, o] = sort(kap .* vs(2:end), 'descend');
for j = o(1:5), fprintf('DIAG sector %d kap %.3g var irf %.3g sim %.3g\n', j, kap(j), vi(j + 1), vs(j + 1)); end
end
