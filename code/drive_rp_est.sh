#!/bin/bash
cd /c/Users/sugarkhuu/repo/rubbo_2024
OUT=results/rp_est_grid.csv
rm -f $OUT
for r in float managed peg; do
  "/c/Program Files/MATLAB/R2018a/bin/matlab.exe" -wait -nosplash -logfile rpest_$r.log -r "try; addpath('C:\dynare\6.3\matlab'); addpath('code'); rp_est_point('$r','$OUT'); catch e; disp(getReport(e)); end; exit"
  rm -rf oen_rpest_*.mod +oen_rpest_* oen_rpest_*/
done
echo DONE > rp_est.done
