"""Imported share of household final consumption (P3_S14) in the Czech 2022 symmetric IO table (Eurostat naio_10_cp1750,
domestic and imported tables in czechia_raw/), summed over the leaf product codes used by build_czechia_calibration.py.
Run: python -I data_calibration/czechia_consumption_import_share.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_czechia_calibration as b

du, da, dn, dval = b.load_jsonstat(b.RAW / "siot_dom_2022.json")
iu, ia, in_, ival = b.load_jsonstat(b.RAW / "siot_imp_2022.json")
dom = b.aggregate_col_over_ava(du, da, dn, dval, "P3_S14").sum()
imp = b.aggregate_col_over_ava(iu, ia, in_, ival, "P3_S14").sum()
print(f"Czechia 2022 household consumption: domestic {dom:.0f}, imported {imp:.0f}, imported share {imp / (dom + imp):.4f}")
