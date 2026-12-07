function density_rule_point(mode, scen, optstr, out_csv)
% DENSITY_RULE_POINT  How the best (FX) rule changes with network density (Christian, Dec 2 2026 seminar).
% One call = one fresh MATLAB process. Driver: code/drive_density_rule.sh. Analysis: code/analysis_density_rule.py.
%
%   mode   : 'flex' -> near-flexible twin (all reset probabilities 0.999); saves the y_gap IRFs to
%                      results/density/flex_<scen>.mat (the flex allocation does not depend on the rule)
%            'grid' -> sticky managed-float model; for every rule of the grid writes the two-part loss on the
%                      flex gap (as code/flexgap_rule_point.m) AND the markup-gap covariances for the cross-sector
%                      term (as code/xs_cov_point.m); shares to <out_csv>_params.csv
%   optstr keys [defaults]:
%     country [chile]  chile | korea | czechia  (3-sector model file open_economy_network_<country>.mod)
%     rho [1]          density dial: scales the OFF-DIAGONAL domestic IO entries of that country's model
%                      (labour share absorbs the change, as in flexgap_rule_point.m); 1 = the data
%     rp [1]           risk-premium s.d. multiple
%     grid [fine]      fine: phi_pi {1.5,3,5,10,20,50,100} x phi_y {0,.25,.5,1,2}
%                            x phi_s {0,.05,.1,.15,.2,.25,.3,.4,.5,.75,1,1.5,2}
%                      full: the slide grid of xs_cov_point.m
% RHO_RP is set to 0.8 for every country (as code/nsector_regime_point.m).
addpath('C:\dynare\6.3\matlab');
global oo_ M_ options_
o = struct('country', 'chile', 'rho', 1, 'rp', 1, 'grid', 'fine', 'oh', '', 'of', '', 'diag', 1, 'link', '', ...
    'ofs', 1, 'dlog', 0, 'rhorp', 0.8, 'bf', NaN, 'master', '', 'kapex', '', 'cpi', 0, 'long', 0, 'lcp', 0);
parts = strsplit(optstr, ';');
for p = 1:numel(parts)
    if isempty(strtrim(parts{p})), continue; end
    kv = strsplit(parts{p}, '='); key = strtrim(kv{1}); val = strtrim(kv{2});
    if any(strcmp(key, {'rho', 'rp', 'diag', 'ofs', 'dlog', 'rhorp', 'bf', 'cpi', 'long', 'lcp'})), o.(key) = str2double(val); else, o.(key) = val; end
