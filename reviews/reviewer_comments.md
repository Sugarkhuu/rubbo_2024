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

# Part 1: Referee report

Referee report: "Exchange Rates and Production Networks" (dissertation.tex, main text lines 65-1951). I read only the files and edited nothing. I checked Propositions 2 and 3 algebraically, and both are correct under the stated approximation. I cross-checked numbers against `results/density/icio_*`.

## MUST FIX before submission

**1. The effect of density is attributed to m, but the paper's own theory says that channel is small (Sec 8.4, l.1809-1818; intro l.143-150; Table 1 l.183).** In Prop. 3 the exchange-rate term relative to the output-gap term is κ_q/κ_x = m̃/[(1−m)(γ+φ)]. Moving the dial from ρ=0 to 1 raises this by only about 10% (0.325/(0.870·3) → 0.346/(0.842·3)), yet the value of leaning goes from 4.9% to 12.4%. The dial also changes Domar weights, K, the welfare weights and the loss level, so the rank correlation of 0.97 across variants does not show that m is sufficient. The m-ordering is also weakest at the optimized rule (l.1844-1848), which is the only rule where Prop. 3 applies directly.

- Fix: report κ_q, κ_x and var(q−q^flex) for each variant.
- Add a test that holds m fixed while changing density: rescale Ω^F so λ'Ω^F stays at 0.158 for ρ ∈ {0, 2} and for the diagonal ×0/×2 variants.
- Soften the wording. Replace l.1809 heading and l.1814-1815 with: "Across the variants, the best coefficient and the value of leaning line up closely with m … m is a useful summary statistic; the theory identifies it as the network's only entry into the index's exchange-rate term, but the quantitative effect also runs through the welfare weights and the level of the loss."
- Intro item 7 title: "Density matters through the import content of consumption" → "Density matters mostly insofar as it raises the import content of consumption."

**2. The rule leans on the LEVEL of the nominal exchange rate (l.609, 615-617, 1391).** Under a DC-index float the nominal rate has a unit root, so any φ_s>0 anchors the level of e_t. That is a partial price-level/history-dependence device, which is well known to be valuable with Calvo pricing. The 48% "value of leaning" at the baseline rule, and the claim that the term "stands in for a weak inflation response" (l.1435), may be mostly this anchoring, not FX stabilization.

- Fix: rerun Table 8 (`tab:phis`) and Table 11 (`tab:density_rule`) with a response to depreciation Δe_t, and report both.
- Say explicitly in Sec 3.4 and Sec 7 that the baseline rule responds to the level.

**3. The "optimized rule" is a corner solution (l.127, 1428-1433, 1661-1669, 1699-1705; Table 1 l.177).** φ_π sits at the grid cap (50). Raising the cap to 100 cuts the FX value from 1.1% to 0.2% at ρ=1, and from 5.1% to 0.8% at ρ=2. There is no cost of policy-rate volatility and no ZLB, even though the appendix finds the policy rate already 2.7× too volatile at the baseline rule. All "optimized" numbers are therefore artifacts of the grid. The paper's own "Limitations" (l.1947) concedes this.

- Fix (preferred): implement the planned penalty on interest-rate variance, or a cap on the policy-rate s.d. matched to data, and report that rule as the optimized one.
- Minimum fix: rename it everywhere "best rule with φ_π ≤ 50". Add to l.1429: "φ_π is at the upper bound of the grid; as φ_π→∞ the rule approaches strict index targeting and the value of the exchange-rate term goes to zero (0.2% at φ_π≤100, 0.3% at 1000)."
- Drop "1%" as a headline in the abstract, intro item 4 and conclusion item 2 without this qualifier.

**4. "Only inefficient exchange-rate movements are costly" overstates Prop. 3 (intro l.108, l.113; conclusion l.1910).** Prop. 3 only says inefficient movements break the link between stabilizing π^DC and closing x. Efficient movements still create sector-specific cost-push, within-sector dispersion and cross-sector misallocation; the peg's export-demand and import-price losses show they are costly whenever policy does not accommodate them.

- Replace with: "Only inefficient exchange-rate movements create a trade-off between stabilizing the divine-coincidence index and closing the welfare-relevant output gap."

**5. Prop. 3 relies on C=Y exactly where it matters (l.764-769, 953-975).** The proof uses labor supply as w̃ − ω_c β'p̃ − (1−ω_c)s̃ = (γ+φ)x_t, which sets the consumption gap equal to the output gap. Risk-premium shocks move the trade balance, so the approximation fails precisely for the shock that drives every headline result. The proposition also says "exactly one extra term" (l.979, 1908).

