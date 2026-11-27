# Project: Small Open Economy Extension of Rubbo (2024)

Extending Rubbo (2024) "Networks, Phillips Curves, and Monetary Policy" to a small open economy
with FX policy analysis. Presentation given **July 22, 2026**. Timeline since: post-presentation
revisions (Christian/Benny/Adam feedback) → robustness campaign (2026-07-30/31, ~350 Dynare solves)
→ full native-resolution calibration (Chile N=12, Korea N=33, Czechia N=81; 2026-07-31/08-02)
→ mechanism for the full-resolution margin (2026-09-30) → joint optimal-FX-rule exercise with and
without the network + framework anatomy (2026-10-01).

**Two paper versions (2026-11-20) + new deck `draft_slides.tex` (2026-11-25, 28 slides + 2 backup, built from the working draft):** `dissertation.tex` (full, polished, ~109 pp.) and `working_draft.tex` (32-pp. working
working draft for supervisors: compact model, propositions with sketches, key tables, questions
for supervisors). Keep the numbers in both in sync when results change.
**One-stop folder: `deliverables/`** (paper, Dec-2 deck, speech notes, cover note, framework anatomy) holds COPIES;
after editing any source, run `bash update_deliverables.sh` (recompiles + recopies).

**Main deliverable: `dissertation.tex` / `dissertation.pdf`** (82 pp. incl. appendices A-D: intro, literature review,
model, theory with proofs, calibration, results incl. full-resolution and optimal-rule sections,
robustness, discussion, appendix). A first complete draft, not referee-ready — see its §8.2
("Limitations and Directions for Future Work"). **Read `dissertation.tex` first** for a from-scratch
orientation; it is more complete and current than any individual `docs_notes/` file.
Other deliverables: `soe_fx_presentation.tex/pdf` (deck: 24 main slides + 17 backup, cut 2026-11-19 for the 45-min Bonn seminar on 2026-12-02; old 40-slide order in git commit 4a553d8a; run sheet + hard Q&A at the top of `speech_notes.md`), `cover_note.tex/pdf` (2-p. note to supervisors: thesis, non-claims, feedback→section map), `speech_notes.md` (script + Q&A),
`framework_anatomy.tex/pdf` (6 pp.: what each model piece does, ablations, claim-conditions table,
audience crib sheet).

## Project summary: what the model says (one screen)
**Theory.** Open-economy sectoral Phillips curve π = ρ(I−V)Eπ' + B(γ+φ)ỹ − Vχ + ΓΔe, with
Γ ∝ Ã·Ω^F (Ã = Δ(I−Ω^HΔ)^-1: direct + inherited imports). Rubbo's divine coincidence (a unique
index whose targeting closes the output gap) generically BREAKS once the exchange rate is a second
cost-push channel; it survives only in the knife-edge Ω^F ∝ α. Welfare = output-gap term +
Σ λ_i ε(1−δ̂_i)/δ̂_i Var(π_i) + cross-sector markup term.

**Quantitative results (all ranking claims below survive every robustness check run).**
1. *Regime ranking at the paper's baseline rule (φπ=1.5, φy=0.5, φs=0.3 managed), 3-sector Chile, ×10⁻⁴:*
   Float 25.47, Managed 10.17, Peg 102.05. Peg is driven ~75% by the risk-premium/UIP shock, not
   terms of trade. The Peg margin is very sensitive to σ_RP and Ψ (both literature defaults, not estimated).
