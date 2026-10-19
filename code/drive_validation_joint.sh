#!/bin/bash
cd /c/Users/sugarkhuu/repo/rubbo_2024
OUT=results/validation_joint_moments.csv
rm -f $OUT
for r in float managed; do
  "/c/Program Files/MATLAB/R2018a/bin/matlab.exe" -wait -nosplash -logfile validj_$r.log -r "try; addpath('C:\dynare\6.3\matlab'); addpath('code'); validation_joint('$r','$OUT'); catch e; disp(getReport(e)); end; exit"
  rm -rf oen_validj_*.mod +oen_validj_* oen_validj_*/
done
echo DONE > validation_joint.done