- Fix: verify (eq. pc_flex) on the simulated model (projection R², or the size of the residual for the RP shock).
- Add "under the maintained approximation" wherever "exactly one extra term" appears.
- State whether x_t in the numerics is the same y used in the proof (Domar-weighted value added? GDP?).

**6. The welfare function is a proposition in name only, and the nonlinear check does not check it (Prop. 4 l.1052-1077; App. l.3860-3868).** The closed-economy loss with an open-economy gap substituted in is not derived. The steady state cannot be efficient with export market power (θ*=2) and incomplete markets, so linear terms are present (l.1074 admits this). The appendix "second-order check" evaluates the same quadratic loss on second-order paths, which is not a test of the loss. All regime and rule rankings rest on this function.

- Rename Prop. 4 "Welfare criterion (approximation)" and move it out of the proposition environment.
- Add one direct check: welfare from a second-order solution of household utility (conditional or unconditional) for float / lean / peg / best rule at ρ=1.
- Replace "would probably raise the value of leaning" (l.1075, 1945) with an evidence-based statement, or "could change the value of leaning in either direction".

**7. The baseline export allocation drives a third of the peg result (l.676-678; App. l.3842-3856).** Exports are allocated by household consumption shares, so Services gets 74% of exports against 12% in the data. With the data allocation the peg's loss falls by a third and Peg/Float goes from 3.4 to 2.3. This is not a robustness detail: it is a calibration error in the headline ratio (intro item 3, Table 1 l.172-175, Table 7, conclusion l.1914).

- Fix: make sector-specific exports the baseline, or report both ratios in Table 7 and the intro.

**8. Results depend on arbitrary 1% shocks, and the data-based results are in the appendix (l.205-207, 1208-1211, Table 1 l.187).** The "62% of the peg's loss" and the value of leaning depend entirely on the relative sizes of the RP and productivity shocks. At data-based sizes Peg/Float ranges from 1.4 to 11, and the moderate-rule FX value from 4 to 23%.

- Fix: add a "data-based shocks" column to Table 7 and Table 8 in the main text.
- In the intro, state the range the headline takes across the two data-based shock sets.

**9. Model pass-through is 3× the data, and this inflates the core mechanism (l.237, 1946).** Impact pass-through is 0.20 in the model against 0.065 in the data, and the cost of FX movements and the value of leaning scale with it. It is acknowledged only in passing.

- Fix: in Sec 7, add one exercise with pass-through brought to the data, for example Ω^F scaled down or import prices with LCP stickiness. Report best φ_s and its value.
- At minimum, state the direction of the bias next to each headline.

**10. Two different m series are mixed in Sec 8 (l.154, 185, 1582-1583 vs Table 13 l.1873-1874).** The text gives median m rising 0.12→0.18 (the 50-industry m_N in `icio_panel.csv`). Table 13 maps the three-sector m_3 (0.133→0.209). Korea 2022 has m=0.213 in the text (l.1565) but an implied φ_s of 0.41, which requires m≈0.23. Chile 2022 has m=0.172 but an implied 0.26, which requires m≈0.177.

- Fix: use one definition throughout, say which one, and make the Table 1 row consistent.

**11. The φ_s mapping is overclaimed, and its 2022 endpoint is a price spike (l.152-158, 186, 1853-1894; conclusion l.1929-1930).** The fit φ_s ≈ −0.26 + 2.93m comes from perturbing one model. It applies only to the arbitrary moderate rule (φ_π=5), and 40% of the 2022 observations are outside its support. The 0.35 for 2022 reflects the 2021-22 import-price surge. Under Cobb-Douglas the model's cost shares do not move with prices, so a current-price m jump is not a structural change in the model's terms. In 2019 the implied value was 0.21.

- Use 2019, or a 2015-19 average, as the endpoint.
- Intro item 8, replace with: "Mapped through the model, the coefficient a moderate rule would choose at the median economy's import content rises from 0.13 in 1995 to about 0.2 before the 2021-22 import-price surge; the mapping holds other primitives at Chile's values and is indicative only."
- Delete "two thirds of economies should lean at least as much as Chile".

**12. The development regressions are worded as null results (l.156-158, 1589-1602, Table 12; conclusion l.1930-1931).** The within estimate for the multiplier is 0.053 (s.e. 0.056): the 95% CI allows a 0.16 rise per log point of income, roughly the cross-country IQR. "Lower in more open economies" is close to an accounting identity, since the imported-input share and the domestic-input share compete for the same cost share. The tercile medians of m are flat between the middle and top terciles (0.196 vs 0.197).

