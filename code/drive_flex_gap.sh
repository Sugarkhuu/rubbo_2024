#!/usr/bin/env bash
# Flexible-price output-gap check: 3 regimes x {sticky, near-flexible}. SEQUENTIAL (never parallel Dynare in one folder).
cd "$(dirname "$0")/.."
ML="/c/Program Files/MATLAB/R2018a/bin/matlab.exe"
mkdir -p results/flex_gap
for reg in float peg managed; do
  for fx in 0 1; do
    echo "=== $reg flex=$fx ==="
    "$ML" -wait -nosplash -nodesktop -minimize -logfile "results/flex_gap/log_${reg}_${fx}.txt" \
      -r "try; addpath('C:\dynare\6.3\matlab'); addpath('code'); if exist('C:\dynare\7.0\matlab','dir'), addpath('C:\dynare\7.0\matlab'); addpath('code/compat_r2018a'); end; flex_gap_point('$reg',$fx,'results/flex_gap/${reg}_${fx}.mat'); catch e; disp(getReport(e)); end; exit"
    tail -2 "results/flex_gap/log_${reg}_${fx}.txt"
  done
done
echo DONE
