function flex_gap_point(regime, flex, outmat)
% FLEX_GAP_POINT  One solve of the 3-sector Chile model for the flexible-price output-gap check.
%
%   regime : 'float' | 'managed' | 'peg'
%   flex   : 0 = baseline Calvo stickiness; 1 = near-flexible prices (all reset probabilities 0.999)
%   outmat : .mat file to save impulse responses (all 7 shocks, 1500 quarters) and variances
%
% The welfare-relevant output gap in an open economy is y - y_flex, where y_flex is output in the
% same economy with flexible prices facing the same shocks. The model's own y_gap measures output
% against TFP only (Rubbo's closed-economy natural output). With order=1 and independent shocks,
%   Var(y - y_flex) = sum_shocks sum_h (irf_sticky(h) - irf_flex(h))^2,
% computed in code/analysis_flex_gap.py from the files this function writes.
% One call per fresh MATLAB process (project sweep pattern).
%
% Usage: matlab -batch "addpath('C:\dynare\6.3\matlab'); addpath('code'); flex_gap_point('float',1,'results/flex_gap/float_flex.mat')"
addpath('C:\dynare\6.3\matlab');
global oo_ M_

src = fileread('open_economy_network_chile.mod');
src = regexprep(src, '@#define REGIME = "float"', sprintf('@#define REGIME = "%s"', regime));
if flex
    src = regexprep(src, '(?m)^DELTA([123])\s*=\s*[0-9.]+;', 'DELTA$1  = 0.999;');
end
% replace both stoch_simul calls with one long-horizon IRF call
src = regexprep(src, '(?m)^stoch_simul\(.*$', '');
src = [src sprintf('\nstoch_simul(order=1, irf=1500, periods=0, nograph, nocorr, nodecomposition, noprint) y_gap y_gap1 y_gap2 y_gap3 PI1 PI2 PI3 S I PIC piDC GDP;\n')];

base = sprintf('fg_%s_%d', regime, flex);
fid = fopen([base '.mod'], 'w'); fprintf(fid, '%s', src); fclose(fid);
eval(['dynare ' base ' noclearall nolog']);

irfs = oo_.irfs;
var_endo = oo_.var;
names = {'y_gap','y_gap1','y_gap2','y_gap3','PI1','PI2','PI3','S'};
Sigma_e = M_.Sigma_e;
exo_names = M_.exo_names;
params = M_.params; param_names = M_.param_names;
[d,~,~] = fileparts(outmat); if ~isempty(d) && ~exist(d,'dir'), mkdir(d); end
save(outmat, 'irfs', 'var_endo', 'names', 'Sigma_e', 'exo_names', 'params', 'param_names', 'regime', 'flex');
fprintf('saved %s\n', outmat);
end