2. *Full native resolution* (Chile 12 / Korea 33 / Czechia 81 sectors): same ranking. Peg's loss is
   UNCHANGED vs 3-sector (+6% / −0.4% / −2%); Float falls 37–67%, Managed 8–35% — so Peg/Float grows
   from ~3–4x to 7–10x because Float gets cheaper, NOT because Peg gets worse. Mechanism:
   the risk-premium shock is one aggregate shock (invariant to N); Float/Managed loss is 81–92%
   sectoral TFP, and N small independent sectoral shocks diversify (Σλ² falls to 28/11/14% of its
   3-sector value; Gabaix 2011). Rescaling TFP s.d. to match 3-sector aggregate variance sends Float/
   Managed up several-fold and moves Peg's output-gap term ≤7% (an upper bound). Caveat: the LEVEL of
   Float/Managed loss depends on the sectoral-shock-volatility normalization, which no IO table
   disciplines. Simulated (not analytic) moments are required at N≥33 (near-unit-root eigenvalue).
3. *Optimal rule with/without network* (3-sector Chile, joint grid over φπ,φy,φs; network dial ρ;
   risk-premium shock scale): optimum is φπ≈20–50, φy≈1 (near strict DC-index targeting); φs is a
   small correction. Baseline→optimized: Managed 10.17→6.26, Float 25.5→6.65. **Managed beats Float by
   only 3–6% once both are optimized; the headline "2.5x" was mostly the weak baseline float rule.**
   Peg stays 16–20x worse than an optimized rule (≈4x worse even with the risk-premium shock off).
   Value of the FX term (near-optimal slice φπ=20, φy=1): real shocks only 0.4/1.7/5.3/12.3% for
   ρ=0/.5/1/1.5 (φs* 0.1/0.3/0.5/1.0); baseline shocks 3.3–8.4%; doubled risk-premium shock ≈11% at
   every ρ (φs*≈0.2). I.e. the network matters for the FX response to REAL shocks, not to financial
   ones. Loss is flat in φs near the optimum (φs weakly identified; report the VALUE of the FX term).
