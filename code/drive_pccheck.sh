#!/usr/bin/env bash
# Numerical check of the flex-gap Phillips curve of the DC index: sticky float, sticky peg, flexible twin.
cd "$(dirname "$0")/.."
ML="/c/Program Files/MATLAB/R2018a/bin/matlab.exe"
mkdir -p results/pccheck
for spec in "sticky float" "sticky peg" "flex float"; do
  set -- $spec
  "$ML" -wait -nosplash -nodesktop -minimize -logfile "results/pccheck/log_$1_$2.txt"     -r "try; addpath('code'); addpath('C:\dynare\7.0\matlab'); addpath('code/compat_r2018a'); check_pc_flex('$1','$2'); catch e; disp(getReport(e)); end; exit"
  grep -h "^OK\|rror" "results/pccheck/log_$1_$2.txt" | tail -2
  rm -rf oen_pc.mod +oen_pc oen_pc/
done
