#!/bin/bash
cd /c/Users/sugarkhuu/repo/rubbo_2024
OUT=results/shock_scen_grid.csv
rm -f $OUT
for r in float managed peg; do
  "/c/Program Files/MATLAB/R2018a/bin/matlab.exe" -wait -nosplash -logfile shk_$r.log -r "try; addpath('C:\dynare\6.3\matlab'); addpath('code'); shock_scen_point('$r','$OUT'); catch e; disp(getReport(e)); end; exit"
  rm -rf oen_shk_*.mod +oen_shk_* oen_shk_*/
done
echo DONE > shock_scen.done