4. *Ablations* (ρ=1, baseline shocks; FX-term value, base 5.9%): uniform stickiness 4.2%, no imported
   inputs 3.6%, flat economy (uniform δ, uniform OF, no network) 1.7%, Ψ 0.005/0.1 → 5.7/5.2%.
   Putting the import-heavy role on Services (stickiest) raises optimized loss ~12% (Christian's point).
5. *Robustness campaign* (earlier): ranking survives network density/topology, rigidity, ψ, σ_RP,
   regime-rule variants, second-order solution, Korea/Czechia. Network premium ≈ +213%/+169%/+92%
   (Float/Peg/Managed). With the risk-premium shock off, Peg ≈ a weak float.
6. *Honest read of the paper:* the robust contributions are (a) the DC-breakdown theory, (b) Peg's
   cost and its dependence on the financial (UIP) shock, (c) when an explicit FX term is worth adding
   (network × shock type). "Managed dominates Float" should NOT be a headline.

## Update 2026-10-19: chapter is now self-contained (dissertation.pdf, 76 pp.)
Done in this session: (a) stale "Managed dominates" claims fixed throughout (baseline-rule statement only; 3-6%
once both rules are optimized); (b) new §8 "Empirical Discipline and Validation" (risk-premium process from the
Chile-US spread and from matching FX volatility; GGDC sectoral productivity, copper and US import-price shocks;
regime ranking over 24 shock scenarios; validation vs Chile moments); (c) Remark in the theory section relating the
DC breakdown to Qiu-Wang-Xu-Zanetti's output-gap weights; (d) rewritten §9.2 Limitations; (e) NEW APPENDICES:
B = complete nonlinear equation system as solved, steady state, welfare formula, solution method; C = IO sources,
concordances, all primitives (Chile as-used / Chile 2008 / Korea / Czechia), parameter table, Calvo derivation,
full-resolution notes; D = data series (FRED ids), estimation formulas, GGDC table, replication guide;
(f) Model section aligned with the implemented system (NFA in consumption units, export-price shifter P^X);
(g) missing references added (Fleming, Mundell, Newey-West, Timmer et al.).
Key findings: ranking Managed<Float<Peg in all 24 scenarios, but Peg/Float is 2-14x at the volatility-matched risk
premium (1.1-2.9x at the 0.1% sovereign-spread value), Float/Managed LEVELS rise 2-8x with data-sized real shocks;
model matches inflation volatility but overstates FX/price co-movement (corr .63 vs .35, PT(0) .12 vs .065) and
policy-rate volatility (2x). Details: `docs_notes/results_summary.md` (last two sections).
**Data provenance caveat:** the Chile 3-sector primitives hard-coded in all `open_economy_network_chile*.mod` files
come from an earlier table vintage (text says 2018 CdeR at 2023 prices) whose raw file is NOT in the repo; the
archived 2008-vintage file regenerates different numbers (`chile_calibration_results.json`). Check done:
ranking identical, levels within 12% (`code/chile2008_point.m`, `results/chile2008_regimes.csv`). Ideally rebuild
all Chile 3-sector runs on one archived table.

## Update 2026-10-20: paper and deck reframed around structure-dependence of FX stabilization
Thesis now leading the abstract/intro/conclusion/deck: *how much FX stabilization is worth depends on the economy's
structure (imported inputs, network, stickiness, shock mix); the network is part of that structure.* Paper structure:
Sec 4.4 (NEW, theory: which structural objects enter the exchange-rate correction, xi = phi^DC'Gamma / phi^DC'B),
Sec 6 (regimes at a baseline rule), **Sec 7 (NEW core section: Economic Structure and the Value of FX Stabilization:
7.1 optimal rule & network, 7.2 ablations, 7.3 data-based shock sizes, 7.4 which structure is crucial (summary table),
7.5 implication for the regime ranking)**, Sec 8 robustness, Sec 9 empirical discipline, Sec 10 discussion, Sec 11 conclusion.
New runs (`code/opt_rule_point_data.m`, `code/drive_opt_rule_data.sh` [SEQUENTIAL; parallel Dynare runs in one folder
crash and one hung], `code/analysis_opt_rule_data.py`, `results/opt_rule_data*.csv`): value of the FX term at data-based
shock sizes (40 scenarios) + ablations. Findings: value of FX term (phi_pi=20, phi_y=1) still rises with network density in
every shock set (real shocks: 0.4->12.3 baseline, 0.4->10.7 'full', 0.1->3.8 'half'; matched RP: 1.5->4.0 half, 0.8->8.1
full, flat 6.7-7.7 baseline); level modest (1-4% benchmark data case at Chile density); network raises loss of near-optimal
rule 62/77/77%; at phi_pi=5 the value is 11-15% (no network), 22-28% (Chile), 27-35% (rho=1.5); ablations at data-based sizes
(base 2.5%): uniform stickiness 1.4, no imports 1.2, flat 1.4, flat no network 0.7. Honest scale: the FX term is a correction;
the first-order choice is the regime (peg 16-20x worse). Deck: 40 pp., new slides 'Does Structure-Dependence Survive
Data-Based Shocks?' and 'Which Structure Is Crucial?'; speech notes updated.

## Update 2026-11-19: literature check + flexible-price output gap (CHANGES THE CORE RESULT)
Literature (docs_notes/literature_notes.md, last section): Itskhoki-Mukhin (Optimal Exchange Rate Policy, NBER 31933
rev. 2026; Mussa Puzzle Redux, ECMA 2025), QWXZ now JME 159 (2026) 103918, Errico 2025 (Chile pass-through, distribution
costs), Kalemli-Ozcan et al. 2025, Drechsel-McLeay-Tenreyro-Turri 2026 (BoE 1186), DCP papers; all added to the paper.
**Flexible-price gap check** (`code/flex_gap_point.m`, `code/drive_flex_gap.sh`, `code/analysis_flex_gap.py`;
`code/flexgap_rule_point.m`, `code/drive_flexgap_rule.sh`, `code/analysis_flexgap_rule.py`;
`results/flex_gap*.csv`, `results/flexgap_rule_*.csv`): the model's y_gap is Rubbo's TFP-only gap; the welfare-relevant
open-economy gap is y - y_flex (twin with all Calvo reset probs 0.999; flex allocation regime-invariant, checked).
- Baseline rule (x1e-4): Float 29.86, Managed 14.46, Peg 110.30 (was 25.47/10.17/102.05); ranking unchanged;
  risk-premium gap contribution ~unchanged (inefficient), foreign-demand/export-price contributions vanish (efficient),
  TFP gap was understated.
- Optimal rule: value of FX term vs REAL shocks = 0 at every rho (old 0.4->12.3% was an artifact of the gap);
  vs baseline shocks (financial) best managed beats best plain by 1.2/1.6/2.6/4.4% for rho 0/.5/1/1.5;
  at phi_pi=5: 8->22% rising with rho. Optimum ~ strict DC-index targeting (phi_pi=50 grid edge, phi_y=0, phi_s 0-0.2),
  optimized loss ~2.2 => Peg ~50x an optimized rule (was 16-20x).
- Regime-dependent risk premium (Mussa): Peg/Float 4.0/1.7/1.2 if Peg's RP s.d. is 1/0.5/0.25 of Float's; Peg/Managed 10/4.4/3.0.
Paper: new Remark (efficient vs inefficient FX moves) after the DC proposition, Sec 6.3 (flex gap at baseline rule),
Sec 7.6 (optimal rule with flex gap), Sec 8.3 (regime-dependent RP), lit review paragraphs, abstract/intro/conclusion/
policy implications rewritten. **Thesis now: the network determines how costly INEFFICIENT (financially driven) FX
movements are; don't lean against efficient ones.** NOT yet redone with the flex gap: ablations (7.2), data-based sizes
(7.3), Korea/Czechia, full resolution. Deck: new slide 16 'Measuring the Gap Correctly'; cover note updated.
The "Project summary" bullets 3-4 above are under the OLD (TFP-based) gap.

## Update 2026-11-20: paper made self-contained; theory corrected; Section 7 on the flex gap
- **Cover note retired** (user: supervisors read the paper itself). Intro now has: question, numbered main findings,
  "Main results at a glance" table, "How to read the numbers" (units, shock sizes, which gap where), contribution,
  what the paper does not do. `deliverables/` no longer contains the cover note (framework anatomy is now 4_).
- **Theory corrected** (supervisor-review agents found the old proof's shortcut invalid): open PC is
  pi = rho(I-V)Epi' + B(g+f)ytilde - V chi + Gamma s_t, s_t = e_t + p*_t (import price in pesos, LEVEL),
  chi = (I-OH)^-1 logA + p_{t-1}, Gamma = M^-1 Delta (OF + (1-wc) alpha) = V*1 (openness breaks zero row sums),
  Gamma = A~z + B*(wc beta' A~ z). DC breakdown is UNIVERSAL once lambda'OF>0 (no knife-edge); the index
  phi'=lambda'Delta^-1 M (~closed DC weights) leaves m~(s - beta'p_{-1} - lambda'logA), m~ = 1 - wc lambda'alpha
  (total import intensity; m = lambda'OF rises 0.130/0.158/0.179 with network rho 0/1/1.5). Verified in
  `code/check_open_pc.py`. Maintained approximation: labor supply written with the closed-economy gap. Welfare
  prop stated with a generic gap g_t (= x_t flex gap) + explicit "approximation" status (missing RER/demand-imbalance
  terms, CDL 2010 / De Paoli 2009). Gamma values: (0.13, 0.032, 0.004).
- **Section 6 headline now flex gap** (29.86/14.46/110.30; RP share of peg 71%; flex shock decomposition table).
- **Section 7 fully on the flex gap** (`code/flexgap_struct_point.m`, `code/drive_flexgap_struct.sh`,
  `code/analysis_flexgap_struct.py`, `results/flexgap_struct_grid.csv`, `_summary.csv`; fig `figs/make_flexgap_value_fig.py`):
  two measures = value in optimized rule (best managed vs best plain) and value at phi_pi=5,phi_y=1.
  Ablations (rho=1, 1% shocks; opt / pi5): ref 2.6/16.9, no network 1.2/7.9, dense 4.4/21.5, uniform stickiness 0.8/16.7,
  no imported inputs 0.4/1.9, flat 0.5/16.7, flat no network 0.2/7.9, Psi .005 2.9, Psi .1 1.8; import role on Services 1.4/23.7.
  Data-based (half/full, matched RP, rho 0..1.5): optimized-rule value 0.4->1.1 (half), <0.1 (full); real-only 0;
  pi5 value 7-9% -> 22-25%. Network raises optimized loss ~25%. Value by phi_pi at phi_y=0: 34/20/8/2.5% (5/10/20/50).
  Closed-gap comparison (Sec 7.6): real-only optimized value 0.9->14% (artifact).
- **Extended grid** (`code/drive_flexgap_gridx.sh`, `results/flexgap_gridx.csv`; phi_pi up to 1000, phi_y=0): the
  optimized-rule value 1.2/1.6/2.6/4.4% (phi_pi<=50) is partly a grid-edge effect; at phi_pi=1000 it is 0.1/0.2/0.4/1.0%
  (real-only 0.1%); optimized loss 2.18 at Chile. Paper now states both ("below 1% with near-strict targeting").
- New Prop (open-economy DC, flex gap): pi^DC = rho E pi^DC' + kx x + kq (q - q^flex), kq = m~/K, q = s - beta'p
  (real import price). "Efficient" := q = q^flex. Second-round reviewers (theory, quant) both said "yes, good-quality draft".
- Robustness (Sec 8), cross-country, full-res, data-based regime comparison remain on the closed-economy gap, labeled.
- Pass-through fix: with one foreign currency PCP imports = dollar pricing; lower pass-through needs LCP-sticky import
  prices or distribution margins (not "DCP"). Deck slide 5 + speech notes updated accordingly.

## Update 2026-11-27: upstreamness exercise (flex gap)
`code/drive_flexgap_upstream.sh` (of_mode 'tilt<theta>' in `code/flexgap_struct_point.m`), `code/upstream_anatomy.py`,
`code/analysis_flexgap_upstream.py`, `results/flexgap_upstream_{grid,summary}.csv`, `results/upstream_anatomy.csv`,
fig `figs/make_upstream_fig.py` -> `figs/upstream_value.pdf`. Total import intensity m=lambda'OF=0.158 fixed (so m~ and
phi'Gamma fixed); share theta on Resource+Manufacturing (upstream), 1-theta on Services; data theta=0.51.
Value of FX term, optimized rule: 0.6/1.4/2.6/3.3/3.8% (theta 0/.25/.51/.75/1); uniform stickiness 0.3->2.1%;
phi_pi=20,phi_y=0: 4.9->11.6; moderate (5,1): flat 15-17%; optimized loss 2.29/2.17/2.22/2.45/2.91; float at baseline
rule 27.9->32.6. Added to dissertation (Sec "Upstream or Downstream?", intro, summary table, conclusion), working
draft (new subsection after ablations) and draft_slides (new slide after "Which structural features matter?").

## TO DO (what is left, in priority order)
0. ~~Redo ablations (7.2) and data-based sizes (7.3) with the flex gap~~ DONE 2026-11-20. Remaining: redo Sec 8 robustness,
   cross-country, full-res and Sec 9 regime comparison with the flex gap (one flex twin each), so one welfare measure is used
   throughout; derive the full open-economy second-order loss (RER / demand-imbalance terms).
   Also: equilibrium risk premium + FX intervention as second instrument (Itskhoki-Mukhin) is now the top model extension.
1. ~~Reframe the headline~~ DONE 2026-10-20 (structure-dependence thesis; see update above). Remaining polish: the
   Robustness section (Sec 8) and Sec 6 still carry some older framing sentences; read them once for consistency.
   Possible extension to strengthen the thesis: repeat the value-of-the-FX-term exercise for Korea and Czechia and at
   full native resolution (needs simulated moments; pattern in `code/opt_rule_point_data.m`).
2. **Cross-border multi-sector calibration** (WIOD / OECD TiVA-ICIO, cf. Qiu et al. 2026): jointly discipline import
   shares, export destinations and foreign sectoral shocks. Not started (files are large; needs design choices).
3. **Structural estimation** of the shock processes (Bayesian, Chile quarterly data) instead of the moment matching in §8;
   also an estimated Psi and rho_RP; sectoral TFP volatility from a proper TFP source (labour productivity overstates it).
4. **Dominant-currency pricing extension** (Gopinath-Itskhoki 2022): the validation shows too little exchange-rate
   disconnect (corr .63 vs .35; impact pass-through .12 vs .065); DCP lowers Gamma and should be the first model change.
5. **Optimal rule at full native resolution and under the estimated shock set** (needs simulated moments and a
   one-parse-per-scenario driver; pattern in `code/opt_rule_point.m`); fully optimal (Ramsey) policy.
6. **Rebuild Chile 3-sector runs on the archived table** (see provenance caveat above) or locate the original file.
7. ~~Update the deck and speech notes~~ DONE 2026-10-20 (deck 40 pp.). The deck's older sweep slides are still on the
   sector-specific-export model variant (levels differ slightly from the paper's); optionally regenerate them.
8. **Polish before circulating:** one more read-through of Sections 6-7 for consistency with §8 (a few robustness
   tables still quote baseline 1% shock sizes), check the remaining overfull boxes in the log, and consider shortening.
9. Longer-term (not for this chapter): HANK / household heterogeneity in FX-regime preferences (see memory file).

## Key code added in the late phase
- Full resolution: `data_calibration/generate_mod.py`, `build_*_calibration.py` (`build_full()`),
  `code/run_full_regime_welfare.m`, `code/run_full_shock_decomposition.m`,
  `code/make_scaled_tfp_mods.py` + `code/drive_scaled_tfp.sh` (TFP-rescaling test),
  `results/full_calib_*.csv`.
- Optimal rule: `code/opt_rule_point.m` (+ `_hipi`, `_slice`, `_peg` copies; drivers
  `code/drive_opt_rule*.sh`), `code/analysis_opt_rule.py`, `code/network_anatomy.py`,
  `figs/make_opt_rule_fig.py`, `results/opt_rule_*.csv`. Trick: ONE `dynare` parse per scenario, then
  hundreds of `stoch_simul` reruns after changing `M_.params`/`M_.Sigma_e` (valid for params that
  don't enter the steady state) — fast (≈40 s/scenario incl. startup for 3-sector).
- Gotchas: Bash heredocs/`sed` here can collapse `\\`→`\` and eat `$N` in LaTeX — write `.tex`/slide
  text with the Write/Edit tools, not heredocs; use raw strings in Python edit scripts; check files for
  CRLF before string-matching. `pdflatex` can hang on an error without `-halt-on-error`.

## Where things live
Detailed project notes have been split out of this file into `docs_notes/` — read the relevant one
before starting work rather than relying on memory of past sessions:

- **[docs_notes/paper_context.md](docs_notes/paper_context.md)** — what this project is, core
  theoretical contribution, planned paper structure, publication-readiness assessment, key files,
  future extensions (not urgent).
- **[docs_notes/decisions.md](docs_notes/decisions.md)** — design/architecture decisions and the
  reasoning behind them (slide order, template choices, sweep-script crash lessons, bugs caught).
  **Check this before restructuring slides or sweep scripts.**
- **[docs_notes/literature_notes.md](docs_notes/literature_notes.md)** — citation list and the full
  literature-check writeups (Qiu/Wang/Xu/Zanetti 2026, Silva 2024).
- **[docs_notes/model_equations.md](docs_notes/model_equations.md)** — quick-reference summary of
  the Phillips curve, DC index, Domar/import-centrality formulas, welfare function. Full proofs
  remain in `rubbo_proofs_and_extension.tex`.
- **[docs_notes/calibration.md](docs_notes/calibration.md)** — data sources, key parameters,
  toolchain invocations, sweep inventory.
- **[docs_notes/results_summary.md](docs_notes/results_summary.md)** — headline welfare numbers,
  the post-presentation-revision findings, the three follow-up exercises, and the full robustness
  campaign (psi/rigidity × network density, alt topologies, regime-rule variants). This is the
  primary source `dissertation.tex`'s results/robustness sections were written from.
- **[docs_notes/slides_outline.md](docs_notes/slides_outline.md)** — deck structure/slide order and
  style constraints to respect when editing `soe_fx_presentation.tex`.
- `speech_feedback_20260722.txt` — raw feedback notes from Christian/Benny/Adam (source of the
  post-presentation revision work), plus a later follow-up reply from Christian appended to it.
- `speech_notes.md` — full talk script + anticipated Q&A, kept in sync with the deck.

## GitHub
https://github.com/Sugarkhuu/rubbo_2024

## Preferences
- **Title and framing (user instruction 2026-11-19):** the paper is "Exchange Rates and Production Networks", an
  independent dissertation chapter that BUILDS ON Rubbo (2024); never present it as "an extension of Rubbo" or call
  objects "Rubbo's index/gap". Use "the closed-economy divine-coincidence index", "the closed-economy (productivity-based)
  gap", and cite Rubbo (2024) as the closed-economy benchmark. Avoid naive/self-referential tone ("I confront directly",
  "honestly", "350 solves", "uncomfortable").
- Don't ask before taking actions, just do them.
- For math: write to a `.tex` file and compile rather than showing raw LaTeX in chat.
- VS Code has MiKTeX + LaTeX Workshop installed (Ctrl+Alt+B builds, Ctrl+Alt+V opens preview).
- Python is at `C:\Users\sugarkhuu\anaconda3` (not on PATH for Bash — `python`/`python3`/`py` all
  resolve to non-functional Windows Store stubs). Invoke directly, e.g.
  `"/c/Users/sugarkhuu/anaconda3/python.exe" script.py` from Bash. Has matplotlib/PIL available.
  Used for `figs/*.py` scripts that generate presentation figures — regenerate the `.pdf`/`.png` by
  re-running the script after editing it, then recompile the deck.
- MATLAB is at `C:\Program Files\MATLAB\R2018a\bin\matlab.exe`, Dynare at `C:\dynare\6.3\matlab`
  (`addpath` it, then `addpath('code')`, before calling any sweep function). Typical invocation from
  Bash: `"/c/Program Files/MATLAB/R2018a/bin/matlab.exe" -wait -nosplash -logfile <log> -r "try; addpath('C:\dynare\6.3\matlab'); addpath('code'); <call>; catch e; disp(getReport(e)); end; exit"`.
  One Dynare solve (Chile calibration, order=1) takes ~20-30s wall time including MATLAB startup.
- **Multi-point sweep pattern (load-bearing — see `docs_notes/decisions.md` for the crash history):**
  write sweep `.m` files as a function taking one grid point, called once per fresh MATLAB process
  from a bash driver script, each appending one row to a results CSV. Never loop many `dynare` calls
  inside one MATLAB session — regex-strip `graph_format=pdf`→`nograph` in any generated `.mod` text.
  Also: never edit a master `.mod` file while a background sweep sourced from it is still running.
- Launching a long MATLAB run via Bash: use `run_in_background: true` on the Bash call itself; do
  **not** additionally append `&`/`nohup` inside the command string — that double-backgrounds it and
  loses the ability to track real completion.