- Replace "Density is not a feature of development" with "We find no robust association between density and income, across or within economies".
- Present the openness coefficient as descriptive and partly mechanical.
- Replace "has not risen with growth" with "is not detectably related to growth within economies once common year effects are removed".

**13. Inconsistent numbers between sections:**

- Best φ_s: "φ_s=0.2 under every rule" (l.125, 176, 1424, 1918) conflicts with Table 11 at ρ=1 (baseline 0.25, strong 0.15).
- Grid claim: l.1642 says the ρ=1 column "reproduces Table 8" in every number; it does not for best φ_s.
- Moderate rule: Table 8's best loss is 11.3, which implies an 11.7% cut, while Table 9 gives 11.2 and 12.4%.
- Fix: say Table 8 shows 7 of 10 φ_s values, list all 10, and write "about 0.2 (0.15-0.25)".
- IRFs: the IRF paragraphs use two-part losses (22.3 of 29.4, 14.4, 2.2, 62.3; l.1245-1285), while Table 7 uses the full loss (27.7 of 30.2, 15.1, 4.1, 65.7). Switch the legends and text to the full loss.
- Cross-sector term: "adds 3-6%" (l.213) vs "2.6-5.7%" (l.1101); harmonize.

**14. Stale statement on which gap is used (l.1008-1014).** It says robustness, cross-country, full resolution and data-based sizes were computed with ỹ. Most were redone on the flex gap, for example App. l.3498 ("flexible-price gap; closed-economy gap in brackets"). Only the second-order check still uses the closed gap.

- Rewrite to: "All numbers use x_t except the second-order check of Appendix rob:second_order."

## SHOULD FIX

**15. Domar weights exclude exports (l.664-667).** The justification ("welfare is defined over domestic households' consumption and labor") is wrong. Labor used to produce exports enters disutility, so price dispersion in exported output (60% of Resource, 18% of Manufacturing) is a welfare cost. Either use sales/GDP weights including exports, or show it is quantitatively negligible because Resource is near-flexible. Delete the current justification.

**16. Korea's density is overstated (intro l.139-140, Table 1 l.181, conclusion l.1927).** "Korea's network is about one and a half times as dense as Chile's" holds only on the multiplier measure. On cross-sector links, the only links the dial scales, Korea is 0.93.

- Replace with "Korea's network has a higher output multiplier (equivalent to 1.5× Chile's on the model's dial), mostly from Manufacturing's own-sector use; on cross-sector links alone it is slightly below Chile."

**17. The inflation index the rule targets.** Every "float" targets π^DC, which puts 93% weight on Services and is unobservable. Real floaters target CPI. The appendix (l.3816-3830) shows CPI targeting is three times worse at φ_π=5, and that PPI beats the DC index (9.33 vs 10.37). That second result undercuts policy implication 2 (l.1935). In Sec 7, report best φ_s and its value under a CPI rule, and qualify "respond strongly to the right inflation index".

**18. The moderate and baseline rules respond to the wrong gap (l.1008-1010).** They respond to ỹ, which counts efficient FX-driven output moves. Part of their "value of leaning" may be correcting this. Report the moderate rule with φ_y on x_t, or with φ_y=0. The strong rule already has φ_y=0, so it is the cleaner benchmark to headline.

**19. Prop. 2(b) gives only the cost-push part of the index's Phillips curve (l.847-857).** With φ' = λ'Δ⁻¹M, one gets φ'(I−V) = φ' − m̃β', so the index's Phillips curve also contains −ρm̃ β'E_tπ_{t+1}. It is not autonomous in φ'π.

- Fix: write the full equation.
- Explain why Prop. 2(b) needs the weights φ = λ(1−δ̂)/δ̂ + m̃β, while Prop. 3 gets an exact result with the closed-economy weights. (Different gap and level vs lag terms; say so.)
- Also: the proof text (l.863) says "generically full rank", but the condition in (a) is exact (ψ' = ω_c(ψ'α)λ'). Write "full rank whenever ω_c(1−m) ≠ 1".

**20. The headline mechanism is not the one that drives results.** Intro item 1 and "the mechanism in one example" (l.102-106, 192-199) stress Services inheriting 41% of its exposure through the network. But Γ_3 = 0.007 on impact (Table 2), l.830-833 says most inherited exposure arrives later, and App. `sec:why_services` calls this channel "secondary". Either align the intro with the m/welfare-weight story or quantify the inherited channel's share of the loss in the main text.

**21. Notation and calibration details:**