end
% calibration sensitivity (2026-12-07, second round):
%   rhorp=<x>  risk-premium persistence (default 0.8; 0.9 for the data-based shock sizes of code/match_rp_scale.m)
%   bf=<x>     imported share of household consumption BF_TOT (default: the model file's 0.2236)
%   master=exp sector-specific exports (open_economy_network_chile_exp.mod), with kapex='k1,k2,k3'
%   cpi=1      the rule responds to CPI inflation log(PIC) instead of the DC index piDC
%   lcp=<x>    import prices sticky in pesos: Calvo importers with reset probability x (0 = producer-currency
%              pricing, the baseline); the flex twin sets x = 0.999
%   long=1     ALSO write, per rule AND per shock (unit shocks, rp=1), the loss pieces to <out>_long.csv
%              (g_new, w1..w3, markup-gap covariances, policy-rate sum of squares, pass-through moments) and the
%              steady-state sales needed for export-inclusive Domar weights to <out>_ss.csv. Losses are additive across
%              shocks and scale with each shock's variance, so shock sizes are set ex post (code/analysis_sensitivity.py).
% referee checks (2026-12-07):
%   ofs=<x>   scale all imported-input shares Omega^F by x (used to hold m = lambda'OF fixed across densities)
%   dlog=1    the rule responds to the depreciation log(S)-log(S(-1)) instead of the level log(S)
% extra keys (density characteristics, 2026-12-04):
%   oh=<country>  take the domestic IO matrix Omega^H from that country's model file
%   of=<country>  take the imported-input shares Omega^F from that country's model file
%   diag=<x>      scale the DIAGONAL (own-sector use) of Omega^H by x (rho scales the off-diagonal)
%   link=<ij>x<v>[+<ij>x<v>...]  scale single entries, e.g. link=32x0 (Services stops buying from Manufacturing)
D = 'results/density'; if ~exist(D, 'dir'), mkdir(D); end
flexmat = fullfile(D, sprintf('flex_%s.mat', scen));

if strcmp(o.master, 'exp'), src = 'open_economy_network_chile_exp.mod'; else, src = sprintf('open_economy_network_%s.mod', o.country); end
txt = fileread(src);
rd = @(t) local_read(t);
[OH0, OF] = rd(txt);
if ~isempty(o.oh), [OH0, ~] = rd(fileread(sprintf('open_economy_network_%s.mod', o.oh))); end
if ~isempty(o.of), [~, OF] = rd(fileread(sprintf('open_economy_network_%s.mod', o.of))); end
OFF = (OH0 - diag(diag(OH0))) * o.rho;
OHf = diag(diag(OH0)) * o.diag + OFF;
if ~isempty(o.link)
    for lk = strsplit(o.link, '+')
        t = regexp(lk{1}, '^(\d)(\d)x([\d.]+)$', 'tokens', 'once');
        OHf(str2double(t{1}), str2double(t{2})) = OHf(str2double(t{1}), str2double(t{2})) * str2double(t{3});
    end
end
OF = OF * o.ofs;
OFF = OHf;   % every entry is substituted below
ALPHA = 1 - sum(OHf, 2)' - OF;
if any(ALPHA <= 0), error('infeasible shares at rho=%g', o.rho); end
sub = @(t, name, val) regexprep(t, ['(?<![A-Za-z0-9_])' name '\s*=\s*[\d.eE+-]+;'], sprintf('%s = %.8f;', name, val));
for i = 1:3
    txt = sub(txt, sprintf('ALPHA%d', i), ALPHA(i));
    txt = sub(txt, sprintf('OF%d', i), OF(i));
    for j = 1:3, txt = sub(txt, sprintf('OH%d%d', i, j), OHf(i, j)); end
end
txt = regexprep(txt, '@#define REGIME = "\w+"', '@#define REGIME = "managed"');
if ~isnan(o.bf), txt = sub(txt, 'BF_TOT', o.bf); end
if ~isempty(o.kapex)
    kx = str2double(strsplit(o.kapex, ','));
    for i = 1:3, txt = sub(txt, sprintf('KAPEX%d', i), kx(i)); end
end
if o.cpi
    pat = 'PHI_PI*piDC + PHI_Y*y_gap + PHI_S*log(S);';
    if numel(strfind(txt, pat)) ~= 1, error('cpi: rule pattern not found once'); end
    txt = strrep(txt, pat, 'PHI_PI*log(PIC) + PHI_Y*y_gap + PHI_S*log(S);');
end
if o.dlog
    n0 = numel(strfind(txt, 'PHI_S*log(S);'));
    if n0 ~= 1, error('dlog: rule pattern found %d times', n0); end
    txt = strrep(txt, 'PHI_S*log(S);', 'PHI_S*(log(S)-log(S(-1)));');
end
if o.lcp > 0
    dF = o.lcp; if strcmp(mode, 'flex'), dF = 0.999; end
    if numel(strfind(txt, 'PFH = S*PF;')) ~= 2, error('lcp: PFH pattern'); end
    txt = regexprep(txt, '(?m)^var\s*$', sprintf('var\n  X1_F X2_F PSTARF PIF'), 'once');
    im = regexp(txt, '(?m)^model;', 'once');
    txt = [txt(1:im - 1) sprintf('parameters DELTAF;\nDELTAF = %.6f;\n', dF) txt(im:end)];
    blk = sprintf(['X1_F = (S*PF/PFH)*IM + (1-DELTAF)*BETA*(C(+1)/C)^(-GAMMA)*PIF(+1)^EPS*X1_F(+1);\n' ...
        'X2_F = IM + (1-DELTAF)*BETA*(C(+1)/C)^(-GAMMA)*PIF(+1)^(EPS-1)*X2_F(+1);\n' ...
        'PSTARF = X1_F/X2_F;\n1 = (1-DELTAF)*PIF^(EPS-1) + DELTAF*PSTARF^(1-EPS);\nPFH = PIF*PFH(-1);']);
    k = strfind(txt, 'PFH = S*PF;'); k = k(1);          % the model-block occurrence comes first
    if k > regexp(txt, '(?m)^steady_state_model;', 'once'), error('lcp: order'); end
    txt = [txt(1:k - 1) blk txt(k + numel('PFH = S*PF;'):end)];
    txt = strrep(txt, 'IM = PH*EX/PFH;', sprintf('IM = PH*EX/PFH;\nPIF = 1; PSTARF = 1; X1_F = IM/(1-(1-DELTAF)*BETA); X2_F = X1_F;'));
end
if strcmp(mode, 'flex')
    for i = 1:3, txt = regexprep(txt, sprintf('(?m)^DELTA%d\\s*=\\s*[\\d.]+;', i), sprintf('DELTA%d = 0.999;', i)); end
end
txt = regexprep(txt, 'graph_format=pdf', 'nograph');
txt = regexprep(txt, '(?m)^stoch_simul\(.*$', '');
txt = [txt sprintf('\nstoch_simul(order=1, irf=0, periods=0, nomoments, nocorr, nodecomposition, noprint, nograph) y_gap;\n')];
fname = sprintf('oen_dr_%s', mode);
fid = fopen([fname '.mod'], 'w'); fwrite(fid, txt); fclose(fid);
eval(sprintf('dynare %s.mod noclearall nolog', fname));

pn = cellstr(M_.param_names); en = cellstr(M_.exo_names); vn = cellstr(M_.endo_names);
gp = @(n) M_.params(find(strcmp(pn, n), 1)); ip = @(n) find(strcmp(pn, n), 1);
if abs(gp('ALPHA3') - ALPHA(3)) > 1e-6 || abs(gp('OH32') - OFF(3, 2)) > 1e-6, error('substitution failed'); end
if strcmp(mode, 'flex') && gp('DELTA3') < 0.99, error('flex substitution failed'); end
M_.params(ip('RHO_RP')) = o.rhorp;
if ~isnan(o.bf) && abs(gp('BF_TOT') - o.bf) > 1e-6, error('bf substitution failed'); end
irp = find(strcmp(en, 'eps_rp'), 1);
M_.Sigma_e(irp, irp) = M_.Sigma_e(irp, irp) * o.rp^2;

H = 1500;
options_.order = 1; options_.irf = H; options_.periods = 0; options_.nograph = 1; options_.nomoments = 1;
options_.nodecomposition = 1; options_.nocorr = 1; options_.noprint = 1;

if strcmp(mode, 'flex')
    [info, oo_, options_, M_] = stoch_simul(M_, options_, oo_, {'y_gap'});
    if info(1) ~= 0, error('flex solve failed info=%d', info(1)); end
    Yf = zeros(H, numel(en));
    for k = 1:numel(en), Yf(:, k) = local_get(oo_.irfs, ['y_gap_' en{k}], H); end
    save(flexmat, 'Yf', 'en');
    fprintf('OK flex %s\n', scen); return
end

F = load(flexmat);
lam = [gp('LAMBDA_D1') gp('LAMBDA_D2') gp('LAMBDA_D3')];
dh = [gp('DHAT1') gp('DHAT2') gp('DHAT3')];
kap = lam .* gp('EPS') .* (1 - dh) ./ dh;
c_g = 0.5 * (gp('GAMMA') + gp('VARPHI'));

pf = [out_csv(1:end-4) '_params.csv'];
newp = ~exist(pf, 'file'); fp = fopen(pf, 'a');
if newp, fprintf(fp, 'scen,country,rho,rp,a1,a2,a3,oh11,oh12,oh13,oh21,oh22,oh23,oh31,oh32,oh33,of1,of2,of3,bh1,bh2,bh3,bf_tot,eta\n'); end
fprintf(fp, '%s,%s,%.4f,%.4f,%s\n', scen, o.country, o.rho, o.rp, strjoin(arrayfun(@(x) sprintf('%.8f', x), ...
    [ALPHA, reshape(OHf', 1, []), OF, gp('BH1'), gp('BH2'), gp('BH3'), gp('BF_TOT'), gp('ETA')], 'UniformOutput', false), ','));
fclose(fp);

vl = {'y_gap'; 'PI1'; 'PI2'; 'PI3'; 'P1'; 'P2'; 'P3'; 'MC1'; 'MC2'; 'MC3'; 'PIC'; 'S'; 'I'};
ssv = @(v) oo_.steady_state(strcmp(vn, v));
ss = cellfun(ssv, vl(5:10));
if o.long
    fs = [out_csv(1:end-4) '_ss.csv']; news = ~exist(fs, 'file'); fq = fopen(fs, 'a');
    if news, fprintf(fq, 'scen,lam1,lam2,lam3,py1,py2,py3,ph_ch,pc_c,kap1,kap2,kap3,c_g\n'); end
    py = [ssv('P1') * ssv('Y1'), ssv('P2') * ssv('Y2'), ssv('P3') * ssv('Y3')];
    fprintf(fq, '%s,%s\n', scen, strjoin(arrayfun(@(x) sprintf('%.10g', x), [lam, py, ssv('PH') * ssv('CH'), ...
        ssv('PC') * ssv('C'), kap, c_g], 'UniformOutput', false), ','));
    fclose(fq);
    fl = [out_csv(1:end-4) '_long.csv']; newl = ~exist(fl, 'file'); fidl = fopen(fl, 'a');
    if newl, fprintf(fidl, 'scen,phi_pi,phi_y,phi_s,shock,status,g_new,w1,w2,w3,c11,c22,c33,c12,c13,c23,vi,pis,ds2\n'); end
    sI = ssv('I'); sS = ssv('S');
end
if strcmp(o.grid, 'fine')
    [c, b, a] = ndgrid([0 0.05 0.1 0.15 0.2 0.25 0.3 0.4 0.5 0.75 1 1.5 2], [0 0.25 0.5 1 2], [1.5 3 5 10 20 50 100]);
else
    [c, b, a] = ndgrid([0 0.05 0.1 0.2 0.3 0.5 0.75 1 1.5 2], [0 0.5 1 2], [1.5 3 5 10 20 50]);
end
rules = [a(:), b(:), c(:)];

newf = ~exist(out_csv, 'file'); fid = fopen(out_csv, 'a');
if newf, fprintf(fid, 'scen,country,rho,rp,phi_pi,phi_y,phi_s,status,w_gap_old,w_gap_new,w_pi,c11,c22,c33,c12,c13,c23\n'); end
for q = 1:size(rules, 1)
    M_.params(ip('PHI_PI')) = rules(q, 1); M_.params(ip('PHI_Y')) = rules(q, 2); M_.params(ip('PHI_S')) = rules(q, 3);
    st = 0; v = nan(1, 3); C = nan(3);
    try
        [info, oo_, options_, M_] = stoch_simul(M_, options_, oo_, vl); st = info(1);
    catch, st = -1;
    end
    if st == 0
        v = zeros(1, 3); C = zeros(3);
        for k = 1:numel(en)
            g = @(x) local_get(oo_.irfs, [x '_' en{k}], H);
            ys = g('y_gap');
            v(1) = v(1) + sum(ys.^2);
            v(2) = v(2) + sum((ys - F.Yf(:, k)).^2);
            for i = 1:3, v(3) = v(3) + kap(i) * sum(g(sprintf('PI%d', i)).^2); end
            mu = [g('P1') / ss(1) - g('MC1') / ss(4), g('P2') / ss(2) - g('MC2') / ss(5), g('P3') / ss(3) - g('MC3') / ss(6)];
            C = C + mu' * mu;
        end
        v = [c_g * v(1), c_g * v(2), 0.5 * v(3)];
    end
    if o.long
        for k = 1:numel(en)
            if st ~= 0
                fprintf(fidl, '%s,%.4f,%.4f,%.4f,%s,%d%s\n', scen, rules(q, :), en{k}, st, repmat(',nan', 1, 13)); continue
            end
            g = @(x) local_get(oo_.irfs, [x '_' en{k}], H);
            ys = g('y_gap'); w = zeros(1, 3);
            for i = 1:3, w(i) = 0.5 * kap(i) * sum(g(sprintf('PI%d', i)).^2); end
            mu = [g('P1') / ss(1) - g('MC1') / ss(4), g('P2') / ss(2) - g('MC2') / ss(5), g('P3') / ss(3) - g('MC3') / ss(6)];
            Ck = mu' * mu;
            sv = g('S') / sS; dS = [sv(1); diff(sv)]; pic = g('PIC');
            fprintf(fidl, '%s,%.4f,%.4f,%.4f,%s,%d,%s\n', scen, rules(q, :), en{k}, st, strjoin(arrayfun(@(x) ...
                sprintf('%.10g', x), [c_g * sum((ys - F.Yf(:, k)).^2), w, Ck(1,1), Ck(2,2), Ck(3,3), Ck(1,2), Ck(1,3), ...
                Ck(2,3), sum((g('I') / sI).^2), sum(pic .* dS), sum(dS.^2)], 'UniformOutput', false), ','));
        end
    end
    fprintf(fid, '%s,%s,%.4f,%.4f,%.4f,%.4f,%.4f,%d,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g,%.10g\n', ...
        scen, o.country, o.rho, o.rp, rules(q, :), st, v, C(1,1), C(2,2), C(3,3), C(1,2), C(1,3), C(2,3));
end
fclose(fid);
if o.long, fclose(fidl); end
fprintf('OK grid %s\n', scen);
end

function [OH, OF] = local_read(txt)
num = @(name) str2double(regexp(txt, ['(?<![A-Za-z0-9_])' name '\s*=\s*([\d.]+)\s*;'], 'tokens', 'once'));
OH = zeros(3); OF = zeros(1, 3);
for i = 1:3
    OF(i) = num(sprintf('OF%d', i));
    for j = 1:3, OH(i, j) = num(sprintf('OH%d%d', i, j)); end
end
end

function x = local_get(irfs, f, H)
if isfield(irfs, f), x = irfs.(f)(:); x = [x; zeros(H - numel(x), 1)]; else, x = zeros(H, 1); end
end
