#!/bin/bash
cd /c/Users/sugarkhuu/repo/rubbo_2024
OUT=results/validation_model_moments.csv
rm -f $OUT
for r in float managed; do
  "/c/Program Files/MATLAB/R2018a/bin/matlab.exe" -wait -nosplash -logfile valid_$r.log -r "try; addpath('C:\dynare\6.3\matlab'); addpath('code'); validation_moments('$r','$OUT'); catch e; disp(getReport(e)); end; exit"
  rm -rf oen_valid_*.mod +oen_valid_* oen_valid_*/
done
echo DONE > validation.done