- Notation: l.658 says ρ is the discount factor; l.1204 says "the discount factor β=0.99", and β^H is consumption shares. ρ is also the density dial and shock persistence. Use a separate symbol for the density dial in the paper (d, as in the working draft).
- "Fourteen variants" (l.1814, 1854): Table 10 shows 12 rows. List all 14 in the table or a footnote, so the correlations and the linear fit can be reproduced.
- Calvo frequencies come from euro-area data (Dhyne et al.). Cite or check against Chilean micro price evidence, or justify the transfer.

## OPTIONAL

**22. Wording that reads as derivative of Rubbo (your rule: the chapter builds on Rubbo):**

- l.305: "that appear in Rubbo's Proposition 3" → "that appear in the closed-economy network welfare function (Rubbo, 2024, Prop. 3)".
- l.398: "that gives Rubbo's, and this paper's, δ̂-weighted objects" → "that gives the δ̂-weighted objects of the closed-economy benchmark and of this paper".
- l.424: "with Rubbo's multi-sector production network" → "with a multi-sector production network of the closed-economy type (Rubbo, 2024)".
- l.284: "(rather than Rubbo's log-linear approximation)" → "(rather than a log-linear approximation)".
- l.691: "exactly the same … techniques Rubbo (2024) uses" → "the log-linearization and Sherman-Morrison techniques of the closed-economy benchmark (Rubbo, 2024)".
- No "Rubbo's index" or "Rubbo's gap" remains in the main text. App. l.2119 and l.2405 are acceptable in the proofs.

**23. The literature review is long and partly unverified (l.257-467).** Silva (2024) is introduced twice (l.406, 460). Verify the "factor of two to three" attributed to Pasten-Schoenle-Weber (l.291). Cut the QWXZ section (l.420-451) and Remark 1 (l.879-910) to about half; they repeat each other.

**24. Typo at l.408-409.** "as an way of closing that gap" → "as a way of closing that gap". Also, l.1206-1208 lists "foreign demand, export demand" as separate shocks, contradicting the single "export demand" convention; write "export demand (two shifters)".

## Overall assessment

The paper asks a relevant question and has one clean theoretical contribution, Prop. 3: with the flexible-price gap, the divine-coincidence index's Phillips curve gains a single term in the inefficient real import price, scaled by m̃. The algebra checks out under the stated approximation. Propositions 1-2 are fairly mechanical generalizations, and the quantitative "don't peg, lean a little" message is close to the existing literature (Galí-Monacelli; Itskhoki-Mukhin). The paper's distinctive claim is therefore Section 8, that density, via m, governs how much to lean, and that is where a referee will push hardest. Under the theory's own κ_q/κ_x the m channel is small, the ordering holds at an arbitrary moderate rule rather than at the optimum, the "optimized" rule is a grid corner, and the cross-country mapping mixes two m measures and ends on a price-spike year. Combined with the export allocation that inflates the peg ratio and the level-of-exchange-rate rule that may confound "leaning" with price-level anchoring, a top field journal would likely return a major revision or reject in the current form. Fixing items 1-3 and 7-11 would make the paper considerably more defensible.

\newpage

# Part 2: Numbers and consistency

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

\newpage

# Part 3: Language and presentation

I reviewed dissertation.tex/pdf (abstract, introduction and Sections 1–9 in full, appendices skimmed), draft_slides.tex/pdf (I rendered all 27 PDF pages, which are 23 numbered frames plus title and section dividers) and draft_slides_backup.tex/pdf. I edited no files. Line numbers refer to the .tex files. "p." is the PDF page; slide references give the frame number shown in the footer (x/23) and the PDF page.

## PAPER-MUST

1. **L30–31, footnote on the title page.** "comments on an earlier presentations of this material" → "comments on earlier presentations of this material".
2. **L408–409, p.18.** "suggest distribution margins (Burstein, Neves and Rebelo, 2003) as an way of closing that gap" → "as a way of closing that gap".
3. **L1105, p.38.** The opening quote is never closed, so the PDF shows `(the "two-part loss),`. Write ``` (the ``two-part loss'') ```.
4. **L1204, p.41.** "the discount factor $\beta=0.99$" clashes with the model, which uses $\rho$ for the discount factor (L507, L658) and $\bm\beta^H$ for consumption shares. Replace with "the discount factor $\rho=0.99$".
5. **L1012–1014, p.36 (stale).** "Robustness exercises that were computed with $\tilde y_t$ (most of Appendix G, the cross-country and full-resolution results, and the regime comparison at data-based shock sizes in Appendix I) say so where they appear." Those appendices are now on the flexible-price gap (their captions at L3452, 3498, 3615, 4005 say so). Replace with: "All welfare numbers in the paper use the flexible-price gap; the only exception is the second-order check in Appendix G, which uses $\tilde y_t$ and says so."
   - L1011 has the same problem: "All welfare numbers in Appendices D and E" → "All welfare numbers, in the main text and the appendices,".
