#!/usr/bin/env bash
# Which features of network density matter for the best FX rule (2026-12-04). Chile 3-sector model with:
#   own-sector (diagonal) use scaled; single groups of cross-sector links removed; Korea's / Czechia's domestic IO
#   matrix (Omega^H) or imported-input shares (Omega^F) swapped in one at a time. SEQUENTIAL, one MATLAB process per
#   call (code/density_rule_point.m). Appends to results/density/rule_grid_fine.csv (resumes).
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
run chile_ohKR "country=chile;oh=korea"
run chile_ofKR "country=chile;of=korea"
run chile_ohCZ "country=chile;oh=czechia"
run chile_ofCZ "country=chile;of=czechia"
run chile_diag0 "country=chile;diag=0"
run chile_diag2 "country=chile;diag=2"
run chile_svcfrom0 "country=chile;link=31x0+32x0"
run chile_tosvc0 "country=chile;link=13x0+23x0"
run chile_goods0 "country=chile;link=12x0+21x0"
echo DONE > $D/done_features.txt
