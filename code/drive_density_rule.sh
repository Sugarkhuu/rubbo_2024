#!/usr/bin/env bash
# Best rule vs network density (Christian, Dec 2 2026): Chile model along the density dial d, and the Korea/Czechia
# 3-sector models at their own data (d=1) and along their own dial. SEQUENTIAL Dynare runs, one fresh MATLAB process
# per call (code/density_rule_point.m). Resumes: skips scenarios already in the CSV.
# Usage: bash code/drive_density_rule.sh [fine|full]
cd "$(dirname "$0")/.."
ML="/c/Program Files/MATLAB/R2018a/bin/matlab.exe"
GRID=${1:-fine}
D=results/density
OUT=$D/rule_grid_$GRID.csv
mkdir -p $D
run() { # scen opts
  if [ -f $OUT ] && grep -q "^$1," $OUT; then echo "skip $1"; return; fi
  for mode in flex grid; do
    "$ML" -wait -nosplash -nodesktop -minimize -logfile "$D/log_${mode}_$1.txt" \
      -r "try; addpath('code'); if exist('C:\dynare\7.0\matlab','dir'), addpath('C:\dynare\7.0\matlab'); addpath('code/compat_r2018a'); end; density_rule_point('$mode','$1','$2;grid=$GRID','$OUT'); catch e; disp(getReport(e)); end; exit"
    grep -h "^OK\|rror" "$D/log_${mode}_$1.txt" | tail -2
  done
  rm -rf oen_dr_*.mod +oen_dr_* oen_dr_*/
}
for d in 1 0 0.25 0.5 0.75 1.25 1.5 1.75 2; do run "chile_d$d" "country=chile;rho=$d"; done
for c in korea czechia; do
  for d in 1 0 0.5 1.5; do run "${c}_d$d" "country=$c;rho=$d"; done
done
echo DONE > $D/done_$GRID.txt
