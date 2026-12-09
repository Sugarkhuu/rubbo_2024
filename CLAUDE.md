# Project: Exchange Rates and Production Networks (dissertation chapter)

Multi-sector New Keynesian small open economy with a domestic production network, imported inputs and heterogeneous
Calvo stickiness, calibrated to Chile (3 sectors: Resource, Manufacturing, Services). Question: how does the production
structure shape the cost of exchange-rate movements and the value of leaning against them in monetary policy?
Builds on Rubbo (2024, closed economy). Supervisors: Christian, Benny, Adam (feedback in `speech_feedback_20260722.txt`).
Bonn internal seminar: **2026-12-02**.

# STATE OF THE PAPER (2026-12-08) — read this first

**Status: publication-/presentation-ready draft; all referee and language comments addressed (third round).** Paper
`dissertation.tex` (141 pp.), working draft `working_draft.tex` (67 pp.), slides `draft_slides.tex` (28 pp.) +
`draft_slides_backup.tex` (28 pp.) all compile with 0 errors and 0 undefined references; one pre-existing 15.7pt overfull
on the theory slide renders fine. Last full build via `bash update_deliverables.sh` on 2026-12-07; slides and note
recompiled 2026-12-08.

**REMINDER (2026-12-09) -- run on the HOME PC (it has the OECD ICIO raw files; this office machine does not):**
the 2.2 GB `data_calibration/<period>_SML/<year>_SML.csv` files are git-ignored and live only on the user's home PC.
Planned job there: model-based best phi_s per economy with each economy's OWN 3-sector IO (instead of the linear fit in
`code/density_two_forces.py`). Steps: (1) extend `code/density_icio.py` to also save per economy-year the 3x3 OH, OF,
betaH, bf, sector weights (e.g. `results/density/icio_matrices.csv`); (2) add an option `io=<country>_<year>` to
`code/density_rule_point.m` that substitutes all OH/OF/betaH/BF_TOT entries from that file; check the steady state
solves for extreme economies (IRL, LUX, MLT, SGP); (3) bash driver over 80 economies x {1995, 2008, 2019}, ~70 s each,
~5 h, sequential, moderate/strong/optimized rules; (4) exact model decomposition: swap only OF (openness) or only OH
(density) 1995 -> 2019 and re-solve; (5) optional: scale the risk-premium shock to each economy's FX volatility
(pattern `code/match_rp_scale.m`); stickiness stays common (Dhyne et al. euro-area values), say so. Then update the
"Two forces" section of `density_note.tex`.

**Latest (2026-12-09): two forces, openness vs density (density note only, NOT in paper/draft/slides).**
`code/density_two_forces.py` -> `results/density/two_forces_{fit.txt,panel.csv}`; fig `figs/make_two_forces_fig.py`
-> `figs/two_forces.pdf`; new Sec "Two forces" in `density_note.tex` (11 pp.) + finding 6 + abstract sentence.
Fit over 18 Chile runs (dial, m-fixed dial, imports x0.5/x0.25 [OF and bf], 9 variants), moderate rule:
phi_s = -0.034 + 1.43 m - 0.32 bf + 0.10 d (R2 .96; out of sample Korea .39 / Czechia .43 vs model .40/.40). Imported
INPUTS raise leaning, imported consumption does not (bf rests on 2 runs); one index m~ fits worse (R2 .92, OOS .27).
Exact decomposition of ICIO changes (m = imp_int x amplification x mix, LMDI): 1995-2019 median openness +.043
(inputs +.053, cons -.009), density -.015 (via m -.005, beyond -.009), net +.021 (fitted median .22 -> .25);
openness up in 78%, density down in 70%, opposed 59%, net up 64%. 1995-2022 net +.044. 2008-2019 net -.020 (falls in
72%: density decided). Chile openness only (+.015), Korea/Turkiye/Vietnam both up, Czechia/Hungary cancel, US flat.
NB the one-variable m mapping of Sec 8.5 (.13 -> .21) loads density-beyond-m onto m; consider bringing this to the paper.

