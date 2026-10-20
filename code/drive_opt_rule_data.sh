#!/bin/bash
# Value of the FX term at data-based shock sizes. SEQUENTIAL (parallel Dynare runs in one folder crash).
# Resumes: skips scenarios already complete in results/opt_rule_data.csv.
cd /c/Users/sugarkhuu/repo/rubbo_2024
OUT=results/opt_rule_data.csv
done_scen() { grep -c "^$1," $OUT 2>/dev/null; }
run() { # scen rho realset rp delta of
  n=$(done_scen $1); if [ "${n:-0}" -ge 24 ]; then echo "skip $1"; return; fi
  "/c/Program Files/MATLAB/R2018a/bin/matlab.exe" -wait -nosplash -logfile optdata_$1.log -r "try; addpath('C:\dynare\6.3\matlab'); addpath('code'); opt_rule_point_data('$1',$2,'$3',$4,'$5','$6','$OUT'); catch e; disp(getReport(e)); end; exit"
  rm -rf oen_optdata_*.mod +oen_optdata_* oen_optdata_*/ optdata_$1.log
}
declare -A RPM=( [base]=1.42 [half]=1.23 [full]=1.11 )
for SET in half full base; do
  for rho in 0 0.5 1 1.5; do
    for rpk in off spread matched; do
      case $rpk in off) rp=0;; spread) rp=0.1;; matched) rp=${RPM[$SET]};; esac
      run "net_${SET}_r${rho}_${rpk}" $rho $SET $rp base base
    done
  done
done
run "abl_half_unifdelta" 1 half 1.23 uniform base
run "abl_half_zeroof"    1 half 1.23 base zero
run "abl_half_flat"      1 half 1.23 uniform uniform
run "abl_half_flat_r0"   0 half 1.23 uniform uniform
echo DONE > opt_rule_data.done
