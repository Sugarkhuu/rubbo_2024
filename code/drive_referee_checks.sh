#!/usr/bin/env bash
# Referee checks (2026-12-07), Chile 3-sector model, fine rule grid, full loss. SEQUENTIAL, one MATLAB process per call.
#  (1) density at FIXED m: imported-input shares rescaled so m = lambda'OF stays at the data value 0.158
#      (scale factors from results/density/features_metrics.csv: m(d=1)/m(variant));
#  (2) rule responding to the depreciation log S - log S(-1) instead of the level log S.
# Appends to results/density/rule_grid_fine.csv (resumes).
cd "$(dirname "$0")/.."
ML="/c/Program Files/MATLAB/R2018a/bin/matlab.exe"
D=results/density
OUT=$D/rule_grid_fine.csv
run() { # scen opts
  if [ -f $OUT ] && grep -q "^$1," $OUT; then echo "skip $1"; return; fi
  for mode in flex grid; do
    "$ML" -wait -nosplash -nodesktop -minimize -logfile "$D/log_${mode}_$1.txt" \
      -r "try; addpath('code'); if exist('C:\dynare\7.0\matlab','dir'), addpath('C:\dynare\7.0\matlab'); addpath('code/compat_r2018a'); end; density_rule_point('$mode','$1','$2;grid=fine','$OUT'); catch e; disp(getReport(e)); end; exit"
    grep -h "^OK\|rror" "$D/log_${mode}_$1.txt" | tail -2
  done
  rm -rf oen_dr_*.mod +oen_dr_* oen_dr_*/
}
run chile_d0_mfix "country=chile;rho=0;ofs=1.21873"
run chile_d2_mfix "country=chile;rho=2;ofs=0.76248"
run chile_diag0_mfix "country=chile;diag=0;ofs=1.36484"
run chile_diag2_mfix "country=chile;diag=2;ofs=0.63039"
run chile_d1_dlog "country=chile;rho=1;dlog=1"
run chile_d0_dlog "country=chile;rho=0;dlog=1"
run chile_d2_dlog "country=chile;rho=2;dlog=1"
echo DONE > $D/done_referee.txt