6. **L1009–1010 vs L210.** L1009–1010 says the optimized rule's response to $\tilde y_t$ "is zero", while the introduction says it "puts little weight on it" and Sec 8.2 (L1700) says "at most 0.25 on the finer grid". Use one phrase everywhere: "little or no weight ($\phi_y\le0.25$)".
7. **L704–705, step (5) of the argument in brief.** It reads "The welfare loss is a weighted sum of the output-gap variance and of sectoral inflation variances", but the main text uses the full loss. Add: "…, plus a small cross-sector term in the dispersion of markup gaps."
8. **Best φ_s contradicts itself (L125, L176, L1424 vs Table 10 at L1658/1660).** The text says "the best coefficient is φ_s=0.2 under every rule". Table 10 at ρ=1 gives 0.25 for the baseline rule and 0.15 for the strong rule. L1642–1643 also claims that at ρ=1 "every number reproduces Table 6", which is false for the φ_s rows.
   - L1424: "On the grid of Table 6, the best exchange-rate coefficient is $\phi_s=0.2$ under every rule (on the finer grid of Section 8.2 it lies between 0.15 and 0.25)."
   - L1642–1643: "…so at $\rho=1$ the values of the exchange-rate term reproduce Table 6; the best $\phi_s$ can differ by one step of the finer grid."
   - L125 and Table 1 row L176: "about 0.2".
9. **Sec 6.1 uses two-part numbers next to a full-loss table (L1231, 1245, 1257–1259, 1270, 1283–1285, p.42–45).** The text says "22.3 of 29.4", "loss 14.4", "loss 2.2" (export demand, peg), "loss 2.2" (risk premium, float) and "loss 62.3". Table 4, three paragraphs later, gives 27.7/30.2, 15.1, 4.1, 2.3 and 65.7. The export-demand pair (2.2 vs 4.1) looks like only one of the two shifters. Either regenerate the IRF legends on the full loss and use the Table 4 numbers, or keep the two-part numbers and add after L1231: "These per-shock numbers use the two-part loss and the export-price shifter alone; Table 4 gives the full loss with both export-demand shifters."
10. **Inconsistent baseline totals.** Table 1 and Table 4 give Float/Peg 30.2/105.9, while Tables 5, 6 and 10 give 30.3/106.0 for the same rule and density. Either harmonize them or add a table note that they come from separate solves and differ by rounding. The same applies to Moderate "best FX" 11.3 (Table 6) vs 11.2 (Table 7).
11. **"Import intensity" names three different objects.**
    - $m$ is called "aggregate import intensity" (L845), "import intensity of final demand" (L1480, L1525) and "import content of household consumption" (abstract, L144, L1503, L1765, L1811).
    - $\tilde m$ is called "total import intensity" (L855, L979).
    - Sec 8.1 introduces a third object, the "total import content" of gross output (L1514).
    - Fix: call $m$ "the import content of household consumption" everywhere, and $\tilde m$ "the import share of consumption, direct and embodied". The changes:
      - L845: "Here $m=\dots$ is the import content of household consumption: the imported inputs embodied, directly or through the network, in a unit of domestic final demand."
      - L855 and L979: "the total import share of consumption $\tilde m$ (imported consumption goods plus imported inputs embodied in domestic goods)".
      - L1525 caption: "$m=\bm\lambda^\top\bm\Omega^F$ is the import content of household consumption (Section 4.3)."
      - L1922: "The import content of household consumption counts."
      - Abstract L46 and L1909: "…in proportion to the import content of consumption, which the network raises."
