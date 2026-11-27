#!/usr/bin/env bash
# After the regime/n-sector campaigns: cross-sector markup-gap covariances (baseline rule) and the second-order check
# (order2/, closed-economy gap) with the data share of imported consumption. SEQUENTIAL.
cd "$(dirname "$0")/.."
ML="/c/Program Files/MATLAB/R2018a/bin/matlab.exe"
P="addpath('code'); addpath('C:\dynare\7.0\matlab'); addpath('code/compat_r2018a');"
rm -f results/regime_campaign/cross_sector_cov.csv
for m in managed peg; do
  "$ML" -wait -nosplash -nodesktop -minimize -logfile results/regime_campaign/log_xs_$m.txt -r "try; $P cross_sector_point('$m','results/regime_campaign/cross_sector_cov.csv'); catch e; disp(getReport(e)); end; exit"
  grep -h "^OK\|Error" results/regime_campaign/log_xs_$m.txt | head -2; rm -rf oen_xs.mod +oen_xs oen_xs/
done
"$ML" -wait -nosplash -nodesktop -minimize -logfile results/regime_campaign/log_order2.txt -r "try; $P addpath(pwd); run('order2/run_order2.m'); catch e; disp(getReport(e)); end; exit"
grep -h "Done\|Error" results/regime_campaign/log_order2.txt | head -3
"$ML" -wait -nosplash -nodesktop -minimize -logfile results/regime_campaign/log_order1sim.txt -r "try; $P addpath(pwd); run('order2/run_order1sim.m'); catch e; disp(getReport(e)); end; exit"
grep -h "Done\|Error" results/regime_campaign/log_order1sim.txt | head -3
echo "ALL DONE $(date)"
