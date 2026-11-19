function flexgap_rule_point(mode, rho, rp_scale, flexmat, out_csv)
% FLEXGAP_RULE_POINT  Section-7 optimal-rule grid re-evaluated with the flexible-price output gap.
%
%   mode     : 'flex' -> solve the near-flexible-price twin (all Calvo reset probabilities 0.999) at
%                        network density rho and save its y_gap impulse responses to flexmat
%              'grid' -> solve the sticky managed-float model at rho, loop over (phi_pi, phi_y, phi_s),
%                        and for each rule write welfare with the OLD gap (vs TFP-only natural output,
%                        as in opt_rule_point.m) and the NEW gap (vs flexible-price output, from flexmat)
%   rho      : domestic-network density dial (0 = no network, 1 = Chile)
%   rp_scale : multiplier on the risk-premium shock s.d. (0 = real shocks only, 1 = baseline)
%
% The flexible-price allocation does not depend on the policy rule (checked: float vs peg y_gap variance
% 3.493 vs 3.500 x1e-4), so one flex solve per (rho, rp_scale) serves every rule. Policy still responds
% to the model's own y_gap measure; only the welfare evaluation changes.
% Var(y - y_flex) = sum_shocks sum_h (irf_sticky - irf_flex)^2 (order 1, independent shocks, 1-s.d. IRFs).
% One call per fresh MATLAB process. Driver: code/drive_flexgap_rule.sh
addpath('C:\dynare\6.3\matlab');
global oo_ M_ options_

OH_diag = [0.0750, 0.2022, 0.2661];
OH_off = [0.1526, 0.1932; 0.0991, 0.1453; 0.0018, 0.0581];
OF_k = [0.0767, 0.1945, 0.0704];
OH_k = rho * OH_off;
ALPHA_k = 1 - OH_diag - rho * sum(OH_off, 2)' - OF_k;

txt = fileread('open_economy_network_chile_managed.mod');
sub = @(t, name, val) regexprep(t, [name '\s*=\s*[\d.]+;'], sprintf('%s = %.6f;', name, val));
for i = 1:3
    txt = sub(txt, sprintf('ALPHA%d', i), ALPHA_k(i));
    txt = sub(txt, sprintf('OF%d', i), OF_k(i));
end
txt = sub(txt, 'OH12', OH_k(1,1)); txt = sub(txt, 'OH13', OH_k(1,2));
txt = sub(txt, 'OH21', OH_k(2,1)); txt = sub(txt, 'OH23', OH_k(2,2));
txt = sub(txt, 'OH31', OH_k(3,1)); txt = sub(txt, 'OH32', OH_k(3,2));
if strcmp(mode, 'flex')
    for i = 1:3, txt = sub(txt, sprintf('DELTA%d', i), 0.999); end
end
txt = regexprep(txt, 'graph_format=pdf', 'nograph');
txt = regexprep(txt, 'irf=40', 'irf=0');

fname = sprintf('oen_fgr_%s_r%02d_p%02d', mode, round(10*rho), round(10*rp_scale));
fid = fopen([fname '.mod'], 'w'); fwrite(fid, txt); fclose(fid);
eval(sprintf('dynare %s.mod noclearall nolog', fname));

pn = cellstr(M_.param_names);
gp = @(n) M_.params(find(strcmp(pn, n), 1));
ip = @(n) find(strcmp(pn, n), 1);
en = cellstr(M_.exo_names);
Sig = M_.Sigma_e;
irp = find(strcmp(en, 'eps_rp'), 1);
Sig(irp, irp) = Sig(irp, irp) * rp_scale^2;
M_.Sigma_e = Sig;

H = 1500;
options_.order = 1; options_.irf = H; options_.periods = 0;
options_.nograph = 1; options_.nomoments = 0; options_.nodecomposition = 1;
options_.nocorr = 1; options_.noprint = 1;
var_list = {'y_gap'; 'PI1'; 'PI2'; 'PI3'};

getirf = @(irfs, v, s) local_get(irfs, [v '_' s], H);

if strcmp(mode, 'flex')
    [info, oo_, options_, M_] = stoch_simul(M_, options_, oo_, var_list);
    if info(1) ~= 0, error('flex solve failed, info=%d', info(1)); end
    Yf = zeros(H, numel(en));
    for k = 1:numel(en), Yf(:, k) = getirf(oo_.irfs, 'y_gap', en{k}); end
    save(flexmat, 'Yf', 'en', 'rho', 'rp_scale');
    fprintf('OK flex rho=%.2f rp=%.2f\n', rho, rp_scale);
    return
end

F = load(flexmat);
GAMMA = gp('GAMMA'); VARPHI = gp('VARPHI'); EPS = gp('EPS');
lam = [gp('LAMBDA_D1') gp('LAMBDA_D2') gp('LAMBDA_D3')];
dh  = [gp('DHAT1') gp('DHAT2') gp('DHAT3')];
kap = lam .* EPS .* (1 - dh) ./ dh;

phi_pi_g = [1.5 3 5 10 20 50];
phi_y_g  = [0 0.5 1 2];
phi_s_g  = [0 0.05 0.1 0.2 0.3 0.5 0.75 1 1.5 2];

if ~exist(out_csv, 'file')
    fid = fopen(out_csv, 'w');
    fprintf(fid, 'rho,rp_scale,phi_pi,phi_y,phi_s,status,w_gap_old,w_gap_new,w_pi,total_old,total_new\n');
    fclose(fid);
end
fid = fopen(out_csv, 'a');
for a = phi_pi_g
  for b = phi_y_g
    for c = phi_s_g
      M_.params(ip('PHI_PI')) = a; M_.params(ip('PHI_Y')) = b; M_.params(ip('PHI_S')) = c;
      status = 0; wo = nan; wn = nan; wp = nan;
      try
        [info, oo_, options_, M_] = stoch_simul(M_, options_, oo_, var_list);
        if info(1) ~= 0
            status = info(1);
        else
            vo = 0; vn = 0; vp = 0;
            for k = 1:numel(en)
                ys = getirf(oo_.irfs, 'y_gap', en{k});
                vo = vo + sum(ys.^2);
                vn = vn + sum((ys - F.Yf(:, k)).^2);
                for i = 1:3
                    vp = vp + kap(i) * sum(getirf(oo_.irfs, sprintf('PI%d', i), en{k}).^2);
                end
            end
            wo = 0.5*(GAMMA+VARPHI)*vo; wn = 0.5*(GAMMA+VARPHI)*vn; wp = 0.5*vp;
        end
      catch
        status = -1;
      end
      fprintf(fid, '%.2f,%.2f,%.4f,%.4f,%.4f,%d,%.10g,%.10g,%.10g,%.10g,%.10g\n', ...
          rho, rp_scale, a, b, c, status, wo, wn, wp, wo + wp, wn + wp);
    end
  end
end
fclose(fid);
fprintf('OK grid rho=%.2f rp=%.2f\n', rho, rp_scale);
end

function x = local_get(irfs, f, H)
if isfield(irfs, f), x = irfs.(f)(:); x = [x; zeros(H - numel(x), 1)]; else, x = zeros(H, 1); end
end