12. **Median m does not match across sections.** L154, L185 and L1583 give "median $m$ from 0.12 to 0.18", but Table 12 (L1873) gives 0.133 → 0.209. Presumably the first is the 50-industry measure and the second the three-sector one. Say so in both places, e.g. L1583: "the median $m$ (50 industries) rose from 0.12 to 0.18", and in the Table 12 caption: "three-sector $m$, which is higher than the 50-industry $m$ of Figure 6". The same issue affects L1894: Chile's 2022 implied 0.26 does not follow from the quoted $m=0.172$ (the fit gives 0.24); add "(three-sector $m$ = 0.18)".
13. **Count of variants (L1814, L1854).** "across all fourteen variants" does not match Table 9, which has 12 Chilean rows. State what the fourteen are, e.g. "the fourteen variants (Table 9 plus the intermediate points of the density dial)", or correct the count.
14. **L1831, p.61.** "(to 9–10\% at the moderate rule)" is wrong: the table gives 9.3, 8.6 and 10.5. Replace with "(to 8.6–10.5\% at the moderate rule)".
15. **L1845, p.62.** "(0–2.5\%, except 8.8\% with doubled own-sector use)" omits ρ=2 (5.1%). Replace with "(0–2.5\%, except 5.1\% at twice Chile's density and 8.8\% with doubled own-sector use)".
16. **Abstract L55–56 and conclusion L1927 overclaim Korea's density.** "Korea's network is about one and a half times as dense as Chile's" holds only by the output multiplier; by cross-sector links Korea is less dense (0.93, Sec 8.1).
    - Abstract replacement: "Korea's network is about one and a half times as dense as Chile's by the output multiplier and calls for twice Chile's exchange-rate response because of its network; Czechia's is about as dense as Chile's and calls for more because it imports more inputs."
    - Intro L139–140 is awkward ("Korea's network has the output multiplier of the Chilean model at one and a half times Chile's density"). Replace with "Korea's output multiplier is the one the Chilean model reaches at one and a half times Chile's density; Czechia's is close to Chile's."
17. **Layout: content runs into the right margin.**
    - Eq. (12), L786–792, p.29: 113 pt overfull; "$\tilde A\equiv\Delta(I-\Omega^H\Delta)^{-1}$" is cut off at the page edge. Move the $\tilde A$ definition to a separate line (e.g. `\\` within multline, or define $\tilde A$ in the text after the equation).
    - Table 8, L1527, p.52: 86 pt overfull; the $m$ column is outside the margin. Add `\resizebox{\textwidth}{!}{…}`, or merge the two "Equivalent ρ" columns.
    - Table 3, L1148, p.40: 37 pt overfull; Table 11, L1720, p.57: 33 pt overfull; Table 7, L1456: 21 pt overfull. Use `\setlength{\tabcolsep}{4pt}` or `\small`.
    - The `psmallmatrix` for $\Omega^H$ (L1168, p.40) is illegible at 12 pt. Use a normal pmatrix in a displayed equation.
    - Eq. (17) L962 (45 pt) and the welfare equation L1062 (17 pt) are also wide. Split $\kappa_x,\kappa_q,K$ onto a second line.

## PAPER-NICE

18. **Sentences that open with a numeral.**
    - L118: "62\% of the peg's loss comes from…" → "The risk-premium shock accounts for 62\% of the peg's loss:…"
    - L1331: "92\% of the float's loss comes from…" → "Productivity shocks account for 92\% of the float's loss,…"
    - L117–118: "6.8 times" → "6.7 times" (105.9/15.7 = 6.7 on the full loss; 6.8 is the two-part ratio).
