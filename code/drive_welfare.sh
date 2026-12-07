#!/usr/bin/env bash
# Utility-based second-order welfare check (code/welfare_point.m). SEQUENTIAL, one MATLAB process per parse.
# Writes results/welfare2/welfare.csv; analysis code/analysis_welfare2.py.
cd "$(dirname "$0")/.."
ML="/c/Program Files/MATLAB/R2018a/bin/matlab.exe"
D=results/welfare2; mkdir -p $D
OUT=$D/welfare.csv
run() { # mode scen opts
  if [ -f $OUT ] && grep -q "^$2,$1," $OUT; then echo "skip $1 $2"; return; fi
  "$ML" -wait -nosplash -nodesktop -minimize -logfile "$D/log_$1_$2.txt" \
    -r "try; addpath('code'); if exist('C:\dynare\7.0\matlab','dir'), addpath('C:\dynare\7.0\matlab'); addpath('code/compat_r2018a'); end; welfare_point('$1','$2','$3','$OUT'); catch e; disp(getReport(e)); end; exit"
  grep -h "^OK\|rror" "$D/log_$1_$2.txt" | tail -2
  rm -rf oen_wf_*.mod +oen_wf_* oen_wf_*/
}
for d in 1 0 2; do
  for m in flex managed peg; do run $m d$d "rho=$d"; done
  [ "$1" = test ] && exit
done
echo DONE > $D/done.txt
