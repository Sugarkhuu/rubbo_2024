#!/usr/bin/env bash
# Upstreamness exercise (flexible-price gap): total import intensity m = lambda'OF fixed at baseline;
# share theta of it on the upstream sectors (Resource, Manufacturing), 1-theta on Services.
# theta = 0.5056 reproduces the baseline import shares. Heterogeneous and uniform stickiness. SEQUENTIAL.
cd "$(dirname "$0")/.."
ML="/c/Program Files/MATLAB/R2018a/bin/matlab.exe"
OUT=results/flexgap_upstream_grid.csv
D=results/flex_gap/upstream
mkdir -p $D
run() { # scen rho realset rp rho_rp delta of psi
  if [ -f $OUT ] && grep -q "^$1," $OUT; then echo "skip $1"; return; fi
  for mode in flex grid; do
    "$ML" -wait -nosplash -nodesktop -minimize -logfile "$D/log_${mode}_$1.txt" \
      -r "try; addpath('C:\dynare\6.3\matlab'); addpath('code'); if exist('C:\dynare\7.0\matlab','dir'), addpath('C:\dynare\7.0\matlab'); addpath('code/compat_r2018a'); end; flexgap_struct_point('$mode','$1',$2,'$3',$4,$5,'$6','$7',$8,'$D/flex_$1.mat','$OUT'); catch e; disp(getReport(e)); end; exit"
    grep -h "^OK\|Error\|error" "$D/log_${mode}_$1.txt" | tail -2
  done
  rm -rf oen_fgs_*.mod +oen_fgs_* oen_fgs_*/
}
for dm in base uniform; do
  for th in 0 0.25 0.5056 0.75 1; do
    run "up_${dm}_t${th}" 1 base 1 0 $dm tilt$th 0.02
  done
done
echo DONE > flexgap_upstream.done
