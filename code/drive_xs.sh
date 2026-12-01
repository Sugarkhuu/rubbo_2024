#!/usr/bin/env bash
# Cross-sector term for the slide tables: markup-gap covariances over the rule grids (code/xs_cov_point.m), then
# code/xs_add_cross_sector.py. SEQUENTIAL Dynare runs, one fresh MATLAB process per scenario. Resumes.
cd "$(dirname "$0")/.."
ML="/c/Program Files/MATLAB/R2018a/bin/matlab.exe"
D=results/xs
mkdir -p $D
run() { # out scen regime opts
  if [ -f $D/$1.csv ] && grep -q "^$2,$3," $D/$1.csv; then echo "skip $2 $3"; return; fi
  "$ML" -wait -nosplash -nodesktop -minimize -logfile "$D/log_$2_$3.txt" \
    -r "try; addpath('code'); if exist('C:\dynare\7.0\matlab','dir'), addpath('C:\dynare\7.0\matlab'); addpath('code/compat_r2018a'); end; xs_cov_point('$2','regime=$3;$4','$D/$1.csv'); catch e; disp(getReport(e)); end; exit"
  grep -h "^OK\|rror" "$D/log_$2_$3.txt" | tail -2
  rm -rf oen_xs_*.mod +oen_xs_* oen_xs_*/
}
# A. Rule grids (phi_s slide, wrong-gap slide, structural features)
for rp in 1 0; do
  for rho in 1 0 0.5 1.5; do run grid "rule_r${rho}_rp${rp}" managed "rho=$rho;rp=$rp;grid=full"; done
done
run grid abl_zeroof    managed "of=zero;grid=full"
run grid abl_unifdelta managed "delta=uniform;grid=full"
run grid up_t0         managed "of=tilt0;grid=full"
run grid up_t1         managed "of=tilt1;grid=full"
# B. Regime cells at the baseline rule (network x stickiness slide)
for d3 in 0.05 0.16 0.40; do
  for rho in 0 1 2; do
    for reg in managed peg; do run regime "d3_${d3}_r${rho}" $reg "rho=$rho;delta=d3_$d3;grid=base"; done
  done
done
"/d/anaconda3/python.exe" code/xs_add_cross_sector.py $D/grid.csv > /dev/null
"/d/anaconda3/python.exe" code/xs_add_cross_sector.py $D/regime.csv > /dev/null
echo DONE > $D/done.txt