**Earlier (2026-12-08).**
- **Note for Christian** `density_note.tex` -> `deliverables/6_density_note.pdf` (7 pp., self-contained, addressed to
  Christian's seminar suggestion): setting, five findings, managing the FX at Chile's network (Q vs utility), density
  across countries + ICIO figure, best rule vs density, which features matter (incl. fixed m), density and development
  (figure + regression table), implied phi_s 1995-2022, caveats. Numbers copied from the paper (Sec 7-8); keep in sync
  if results change. Built by `update_deliverables.sh`.
- **Slides:** new slide 12 "What an input--output table says: Chile, three sectors" before the calibration slide
  (3x5 cost-share table Omega^H | Omega^F | alpha from the .mod, a worked Manufacturing example, network/multiplier
  1.60, density dial on off-diagonals). Listed as 10a in `deliverables/presentation_structure.txt`. Not in the paper/draft.
- **Git:** pushed to GitHub up to 6f62475b; local commits 026fa517 (note) and ddb54ae6 (IO slide, note to Christian)
  NOT pushed; push only if asked.
- To check by the user: the Medina, Rappoport and Soto (2007, CBC WP 432) reference for the Calvo sentence; the new
  "don't peg; float and lean" headline (peg/float 1.4x under utility welfare instead of 3.5x).

**What the paper is now.** "Exchange Rates and Production Networks": in a multi-sector NK small open economy with a
domestic network and imported inputs, (i) the exchange rate is a cost-push in every sector and the divine coincidence
breaks; only INEFFICIENT exchange-rate moves (q != q^flex, mainly risk-premium shocks) create a trade-off; (ii) don't
peg (3.5x the float's loss at the baseline rule, mostly risk premium); (iii) lean a little (best phi_s ~0.2; value
48/12/9/1% at baseline/moderate/strong/optimized rules, full loss); (iv) denser networks call for more leaning
(moderate rule best phi_s 0.1 -> 0.4, value 5 -> 18% from d=0 to 2); the import content of household consumption m is
the best single guide to which network features matter (own-sector loops in import-intensive sectors most), but density
matters beyond m; (v) across 80 economies (OECD ICIO 1995-2022) networks got sparser but m rose, so the model-implied
phi_s rose (median 0.13 in 1995 -> 0.21 in 2019); density is unrelated to income.

**Three independent reviews (2026-12-07: referee, numbers consistency, language).** Verdict: solid chapter; main
referee concerns were (1) the optimized rule is a corner of phi_pi (no rate-volatility cost), (2) welfare is an
approximation without RER / trade-imbalance terms, (3) "density matters only through m" overclaimed, (4) the rule
responds to the LEVEL of S (part of the value may be price-level anchoring), (5) PCP + 22% imported consumption gives
3x the data's pass-through, (6) peg/float ratio sensitive to export allocation (2.3) and shock sizes (1.4-11).
Fixes applied in paper, draft and slides: typos/quotes, consistent m naming, softened claims (abstract, intro,
Sec 8, conclusion), caveats for (1), (2), (5), (6), stale appendix numbers, Rubbo framing, layout (resizebox tables,
emergencystretch, split equations), IRF legends flagged as two-part loss, implied phi_s endpoint 2019.
Two new robustness runs (`code/drive_referee_checks.sh`, rows in `results/density/rule_grid_fine.csv`, summary
`summary_fine.csv`), now in the paper (Sec 7 "Level or depreciation", Sec 8.4 "Density matters beyond m"), draft,
slides:
- **m held fixed** (option `ofs=<x>` scales Omega^F so m = 0.158): moderate value d=0 -> 2 6.8 -> 16.2% (vs 4.9 -> 18.4%),
  best phi_s .15 -> .30; strong 6.5 -> 13.3%; diag x0 2.5%, diag x2 8.0%. m accounts for ~1/3 of the density effect.
- **Depreciation rule** (option `dlog=1`: PHI_S*(log S - log S(-1))): at d=1 value 16.5% baseline (48.7 level), 2.8%
  moderate (12.4), 2.7% strong (9.4), 0.3% optimized (1.1); still rises with density (moderate 1.5 -> 4.8%, strong
  1.2 -> 5.4%; best coef .15 -> .75). Part of "leaning" is level anchoring.

**Reviews as a document:** `reviews/` holds the three reports verbatim (`review1_referee.md`, `review2_numbers.md`,
`review3_language.md`) and a status table `00_status.md` (what was done with each comment); `bash
reviews/build_reviews.sh` (pandoc + xelatex) -> `reviews/reviewer_comments.pdf` -> `deliverables/5_reviewer_comments.pdf`.
UPDATE `00_status.md` when an open comment is addressed.

**Calibration sensitivity (second round, 2026-12-07; paper/draft Sec 7.3 `sec:sensitivity`, Table `tab:sensitivity`;
backup slide "how robust is the case for leaning?").** `code/density_rule_point.m` new options `rhorp`, `bf` (BF_TOT),
`master=exp` + `kapex`, `cpi=1` (rule on log PIC), `long=1` (per-rule-per-shock rows -> `<out>_long.csv`: g_new, w1..w3,
markup covariances, policy-rate sum of squares vi, pass-through moments; steady-state sales -> `<out>_ss.csv`). Driver
`code/drive_sensitivity.sh` (12 scenarios, ~70 s each) -> `results/density/sens_grid*.csv`; analysis
`code/analysis_sensitivity.py` -> `sens_summary.csv` (shock sizes, penalty, export-inclusive weights ex post).
Moderate rule best phi_s / value at d=1 (d=0/2); strong; optimized; PT(0):
baseline .20/12.4 (4.9/18.4); 9.4; 1.1; .23 | data-based half .15/10.7 (3.4/18.5); 3.7; 0.6; .20 | full .25/14.5
(5.3/21.7); 0.3; 0.1 | sector-specific exports .25/16.5; 8.0; 2.2 | export-incl. weights .25/15.6 (6.5/23.4); 7.7; 1.3 |
imports x0.5 .15/7.6; 4.5; 1.1; .14 | imports x0.25 .10/4.7; 1.7; 0.4; .09 | CPI rule .20/7.9 (3.0/14.5); 0.0; 2.6
(optimized CPI loss 14.9 = 6x) | depreciation rule .30/2.8 (1.5/4.8); 2.7; 0.3 | (5,0) .15/36.9 (32/39).
Penalty on policy-rate variance (weights .5/2/10/50): optimum stays at phi_pi=100 (strongest response also gives the
lowest rate s.d., 3.0 vs 3.7 pp ann.), FX value 0.15/0.10/0/0%. Message: best phi_s robust (0.1-0.25), rises with
density in every check; the SIZE of the gain is not (upper bound; ~5% at the moderate rule with data-like pass-through).
IRF legends now on the full loss (`figs/make_irf_grid.py`, larger fonts); intro example says the network works through
m and sticky-sector weights, not inherited impact exposure; language leftovers fixed (Equation count paragraph,
pmatrix, Silva merged, appendix headings title case).

**Third round (2026-12-07, all referee/language comments addressed; status in `reviews/00_status.md`).**
- **Utility-based welfare** (paper/draft Sec 7.4 `sec:utility`, `tab:utility`; backup slide): `code/welfare_point.m`
  (adds Calvo dispersion DSP_i to factor demands, production subsidy MUW=1, UTIL/WELF; order 2, conditional at ss;
  loss = (1-beta)(W_flex - W)*1e4; per shock + all) + `code/drive_welfare.sh` (d=0,1,2) -> `results/welfare2/welfare.csv`;
  `code/analysis_welfare2.py` -> `compare.csv` (Q from the fine grid; peg Q hard-coded 74.6/106.0/195.6).
  U vs Q: float 17.5/20.3, 24.3/30.3, 42.1/66.0; peg 32.2/74.6, 33.3/106.0, 36.2/195.6; peg/float U 1.83/1.37/0.86 vs Q
  3.68/3.50/2.96; peg / best leaning baseline rule U 4.2/3.4/2.5 (Q 7.2/6.8/5.2). Leaning (% removed, best phi_s) U vs Q:
  baseline 56/60/66 vs 49/48/43; moderate 12/25/44 vs 5/12/18; strong 4.9/4.5/3.2 vs 5.5/9.0/15.5. Peg RP shock U 16.0 vs
  Q 65.7 (`code/check_peg_cy.m`: RP under peg, Domar y_gap -4.4%, C -3.0%, L -0.8%). Headline now "don't peg; float and
  lean": 3.5x (quadratic), 1.4x (utility), 2.5-4.2x a leaning float.
- **Prop 3 numerical check** (`code/check_pc_flex.m` + `code/drive_pccheck.sh` -> `results/pccheck/*.mat`;
  `code/check_pc_flex.py` -> `pccheck_summary.csv`): Calvo step and price block + labor supply exact
  (K(piDC - rho piDC') = (1-m)(gamma c~ + varphi l~) + mtilde q~, 0.000 unexplained); with the Domar y_gap in place of
  c~, l~ it fails (y~ ~4x c~, l~): the approximation is C=Y=L. Paragraph "A numerical check" after the proof.
- **LCP** (`density_rule_point.m` option `lcp=<deltaF>`: Calvo importers in pesos): reset 0.5 -> PT(0) .084, moderate
  best .15 / 7.0% (d=0 1.3, d=2 13.5), strong 1.5, opt 0; reset .25 -> PT .029, 3.6% (0.0/9.9), strong 0. Rows in
  tab:sensitivity; "5-7% with data-like pass-through" in abstract/intro/conclusion/slides.
- CPI rule = discipline for phi_pi: optimized CPI rule interior (10,2,.2), value 2.6% (corner paragraph Sec 7.1).
- Prop 2(b) full equation `eq:dc_full` (paper); abstract cut to ~320 words (paper and draft); QWXZ section and Remark 1
  halved; Calvo source sentence (Medina, Rappoport and Soto 2007, Central Bank of Chile WP 432 -- user to verify the
  reference); "Managed float" naming; density figures x1.4 fonts, footnotes dropped; `make_density_rule_fig.py` now
  filters the density-dial scenarios (summary_fine.csv also holds feature/robustness rows); slide titles.

**Open items (need new modelling, not done):** an analytical open-economy second-order loss (the utility check is
numerical); quadratic loss uses the Domar gross-output gap, which overstates output costs vs consumption/hours (a
consumption-and-hours gap in the loss would align Q with U); sector-specific exports as the BASELINE (robustness row
only); real terms-of-trade channel for the export price; appendices still on the two-part loss. Older open decisions
below (FX-term framing, upstreamness IRFs) still apply.

# HANDOVER STATUS (2026-11-27)

## Deliverables (sources in repo root; `deliverables/` holds COPIES, incl. `5_reviewer_comments.pdf` from `reviews/`)
After editing any source run `bash update_deliverables.sh` (recompiles all five .tex files and recopies).

| Source | Copy in `deliverables/` | State |
|---|---|---|
| `dissertation.tex` | `1_paper.pdf` (138 pp.) | **Restructured 2026-12-03 around the Dec 2 deck**: Intro, Lit, Model, Theory, Data, Results I (IRFs, peg vs float by shock/component, network x stickiness), Results II (phi_s table, structural features, gap benchmark), NEW Sec 8 Network density (across countries + best rule vs density), Conclusion. Main text = FULL loss (incl. cross-sector); everything else moved (not deleted) to appendices A-J (proofs, model, calibration, baseline-rule details, optimal-rule details, countries/full res, robustness, empirical, extended discussion, data) which keep the TWO-PART loss (note at the start of App. D). Export price presented as a shifter of export demand (no ToT). Old version: git history before this date. |
| `working_draft.tex` | `ExchangeRates_ProductionNetworks_draft.pdf` (62 pp.) | Short version for supervisors (file name chosen by the user). **Rebuilt 2026-12-03 from the paper** (script logic: paper abstract+intro and Results I/II/Density/Conclusion text, the draft's own condensed lit/model/theory/calibration, density called d, no limitations / next-steps paragraphs, no orange boxes -- discussed in person, see `supervisor_talking_points.md`); its old results sections are now its appendix (two-part loss). |
| `draft_slides.tex` (+ `draft_slides_backup.tex`, shared `slides_preamble.tex`) | `ExchangeRates_ProductionNetworks_slides.pdf` (23 main) + `..._slides_backup.pdf` (26 backup, separate file since 2026-11-30); 4:3, single column, 10pt | **The deck for Dec 2 (user's choice, 2026-11-27).** Restructured 2026-11-27, order since 2026-11-30: intro, model, theory (2 slides), calibration + IRFs, Results I peg vs float only (managed float appears only in Results II as the FX term, and in backup; since 2026-12-01) + network x stickiness (the peg's-margin slide folded into the decomposition slide as a bullet, 2026-12-01), Results II = one slide (loss by phi_s 0..2/peg for baseline/moderate/phi_pi=20/optimized rules at d=1; density table in backup; the wrong-output-gap slide moved to backup 2026-12-01; the structural-features table moved to backup 2026-12-02, its findings are two "results not shown" bullets on the network x stickiness slide), conclusion+policy); side material in backup. Theory = two slides since 2026-11-30 (Props 1-2 together; welfare with the cross-sector term written out), detailed theory slides are B1-B4. Slide list: `deliverables/presentation_structure.txt` (user will add their own structure there). Impulse-response block after Calibration (figs/make_irf_grid.py, one 2x3 grid per shock, float and peg as lines, loss per shock in the legend; no separate intro/summary slides, the reading guide is a line under each figure). All numbers on the flex gap. |
| `soe_fx_presentation.tex` | `2_presentation_Dec2.pdf` | Older seminar deck (24 main + 17 backup). Does NOT contain the upstreamness exercise or the latest wording. `speech_notes.md` (-> `3_speech_notes.md`) is synced with THIS deck, not with `draft_slides`. |
| `supervisor_talking_points.md` | `3b_supervisor_talking_points.md` | Points removed from the working draft, for in-person discussion. |
| `framework_anatomy.tex` | `4_framework_anatomy.pdf` | Crib sheet "what each model piece does"; not updated for the latest results. |

**Keep the numbers in `dissertation.tex`, `working_draft.tex` and `draft_slides.tex` in sync** when results change.
Note the network-density dial is called `\rho` in the dissertation and `d` in the working draft / new slides.

## Current results (all on the open-economy FLEXIBLE-PRICE output gap unless stated)
**Recalibrated 2026-11-27:** imported share of household consumption 1-wc = 0.2236 from the Chile CdeR 2023 table
(was an assumed 0.10; `BF_TOT` in all `open_economy_network_chile*.mod`). The whole flex-gap pipeline was re-run
(`code/drive_rerun_bf.sh`; old results in `results/archive_bf010/`); paper, working draft and slides updated.
Theory:
1. **Open-economy sectoral Phillips curve** (Prop. 1): pi = rho(I-V)E pi' + B(g+f) y~ - V p_{-1} - V^A logA + Gamma s,
   s = e + p* (peso import price, level), Gamma = V 1 = M^-1 Delta (OF + (1-wc) alpha), M = I - Delta OH - wc Delta alpha beta'.
   Imported inputs make s a cost-push in every sector; the network passes it on (Services: 41% of its import exposure
   is inherited). Gamma = (0.19, 0.038, 0.007). Verified numerically in `code/check_open_pc.py`.
2. **Divine coincidence breaks** (Prop. 2) whenever lambda'OF > 0. The index phi' = lambda'Delta^-1 M leaves
   m~ (s - beta'p_{-1}) - m lambda'logA; m = lambda'OF = 0.130/0.158/0.179 and m~ = 0.325/0.346/0.363 at density 0/1/1.5.
3. **Flex-gap version** (Prop. 3): pi^DC = rho E pi^DC' + kx x + kq (q - q^flex), kq = m~/K. Only INEFFICIENT
   exchange-rate moves (q != q^flex; in the model mainly risk-premium shocks) are costly; don't lean against efficient ones.
4. **Welfare**: output-gap term + sum zeta_i pi_i^2 + cross-sector term. It is an APPROXIMATION (misses real-exchange-rate
   and trade-imbalance terms of a full open-economy loss).

**Optimized-rule convention (2026-12-03):** the optimized rule in the main text (paper/draft Secs 7-8, slides) is always chosen on the slide grid (phi_pi<=50, phi_y {0,.5,1,2}, 10 phi_s values); `analysis_density_rule.py` column `val_opt_sg` gives it from the fine density grid (Chile 0.3/0.6/1.1/2.2/5.1% at d=0/.5/1/1.5/2; Korea 3.7%, Czechia 3.1%). The fine-grid phi_pi<=100 values are reported only as a secondary row.

**Full loss on the Dec 2 slides (2026-12-01):** every Results I-II table in `draft_slides.tex` (network x stickiness,
phi_s table, structural features, wrong gap, backup density table) now INCLUDES the cross-sector term:
`code/xs_cov_point.m` (markup-gap covariances over the rule grids) + `code/drive_xs.sh` -> `results/xs/`,
`code/xs_add_cross_sector.py`, tables printed by `code/xs_tables.py`. Shifts are small (baseline float 29.5 -> 30.3,
peg 100.4 -> 106.0; FX-term cut optimized 1.0 -> 1.1%, moderate 13.5 -> 12.4%, by density 5-16% instead of 6-17%;
best phi_s now 0.2 in every row). Since 2026-12-03 the MAIN TEXT of the paper and the working draft uses this full loss
too; their appendices, the numbers below and other backup tables (cross-country, k x rho grids) are still two-part
(each appendix says so). Converting the appendices fully would need cross-sector covariances for every campaign
scenario (new code for the regime campaign, struct/upstream sweeps; N-sector term for full resolution).

**Export price = export demand (found 2026-12-01):** PX enters ONLY `EX = KAPEX*DSTAR*PX*(PH/PFH)^-THETA_S`, exactly like
foreign demand DSTAR (persistence 0.85 vs 0.80); there is no real terms-of-trade channel. Slides present it as ONE
"export demand" shock (user: never say two; the foreign-demand IRF backup slide was removed); paper/working draft still say "export price / terms of trade" (fix there, or model a
commodity sector whose revenue is S*PX). Decision (user, 2026-12-01): keep both shifters for Dec 2 -- PX adds only
0.1 (float) / 2.2 (peg) to the two-part loss, peg/float 3.41 vs 3.37 without it. Merge or model a real ToT channel
when revising the paper.

Quantitative (3-sector Chile, 1% shocks, x1e-4):
5. **Regimes at the baseline rule** (phi_pi=1.5, phi_y=0.5; managed phi_s=0.3): Float 29.41, Managed 14.83, Peg 100.31. With the cross-sector term (full decomposition on the slides, `code/cross_sector_by_shock.py`): 30.2/15.7/105.9.
   ~62% of the peg's loss is the risk-premium shock; RP off: Peg/Float 1.4. Peg ~45x an optimized rule (~18x with RP off).
   Peg's margin vs RP volatility (0/.5/1/3x): Peg/Float 1.4/1.9/3.4/12.6; regime-dependent premium (peg RP s.d.
   1/.5/.25/0 of float's): Peg/Float 3.4/1.8/1.4/1.3, Peg/Managed 6.8/3.6/2.8/2.6 (`code/peg_margin_rp.py`, exact).
6. **Value of an FX term in the rule** (best managed vs best plain rule; ALWAYS 1 - W(best)/W(phi_s=0), the share of
   the plain rule's loss removed -- unified 2026-11-30, the optimized-rule measure used to be W_plain/W_best - 1):
   - optimized rule (near strict DC-index targeting): 0.3/0.6/1.0/2.1% for density 0/.5/1/1.5 at phi_pi<=50 (best plain
     rule now has phi_y=0.5); 0.1/0.2/0.3/0.7% at phi_pi=1000; ZERO against real shocks only. Optimized loss 2.21.
   - moderate rule (phi_pi=5, phi_y=1): 5.7 -> 17.4% rising with density; by phi_pi (phi_y=0): 36/22/10/3% at 5/10/20/50.
   - at data-based shock sizes (RP re-matched to 5.1% FX vol: 1.51 half / 1.37 full, `code/match_rp_scale.m`):
     optimized 0-1.6% (half), ~0.1% (full); moderate 4-23%.
7. **Ablations** (opt / phi_pi=5): ref 1.0/13.5; no network 0.3/5.7; denser 2.1/17.4; uniform stickiness 1.0/13.7;
   no imported inputs 0.7/3.4; imports on Services 1.9/18.2. Imported inputs and the network carry the value;
   heterogeneous stickiness hardly matters for it (CHANGED vs the 0.10 calibration, where it did).
8. **Upstreamness**: total import intensity fixed (m=0.158), share theta of imported inputs upstream
   (Resource+Manufacturing) vs downstream (Services); data theta=0.51. Optimized-rule value now FLAT ~1%
   (1.1/1.0/1.0/0.9/1.0 for theta 0/.25/.51/.75/1; uniform stickiness 0.4 -> 1.0%) -- the old 0.6 -> 3.8% rise is gone;
   phi_pi=20: 6.8 -> 13.0%; moderate rule 12-14%; optimized loss 2.29/2.19/2.21/2.37/2.70. Timing interpretation for the
   phi_pi=20 rise and the loss NOT yet verified with IRFs.
9. **Closed vs flex gap**: with the closed-economy (productivity-only) gap the network seems to justify leaning against
   REAL-shock FX moves (0.7 -> 11%); that is an artifact of the gap.
10. Model vs Chilean data (half shocks, matched RP): Float inflation s.d. 1.36% vs 0.96% (managed 1.02%); corr .74 vs .35;
   impact pass-through .20 vs .065 (3x; was .12 with the 0.10 share); policy-rate s.d. 2.7x. PCP + 22% imported
   consumption = too much CPI pass-through.

11. **Robustness / cross-country / full resolution / Sec 9 (redone 2026-11-27 on the flex gap + data share):**
   `code/regime_point.m` (3-sector, any structure; shock-by-shock losses, both gaps) + `code/nsector_regime_point.m`
   (Korea/Czechia N=3 and full resolution); drivers `code/drive_regime_campaign.sh` (scenarios in
   `code/regime_campaign_scenarios.txt`) and `code/drive_nsector_campaign.sh`; summary `code/summarize_regime_campaign.py`
   -> `results/regime_campaign/summary.txt`; `code/fullres_tables.py`; cross-sector term `code/cross_sector_point.m` +
   `code/cross_sector_welfare_flex.py` (2.7/5.7/5.5%). Shock sizes are varied ex post (`code/analysis_regime_campaign.py`).
   Density rho 0..2: Peg/Float 3.5 -> 2.9; network premium +195/+205/+181% (F/P/M); Psi 0.005..0.08: Peg/Float 4.3 -> 2.5;
   sector-specific exports cut the peg's loss by a third (100 -> 69); Sec 9: Peg/Float 2.2-11 (matched RP) / 1.4-3.2
   (spread), ranking holds at all 48 grid points. Korea N=3 51.8/23.4/138.1; Czechia (BF 0.1525, Eurostat)
   39.3/17.8/85.5; full resolution Chile N=12 (now the 2023 table, `data_calibration/build_chile2023_full.py`)
   13.3/9.4/89.2, Korea N=33 15.6/10.1/124.0, Czechia N=81 12.6/8.5/74.6. Second-order check (closed gap) +2.0/+0.6/+0.7%.
   **The ranking FAILS at the ends of the rigidity grids:** half the stickiness x rho=2: peg 39 < float 71; delta3=0.6:
   peg ~ float; delta3=0.05 or k=1.15: float < managed. The paper says so (Sec 8, summary table, conclusion).
   Korea keeps an assumed BF_TOT 0.10 (raw BoK table not in the repo).
   Gotcha: a model file with NO stoch_simul makes the Dynare 7 preprocessor derive to order 2 (out of memory at N=81,
   wrong results at N=33); the point functions append a light order-1 stoch_simul line.

## Supervisor feedback from the Dec 2 seminar (2026-12-02)
- **Christian:** network DENSITY looks like the interesting dimension. (a) Show how density differs ACROSS COUNTRIES;
  (b) check how the BEST FX RULE (optimal phi_s and the rest of the rule) changes with density.
  Work started 2026-12-02: see "Density follow-up" below.

### Density follow-up (2026-12-02; paper Sec 8 and working draft since 2026-12-03; slides: one main slide after the phi_s slide + a backup country table; findings and conclusion slides have a density bullet)
**(a) Density across countries** (`code/density_across_countries.py` -> `results/density/density_across_countries.csv`,
gross-output weighted; aggregation-invariant measures agree at 3-sector and full resolution):
| | dom. interm. share | output multiplier | d (multiplier-matched) | d (off-diagonal only) | direct / total import content | m |
|---|---|---|---|---|---|---|
| Chile | 0.376 | 1.60 | 1.0 | 1.0 | 0.108 / 0.173 | 0.158 |
| Korea | 0.450 | 1.83 | **1.5** | 0.93 | 0.149 / 0.284 | 0.213 |
| Czechia | 0.390 | 1.64 | **1.07** (1.13 full res) | 0.77 | 0.209 / 0.331 | 0.281 |
Caveat: Korea's density is mostly WITHIN Manufacturing (diagonal), so the cross-sector-only measure ranks it below
Chile; the model's dial scales only off-diagonal entries. Chile dial reference: multiplier 1.29/1.60/1.83/2.15 at d=0/1/1.5/2.
**ICIO panel (2026-12-07):** OECD ICIO 2025 edition (80 economies + ROW, 50 industries, 1995-2022, SML CSVs, one per
year) in `data_calibration/<period>_SML/<year>_SML.csv` (2.2 GB, git-ignored). `code/density_icio.py [years]` ->
`results/density/icio_panel.csv` (country x year; measures at 50 industries `_N` and at the model's 3-sector
aggregation `_3`: dom_int, mult, imp_int, imp_tot, inherit, m = betaH'(I-OH)^-1 OF from HFCE, bf = imported HFCE share,
offdiag/own, d_mult on the Chile dial). ~8 s per year. Fig `figs/make_density_icio_fig.py` -> `figs/density_icio.pdf`
(in paper Sec 8.1 'Eighty economies' paragraph + fig:density_icio, working draft same, slides main slide '80 economies, 1995--2022' after the density-features slide). Checks vs the national tables: Chile ICIO 2022 dom .389 / mult 1.66 / m .172 / bf .21
(BCCh 2023: .376/1.60/.158/.224); Korea .458/1.88/.213 (BoK .450/1.83/.213); Czechia .403/1.69/m .233 (.390/1.64/.281).
Findings: (i) 2022 cross-section: denser economies are larger and less open, so multiplier vs m rank corr -0.26
(vs direct import share -0.44, vs inherited share +0.94); Korea 6th / Czechia 26th / Chile 30th of 80 by multiplier.
(ii) Over time the median multiplier FALLS 1.69 -> 1.62 (69% of economies less dense 1995-2022) while median m RISES
0.116 -> 0.181 (81% rising; 2021-22 jump = import prices): imported inputs replace domestic links. (iii) Chile's density
is stable (d_mult 1.05-1.15), its m rose .107 -> .172 (mostly 2022); Korea densifies (mult 1.78 -> 1.88); Czechia
de-densifies (1.84 -> 1.69) with m stable high.
**(b) Best rule vs density** (`code/density_rule_point.m` + `code/drive_density_rule.sh fine` ->
`results/density/rule_grid_fine.csv`; `code/analysis_density_rule.py` -> `summary_fine.csv`; fig
`figs/make_density_rule_fig.py` -> `figs/density_rule.pdf`). FULL loss (incl. cross-sector term); finer grid
phi_pi {1.5..100} x phi_y {0,.25,.5,1,2} x phi_s {0,.05,...,.4,.5,...,2}. Validated: at d=1 on the slide grid it
reproduces the slide numbers exactly (`results/density/test_full.csv`). Chile, d = 0 / 0.5 / 1 / 1.5 / 2:
  - best phi_s: baseline rule 0.20/0.20/0.25/0.30/0.40; moderate (5,1) 0.10/0.15/0.20/0.30/0.40; (20,0) 0.15/0.15/0.15/0.20/0.20;
    optimized on the SLIDE grid (main-text convention, column best_sg) 0.2/0.2/0.2/0.2/0.3 with (50,0,.).
  - FX-term value (1 - W_best/W_plain): moderate 4.9/8.2/12.4/16.4/18.4%; (20,0) 5.8/7.3/9.4/12.3/15.5%;
    optimized (slide grid, val_opt_sg) 0.3/0.6/1.1/2.2/5.1%, loss 2.20/2.31/2.51/2.96/4.07; at phi_pi<=100 0.1/0.1/0.2/0.3/0.8%. Baseline rule ~48% flat (43% at d=2).
  - The rest of the rule hardly moves: phi_pi always at the grid cap (100; 50 when capped), phi_y 0-0.25.
  - Float loss at the baseline rule rises 20.3/23.9/30.3/42.1/66.0.
  - Korea (own data) best phi_s 0.40 (moderate), value 26% moderate / 3.7% optimized (slide grid); Czechia 0.40, 23% / 3.1%.
    Both sit ABOVE the Chile curve at their density (Chile d=1.5 moderate: 0.30, 16%) -> higher import intensity
    (m 0.21/0.28 vs 0.16) adds to density. Along their own dial (d=0/.5/1/1.5) the same monotone rise:
    Korea moderate phi_s 0.15/0.30/0.40/0.75, value 11/20/26/27%; Czechia 0.25/0.30/0.40/0.50, 15/19/23/25%.
  - Message: denser network -> lean MORE against the exchange rate (higher phi_s) and the FX term is worth more;
    the effect is large for realistic rules, small near strict DC-index targeting.
**(c) Which features of density matter (2026-12-04; paper Sec 8.4 `sec:dens_features`, working draft same, slides:
main slide "Which features of density matter" + backup table).** `code/density_rule_point.m` now takes `oh=<country>`, `ofs=<x>`, `dlog=1`,
`of=<country>`, `diag=<x>`, `link=<ij>x<v>[+...]` and substitutes ALL OH and OF entries; driver
`code/drive_density_features.sh` (appends to rule_grid_fine.csv); metrics `code/density_features_metrics.py`
-> `features_metrics.csv`; merge `code/analysis_density_features.py` -> `features_summary.csv`; fig
`figs/make_density_features_fig.py` -> `figs/density_features.pdf/png` (no d/rho symbol, used in all three).
Moderate-rule best phi_s / value; strong-rule value; optimized value (slide grid):
  data .20/12.4; 9.4; 1.1 | no own-sector use (diag x0) 0/0.0; 5.1; 0.0 (m .116) | diag x2 .50/9.7; 22.8; 8.8 (m .25,
  multiplier 2.49, moderate loss 9x data) | Services buys no goods .15/9.3; 7.8; 0.9 | goods buy no Services .15/8.6; 7.2; 0.2 |
  no R-M links .20/10.5; 8.5; 1.3 | Korea OH .40/19.7; 10.8; 0.6 (m .202) | Korea OF .20/12.0; 9.6; 0.9 (m .151) |
  Czechia OH .25/13.3; 9.6; 1.4 | Czechia OF .30/18.1; 12.3; 2.5 (m .244).
Message: the network enters the DC index's FX term only via m~ = 1 - wc(1-m), m = lambda'OF (import content of
household consumption); across 14 Chile variants best phi_s (moderate) has rank corr 0.97 with m (0.70 with the
cross-sector share), strong-rule value 0.95. Own-sector loops in import-intensive Manufacturing matter most. Korea
leans more because of its NETWORK, Czechia because of its IMPORT SHARES. Optimized-rule values are less ordered by m.
**(d) Model-implied best phi_s across the ICIO panel (2026-12-07; paper/draft Sec 8.5 `sec:dens_implied`,
tab:density_implied; slides bullet).** `code/density_icio_implied.py` -> `results/density/icio_implied.csv`: OLS over the
14 Chile variants, moderate rule, phi_s = -0.263 + 2.93 m (R2 0.82, support m in [0.116, 0.250]), applied to the
3-sector ICIO m_3, clipped at 0; predicts Korea 0.36 (model 0.40), overshoots Czechia (0.56 vs 0.40, outside support).
Median economy 1995/2008/2019/2022: m_3 .133/.176/.163/.209, implied phi_s .13/.25/.21/.35; share >= 0.20:
36/65/53/64%; inside support 55/69/61/60%. Chile .07*/.30/.12/.26 (ICIO 2022 m gives .26 vs calibrated .20 from the
2023 national table), Korea .17/.42/.30/.41, Czechia .35/.43/.44/.49*. Message: implied leaning rose over time through
imported inputs, not density (networks got sparser). Indicative only (Chile's stickiness/shocks/household import share).
**(e) Density, openness and development (2026-12-07; paper/draft Sec 8.1 paragraph 'Density, openness and development',
fig:density_dev, tab:density_dev; slides: backup slide + one clause on the ICIO main slide).** World Bank WDI
NY.GDP.PCAP.PP.KD (PPP, constant 2021 $) from the public API -> `data_calibration/wdi/gdppc_ppp_kd.json` (Taiwan missing,
79 economies, 2212 obs). `code/density_icio_development.py` -> `results/density/icio_development{.csv,_summary.txt,_regs.csv}`;
fig `figs/make_density_dev_fig.py` -> `figs/density_dev.pdf`. Density is NOT a development feature: 2022 rank corr of
multiplier with log GDPpc 0.08; pooled (year FE, clustered) 0.012 (0.022), with size and direct import share 0.013
(0.029), import share -0.97 (0.33); within (economy+year FE) 0.053 (0.056); ten fastest growers -0.10 vs -0.08 all
(Vietnam 1.68 -> 2.26 the exception). m: rank corr +0.33, terciles .125/.196/.197, pooled 0.014 (0.006), with size
0.027 (0.007); within -0.007 (0.011) -> the rise in m since 1995 is a common worldwide shift, not growth.

## Open decisions / immediate next steps
1. **Framing of the FX-term result (user to decide, raised 2026-11-25, NOT applied):** current text says the FX term
   "adds little" in a well-designed rule. Proposed reframing: "valuable unless the central bank responds very
   aggressively to the right inflation index; it substitutes for a weak or imperfect inflation response, and the network
   raises its value (6 -> 17%); only near strict targeting does it fall below 1%". (After the recalibration the
optimized-rule values are even smaller, 0.3-2.1%, which strengthens "adds little" in a well-designed rule.) Reason: the small values need
   phi_pi of 20-1000, perfect observation of the DC index, and a welfare loss without RER terms.
   If adopted: rewrite abstract/findings/conclusion in all three sources.
2. **Discipline phi_pi** (proposed, not started): optimize the rule with a penalty on policy-rate volatility, so the
   "moderate rule" is not arbitrary. Use the pattern of `code/flexgap_struct_point.m` (one MATLAB process per point).
3. Upstreamness: verify the timing mechanism with IRFs (Services' marginal cost / markup gap under theta=0 vs 1);
   optionally repeat at data-based shock sizes (`realset` 'half', rp 1.51, rho_rp 0.9 in the same driver).
4. `soe_fx_presentation` and `speech_notes.md` (old deck) still carry the pre-recalibration numbers; `draft_slides` is the
   Dec 2 deck. Korea/Czechia consumption-import shares could be taken from their IO tables the same way.
5. (Done 2026-11-27) Sec 8, cross-country, full resolution and Sec 9 are on the flex gap; only the second-order check
   is still on the closed gap.
6. Derive the full open-economy second-order loss (RER / trade-imbalance terms).
7. Measure q - q^flex shock by shock (currently efficient/inefficient is inferred indirectly).

Longer list (unchanged from before): equilibrium risk premium + FX intervention as a second instrument
(Itskhoki-Mukhin); cross-border multi-sector calibration (OECD ICIO / WIOD); Bayesian estimation of the shock
processes, Psi and rho_RP; lower pass-through via peso-sticky import prices or distribution margins; optimal rule at full
resolution / Ramsey policy; rebuild Chile 3-sector runs on one archived IO table (see caveat below); HANK extension of
FX-regime preferences (a separate future project).

**Data provenance (resolved 2026-11-27):** the Chile 3-sector primitives come from BCCh Cuadros 12x12, 2018 base,
reference year 2023, now archived in `data_calibration/raw_chile_2023/` (README + `aggregate_chile_2023.pl`, which
reproduces every hard-coded primitive to 4 decimals and gives 1-wc = 0.2236). `data_calibration/cou_12x12.xlsx` on
this machine is that same 2023 file; on the original machine it held the 2008 table used by the full-resolution run.

## Repo state at handover
- Pushed to GitHub up to 6f62475b (2026-12-07); later commits local (see 'Latest' at the top). Push only if asked.
- **This machine:** MATLAB R2018a + Dynare 7.0 (no 6.3). Dynare 7 needs `code/compat_r2018a/sparse.m` (int32 index shim,
  numerically identical; reproduced the old baseline exactly). The flex-gap drivers add it automatically. Python:
  `/d/anaconda3/python.exe`.
- Uncommitted: `framework_anatomy.pdf`, `soe_fx_presentation.pdf` (rebuild artefacts only), run logs/mats in
  `results/flex_gap/upstream/` (untracked, not needed).

# REFERENCE

## Code map (current pipeline, flex gap)
- Master model: `open_economy_network_chile_managed.mod` (one rule nests float phi_s=0 / managed / peg variants).
- Point functions (one call = one fresh MATLAB process; bash drivers loop over points and append to a CSV):
  - `code/flexgap_struct_point.m` — workhorse for Section 7: mode 'flex' (twin with all reset probs 0.999, saves y_gap
    IRFs) then 'grid' (joint grid phi_pi x phi_y x phi_s, welfare on the flex gap). Options: network dial, shock set,
    risk-premium scale/persistence, stickiness, import-share pattern (`of_mode`: base/uniform/zero/big*/tilt<theta>), Psi.
    Drivers: `code/drive_flexgap_struct.sh` (ablations, data sizes), `code/drive_flexgap_upstream.sh` (upstreamness),
    `code/drive_flexgap_gridx.sh` (phi_pi up to 1000). Analysis: `code/analysis_flexgap_{struct,upstream}.py`.
  - `code/flexgap_rule_point.m` + `code/drive_flexgap_rule.sh` + `code/analysis_flexgap_rule.py` (network dial x shocks).
  - `code/flex_gap_point.m` + `code/drive_flex_gap.sh` (regimes at the baseline rule on the flex gap).
- Analytics: `code/check_open_pc.py` (Prop 1-2 identities), `code/upstream_anatomy.py`, `code/network_anatomy.py`.
- Figures: `figs/make_*.py` (re-run, then recompile). Key: `make_flexgap_value_fig.py` (arg `d` for the draft/slides
  version), `make_upstream_fig.py`, `make_rp_mechanism_fig.py`.
- Older (closed-gap) pipelines: `code/opt_rule_point*.m`, `code/run_full_*.m`, `data_calibration/` (IO builds,
  `generate_mod.py`, full-resolution builds). Results in `results/*.csv`.
- Trick used everywhere: ONE `dynare` parse per scenario, then many `stoch_simul` calls after changing
  `M_.params` / `M_.Sigma_e` (valid only for parameters that do not enter the steady state). ~1 min per scenario.

## Where things live
- `docs_notes/history_log.md` — full dated history of the project (old summaries and session updates, moved here from
  this file; the earlier entries use the old closed-economy gap).
- `docs_notes/decisions.md` — design decisions, sweep-crash lessons. **Check before restructuring slides or sweeps.**
- `docs_notes/results_summary.md` — detailed numbers incl. the robustness campaign (mostly closed gap).
- `docs_notes/model_equations.md`, `docs_notes/calibration.md`, `docs_notes/literature_notes.md`,
  `docs_notes/paper_context.md`, `docs_notes/slides_outline.md` (for `soe_fx_presentation`).
- GitHub: https://github.com/Sugarkhuu/rubbo_2024

## Preferences and conventions (user's standing instructions)
- **Framing:** the paper is "Exchange Rates and Production Networks", an independent chapter that BUILDS ON Rubbo (2024);
  never "an extension of Rubbo", never "Rubbo's index/gap" — say "the closed-economy divine-coincidence index",
  "the closed-economy (productivity-based) gap". No naive/self-referential tone ("honestly", "I confront directly",
  "350 solves", "uncomfortable").
- Drafts for supervisors must be self-contained and explicit (no separate cover note).
- Don't ask before taking actions; commit locally, don't push unless asked.
- For math: write a `.tex` file and compile rather than raw LaTeX in chat.

## Tooling and gotchas
- LaTeX: MiKTeX; always `pdflatex -halt-on-error -interaction=nonstopmode` (it can hang otherwise). `pdftoppm` is
  available for rendering slide pages to PNG to check overflow (beamer overflow does not show as overfull hbox).
- Write `.tex` with the Write/Edit tools, not Bash heredocs/`sed` (they collapse `\\` and eat `$N`); use raw strings in
  Python edit scripts; check for CRLF before string matching.
- Python: `"/c/Users/sugarkhuu/anaconda3/python.exe"` (python/python3/py on PATH are broken Store stubs);
  has numpy/pandas/matplotlib, not PyMuPDF.
- MATLAB R2018a `C:\Program Files\MATLAB\R2018a\bin\matlab.exe`, Dynare 6.3 at `C:\dynare\6.3\matlab`. Invocation:
  `"/c/Program Files/MATLAB/R2018a/bin/matlab.exe" -wait -nosplash -logfile <log> -r "try; addpath('C:\dynare\6.3\matlab'); addpath('code'); <call>; catch e; disp(getReport(e)); end; exit"`.
- **Sweeps (load-bearing):** one grid point per fresh MATLAB process, called from a bash driver, appending one CSV row;
  never loop many `dynare` calls in one session; strip `graph_format=pdf` -> `nograph` in generated `.mod` text;
  runs must be SEQUENTIAL (parallel Dynare runs in one folder crash/hang); never edit a master `.mod` while a sweep that
  reads it is running. Launch long drivers with the Bash tool's `run_in_background: true`, without `&`/`nohup`.
- MATLAB processes from the VS Code MATLAB language server may be running; they are harmless.
