#!/usr/bin/env bash
# Section-7 rule grid re-evaluated with the flexible-price output gap. SEQUENTIAL Dynare runs.
cd "$(dirname "$0")/.."
ML="/c/Program Files/MATLAB/R2018a/bin/matlab.exe"
OUT=results/flexgap_rule_grid.csv
mkdir -p results/flex_gap
for rp in 0 1; do
  for rho in 0 0.5 1 1.5; do
    tag="r${rho}_p${rp}"
    for mode in flex grid; do
      echo "=== $mode rho=$rho rp=$rp ==="
      "$ML" -wait -nosplash -nodesktop -minimize -logfile "results/flex_gap/log_rule_${mode}_${tag}.txt" \
        -r "try; addpath('C:\dynare\6.3\matlab'); addpath('code'); if exist('C:\dynare\7.0\matlab','dir'), addpath('C:\dynare\7.0\matlab'); addpath('code/compat_r2018a'); end; flexgap_rule_point('$mode',$rho,$rp,'results/flex_gap/flexirf_${tag}.mat','$OUT'); catch e; disp(getReport(e)); end; exit"
      grep -h "^OK\|Error\|error" "results/flex_gap/log_rule_${mode}_${tag}.txt" | tail -2
    done
  done
done
echo DONE
