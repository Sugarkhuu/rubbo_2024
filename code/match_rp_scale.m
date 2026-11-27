function match_rp_scale(target_sd_dS, rho_rp)
% Risk-premium shock scale k that makes the model's s.d. of quarterly depreciation under Float equal the data
% (5.1%), for each real-shock set of validation_joint.m. Order 1: Var(dS) = A + k^2 B, so two solves suffice.
% Prints k per set. One fresh MATLAB process (project sweep pattern).
if nargin < 1, target_sd_dS = 0.051; end
if nargin < 2, rho_rp = 0.90; end
global oo_ M_ options_
txt = fileread('open_economy_network_chile.mod');
txt = regexprep(txt, '@#define REGIME = "float"', '@#define REGIME = "float"');
txt = regexprep(txt, 'graph_format=pdf', 'nograph');
txt = regexprep(txt, 'irf=40', 'irf=0');
fid = fopen('oen_matchrp.mod', 'w'); fwrite(fid, txt); fclose(fid);
eval('dynare oen_matchrp.mod');
pn = cellstr(M_.param_names); en = cellstr(M_.exo_names);
M_.params(find(strcmp(pn, 'RHO_RP'), 1)) = rho_rp;
Sig0 = M_.Sigma_e; irp = find(strcmp(en, 'eps_rp'), 1);
sets = {'base', [1 1 1 1 1 1]; 'half', [4 1.9 1.6 3 1 6]; 'full', [8 3.8 3.2 3 1 6]};
orderx = {'eps_a1', 'eps_a2', 'eps_a3', 'eps_pF', 'eps_D', 'eps_pX'};
options_.order = 1; options_.irf = 0; options_.periods = 0; options_.ar = 2;
options_.nograph = 1; options_.nomoments = 0; options_.nodecomposition = 1; options_.nocorr = 1; options_.noprint = 1;
for k = 1:size(sets, 1)
    v = zeros(1, 2);
    for j = 1:2
        Sig = Sig0; Sig(irp, irp) = Sig0(irp, irp) * (j - 1)^2;
        for q = 1:numel(orderx)
            jj = find(strcmp(en, orderx{q}), 1); Sig(jj, jj) = Sig0(jj, jj) * sets{k, 2}(q)^2;
        end
        M_.Sigma_e = Sig;
        [~, oo_, options_, M_] = stoch_simul(M_, options_, oo_, {'S'});
        G = oo_.gamma_y; c0 = G{1}; c1 = G{2};          % S is in log level: Var(dS) = 2(Var - Cov(S_t,S_{t-1}))
        sdS = sqrt(c0(1,1)); v(j) = 2 * (c0(1,1) - c1(1,1) * c0(1,1));
    end
    A = v(1); B = v(2) - v(1);
    kk = sqrt(max(target_sd_dS^2 - A, 0) / B);
    fprintf('MATCH %s: sd_dS(k=0)=%.4f sd_dS(k=1)=%.4f -> k=%.4f\n', sets{k, 1}, sqrt(v(1)), sqrt(v(2)), kk);
end
end
