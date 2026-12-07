I found 20 inconsistencies; no files were edited. I checked the numbers against `CLAUDE.md` and re-derived them from `results/density/*.csv`, `results/flex_gap_by_shock.csv`, `code/cross_sector_by_shock.py` and `code/analysis_density_rule.py`. The serious ones are E1, E2 and E4, all in the working draft: its density-rule tables use the old grid convention, and one appendix table is from before the recalibration. Everything not listed matched: abstract, results-at-a-glance table, Tables 4–6, the density, features, development and implied-φs tables, Korea/Czechia, and most slide numbers.

## ERRORS

**E1. working_draft.tex, `tab:density_rule` and its text (lines 1099–1101, 1118, 1123, 1126–1127, 1154, 1158–1160) use the old optimized-rule convention.**
- The draft's numbers come from the `best50` column (fine grid, φπ≤50): best φs 0.15/0.10/0.10/0.20/0.25, value 0.4/0.6/0.8/1.1/1.9, loss 2.17/2.27/2.47/2.88/3.91, "rises by 80%", "below 2%".
- The paper (1661–1670), `CLAUDE.md` and `summary_fine.csv` (`val_opt_sg`) use the slide grid: 0.2/0.2/0.2/0.2/0.3, value 0.3/0.6/1.1/2.2/5.1, loss 2.20/2.31/2.51/2.96/4.07.
- The draft also contradicts itself: its own Table phis says 1%, its features table says 1.1 / 0.3 / 5.1, and `figs/density_rule.pdf` plots `val_opt_sg`.
- Fix: copy the paper's rows. That means the optimized-rule rows, the row "Optimized rule, finer grid (φπ≤100) 0.1/0.1/0.2/0.3/0.8", the rule row ((50,0,0.2)×4, (50,0,0.3)) and "Loss of the optimized rule (φπ≤50)". Replace the parenthetical at 1099–1101 with paper 1641–1644, change "80%" to "85%", and replace 1156–1160 with paper 1699–1705.

**E2. working_draft.tex lines 1185–1186 (`tab:density_ctry_rule`) have the same problem.**
- Draft: φs 0.10 / 0.25 / 0.20→0.30 / 0.25 / 0.20→0.30; value 0.8% / 3.2% / 0.9→5.9% / 2.6% / 1.2→4.1%.
- Correct (paper 1730–1731, `CLAUDE.md` "Korea 3.7%, Czechia 3.1%"): 0.2 / 0.3 / 0.1→0.3 / 0.3 / 0.2→0.3; 1.1% / 3.7% / 0.8→6.5% / 3.1% / 1.4→4.4%.

**E3. dissertation.tex 1642–1644 claims that at ρ=1 "every number reproduces Table phis". That is false for two rows.**
- Table `density_rule` at ρ=1 (fine grid) has baseline best φs 0.25 with 48.7%, and strong rule 0.15 with 9.4%.
- Table phis (slide grid) has 0.2 with 48%, and 0.2 with 9% (exactly 8.98%).
- So intro item 4 (125–127), the glance-table rows 176–177 ("0.2 every rule"; "48/12/9/1") and line 1424 conflict with Tables `density_rule` and `density_features` (strong rule 9.4).
- Backup slide line 192 shows moderate 7.7 at d=0.5 (slide grid) against 8.2 in the paper (fine grid).
- Fix 1643: "At ρ=1 the moderate and optimized rows reproduce Table phis; the finer φs grid (steps of 0.05) moves the best φs of the baseline and strong rules to 0.25 and 0.15 (values 48.7% and 9.4%, against 48% and 9.0% on the coarser grid)."
- Fix 1424: "is φs=0.2 on this grid".
- Put the same note in working_draft 1099–1101, and label backup slide 178–194 "slide grid".

**E4. working_draft.tex 1541–1544 and text 1549–1558: the output-gap-by-shock table is from before the recalibration.**
- Draft: peg RP 64.78/66.85, float RP 1.32/1.04, peg import price 7.02/6.88, foreign demand + export price 2.99/1.79.
- Current values (paper 2866–2869, `flex_gap_by_shock.csv`):

  | Shock | Float closed/flex | Managed closed/flex | Peg closed/flex |
  |---|---|---|---|
  | TFP | 0.03 / 4.88 | 0.51 / 5.19 | 4.93 / 13.11 |
  | Import price | 0.06 / 0.02 | 0.73 / 0.54 | 11.27 / 10.38 |
  | Foreign demand + export price | 0.04 / 0.07 | 0.35 / 0.02 | 4.56 / 2.82 |
  | Risk premium | 2.21 / 0.73 | 0.12 / 0.40 | 43.90 / 53.55 |

- Text fixes:
  - Replace "about the same under both definitions" with "not removed; under the peg it rises from 43.9 to 53.6".
  - "0.27 to 0.01" → "0.35 to 0.02".
  - "still cost 1.8" → "2.8".
  - "6.9 under the peg" → "10.4".

**E5. The cross-sector shares are quoted three different ways.**
- dissertation 1338 says "2.6%, 5.7% and 5.6%", which mixes bases.
- Line 1101 says "2.6–5.7%"; Remark line 2362 says "2.7%, 5.7% and 5.5%".
- Exact values (cross 0.79/0.85/5.57): 2.7/5.7/5.6% of the two-part loss (29.41/14.83/100.31), or 2.6/5.4/5.3% of the full loss.
- Fix: line 1338 → "(2.7%, 5.7% and 5.6% of the two-part loss)"; line 1101 → "2.7–5.7%"; Remark → "5.6%".

