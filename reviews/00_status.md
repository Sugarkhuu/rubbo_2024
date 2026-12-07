---
title: "Exchange Rates and Production Networks: three internal reviews"
subtitle: "Referee report, numbers and consistency check, language and presentation review (December 2026)"
date: "7 December 2026 (status updated after the third revision round)"
header-includes:
  - \providecommand{\bm}[1]{\boldsymbol{#1}}
---

# How to read this document

Three independent reviews were written on the version of the paper (`dissertation.tex`), the working draft and the
slides of 7 December 2026:

1. **Referee report:** content, identification of the mechanism, robustness, framing.
2. **Numbers and consistency:** every number in the paper, working draft and slides checked against the result files.
3. **Language and presentation:** wording, notation, layout, slides.

The reports are reproduced unchanged in Parts 1--3. Line numbers in them refer to the `.tex` files *before* the
revision and no longer match the current files. The table below records what was done with each comment.
**Done** = addressed in the paper, working draft and slides; **Partly** = caveat or wording added, the full
exercise is not done; **Open** = not addressed yet.

# Status of the comments

## Review 1: referee report

| # | Comment | Status | What was done |
|--|------------|-----|--------------------------|
| 1 | Density effect attributed to $m$; theory says that channel is small | Done | New experiment holding $m$ fixed (Sec. 8.4, "Density matters beyond $m$"): density still raises the value of leaning (moderate rule 6.8 → 16.2%), $m$ explains about a third. Abstract, intro, Sec. 8, conclusion reworded ("best single guide", not "only channel"). |
| 2 | Rule leans on the *level* of the exchange rate | Done | Depreciation rule $\phi_s\Delta\log S_t$ solved at density 0/1/2 (Sec. 7, "Level or depreciation"): value 16.5/2.8/2.7/0.3% (baseline/moderate/strong/optimized) vs 48.7/12.4/9.4/1.1% with the level; still rises with density. Stated in abstract, intro, conclusion, slides. |
| 3 | "Optimized rule" is a corner of the $\phi_\pi$ grid | Done | Corner stated wherever the optimized rule appears; moderate and strong rules presented as the relevant benchmarks. A penalty on policy-rate variance does NOT make $\phi_\pi$ interior (the strongest inflation response also gives the least volatile rate, s.d. 3.0 vs 3.7 pp); with it the FX term is worth 0.1% (weight 2) or nothing (weight 10). What does discipline $\phi_\pi$ is an observable target: the optimized CPI-inflation rule is interior, $(\phi_\pi,\phi_y,\phi_s)=(10,2,0.2)$, FX value 2.6% (Sec. 7.1, Sec. 7.3). |
| 4 | "Only inefficient moves are costly" overstates Prop. 3 | Done | Reworded to "only inefficient moves create a trade-off between stabilizing the index and the output gap". |
| 5 | Prop. 3 relies on $C=Y$ | Done | Numerical check of Prop. 3 on the nonlinear model (`code/check_pc_flex.m/.py`, all seven shocks, float and peg): the Calvo step and price block + labor supply hold exactly ($K(\pi^{DC}-\rho\pi^{DC}{}')=(1-m)(\gamma\tilde c+\varphi\tilde l)+\tilde m\,\tilde q$, <0.2% unexplained); the approximation is $C=Y=L$: the Domar-weighted output gap moves ~4x as much as consumption and hours. Reported after the proof (Sec. 4); the $q$-term statement is unaffected. |
| 6 | Welfare function is an approximation; second-order check does not test it | Done | Utility-based second-order welfare in the nonlinear model (price dispersion, production subsidy; `code/welfare_point.m`, `drive_welfare.sh`, `analysis_welfare2.py`), new Sec. 7.4 and Table `tab:utility`, backup slide. Leaning confirmed (best $\phi_s$ 0.2--0.5; gains at baseline/moderate rules as large or larger and rising with density; small at strong rules). The peg's margin shrinks: peg/float 1.4 (vs 3.5) at Chile's density, 0.86 at twice the density; the peg still loses 2.5--4.2x to a float that leans. Abstract, intro, conclusion and slides revised ("don't peg; float and lean"). |
| 7 | Export allocation drives a third of the peg result | Partly | Sector-specific exports re-solved for the best rule (new Sec. 7.3, Table 8): best $\phi_s$ 0.25, value 16.5% at the moderate rule (12.4% baseline), 2.2% optimized. Peg/Float 2.3 reported next to the headline. Not made the baseline. |
| 8 | Results depend on 1% shocks | Done | Data-based shock sizes in the main text (Table 8): moderate-rule value 10.7--14.5%, best $\phi_s$ 0.15--0.25, still rising with density; strong/optimized rules gain little (0.1--3.7%). Peg/Float range 1.4--11 in intro and conclusion. |
| 9 | Pass-through 3× the data | Done | Pass-through exercise (Table 8): imported shares scaled by 1/2 and 1/4 (impact pass-through 0.14, 0.09), and NEW import prices sticky in pesos (Calvo importers, reset prob. 0.5 / 0.25; pass-through 0.08 / 0.03 vs 0.065 in the data): moderate-rule value 7.0% / 3.6%, still rising with density (1.3 -> 13.5%). Abstract, intro, conclusion: 5--7% with data-like pass-through, baseline values are upper bounds. |
| 10 | Two $m$ series mixed in Sec. 8 | Done | 50-industry and three-sector $m$ labelled everywhere. |
| 11 | $\phi_s$ mapping overclaimed; 2022 is a price spike | Done | Endpoint 2019 (0.13 → 0.21), Cobb--Douglas/current-price caveat, "indicative only"; "two thirds of economies" deleted. |
| 12 | Development results worded as null results | Done | "No robust association with income"; openness coefficient described as partly mechanical. |
| 13 | Inconsistent numbers between sections | Done | "About 0.2 (0.15--0.25)"; grid notes; cross-sector shares harmonized; IRF legends regenerated on the full loss (text and slides updated). |
| 14 | Stale statement on which gap is used | Done | Rewritten: all numbers on the flexible-price gap except the second-order check. |
| 15 | Domar weights exclude exports | Done | Export-inclusive welfare weights (Table 8): value 15.6% at the moderate rule, 1.3% optimized, 6.5 → 23.4% across density. |
| 16 | Korea's density overstated | Done | "By the output multiplier", cross-sector caveat added. |
| 17 | Rule targets an unobservable index; CPI rule | Done | CPI-inflation rule (Table 8): moderate-rule value 7.9% (3.0 → 14.5% across density), strong CPI rule gains nothing; optimized CPI rule loses 6× the index rule. |
| 18 | Moderate/baseline rules respond to the wrong gap | Done | Moderate rule without gap response (5,0) in Table 8: value 37% (larger), so the gap response does not create the value of leaning. |
| 19 | Prop. 2(b) gives only the cost-push part | Done | Full index Phillips curve added to Prop. 2(b) (eq. `dc_full`) with the identity $\phi^\top(I-\mathcal V)=\phi^\top-\tilde m\beta^{H\top}$; the working draft states the forward-looking term. |
| 20 | Headline mechanism (inherited exposure) not what drives results | Done | Intro example now says the network matters mainly through the import content of consumption and the weight of sticky sectors, not the small inherited impact exposure. |
| 21 | Notation and calibration details | Done | Discount factor $\rho$; the fourteen variants listed; Calvo source justified (euro-area/US estimates used because available by sector; Chilean micro data, Medina, Rappoport and Soto 2007, named as the check; stickiness grids reported). Density dial remains $\rho$ in the paper (author's convention; $d$ in draft and slides). |
| 22 | Wording derivative of Rubbo | Done | All five places reworded. |
| 23 | Literature review long; Silva twice | Done | Silva paragraphs merged; QWXZ section and Remark 1 cut to about half. |
| 24 | Typo; shock list | Done | |

## Review 2: numbers and consistency

| # | Status | Note |
|------|----|------------------|
| E1, E2 | Done | Working draft Sec. 8 replaced with the paper's (slide-grid convention). |
| E3 | Done | Grid notes added; "about 0.2". |
| E4 | Done | Working-draft appendix table updated to the current calibration, text corrected. |
| E5 | Done | 2.7/5.7/5.6% of the two-part loss. |
| E6 | Done | Two-part slides labelled; 5 → 18% with the full loss. |
| E7 | Done | $m$ measures labelled. |
| E8--E13 | Done | |
| S1--S5 | Done | |
| M1, M2, M4 | Done | M2: footnote on 29.50 vs 29.41 (separate solves). |
| M3 | Done | Backup slide retitled "breakdown of the divine coincidence (closed-economy gap)"; proposition numbers dropped from backup cross-references. |

## Review 3: language and presentation

| Items | Status | Note |
|------|----|------------------|
| 1--17 (paper, must) | Done | Typos, quotes, stale text, notation for $m$, Korea wording, layout (tables resized, equations split, headings shortened). |
| 18--33 (paper, nice) | Done | Numerals, 6.7×, cross-sector bases, shock list, Sec. 8 wording, "Equation count" paragraph, pmatrix, "out-of-sample", "one thirtieth", Silva merged, shock label $P^*_t$, appendix headings in title case; abstract cut from ~470 to ~320 words; Remark 1 and the QWXZ section halved; Prop. 4 titled as an approximation; "Managed float" in Tables 1 and 4, "exchange-rate term" in running text; code path removed from the main text. |
| 34--36, 38, 39 (slides, must) | Done | Theory slide overflow fixed; IRF legend note; "0.15--0.25 on a finer grid"; stale backup numbers; two-part labels. |
| 37 (figure fonts on slides) | Done | IRF and density figures re-exported with larger fonts (×1.4); in-figure footnotes dropped (captions carry them). |
| 40 (slides, nice) | Mostly done | "Import content of consumption", "up to 11×"; titles "Lean a little: best $\phi_s\approx0.2$; the gain shrinks with $\phi_\pi$" and "float, lean or peg"; "foreign currency (producer-currency pricing)". The frame-18 bullet stays where it is. |

\newpage
