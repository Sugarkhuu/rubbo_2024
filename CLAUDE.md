# Project: Exchange Rates and Production Networks (dissertation chapter)

Multi-sector New Keynesian small open economy with a domestic production network, imported inputs and heterogeneous
Calvo stickiness, calibrated to Chile (3 sectors: Resource, Manufacturing, Services). Question: how does the production
structure shape the cost of exchange-rate movements and the value of leaning against them in monetary policy?
Builds on Rubbo (2024, closed economy). Supervisors: Christian, Benny, Adam (feedback in `speech_feedback_20260722.txt`).
Bonn internal seminar: **2026-12-02**.

# HANDOVER STATUS (2026-11-27) — read this first

## Deliverables (sources in repo root; `deliverables/` holds COPIES)
After editing any source run `bash update_deliverables.sh` (recompiles all five .tex files and recopies).

| Source | Copy in `deliverables/` | State |
|---|---|---|
| `dissertation.tex` | `1_paper.pdf` (114 pp.) | Full, polished version incl. appendices A-D. Most complete reference: read it first. |
| `working_draft.tex` | `ExchangeRates_ProductionNetworks_draft.pdf` (34 pp.) | Short version for supervisors (file name chosen by the user). No limitations/next-steps/questions sections, no orange boxes (on purpose: the user discusses those in person, see `supervisor_talking_points.md`). |
| `draft_slides.tex` | `ExchangeRates_ProductionNetworks_slides.pdf` (26 main + 8 backup; 4:3, single column, 10pt) | **The deck for Dec 2 (user's choice, 2026-11-27).** Restructured 2026-11-27 (intro, model, theory, Results I regimes + peg's margin, Results II value of FX term ending with "wrong output gap" and regime implication, conclusion+policy); side material in backup. Slide list: `deliverables/presentation_structure.txt` (user will add their own structure there). Peg-margin slide and backup B3 are closed-gap (labelled). |
| `soe_fx_presentation.tex` | `2_presentation_Dec2.pdf` | Older seminar deck (24 main + 17 backup). Does NOT contain the upstreamness exercise or the latest wording. `speech_notes.md` (-> `3_speech_notes.md`) is synced with THIS deck, not with `draft_slides`. |
| `supervisor_talking_points.md` | `3b_supervisor_talking_points.md` | Points removed from the working draft, for in-person discussion. |
| `framework_anatomy.tex` | `4_framework_anatomy.pdf` | Crib sheet "what each model piece does"; not updated for the latest results. |

**Keep the numbers in `dissertation.tex`, `working_draft.tex` and `draft_slides.tex` in sync** when results change.
Note the network-density dial is called `\rho` in the dissertation and `d` in the working draft / new slides.

## Current results (all on the open-economy FLEXIBLE-PRICE output gap unless stated)
Theory:
1. **Open-economy sectoral Phillips curve** (Prop. 1): pi = rho(I-V)E pi' + B(g+f) y~ - V p_{-1} - V^A logA + Gamma s,
   s = e + p* (peso import price, level), Gamma = V 1 = M^-1 Delta (OF + (1-wc) alpha), M = I - Delta OH - wc Delta alpha beta'.
   Imported inputs make s a cost-push in every sector; the network passes it on (Services: 41% of its import exposure
   is inherited). Gamma = (0.13, 0.032, 0.004). Verified numerically in `code/check_open_pc.py`.