**E6. Backup slides show two-part numbers without saying so, and they clash with the full-loss main deck and other backup slides.**
- (a) `draft_slides_backup.tex` 151–153: moderate (5,1) = 13.5, against 12% on the main deck.
- (b) Line 171: "6 → 17%" (two-part, d 0→1.5), against 4.9→16.4 on the next backup slide (191–192) and "5 → 18%" on the main slide.
- (c) Upstream slide 215–217: "12–14%", "2.21 → 2.70", against the structural-features backup slide (266–272): 11.1–12.2%, optimized 2.51 / 3.11.
- (d) Lines 229, 297, 308, 329, 338: 29.5/14.8/100.4 and Peg/Float 3.4, against 30.3/106.0 and 3.5 on the main deck.
- Fix: add "two-part loss (no cross-sector term)" to each of these slide headers. In (b), write "5 → 16% (full loss)".

**E7. Two different m measures are given without saying which is which.**
- dissertation 154, 185 and 1583, and the slide at 364, say median m "0.12 → 0.18". Those are 50-industry values (`m_N` 0.116→0.181).
- The implied φs 0.13→0.35 (lines 155, 186, 1874) uses the three-sector `m_3` 0.133→0.209 (Table `density_implied`, `icio_implied.csv`).
- Plugging 0.18 into the fit gives 0.26, not 0.35.
- Fix: say "(50 industries; 0.13 to 0.21 at the model's three-sector aggregation)" at 154/1583, and say which measure is meant in glance row 185 and on the slide.

**E8. Glance-table row 175, "Peg / float from very sticky to more flexible Services: 10.7 to 1.2".** The 10.7 is at ρ=0 and the 1.2 needs ρ=2 as well (Table `netstick`). Fix: "very sticky Services, no network → flexible Services, twice the density".

**E9. dissertation 1478–1479 (and the draft's matching text): "upstream imports raise the optimized loss by about a fifth".** Table `struct_full` gives 2.51 → 3.11, which is +24% against the reference (+19% against downstream). Fix: "by about a quarter (2.51 to 3.11)".

**E10. dissertation 1831 and 1834 (and the draft's matching text) misread the features table.**
- "value of leaning to 9–10%": the table has 9.3 / 8.6 / 10.5. Fix: "8.6–10.5%".
- "lowers it about as much": 8.6 is lower than 9.3. Fix: "slightly more (8.6% vs 9.3%)".

**E11. Table phis (1417, slide 317) gives the moderate rule at φs=0.2 as 11.3; Table `struct_full` (1462, backup 266) gives 11.2.** The exact value is 11.250. Pick one, for example 11.3 in both; the 12.4% cut is unaffected.

**E12. Section 6 of the paper (and the draft's copy) quotes two-part numbers in prose inside a full-loss section.**
- Line 1245: "22.3 of 29.4" against Table 4's 30.2. Fix: "(22.3 of the float's 29.4 in the two-part loss of the figure legends)".
- Line 1270: "loss 2.2" is the export-price shifter alone, while Table 4 has export demand under the peg at 4.1 (both shifters). Fix: add "(4.1 for both shifters, Table `main_decomp`)".
- Line 1376: "39 against 71" is also two-part. Add "two-part loss".

**E13. dissertation 1489 (and the draft's copy): closed-gap value "0.5% → 9.4% at ρ=1.5" (full loss) is cited to Appendix `gap_matters`, which shows 0.7 → 11.0 (two-part).** Fix: add "(full loss; 0.7 to 11.0% with the two-part loss of Appendix …)".

## STALE TEXT

**S1. dissertation 3426–3428 says that repeating the optimal-rule exercise "for Korea and Czechia … is not done here".** Section 8.3 now does it. Lines 4207–4209 likewise say "restricted to … the three-sector Chile calibration". Fix: "Section 8.3 repeats it for the Korean and Czech three-sector models; full native resolution would require simulated moments…".

**S2. dissertation 1500–1505 (and working_draft 958) says "This section asks three questions" and "ends by measuring density and m in 80 economies".** The 80-economy measurement and the development analysis are in 8.1; only the implied-φs mapping comes at the end (8.5). Fix: "four questions … The section measures density in 80 economies (Section 8.1) and ends by translating m into the implied exchange-rate response."

**S3. Leftovers from earlier versions in the working draft:**
- Line 1951: "(1.4–1.8% at the data share, 1.1–1.4% in the earlier calibration; the one I use)". Change to "(1.4–1.8%; the one I use)".
- Lines 1840–1841: "(An earlier version of this project reported the closed-gap numbers as a main result.)" Delete it; it is self-referential and against the style rules.

**S4. dissertation 3475: "A fully disaggregated, many-sector calibration … is the natural next step".** The next subsection (F.2) does exactly that at full native resolution. Rephrase it to point to Appendix `sec:fullres`.

**S5. dissertation 4174–4180 calls an ICIO/WIOD cross-border calibration "the most natural next step".** Add that Section 8.1 already uses the OECD ICIO to measure density and m, though not to calibrate.

## MINOR

**M1.** dissertation line 1105 is missing its closing quotes: "the ``two-part loss)". Line 2688 has the same problem: "``export price refers". Add the closing `''` in both.

**M2.** Appendix E gives the baseline float as 29.50 (line 3023, `tab:optrule` "14.8 / 29.5"), while Appendix D and its note give 29.4 (29.41). These are the grid run and the regime run. Use one value, or footnote the difference.

**M3.** Proposition numbers differ across documents:

| | Open-economy PC | DC against the flexible-price gap |
|---|---|---|
| Paper | Prop 3 | Prop 5 |
| Working draft | Prop 1 | Prop 3 |
| Slides | Prop 1 | Prop 2 |

  Backup line 102 ("Prop. 2: q≠q^flex") refers to draft Prop 3. Drop the numbers on the slides or align them.

**M4.** `draft_slides.tex` 378 says "up to 10×" but the table says 10.7. Change to "up to 11×".