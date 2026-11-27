#!/usr/bin/env bash
# Cross-country (3-sector) and full-resolution regimes on the flexible-price gap (code/nsector_regime_point.m).
# Run AFTER code/drive_regime_campaign.sh (same output CSV); SEQUENTIAL; resumable via results/regime_campaign/done.txt.
cd "$(dirname "$0")/.."
ML="/c/Program Files/MATLAB/R2018a/bin/matlab.exe"
D=results/regime_campaign; mkdir -p $D; OUT=$D/regime_campaign.csv; DONE=$D/done.txt; touch $DONE
run() { # mode scen srcmod N
  if grep -qx "$1 $2" $DONE; then return; fi
  "$ML" -wait -nosplash -nodesktop -minimize -logfile "$D/log_$1_$2.txt" \
    -r "try; addpath('code'); if exist('C:\dynare\7.0\matlab','dir'), addpath('C:\dynare\7.0\matlab'); addpath('code/compat_r2018a'); else, addpath('C:\dynare\6.3\matlab'); end; nsector_regime_point('$1','$2','$3',$4,'$OUT'); catch e; disp(getReport(e)); end; exit"
  if grep -q "^OK $1 $2" "$D/log_$1_$2.txt"; then echo "$1 $2" >> $DONE; echo "OK $1 $2"; else echo "FAIL $1 $2"; grep -h "Error\|error" "$D/log_$1_$2.txt" | head -3; fi
  rm -rf oen_ns_*.mod +oen_ns_* oen_ns_*/
}
for c in korea czechia; do
  for m in flex managed peg; do run $m ${c}_3 open_economy_network_${c}.mod 3; done
done
for cn in chile:12 korea:33 czechia:81; do
  c=${cn%%:*}; n=${cn##*:}
  run flex ${c}_full oen_full_${c}_managed.mod $n
  run managed ${c}_full oen_full_${c}_managed.mod $n
  run peg ${c}_full oen_full_${c}_peg.mod $n
done
echo "ALL DONE $(date)"