2. **Divine coincidence breaks** (Prop. 2) whenever lambda'OF > 0. The index phi' = lambda'Delta^-1 M leaves
   m~ (s - beta'p_{-1}) - m lambda'logA; m = lambda'OF = 0.130/0.158/0.179 and m~ = 0.217/0.242/0.261 at density 0/1/1.5.
3. **Flex-gap version** (Prop. 3): pi^DC = rho E pi^DC' + kx x + kq (q - q^flex), kq = m~/K. Only INEFFICIENT
   exchange-rate moves (q != q^flex; in the model mainly risk-premium shocks) are costly; don't lean against efficient ones.
4. **Welfare**: output-gap term + sum zeta_i pi_i^2 + cross-sector term. It is an APPROXIMATION (misses real-exchange-rate
   and trade-imbalance terms of a full open-economy loss).

Quantitative (3-sector Chile, 1% shocks, x1e-4):
5. **Regimes at the baseline rule** (phi_pi=1.5, phi_y=0.5; managed phi_s=0.3): Float 29.86, Managed 14.46, Peg 110.30.
   ~71% of the peg's loss is the risk-premium shock. Peg ~50x an optimized rule (still ~15x with the risk premium off).
   Peg's margin depends on risk-premium volatility (regime-dependent premium a la Itskhoki-Mukhin: Peg/Float 4.0/1.7/1.2).
6. **Value of an FX term in the rule** (best managed vs best plain rule):
   - optimized rule (near strict DC-index targeting): 1.2/1.6/2.6/4.4% for density 0/.5/1/1.5 at phi_pi<=50; below 1% at
     phi_pi=1000; ZERO against real shocks only.
   - moderate rule (phi_pi=5, phi_y=1): 8 -> 22% rising with density; by phi_pi (phi_y=0): 34/20/8/2.5% at 5/10/20/50.
   - at data-based shock sizes: optimized <= ~1%; moderate 7-25%.
7. **Ablations** (opt / phi_pi=5): ref 2.6/16.9; no network 1.2/7.9; denser 4.4/21.5; uniform stickiness 0.8/16.7;
   no imported inputs 0.4/1.9. Imported inputs are necessary; the network and stickiness scale the value.
8. **Upstreamness** (NEW 2026-11-27): total import intensity fixed (m=0.158), share theta of imported inputs upstream
   (Resource+Manufacturing) vs downstream (Services); data theta=0.51. Optimized-rule value 0.6/1.4/2.6/3.3/3.8% for
   theta 0/.25/.51/.75/1 (uniform stickiness 0.3 -> 2.1%); phi_pi=20: 4.9 -> 11.6%; moderate rule flat 15-17%;
   optimized loss 2.29/2.17/2.22/2.45/2.91. Interpretation (NOT yet verified with IRFs): upstream imports reach the
   sticky downstream sector late, through suppliers, which an inflation response alone offsets less well.
9. **Closed vs flex gap**: with the closed-economy (productivity-only) gap the network seems to justify leaning against
   REAL-shock FX moves (0.9 -> 14%); that is an artifact of the gap.
10. Model vs Chilean data: inflation volatility matched; FX/price co-movement (.63 vs .35), impact pass-through
   (.12 vs .065) and policy-rate volatility (2x) too high.

Still on the OLD closed-economy gap (labelled as such in the paper): Sec 8 robustness campaign, Korea/Czechia,
full native resolution (12/33/81 sectors), data-based regime comparison (Sec 9). The regime RANKING
(Managed < Float < Peg) survived all of them.

## Open decisions / immediate next steps
1. **Framing of the FX-term result (user to decide, raised 2026-11-25, NOT applied):** current text says the FX term
   "adds little" in a well-designed rule. Proposed reframing: "valuable unless the central bank responds very
   aggressively to the right inflation index; it substitutes for a weak or imperfect inflation response, and the network
   raises its value (8 -> 22%); only near strict targeting does it fall below 1%". Reason: the small values need
   phi_pi of 20-1000, perfect observation of the DC index, and a welfare loss without RER terms.
   If adopted: rewrite abstract/findings/conclusion in all three sources.
2. **Discipline phi_pi** (proposed, not started): optimize the rule with a penalty on policy-rate volatility, so the
   "moderate rule" is not arbitrary. Use the pattern of `code/flexgap_struct_point.m` (one MATLAB process per point).
3. Upstreamness: verify the timing mechanism with IRFs (Services' marginal cost / markup gap under theta=0 vs 1);
   optionally repeat at data-based shock sizes (`realset` 'half', rp 1.23, rho_rp 0.9 in the same driver).
4. Review the new slide 25 of `draft_slides`; decide which deck is used on Dec 2 and, if `soe_fx_presentation`,
   port the upstreamness slide and update `speech_notes.md`.
5. Redo Sec 8 robustness, cross-country, full resolution and Sec 9 with the flex gap (one flex twin each).
6. Derive the full open-economy second-order loss (RER / trade-imbalance terms).
7. Measure q - q^flex shock by shock (currently efficient/inefficient is inferred indirectly).

Longer list (unchanged from before): equilibrium risk premium + FX intervention as a second instrument
(Itskhoki-Mukhin); cross-border multi-sector calibration (OECD ICIO / WIOD); Bayesian estimation of the shock
processes, Psi and rho_RP; lower pass-through via peso-sticky import prices or distribution margins; optimal rule at full
resolution / Ramsey policy; rebuild Chile 3-sector runs on one archived IO table (see caveat below); HANK extension of
FX-regime preferences (a separate future project).

**Data provenance caveat:** the Chile 3-sector primitives hard-coded in `open_economy_network_chile*.mod` come from an
IO-table vintage whose raw file is not in the repo; the archived 2008 table gives a ranking identical and levels within
12% (`code/chile2008_point.m`, `results/chile2008_regimes.csv`).

## Repo state at handover
- Last commit: 3db38516 (upstreamness exercise). Nothing pushed to GitHub (user commits locally; push only if asked).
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
