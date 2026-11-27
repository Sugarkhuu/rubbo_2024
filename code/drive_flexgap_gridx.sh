#!/usr/bin/env bash
# Extended rule grid (phi_pi up to 1000, phi_s up to 40, phi_y=0) to check that the optimized-rule value of the
# exchange-rate term is not an artifact of the phi_pi<=50 grid edge. SEQUENTIAL Dynare runs.
cd "$(dirname "$0")/.."
ML="/c/Program Files/MATLAB/R2018a/bin/matlab.exe"
OUT=results/flexgap_gridx.csv
D=results/flex_gap/struct
run() { # scen rho rp
  for mode in flex gridx; do
    "$ML" -wait -nosplash -nodesktop -minimize -logfile "$D/log_${mode}_$1.txt" \
      -r "try; addpath('C:\dynare\6.3\matlab'); addpath('code'); if exist('C:\dynare\7.0\matlab','dir'), addpath('C:\dynare\7.0\matlab'); addpath('code/compat_r2018a'); end; flexgap_struct_point('$mode','$1',$2,'base',$3,0,'base','base',0.02,'$D/flex_$1.mat','$OUT'); catch e; disp(getReport(e)); end; exit"
    grep -h "^OK\|Error\|error" "$D/log_${mode}_$1.txt" | tail -2
  done
  rm -rf oen_fgs_*.mod +oen_fgs_* oen_fgs_*/
}
run gx_r0_p1 0 1
run gx_r0.5_p1 0.5 1
run gx_r1_p1 1 1
run gx_r1.5_p1 1.5 1
run gx_r1_p0 1 0
echo DONE > flexgap_gridx.done
