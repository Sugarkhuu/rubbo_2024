#!/usr/bin/env bash
# Re-run of the whole flexible-price-gap pipeline after calibrating the imported share of household
# consumption from data (BF_TOT 0.10 -> 0.2236, CdeR 2023). Old results: results/archive_bf010/.
# All Dynare runs SEQUENTIAL. Progress in results/rerun_bf.log.
cd "$(dirname "$0")/.."
L=results/rerun_bf.log
echo "start $(date)" > $L
for d in drive_flex_gap drive_flexgap_rule drive_flexgap_struct drive_flexgap_gridx drive_flexgap_upstream drive_validation_joint; do
  echo "=== $d $(date)" >> $L
  bash code/$d.sh >> $L 2>&1
done
echo "ALL DONE $(date)" >> $L
