#!/usr/bin/env bash
# Calibration sensitivity of the best FX rule (2026-12-07, after the internal referee report).
# Chile 3-sector model, fine rule grid, full loss, per-shock output (long=1) so that shock sizes, an interest-rate
# volatility penalty, pass-through moments and export-inclusive Domar weights are computed ex post in
# code/analysis_sensitivity.py.  SEQUENTIAL, one MATLAB process per call.  Writes results/density/sens_grid*.csv.
# Usage: bash code/drive_sensitivity.sh [test]
cd "$(dirname "$0")/.."
ML="/c/Program Files/MATLAB/R2018a/bin/matlab.exe"
D=results/density
OUT=$D/sens_grid.csv
run() { # scen opts
  if [ -f $OUT ] && grep -q "^$1," $OUT; then echo "skip $1"; return; fi
  for mode in flex grid; do
    "$ML" -wait -nosplash -nodesktop -minimize -logfile "$D/log_${mode}_$1.txt" \
      -r "try; addpath('code'); if exist('C:\dynare\7.0\matlab','dir'), addpath('C:\dynare\7.0\matlab'); addpath('code/compat_r2018a'); end; density_rule_point('$mode','$1','$2;grid=fine;long=1','$OUT'); catch e; disp(getReport(e)); end; exit"
    grep -h "^OK\|rror" "$D/log_${mode}_$1.txt" | tail -2
  done
  rm -rf oen_dr_*.mod +oen_dr_* oen_dr_*/
}
KX="0.243529,0.146505,0.048234"   # sector-specific export scales at the data density (regime campaign 'exp')
if [ "$1" = test ]; then run sens_d1 "country=chile;rho=1"; exit; fi
# (a) baseline, 1% shocks, rho_RP 0.8: penalty on policy-rate volatility, export-inclusive weights
run sens_d1 "country=chile;rho=1"
run sens_d0 "country=chile;rho=0"
run sens_d2 "country=chile;rho=2"
# (b) data-based shock sizes need rho_RP 0.9 (code/match_rp_scale.m); sizes applied ex post
run sens_d1_rp9 "country=chile;rho=1;rhorp=0.9"
run sens_d0_rp9 "country=chile;rho=0;rhorp=0.9"
run sens_d2_rp9 "country=chile;rho=2;rhorp=0.9"
# (c) sector-specific exports (data allocation), data density
run sens_d1_exp "country=chile;rho=1;master=exp;kapex=$KX"
# (d) CPI-inflation rule instead of the DC index
run sens_d1_cpi "country=chile;rho=1;cpi=1"
run sens_d0_cpi "country=chile;rho=0;cpi=1"
run sens_d2_cpi "country=chile;rho=2;cpi=1"
# (e) lower pass-through: imported consumption share and imported-input shares scaled down together
run sens_d1_pt50 "country=chile;rho=1;bf=0.1118;ofs=0.5"
run sens_d1_pt25 "country=chile;rho=1;bf=0.0559;ofs=0.25"
# (f) import prices sticky in pesos (local-currency pricing by importers), reset probability 0.5 / 0.25 per quarter
run sens_d1_lcp50 "country=chile;rho=1;lcp=0.5"
run sens_d1_lcp25 "country=chile;rho=1;lcp=0.25"
run sens_d0_lcp25 "country=chile;rho=0;lcp=0.25"
run sens_d2_lcp25 "country=chile;rho=2;lcp=0.25"
run sens_d0_lcp50 "country=chile;rho=0;lcp=0.5"
run sens_d2_lcp50 "country=chile;rho=2;lcp=0.5"
echo DONE > $D/done_sens.txt
