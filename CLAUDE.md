# Project: Small Open Economy Extension of Rubbo (2024)

Extending Rubbo (2024) "Networks, Phillips Curves, and Monetary Policy" to a small open economy
with FX policy analysis. Presentation given **July 22, 2026**. Timeline since: post-presentation
revisions (Christian/Benny/Adam feedback) → robustness campaign (2026-07-30/31, ~350 Dynare solves)
→ full native-resolution calibration (Chile N=12, Korea N=33, Czechia N=81; 2026-07-31/08-02)
→ mechanism for the full-resolution margin (2026-09-30) → joint optimal-FX-rule exercise with and
without the network + framework anatomy (2026-10-01).

**Main deliverable: `dissertation.tex` / `dissertation.pdf`** (55 pp.: intro, literature review,
model, theory with proofs, calibration, results incl. full-resolution and optimal-rule sections,
robustness, discussion, appendix). A first complete draft, not referee-ready — see its §8.2
("Limitations and Directions for Future Work"). **Read `dissertation.tex` first** for a from-scratch
orientation; it is more complete and current than any individual `docs_notes/` file.
Other deliverables: `soe_fx_presentation.tex/pdf` (deck, 34 pp.), `speech_notes.md` (script + Q&A),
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

## Update 2026-10-19: empirical discipline done (dissertation §8, now 60 pp.)
Stale "Managed dominates" claims fixed throughout (baseline-rule statement only; 3-6% once optimized).
Shock process disciplined with FRED/GGDC data (`data_estimation/`, results in `docs_notes/results_summary.md`
last section): ranking Managed<Float<Peg survives all 24 scenarios, but Peg/Float is 2-14x (not "10x"),
Float/Managed levels rise 2-8x with data-sized real shocks; validation vs Chile: matches inflation
volatility, overstates exchange-rate/price co-movement (corr .63 vs .35, PT(0) .12 vs .065) and policy-rate
volatility (2x). QWXZ output-gap-weight engagement added as Remark in the theory section.

## Remaining work
Cross-border multi-sector calibration (WIOD/TiVA, cf. Qiu/Wang/Xu/Zanetti 2026); structural (Bayesian)
estimation of the shock processes instead of moment matching; optimal-rule exercise at full native
resolution under the estimated shock set (simulated moments, one-parse-per-scenario driver, pattern in
`code/opt_rule_point.m`); fully optimal (Ramsey) policy; dominant-currency pricing extension (the
validation points to it); update the deck and speech notes with the robustness/optimal-rule/empirical results.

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
