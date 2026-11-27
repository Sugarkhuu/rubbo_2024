#!/usr/bin/env bash
# Section-7 ablations and data-based shock sizes with the flexible-price output gap. SEQUENTIAL Dynare runs.
# Resumes: skips scenarios already in the CSV.
cd "$(dirname "$0")/.."
ML="/c/Program Files/MATLAB/R2018a/bin/matlab.exe"
OUT=results/flexgap_struct_grid.csv
D=results/flex_gap/struct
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
# A. Ablations at baseline (1%) shocks, Chile density
run abl_base          1 base 1 0 base    base    0.02
run abl_unifdelta     1 base 1 0 uniform base    0.02
run abl_zeroof        1 base 1 0 base    zero    0.02
run abl_flat          1 base 1 0 uniform uniform 0.02
run abl_flat_r0       0 base 1 0 uniform uniform 0.02
run abl_psi005        1 base 1 0 base    base    0.005
run abl_psi10         1 base 1 0 base    base    0.1
run place_bigres      1 base 1 0 base    bigres  0.02
run place_bigman      1 base 1 0 base    bigman  0.02
run place_bigserv     1 base 1 0 base    bigserv 0.02
# B. Data-based shock sizes (rho_RP = 0.90), network dial x risk-premium size
declare -A RPM=( [half]=1.51 [full]=1.37 )
for SET in half full; do
  for rho in 0 0.5 1 1.5; do
    for rpk in off spread matched; do
      case $rpk in off) rp=0;; spread) rp=0.1;; matched) rp=${RPM[$SET]};; esac
      run "net_${SET}_r${rho}_${rpk}" $rho $SET $rp 0.90 base base 0.02
    done
  done
done
run dabl_half_unifdelta 1 half 1.51 0.90 uniform base    0.02
run dabl_half_zeroof    1 half 1.51 0.90 base    zero    0.02
run dabl_half_flat      1 half 1.51 0.90 uniform uniform 0.02
run dabl_half_flat_r0   0 half 1.51 0.90 uniform uniform 0.02
echo DONE > flexgap_struct.done
