function regime_point(mode, scen, optstr, out_csv)
% REGIME_POINT  Regimes at a given rule for one structural scenario, flexible-price AND closed-economy gap,
% shock by shock (order 1, independent shocks => every loss component is additive across shocks and scales
% with each shock's variance, so shock sizes are varied ex post in code/analysis_regime_campaign.py).
% Replaces the closed-gap robustness sweeps of Sections 8-9 (one parse per fresh MATLAB process).
%
%   mode   : 'flex'    near-flexible twin (all Calvo reset probs 0.999): saves y_gap IRFs per shock and per rho_rp
%            'managed' sticky, managed rule; loops phi_s over a grid (phi_s=0 is the float)
%            'peg' | 'cpi_it' | 'ppi_it'   sticky, that regime
%   scen   : scenario tag (also names the flex file results/regime_campaign/flex_<scen>.mat)
%   optstr : 'key=val;key=val' with keys (defaults in brackets)
%            rho [1]      network density dial on off-diagonal Omega^H (diagonal fixed, labor absorbs)
%            net [data]   data | hub | chain | none (none: all of Omega^H incl. diagonal = 0)
%            psi [0.02]   debt elasticity of the risk premium
%            delta [base] base | uniform (0.23) | k<x> (scale 1-delta_i by x) | d3_<x> (Services delta = x)
%            master [std] std (open_economy_network_chile.mod) | exp (sector-specific exports, _exp.mod)
%            kapex []     'k1,k2,k3' export scale constants for master=exp
%            rhorp [0.8]  comma list of risk-premium persistences
%            rule [1.5,0.5] phi_pi,phi_y
%            phis [0,0.05,0.1,0.15,0.2,0.3,0.4,0.5,0.75,1,1.5,2] phi_s grid for mode=managed
%            fgrid [0]    1 => also loop a float rule grid phi_pi x phi_y in {1.5,3,5}x{0,0.5,1} (mode=managed)
%   out_csv: long CSV: scen,regime,phi_pi,phi_y,phi_s,rho_rp,shock,status,g_old,g_new,w1,w2,w3,vy3
addpath('C:\dynare\6.3\matlab');
global oo_ M_ options_
o = parse_opts(optstr);
D = 'results/regime_campaign'; if ~exist(D, 'dir'), mkdir(D); end
flexmat = fullfile(D, sprintf('flex_%s.mat', scen));

% ---------------- structure ----------------
OH_diag = [0.0750, 0.2022, 0.2661];
OF = [0.0767, 0.1945, 0.0704];
TRI = [0 0.1526 0.1932; 0.0991 0 0.1453; 0.0018 0.0581 0];
switch o.net
    case 'data', OFF = o.rho * TRI;
    case 'hub',  R = [0 0.1526 0; 0.0991 0 0.1453; 0 0.0581 0]; OFF = R * (sum(TRI(:)) / sum(R(:)));
    case 'chain', R = [0 0 0; 0.0991 0 0; 0 0.0581 0]; OFF = R * (sum(TRI(:)) / sum(R(:)));
    case 'none', OFF = zeros(3); OH_diag = [0 0 0];
    otherwise, error('bad net');
end
ALPHA = 1 - OH_diag - sum(OFF, 2)' - OF;
if any(ALPHA <= 0), error('infeasible shares'); end
delta0 = [0.90 0.31 0.16];
dl = delta0;
if strcmp(o.delta, 'uniform'), dl = [0.23 0.23 0.23];
elseif strncmp(o.delta, 'k', 1), k = str2double(o.delta(2:end)); dl = 1 - k * (1 - delta0);
elseif strncmp(o.delta, 'd3_', 3), dl(3) = str2double(o.delta(4:end));
end
if any(dl <= 0) || any(dl >= 1), error('infeasible delta'); end

if strcmp(o.master, 'exp'), src = 'open_economy_network_chile_exp.mod'; else, src = 'open_economy_network_chile.mod'; end
txt = fileread(src);
sub = @(t, name, val) regexprep(t, ['(?<![A-Za-z0-9_])' name '\s*=\s*[\d.eE+-]+;'], sprintf('%s = %.8f;', name, val));
for i = 1:3
    txt = sub(txt, sprintf('ALPHA%d', i), ALPHA(i));
    txt = sub(txt, sprintf('OH%d%d', i, i), OH_diag(i));
    for j = 1:3, if i ~= j, txt = sub(txt, sprintf('OH%d%d', i, j), OFF(i, j)); end, end
end
reg = mode; if strcmp(mode, 'flex'), reg = 'managed'; end
txt = regexprep(txt, '@#define REGIME = "float"', sprintf('@#define REGIME = "%s"', reg));
if strcmp(mode, 'flex')
    for i = 1:3, txt = regexprep(txt, sprintf('(?m)^DELTA%d\\s*=\\s*[\\d.]+;', i), sprintf('DELTA%d = 0.999;', i)); end
else
    for i = 1:3, txt = regexprep(txt, sprintf('(?m)^DELTA%d\\s*=\\s*[\\d.]+;', i), sprintf('DELTA%d = %.6f;', i, dl(i))); end
end
txt = regexprep(txt, '(?m)^PSI\s*=\s*[\d.]+;', sprintf('PSI = %.6f;', o.psi));
if strcmp(o.master, 'exp') && ~isempty(o.kapex)
    for i = 1:3, txt = sub(txt, sprintf('KAPEX%d', i), o.kapex(i)); end
end
txt = regexprep(txt, 'graph_format=pdf', 'nograph');
txt = regexprep(txt, '(?m)^stoch_simul\(.*$', '');
% keep one light order-1 command (without any stoch_simul the preprocessor derives to order 2)
txt = [txt sprintf('\nstoch_simul(order=1, irf=0, periods=0, nomoments, nocorr, nodecomposition, noprint, nograph) y_gap;\n')];
fname = sprintf('oen_rc_%s', mode);
fid = fopen([fname '.mod'], 'w'); fwrite(fid, txt); fclose(fid);
eval(sprintf('dynare %s.mod noclearall nolog', fname));

pn = cellstr(M_.param_names); en = cellstr(M_.exo_names);
gp = @(n) M_.params(find(strcmp(pn, n), 1)); ip = @(n) find(strcmp(pn, n), 1);
if abs(gp('PSI') - o.psi) > 1e-9, error('PSI substitution failed'); end
if ~strcmp(mode, 'flex') && max(abs([gp('DELTA1') gp('DELTA2') gp('DELTA3')] - dl)) > 1e-6, error('DELTA substitution failed'); end
if abs(gp('ALPHA3') - ALPHA(3)) > 1e-6, error('ALPHA substitution failed'); end
M_.params(ip('PHI_PI')) = o.rule(1); M_.params(ip('PHI_Y')) = o.rule(2);

H = 1500;
options_.order = 1; options_.irf = H; options_.periods = 0; options_.nograph = 1; options_.nomoments = 1;
options_.nodecomposition = 1; options_.nocorr = 1; options_.noprint = 1;
var_list = {'y_gap'; 'y_gap3'; 'PI1'; 'PI2'; 'PI3'};

if strcmp(mode, 'flex')
    Yf = zeros(H, numel(en), numel(o.rhorp));
    for r = 1:numel(o.rhorp)
        M_.params(ip('RHO_RP')) = o.rhorp(r);
        [info, oo_, options_, M_] = stoch_simul(M_, options_, oo_, var_list);
        if info(1) ~= 0, error('flex solve failed info=%d', info(1)); end
        for k = 1:numel(en), Yf(:, k, r) = local_get(oo_.irfs, ['y_gap_' en{k}], H); end
    end
    rhorp = o.rhorp; save(flexmat, 'Yf', 'en', 'rhorp');
    fprintf('OK flex %s\n', scen); return
end

F = load(flexmat);
lam = [gp('LAMBDA_D1') gp('LAMBDA_D2') gp('LAMBDA_D3')]; dh = [gp('DHAT1') gp('DHAT2') gp('DHAT3')];
kap = lam .* gp('EPS') .* (1 - dh) ./ dh; c_g = 0.5 * (gp('GAMMA') + gp('VARPHI'));
rules = o.rule;   % rows: phi_pi, phi_y, phi_s
if strcmp(mode, 'managed')
    rules = [repmat(o.rule, numel(o.phis), 1), o.phis(:)];
    if o.fgrid
        [a, b] = meshgrid([1.5 3 5], [0 0.5 1]); rules = [rules; a(:), b(:), zeros(numel(a), 1)];
    end
else
    rules = [o.rule, 0];
end
newf = ~exist(out_csv, 'file');
fid = fopen(out_csv, 'a');
if newf, fprintf(fid, 'scen,regime,phi_pi,phi_y,phi_s,rho_rp,shock,status,g_old,g_new,w1,w2,w3,vy3\n'); end
for r = 1:numel(o.rhorp)
    ir = find(abs(F.rhorp - o.rhorp(r)) < 1e-9, 1); if isempty(ir), error('flex file lacks rho_rp'); end
    M_.params(ip('RHO_RP')) = o.rhorp(r);
    for q = 1:size(rules, 1)
        M_.params(ip('PHI_PI')) = rules(q, 1); M_.params(ip('PHI_Y')) = rules(q, 2);
        if strcmp(mode, 'managed'), M_.params(ip('PHI_S')) = rules(q, 3); end
        st = 0;
        try
            [info, oo_, options_, M_] = stoch_simul(M_, options_, oo_, var_list); st = info(1);
        catch, st = -1;
        end
        for k = 1:numel(en)
            v = nan(1, 6);
            if st == 0
                ys = local_get(oo_.irfs, ['y_gap_' en{k}], H);
                v = [c_g * sum(ys.^2), c_g * sum((ys - F.Yf(:, k, ir)).^2), ...
                     0.5 * kap(1) * sum(local_get(oo_.irfs, ['PI1_' en{k}], H).^2), 0.5 * kap(2) * sum(local_get(oo_.irfs, ['PI2_' en{k}], H).^2), ...
                     0.5 * kap(3) * sum(local_get(oo_.irfs, ['PI3_' en{k}], H).^2), sum(local_get(oo_.irfs, ['y_gap3_' en{k}], H).^2)];
            end
            fprintf(fid, '%s,%s,%.4f,%.4f,%.4f,%.3f,%s,%d,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g\n', scen, mode, ...
                rules(q, 1), rules(q, 2), rules(q, 3), o.rhorp(r), en{k}, st, v);
        end
    end
end
fclose(fid);
fprintf('OK %s %s\n', mode, scen);
end

function o = parse_opts(s)
o = struct('rho', 1, 'net', 'data', 'psi', 0.02, 'delta', 'base', 'master', 'std', 'kapex', [], ...
    'rhorp', 0.8, 'rule', [1.5 0.5], 'phis', [0 0.05 0.1 0.15 0.2 0.3 0.4 0.5 0.75 1 1.5 2], 'fgrid', 0);
parts = strsplit(s, ';');
for p = 1:numel(parts)
    if isempty(strtrim(parts{p})), continue; end
    kv = strsplit(parts{p}, '='); key = strtrim(kv{1}); val = strtrim(kv{2});
    switch key
        case {'net', 'delta', 'master'}, o.(key) = val;
        otherwise, o.(key) = str2num(val); %#ok<ST2NM>
    end
end
end

function x = local_get(irfs, f, H)
if isfield(irfs, f), x = irfs.(f)(:); x = [x; zeros(H - numel(x), 1)]; else, x = zeros(H, 1); end
end
