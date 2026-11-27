#!/bin/bash
cd "$(dirname "$0")/.."
OUT=results/validation_joint_moments.csv
rm -f $OUT
for r in float managed; do
  "/c/Program Files/MATLAB/R2018a/bin/matlab.exe" -wait -nosplash -logfile validj_$r.log -r "try; addpath('C:\dynare\6.3\matlab'); addpath('code'); if exist('C:\dynare\7.0\matlab','dir'), addpath('C:\dynare\7.0\matlab'); addpath('code/compat_r2018a'); end; validation_joint('$r','$OUT'); catch e; disp(getReport(e)); end; exit"
  rm -rf oen_validj_*.mod +oen_validj_* oen_validj_*/
done
echo DONE > validation_joint.done
