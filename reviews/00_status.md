---
title: "Exchange Rates and Production Networks: three internal reviews"
subtitle: "Referee report, numbers and consistency check, language and presentation review (December 2026)"
date: "7 December 2026 (status updated after the second revision round)"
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
| 3 | "Optimized rule" is a corner of the $\phi_\pi$ grid | Partly | Corner stated wherever the optimized rule appears; moderate and strong rules presented as the relevant benchmarks. A penalty on policy-rate variance was added (Sec. 7.1): it does NOT make $\phi_\pi$ interior, because the strongest inflation response also gives the least volatile rate (s.d. 3.0 vs 3.7 pp); with the penalty the FX term is worth 0.1% (weight 2) or nothing (weight 10). Another discipline (lower bound, estimated rule) remains open. |
| 4 | "Only inefficient moves are costly" overstates Prop. 3 | Done | Reworded to "only inefficient moves create a trade-off between stabilizing the index and the output gap". |
| 5 | Prop. 3 relies on $C=Y$ | Partly | "Under the maintained approximation" added where the result is stated. Numerical verification of the flex-gap Phillips curve: open. |
| 6 | Welfare function is an approximation; second-order check does not test it | Partly | Approximation stated; "probably raise" replaced by "could change in either direction". Utility-based second-order welfare: open. |
| 7 | Export allocation drives a third of the peg result | Partly | Sector-specific exports re-solved for the best rule (new Sec. 7.3, Table 8): best $\phi_s$ 0.25, value 16.5% at the moderate rule (12.4% baseline), 2.2% optimized. Peg/Float 2.3 reported next to the headline. Not made the baseline. |
| 8 | Results depend on 1% shocks | Done | Data-based shock sizes in the main text (Table 8): moderate-rule value 10.7--14.5%, best $\phi_s$ 0.15--0.25, still rising with density; strong/optimized rules gain little (0.1--3.7%). Peg/Float range 1.4--11 in intro and conclusion. |
| 9 | Pass-through 3× the data | Done | Pass-through exercise (Table 8): imported shares scaled by 1/2 and 1/4 (impact pass-through 0.14 and 0.09 vs 0.23; data 0.065). Moderate-rule value 12.4 → 7.6 → 4.7%, strong 9.4 → 1.7%. Stated in abstract, intro, conclusion: baseline values are upper bounds. Prices sticky in pesos (LCP) not modelled. |
| 10 | Two $m$ series mixed in Sec. 8 | Done | 50-industry and three-sector $m$ labelled everywhere. |
| 11 | $\phi_s$ mapping overclaimed; 2022 is a price spike | Done | Endpoint 2019 (0.13 → 0.21), Cobb--Douglas/current-price caveat, "indicative only"; "two thirds of economies" deleted. |
| 12 | Development results worded as null results | Done | "No robust association with income"; openness coefficient described as partly mechanical. |
| 13 | Inconsistent numbers between sections | Done | "About 0.2 (0.15--0.25)"; grid notes; cross-sector shares harmonized; IRF legends regenerated on the full loss (text and slides updated). |
| 14 | Stale statement on which gap is used | Done | Rewritten: all numbers on the flexible-price gap except the second-order check. |
| 15 | Domar weights exclude exports | Done | Export-inclusive welfare weights (Table 8): value 15.6% at the moderate rule, 1.3% optimized, 6.5 → 23.4% across density. |
| 16 | Korea's density overstated | Done | "By the output multiplier", cross-sector caveat added. |
| 17 | Rule targets an unobservable index; CPI rule | Done | CPI-inflation rule (Table 8): moderate-rule value 7.9% (3.0 → 14.5% across density), strong CPI rule gains nothing; optimized CPI rule loses 6× the index rule. |
| 18 | Moderate/baseline rules respond to the wrong gap | Done | Moderate rule without gap response (5,0) in Table 8: value 37% (larger), so the gap response does not create the value of leaning. |
| 19 | Prop. 2(b) gives only the cost-push part | Partly | "Full rank whenever $\omega_c(1-m)\neq1$" fixed; full index equation: open. |
| 20 | Headline mechanism (inherited exposure) not what drives results | Done | Intro example now says the network matters mainly through the import content of consumption and the weight of sticky sectors, not the small inherited impact exposure. |
| 21 | Notation and calibration details | Partly | Discount factor $\rho$; the fourteen variants listed. Density dial remains $\rho$ in the paper (author's convention); Calvo source: open. |
| 22 | Wording derivative of Rubbo | Done | All five places reworded. |
| 23 | Literature review long; Silva twice | Partly | Silva paragraphs merged; Remark 1 / QWXZ section not shortened. |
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
| M3 | Partly | Slides keep their own proposition numbering (consistent within the deck). |

## Review 3: language and presentation

| Items | Status | Note |
|------|----|------------------|
| 1--17 (paper, must) | Done | Typos, quotes, stale text, notation for $m$, Korea wording, layout (tables resized, equations split, headings shortened). |
| 18--33 (paper, nice) | Mostly done | Numerals, 6.7×, cross-sector bases, shock list, Sec. 8 wording, "Equation count" paragraph, pmatrix, "out-of-sample", "one thirtieth", Silva merged, shock label $P^*_t$, appendix headings in title case. Remaining: abstract length, Remark 1, Prop. 4 environment, managed-regime naming. |
| 34--36, 38, 39 (slides, must) | Done | Theory slide overflow fixed; IRF legend note; "0.15--0.25 on a finer grid"; stale backup numbers; two-part labels. |
| 37 (figure fonts on slides) | Partly | IRF figures re-exported with larger fonts; density figures unchanged. |
| 40 (slides, nice) | Partly | "Import content of consumption", "up to 11×" done; titles and frame-22 trimming not done. |

\newpage
