function flexgap_struct_point(mode, scen, rho, realset, rp_scale, rho_rp, delta_mode, of_mode, psi, flexmat, out_csv)
% FLEXGAP_STRUCT_POINT  Section-7 structure exercises (ablations, data-based shock sizes) with the
% flexible-price output gap. Generalizes flexgap_rule_point.m (structure options of
% opt_rule_point_slice.m and shock sizes of opt_rule_point_data.m).
%
%   mode       : 'flex' -> near-flexible twin (all Calvo reset probs 0.999), save y_gap IRFs to flexmat
%                'grid' -> sticky managed-float model, joint grid over (phi_pi, phi_y, phi_s);
%                          welfare with the flexible-price gap (IRFs from flexmat)
%   scen       : tag written to every CSV row
%   rho        : network density dial (0 = none, 1 = Chile)
%   realset    : 'base' (all 1%) | 'half' | 'full' real-shock sizes (see opt_rule_point_data.m)
%   rp_scale   : risk-premium s.d. multiple of 1%
%   rho_rp     : risk-premium persistence (0 = keep the .mod default 0.80)
%   delta_mode : 'base' | 'uniform' (0.23)   [ignored in flex mode: all 0.999]
%   of_mode    : 'base' | 'uniform' | 'zero' | 'bigres' | 'bigserv' | 'bigman'
%   psi        : debt elasticity of the risk premium (baseline 0.02)
% One call per fresh MATLAB process. Driver: code/drive_flexgap_struct.sh
addpath('C:\dynare\6.3\matlab');
global oo_ M_ options_

OH_diag = [0.0750, 0.2022, 0.2661];
OH_off = [0.1526, 0.1932; 0.0991, 0.1453; 0.0018, 0.0581];
OF_base = [0.0767, 0.1945, 0.0704];
switch of_mode
    case 'base',    OF_k = OF_base;
    case 'uniform', OF_k = [0.10 0.10 0.10];
    case 'zero',    OF_k = [0 0 0];
    case 'bigres',  OF_k = [0.1945 0.0767 0.0704];
    case 'bigserv', OF_k = [0.0704 0.0767 0.1945];
    case 'bigman',  OF_k = [0.0704 0.1945 0.0767];
    otherwise
        if strncmp(of_mode, 'tilt', 4)
            % Upstreamness exercise: total import intensity m = lambda'OF held at its baseline value;
            % share theta of it in the upstream sectors (Resource, Manufacturing; baseline proportions),
            % 1-theta in Services (downstream). Baseline theta = 0.5056.
            theta = str2double(of_mode(5:end));
            bH = [0.0265, 0.2294, 0.7441];
            OHf = diag(OH_diag) + [0 rho*OH_off(1,:); rho*OH_off(2,1) 0 rho*OH_off(2,2); rho*OH_off(3,:) 0];
            lamk = bH / (eye(3) - OHf);
            m0 = lamk * OF_base';
            up0 = lamk(1:2) * OF_base(1:2)';
            OF_k = [OF_base(1:2) * theta * m0 / up0, (1 - theta) * m0 / lamk(3)];
        else
            error('bad of_mode');
        end
end
OH_k = rho * OH_off;
ALPHA_k = 1 - OH_diag - rho * sum(OH_off, 2)' - OF_k;
if any(ALPHA_k <= 0), error('Infeasible shares'); end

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
elseif strcmp(delta_mode, 'uniform')
    for i = 1:3, txt = sub(txt, sprintf('DELTA%d', i), 0.23); end
end
if strcmp(mode,'gridx'), mode_parse='grid'; else, mode_parse=mode; end
txt = regexprep(txt, 'PSI\s*=\s*0\.020;', sprintf('PSI = %.6f;', psi));
txt = regexprep(txt, 'graph_format=pdf', 'nograph');
txt = regexprep(txt, 'irf=40', 'irf=0');

fname = sprintf('oen_fgs_%s', mode_parse);
fid = fopen([fname '.mod'], 'w'); fwrite(fid, txt); fclose(fid);
eval(sprintf('dynare %s.mod noclearall nolog', fname));

pn = cellstr(M_.param_names);
gp = @(n) M_.params(find(strcmp(pn, n), 1));
ip = @(n) find(strcmp(pn, n), 1);
if abs(gp('PSI') - psi) > 1e-9, error('PSI substitution failed'); end

switch realset
    case 'base', mult = [1 1 1 1 1 1];
    case 'half', mult = [4 1.9 1.6 3 1 6];
    case 'full', mult = [8 3.8 3.2 3 1 6];
    otherwise, error('bad realset');
end
order = {'eps_a1', 'eps_a2', 'eps_a3', 'eps_pF', 'eps_D', 'eps_pX'};
en = cellstr(M_.exo_names);
Sig = M_.Sigma_e;
for q = 1:numel(order)
    j = find(strcmp(en, order{q}), 1); Sig(j, j) = Sig(j, j) * mult(q)^2;
end
irp = find(strcmp(en, 'eps_rp'), 1);
Sig(irp, irp) = Sig(irp, irp) * rp_scale^2;
M_.Sigma_e = Sig;
if rho_rp > 0, M_.params(ip('RHO_RP')) = rho_rp; end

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
    save(flexmat, 'Yf', 'en');
    fprintf('OK flex %s\n', scen);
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
if strcmp(mode, 'gridx')   % extended grid: larger inflation responses, exchange-rate weight scaled up with them
    phi_pi_g = [50 100 200 500 1000];
    phi_y_g  = [0];
    phi_s_g  = [0 0.05 0.1 0.2 0.3 0.5 1 2 3 5 10 20 40];
end

if ~exist(out_csv, 'file')
    fid = fopen(out_csv, 'w');
    fprintf(fid, 'scen,rho,realset,rp_scale,phi_pi,phi_y,phi_s,status,w_gap_old,w_gap_new,w_pi,total_old,total_new\n');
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
      fprintf(fid, '%s,%.2f,%s,%.4f,%.4f,%.4f,%.4f,%d,%.10g,%.10g,%.10g,%.10g,%.10g\n', ...
          scen, rho, realset, rp_scale, a, b, c, status, wo, wn, wp, wo + wp, wn + wp);
    end
  end
end
fclose(fid);
fprintf('OK grid %s\n', scen);
end

function x = local_get(irfs, f, H)
if isfield(irfs, f), x = irfs.(f)(:); x = [x; zeros(H - numel(x), 1)]; else, x = zeros(H, 1); end
end
