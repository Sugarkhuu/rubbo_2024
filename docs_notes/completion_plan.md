# Plan for finishing the paper (2026-12-08 to about 2027-01-09)

Goal: a final version of `dissertation.tex`, with the working draft, slides and density note in sync, and a
replication package. Rule: **settle the model and the baseline first, re-run everything once, then write.** Each step
ends with a local commit and a status line in this file.

Status key: [ ] not started, [~] in progress, [x] done.

## Week 1 (Dec 8-14): settle the open decisions, then fix the welfare measure

- [ ] **0. Decisions (one short session).** These change the numbers, so they come before any re-run:
  - D1 Framing of the FX-term result: keep "don't peg; float and lean", or reframe as "leaning substitutes for a weak
    inflation response"? (open since 2026-11-25)
  - D2 Baseline welfare measure in the main text: quadratic Domar-gap loss (now), a quadratic loss on the
    consumption-and-hours gap, or the utility-based loss?
  - D3 Baseline export block: common export demand (now) or sector-specific exports (robustness row now)?
  - D4 Export price: drop PX and keep one export-demand shock, or model a commodity sector with a real terms-of-trade
    channel (revenue S*PX)?
  - D5 Baseline pricing: PCP (pass-through 3x the data) or peso-sticky imports (`lcp=0.5`) as the baseline?
  - D6 Appendices still on the two-part loss: convert to the full loss, or cut/condense them?
- [ ] **1. Welfare (code + theory).** Depending on D2: derive the quadratic loss with a consumption-and-hours gap
  (`.tex` derivation in `docs_notes/`), add it to `density_rule_point.m` / `welfare_point.m`, check that it lines up
  with the utility loss at d=0/1/2 (`results/welfare2/compare.csv`). Analytical open-economy loss (RER / trade-balance
  terms) only if it comes out in a few days; otherwise state it as a limitation.

## Week 2 (Dec 15-21): model changes and one full re-run

- [ ] **2. Export block (D3, D4).** Change the `.mod` files and the point functions; check IRFs against the old ones.
- [ ] **3. Pricing (D5).** If LCP becomes the baseline, re-match the risk-premium scale (`code/match_rp_scale.m`) and
  the moments in the validation appendix.
- [ ] **4. Full re-run** with one master script (`code/run_all.sh`, new): fine density grid, features, sensitivity,
  utility welfare, Korea/Czechia, ICIO implied phi_s, figures. Archive the old results as in `results/archive_bf010/`.
- [ ] **5. Numbers check.** A script that pulls every headline number from the CSVs and lists where it appears in
  the paper, draft, slides and note (catches stale numbers).

## Week 3 (Dec 22-28, lighter): appendices and length

- [ ] **6. Appendices (D6).** Recommended: cut the superseded two-part-loss material (App. D-F, H keep only what the
  main text cites), keep proofs, model, calibration, data. Target: main text ~55 pp., total under 100 pp.
- [ ] **7. Theory section pass.** Proofs consistent with the final loss; Prop 3 check paragraph; notation table.
- [ ] **8. Literature.** Update the review (QWXZ 2026 and anything new in 2026), check every reference, including
  Medina, Rappoport and Soto (2007).

## Week 4 (Dec 29 - Jan 9): writing and packaging

- [ ] **9. Text, section by section** (one session each): Results I, Results II, Density, then Introduction and
  abstract last, Conclusion. Read-through for claims that the final numbers no longer support.
- [ ] **10. Sync** the working draft, slides, density note and `reviews/00_status.md`.
- [ ] **11. Replication package:** README (software, run order, run times), `run_all.sh`, data provenance,
  `.gitignore` check for the ICIO files.
- [ ] **12. Final review round** (referee, numbers, language, as on 2026-12-07), fixes, final build with
  `bash update_deliverables.sh`, push to GitHub.

## Log
- 2026-12-08: plan written.
