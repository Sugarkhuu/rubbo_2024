# Project history log (moved verbatim from CLAUDE.md on 2026-11-27)

Chronological record. Older entries are SUPERSEDED where later ones say so: the 'Project summary' block
and the 2026-10-20 numbers use the OLD closed-economy (TFP-only) output gap; the flexible-price gap
(2026-11-19 onward) is the current welfare measure. CLAUDE.md has the current status.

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


## Update 2026-11-27 (later): imported consumption share calibrated from data; full flex-gap re-run
- Data source found: the Chile 3-sector primitives come from BCCh Cuadros 12x12 (2018 base, reference year 2023,
  basic prices); `data_calibration/cou_12x12.xlsx` on this machine is that file. Archived as
  `data_calibration/raw_chile_2023/` with `aggregate_chile_2023.pl`, which reproduces Omega^H, Omega^F, alpha, beta^H and
  export shares to 4 decimals.
- Same table: imported share of household consumption 33,346/149,102 = 0.2236 (incl. residents' direct purchases
  abroad; 0.207 excl.; 0.233 at purchasers' prices). BF_TOT 0.10 (assumed) -> 0.2236 in all Chile .mod files,
  calibrate_kapex_chile.m, check_open_pc.py, upstream_anatomy.py, cross_sector_welfare.py.
- Machine: Dynare 7.0 + MATLAB R2018a needs `code/compat_r2018a/sparse.m`; old baseline reproduced exactly (29.86/14.46/110.30).
- Re-run (`code/drive_rerun_bf.sh`, then struct matched + validation with re-matched RP 1.83/1.51/1.37 from
  `code/match_rp_scale.m`). Old CSVs in `results/archive_bf010/`. New helper scripts: `code/peg_margin_rp.py`,
  `code/tables_flex_gap.py`, `code/tables_flexgap_rule.py`.
- New numbers: Gamma (0.19,0.038,0.007); m~ 0.325/0.346/0.363. Regimes 29.41/14.83/100.31; RP share of peg 62%;
  RP off Peg/Float 1.4; peg 45x optimized (18x RP off). Optimized-rule FX value 0.3/0.6/1.1/2.2% (phi_pi<=50),
  0.1/0.2/0.3/0.7% (phi_pi=1000); moderate 5.7->17.4%; by phi_pi 36/22/10/3%. Ablations opt/pi5: ref 1.1/13.5, no network
  0.3/5.7, denser 2.2/17.4, uniform stickiness 1.0/13.7, no imported inputs 0.7/3.4. Upstreamness: optimized value flat
  ~1% (old 0.6->3.8 gone), phi_pi=20 6.8->13.0, optimized loss 2.29->2.70. Closed-gap artifact 0.7->12%. Peg margin now
  on the flex gap (exact from shock decomposition). Validation: pass-through 3x data (0.20 vs 0.065), Float inflation
  s.d. 1.36% vs 0.96%.
- Qualitative changes: heterogeneous stickiness no longer scales the FX value; imported inputs no longer strictly
  necessary in the optimized rule (imported consumption gives a wage channel); upstream position no longer matters for
  the optimized-rule value. Robust: peg worst, ranking, value zero against real shocks, rises with network, moderate-rule
  value large, closed-gap artifact.
- Sections still on closed gap + old share: Sec 8 (except RP vol / regime-dependent RP), Korea/Czechia, full resolution,
  Sec 9 regime comparison, cross-sector term, why-Services / sector preferences. Labelled in the paper.

## Update 2026-11-27 (evening): Sections 8-9, cross-country and full resolution on the flex gap + data share
New point functions `code/regime_point.m` / `code/nsector_regime_point.m` record losses shock by shock (both gaps),
so shock sizes and regime-dependent premia are exact ex-post rescalings; ~170 solves. Czechia's consumption-import share
from Eurostat (0.1525); Korea stays at 0.10 (raw table missing). Chile full resolution rebuilt from the 2023 table.
Sector-specific export constants recalibrated (`code/calibrate_kapex_net.m`: export composition + total, since the trade
balance pins total exports). Findings: ranking holds except at the ends of the rigidity grids (much more flexible
prices: peg <= float; extremely sticky Services: float < managed). Sector-specific exports cut the peg's loss by a third.
Cross-sector term 2.7/5.7/5.5%. Second-order check +2.0/+0.6/+0.7% (closed gap). Bugs found and fixed: model files
without any stoch_simul line are derived to order 2 by Dynare 7 (OOM at N=81, wrong at N=33); loss() dropped unmapped
sectoral shocks (pandas NaN sum); old cross-sector script passed beta^H instead of omega*beta^H (fixed in the flex version).
Paper, working draft and slides updated; CLAUDE.md result 11.