19. **L1338.** "(2.6\%, 5.7\% and 5.6\%)" mixes bases: 5.6/105.9 is 5.3% of the full loss. Use "(2.7\%, 6.1\% and 5.6\% of the two-part loss)" or recompute all three on one base.
20. **Naming of the managed regime.** It is "Lean" in Table 1 (L172) and Table 4 (L1302) but "managed float" in Sec 3.4 and the appendices; the coefficient's contribution is variously "FX term", "exchange-rate term" and "leaning". Suggest "managed float ($\phi_s=0.3$)" as the column header, "exchange-rate term" in running text and "FX term" only in table headers; Table 1 L177 "Loss removed by the FX term" → "by the exchange-rate term".
21. **L1207–1208** lists "foreign demand, export demand" as separate shocks, contradicting the one-export-demand-shock convention (L586–591, Table 2). Replace with "(sectoral productivity, the import price, the two export-demand shifters, and the risk premium)".
22. **L1090–1094** says the exchange rate enters welfare "only indirectly… plus a direct cross-sector misallocation term", which contradicts itself in one overlong sentence. Replace with: "The output-gap and within-sector terms have the same form as in the closed economy; the exchange rate affects them only through the equilibrium paths of $x_t$ and $\bm\pi_t$. It also enters the cross-sector term, because sectors face different import-cost shocks, which distorts relative prices even without within-sector dispersion."
23. **L669, the "Is the model over-identified?" paragraph.** "Exactly identified" is the wrong (econometric) term, and the paragraph reads as defensive. Move it to Appendix B, or retitle it "Equation count" and replace the phrase with "so each regime has one equation for each of $\pi_t$, $e_t$ and $i_t$".
24. **L874–877.** A code path appears in the main text: "(\texttt{code/check\_open\_pc.py})". Move it to Appendix B or a footnote.
25. **L460–467.** The Silva (2024) paragraph comes after "Summary: what this paper adds", repeats L406–407 and contains "the positive-inflation domain". Merge it into the Errico/Silva paragraph at L403–407 and delete the rest.
26. **L422–424.** "an independent and contemporaneous open-economy analysis built on the same closed-economy network framework, applied to the open economy" is redundant. Replace with "an independent and contemporaneous analysis that takes the same closed-economy network framework to the open economy". Also, Remark 1 (L879–910, 30 lines) restates much of Sec 2.4; consider cutting it to the paragraph on "related but distinct reasons".
27. **L380–381 and L391, overclaims.** "disciplining this paper's calibration of the exchange-rate pass-through vector Γ" → "consistent with the exchange-rate pass-through vector Γ derived here". "consistent with this paper's assumption that Γ_i is proportional to…" → "consistent with Γ_i, which in the model is built from sector i's import cost share, amplified through the network" (Γ is derived, not assumed).
28. **L1114–1121.** "out-of-sample checks" misuses the term, and the last sentence is awkward. Replace with "Korea and Czechia test whether the results are specific to Chile… Appendix F re-solves every calibration at full native resolution (12, 33 and 81 sectors); the three-sector model is a simplified version of these."
29. **L1196.** "translates into roughly thirty times less inflation" → "produces about one thirtieth of the impact inflation".
30. **Sec 8, smaller wording fixes.**
    - L1547: "The total measures are the same" → "nearly the same" (Czechia 1.07 vs 1.13).
    - L1513: $\mathbf w$ is undefined; add "with $\mathbf w$ the gross-output weights".
    - L1579: "and with $m$ $-0.26$" → "and that with $m$ is $-0.26$".
    - L1885 heading: "Most economies should lean…" → "The model implies that most economies should lean at least as much as Chile".
    - L1888–1890: two consecutive sentences begin with "Since"; change the second to "Because".
31. **Headings.**
    - Appendix headings are in sentence case (L2412, 2477, 2495, 2508, 2528, 2560, 2632, 2664, 3933, 3972, 3990, 4051, 4220–4353) while the rest of the paper uses title case. Make them title case.
    - L2185 and L2197 render as "Proof of Lemma (Output Gap…)" with no number; add labels.
    - Long headings overflow: L262 (41 pt), L758, L912. Shorten them, e.g. "Networks and Monetary Policy in Closed Economies" and "Efficient and Inefficient Exchange-Rate Movements".
    - Sec 4.5's "Exchange-Rate Correction" is never defined; use "What Structure Determines the Exchange-Rate Term".
32. **Notation.** $\Omega^H$ is unbolded while $\bm\Omega^F$ is bold (fine), but L907 writes $\bm\Gamma$ where the rest of the paper uses $\Gamma$. Table 2 (L645) lists the shock as "Imported-input price $P^F_t$" although $P^F_t=\mathcal E_tP^*_t$ is the domestic-currency price (L542); the shock is to $P^*_t$.
33. **Abstract length.** It is about 330 words. To trim, cut the final sentence ("Density is unrelated to income…") and merge "Moving from no cross-sector links…" into the preceding sentence.

## SLIDES-MUST

34. **Frame 10 "Theory: the exchange rate as a cost-push shock" (PDF p.12, draft_slides.tex L135–164).**
    - Problem: 15.7 pt overfull hbox at L164, the title sits flush against the top, and the grey `\where` note collides with the footer.
    - Delete the bullet "$\Gamma=\mathcal V\mathbf 1\neq\mathbf 0$: imported inputs break…" (L145–146), since it is already in the equation.
    - Move the `\where{…}` at L162–163 to backup.
    - Shorten L156–157 to "$\pi^{DC}$ weights $w_i\propto\lambda_i(1-\hat\delta_i)/\hat\delta_i$: large, sticky sectors (Services 93\%)."
    - This also removes the clash between $\phi_i$ (index weights) and $\phi_\pi,\phi_y,\phi_s$ (rule coefficients) on the same deck.
