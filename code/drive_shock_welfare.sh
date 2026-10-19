#!/bin/bash
cd /c/Users/sugarkhuu/repo/rubbo_2024
OUT=results/shock_welfare_decomp.csv
rm -f $OUT
for r in float managed peg; do
  "/c/Program Files/MATLAB/R2018a/bin/matlab.exe" -wait -nosplash -logfile swd_$r.log -r "try; addpath('C:\dynare\6.3\matlab'); addpath('code'); shock_welfare_decomp('$r','$OUT'); catch e; disp(getReport(e)); end; exit"
  rm -rf oen_swd_*.mod +oen_swd_* oen_swd_*/
done
echo DONE > swd.done
