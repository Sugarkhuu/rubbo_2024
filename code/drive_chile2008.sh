#!/bin/bash
cd /c/Users/sugarkhuu/repo/rubbo_2024
OUT=results/chile2008_regimes.csv
rm -f $OUT
for r in float managed peg; do
  "/c/Program Files/MATLAB/R2018a/bin/matlab.exe" -wait -nosplash -logfile c08_$r.log -r "try; addpath('C:\dynare\6.3\matlab'); addpath('code'); chile2008_point('$r','$OUT'); catch e; disp(getReport(e)); end; exit"
  rm -rf oen_c08_*.mod +oen_c08_* oen_c08_*/
done
echo DONE > c08.done