35. **IRF slides, frames 13–16 (PDF p.16–19).** The legends show two-part losses (Services productivity: Float 22.3 / Peg 17.3), but frame 17 shows the full loss (Productivity 27.7 / 21.0; Risk premium 2.3 / 65.7). Regenerate figs/make_irf_grid.py on the full loss, or add a grey line under each figure: "Legend: loss from this shock, excluding the cross-sector term."
36. **Frame 19 vs frame 20.** L326 says "Best $\phi_s=0.2$ under every rule", but the next slide's panel A shows 0.25 (baseline) and 0.15 (strong) at d=1. Replace with "Best $\phi_s\approx0.2$ under every rule (0.15–0.25 on a finer grid); larger $\phi_s$ ⇒ loss rises towards the peg's."
37. **Figure legibility at projection size.**
    - Frame 20 (density_rule.png), frame 21 (density_features.png) and frame 22 (density_icio.png): in-figure legends, tick labels and the embedded footnotes ("Lines: Chile model along…", "OECD ICIO tables…") are about 4–5 pt and unreadable. The frame 21 marker legend (10 entries under the panels) cannot be read at all.
    - IRF panel titles and ticks (frames 13–16) are also small.
    - Fix: re-export with font size ≥ 11 pt at final size, drop the in-figure footnotes (the grey caption already carries them), and in frame 21 label only 4–5 key markers directly (no own-sector use, diag ×2, Korea $\Omega^H$, Czechia $\Omega^F$).
38. **Proposition numbering differs between main deck, backup and paper.**
    - Main deck: Prop 1 = sectoral Phillips curve, Prop 2 = flexible-gap DC index.
    - Backup (draft_slides_backup.tex L106): "Backup: Proposition 2 — the divine coincidence breaks", a different result, referenced again in backup L196 ("higher $\tilde m$, Prop. 2") and in the "what the structure determines" slide.
    - The paper numbers these Props 3, 4 and 5.
    - Fix: retitle backup L106 "Backup: breakdown of the divine coincidence (closed-economy gap)" and drop the numbers in backup cross-references, or use the paper's numbering throughout.
39. **Backup slides with stale or mismatched numbers.**
    - L166–176, "value of the FX term by network density": "6 → 17\%" (old two-part) vs the main deck's 5 → 18\%.
    - L362–363, "policy implications": "worth 5–16\%" → "5–18\%"; also "our numbers are a lower bound" → "the numbers here are a lower bound" (first person singular elsewhere).
    - L222–256, "the ranking across countries": Chile 29.5/14.8/100.4 are two-part numbers without a label, while the main deck says 30.2/105.9. Add "two-part loss" to the grey header at L223.

## SLIDES-NICE

40. **Flow and wording.**
    - Frame 18, L301–302: the bullet "For the value of leaning, stickiness differences and where imports enter hardly matter (results not shown)" anticipates the leaning slide. Move it to frame 19.
    - Frame 19 title: replace the question with the message: "Lean a little: best $\phi_s\approx0.2$, and the gain shrinks with $\phi_\pi$".
    - Frame 9 title "Monetary policy: float or peg" → "Monetary policy: float, lean or peg".
    - Frame 8 L116: "Imports priced in dollars" → "Imports priced in foreign currency (producer-currency pricing)".
    - Frames 5 and 23 (L68–69, L381–382): "total import intensity counts, not where imports enter" → "the import content of consumption counts, not where imports enter", to match the density bullet.
    - Frame 21 L351–352: "(its imports: 12\%, as Chile)" → "(Korea's import shares alone: 12\%, as in Chile)" and "(its network: 13\%)" → "(Czechia's network alone: 13\%)". Bold the vectors as in the paper: $\bm\lambda^\top\bm\Omega^F$.
    - Frame 17 L272: "Even with no premium shock under the peg, it loses (peg/float 1.3)" → "Even if pegging removed the premium shock (float keeps it), the peg loses: peg/float 1.3 (1.4 with the shock off in both)".
    - Frame 22: trim the three long bullets. Suggested text: "Chile typical (30th/80); dense networks = large, less open economies ⇒ look at $m$" / "1995→2022: multiplier 1.69→1.62, $m$ 0.12→0.18" / "Implied best $\phi_s$: 0.13→0.35". Put "density unrelated to income" in backup.
    - Conclusion (frame 23): "up to 10×" → "up to 11×"; "a rule targeting size × stickiness inflation" → "a rule targeting inflation weighted by size and stickiness".
    - Welfare slide (frame 11) notation ($\zeta_i$, $\lambda_i$, $\varepsilon$, $\Phi_i$) differs from the paper ($\kappa_i$, $\lambda_{D,i}$, $\varepsilon_i$, $\Phi_s$). Align with the paper or note it in the speech.

The four most visible problems before any circulation:

- the mixed two-part and full-loss numbers in Sec 6.1 and in the IRF legends (items 9, 35);
- the "best φ_s = 0.2 under every rule" claim that Table 10 and the slides' own density figure contradict (items 8, 36);
- the inconsistent names for m (item 11);
- the theory slide's overflow and the unreadable density figures (items 34, 37).