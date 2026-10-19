function shock_welfare_decomp(regime, out_csv)
% Welfare loss decomposed by SHOCK and by COMPONENT (output gap, within-sector,
% cross-sector) on the 3-sector Chile baseline (open_economy_network_chile.mod,
% baseline rule, all shocks 1%).
%
%   W = 1/2 E[ (gamma+varphi) y~^2                                  <- output gap
%             + sum_i lambda_i eps (1-dhat_i)/dhat_i pi_i^2         <- within sector
%             + Phi_C(mu,mu) + sum_s lambda_s Phi_s(mu,mu) ]        <- cross sector
%
% The cross-sector term uses the same closed forms as code/cross_sector_welfare.py
% (Cobb-Douglas nests => unit elasticities; only the outer home/foreign consumption
% nest has eta = 1.5; mu_labour = mu_import = 0), but evaluated on the SAME model and
% the SAME simulation as the other two terms. Shocks are independent and the solution
% is first order, so every term is a quadratic form in the covariance matrix and is
% exactly additive across shocks; each shock is isolated by zeroing the other
% innovation variances. A final "all" row (all shocks on) checks additivity.
% One regime per fresh MATLAB process; Dynare parses once.
addpath('C:\dynare\6.3\matlab');
global oo_ M_ options_

txt = fileread('open_economy_network_chile.mod');
txt = regexprep(txt, '@#define REGIME = "float"', sprintf('@#define REGIME = "%s"', regime));
% markup-gap reporting variables: log(P_i/MC_i) - log(eps/(eps-1))
txt = regexprep(txt, 'GDP\s+// nominal GDP \(absorption \+ net exports\), reporting only', ...
    ['GDP                 // nominal GDP, reporting only' char(10) '  MARKUPGAP1 MARKUPGAP2 MARKUPGAP3']);
txt = regexprep(txt, '(GDP = PC\*C \+ PH\*EX - PFH\*IM;\s*\r?\n\s*\r?\nend;)', ...
    ['MARKUPGAP1 = log(P1/MC1) - log(EPS/(EPS-1));' char(10) ...
     'MARKUPGAP2 = log(P2/MC2) - log(EPS/(EPS-1));' char(10) ...
     'MARKUPGAP3 = log(P3/MC3) - log(EPS/(EPS-1));' char(10) '$1']);
txt = regexprep(txt, 'piDC = 0; y_gap = 0;', 'piDC = 0; MARKUPGAP1 = 0; MARKUPGAP2 = 0; MARKUPGAP3 = 0; y_gap = 0;');
txt = regexprep(txt, 'graph_format=pdf', 'nograph');
txt = regexprep(txt, 'irf=40', 'irf=0');
fname = sprintf('oen_swd_%s', regime);
fid = fopen([fname '.mod'], 'w'); fwrite(fid, txt); fclose(fid);
eval(sprintf('dynare %s.mod', fname));

pn = cellstr(M_.param_names);
gp = @(n) M_.params(find(strcmp(pn, n), 1));
GAMMA = gp('GAMMA'); VARPHI = gp('VARPHI'); EPS = gp('EPS'); ETA = gp('ETA');
lam = [gp('LAMBDA_D1') gp('LAMBDA_D2') gp('LAMBDA_D3')];
dh  = [gp('DHAT1') gp('DHAT2') gp('DHAT3')];
ALPHA = [gp('ALPHA1') gp('ALPHA2') gp('ALPHA3')];
OH = [gp('OH11') gp('OH12') gp('OH13'); gp('OH21') gp('OH22') gp('OH23'); gp('OH31') gp('OH32') gp('OH33')];
OF = [gp('OF1') gp('OF2') gp('OF3')];
BH = [gp('BH1') gp('BH2') gp('BH3')];
BF = 1 - gp('OMEGA');

en = cellstr(M_.exo_names);
Sig0 = M_.Sigma_e;
shocks = {'eps_a1', 'eps_a2', 'eps_a3', 'eps_pF', 'eps_D', 'eps_pX', 'eps_rp', 'all'};

var_list = {'y_gap'; 'PI1'; 'PI2'; 'PI3'; 'MARKUPGAP1'; 'MARKUPGAP2'; 'MARKUPGAP3'};
options_.order = 1; options_.irf = 0; options_.periods = 0;
options_.nograph = 1; options_.nomoments = 0; options_.nodecomposition = 1;
options_.nocorr = 1; options_.noprint = 1;

if ~exist(out_csv, 'file')
    fid = fopen(out_csv, 'w');
    fprintf(fid, 'regime,shock,var_ygap,var_pi1,var_pi2,var_pi3,w_output,w_within,w_cross,phi_C,sum_lam_phi_s,total\n');
    fclose(fid);
end
fid = fopen(out_csv, 'a');
for k = 1:numel(shocks)
    Sig = zeros(size(Sig0));
    if strcmp(shocks{k}, 'all')
        Sig = Sig0;
    else
        j = find(strcmp(en, shocks{k}), 1); Sig(j, j) = Sig0(j, j);
    end
    M_.Sigma_e = Sig;
    [info, oo_, options_, M_] = stoch_simul(M_, options_, oo_, var_list);
    if info(1) ~= 0, error('solve failed'); end
    vn = cellstr(oo_.var_list);
    ix = @(n) find(strcmp(vn, n), 1);
    V = oo_.var;
    vy = V(ix('y_gap'), ix('y_gap'));
    vp = [V(ix('PI1'), ix('PI1')) V(ix('PI2'), ix('PI2')) V(ix('PI3'), ix('PI3'))];
    mi = [ix('MARKUPGAP1') ix('MARKUPGAP2') ix('MARKUPGAP3')];
    S3 = V(mi, mi);                              % covariance of the markup gaps
    wo = 0.5 * (GAMMA + VARPHI) * vy;
    ww = 0.5 * sum(lam .* EPS .* (1 - dh) ./ dh .* vp);
    % Phi_C over {3 domestic goods, import composite}; mu_F = 0
    w4 = [BH * (1 - BF), BF];
    E4 = zeros(4); E4(1:3, 1:3) = S3;
    sg = ones(4); sg(1:3, 4) = ETA; sg(4, 1:3) = ETA;
    phiC = 0;
    for a = 1:4
        for b = 1:4
            phiC = phiC + w4(a) * w4(b) * sg(a, b) * (E4(a, a) + E4(b, b) - 2 * E4(a, b));
        end
    end
    phiC = 0.5 * phiC;
    % Phi_s over {labour, 3 domestic, import}; unit elasticities; mu_L = mu_F = 0
    phis = zeros(1, 3);
    for s = 1:3
        w5 = [ALPHA(s), OH(s, :), OF(s)];
        E5 = zeros(5); E5(2:4, 2:4) = S3;
        phis(s) = sum(w5 .* diag(E5)') - w5 * E5 * w5';
    end
    slp = sum(lam .* phis);
    wc = 0.5 * (phiC + slp);
    fprintf(fid, '%s,%s,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g\n', ...
        regime, shocks{k}, vy, vp, wo, ww, wc, phiC, slp, wo + ww + wc);
end
fclose(fid);
fprintf('OK: %s done\n', regime);
end
