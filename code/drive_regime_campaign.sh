#!/usr/bin/env bash
# Sections 8-9 on the flexible-price gap and the data share of imported consumption (code/regime_point.m).
# SEQUENTIAL Dynare runs; resumable (skips scenario/mode pairs already logged as OK in results/regime_campaign/done.txt).
# Usage: bash code/drive_regime_campaign.sh [scenario-file]   (default: code/regime_campaign_scenarios.txt)
cd "$(dirname "$0")/.."
ML="/c/Program Files/MATLAB/R2018a/bin/matlab.exe"
D=results/regime_campaign; mkdir -p $D
OUT=$D/regime_campaign.csv
DONE=$D/done.txt; touch $DONE
LIST=${1:-code/regime_campaign_scenarios.txt}
run() { # mode scen opts
  if grep -qx "$1 $2" $DONE; then return; fi
  "$ML" -wait -nosplash -nodesktop -minimize -logfile "$D/log_$1_$2.txt" \
    -r "try; addpath('code'); if exist('C:\dynare\7.0\matlab','dir'), addpath('C:\dynare\7.0\matlab'); addpath('code/compat_r2018a'); else, addpath('C:\dynare\6.3\matlab'); end; regime_point('$1','$2','$3','$OUT'); catch e; disp(getReport(e)); end; exit"
  if grep -q "^OK $1 $2" "$D/log_$1_$2.txt"; then echo "$1 $2" >> $DONE; echo "OK $1 $2"; else echo "FAIL $1 $2"; grep -h "Error\|error" "$D/log_$1_$2.txt" | head -3; fi
  rm -rf oen_rc_*.mod +oen_rc_* oen_rc_*/
}
while IFS='|' read -r scen modes opts; do
  [[ -z "$scen" || "$scen" =~ ^# ]] && continue
  run flex "$scen" "$opts"
  for m in $modes; do run "$m" "$scen" "$opts"; done
done < "$LIST"
echo "ALL DONE $(date)"
