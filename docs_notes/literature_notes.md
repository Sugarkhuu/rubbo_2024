# Literature Notes

See `paper_context.md` for how this fits the planned paper's Introduction section.

## Key papers to cite
- **La'O & Tahbaz-Salehi (2022, Econometrica)** — optimal MP in production networks
- **Auer, Levchenko & Sauré (2019, ReStud)** — international inflation spillovers via IO linkages
- **Pasten, Schoenle & Weber (2020, JPE)** — MP propagation in heterogeneous production economy
- **Fanelli & Straub (2021, JPE)** — theory of FX interventions
- **Gopinath & Itskhoki (2022)** — dominant currency paradigm
- **Amiti, Itskhoki & Konings (2019, QJE)** — variable markups and pass-through
- **Qiu, Wang, Xu & Zanetti (2026, JME)** — closest paper: open-economy DC index, independently
  confirms DC breakdown, but static/no UIP/no FX-regime choice (see below)
- **Silva (2024, Boston Fed WP 24-12 / arXiv 2410.00705)** — production-network CPI pass-through,
  empirically applied to Chile

## Literature check (2026-07-17, full-text read) — RESOLVED, not a threat to the core claim
Full text obtained (`docs/QWXZ-Open-Econ-Network-JME-2026.pdf`) and read in full — the initial
"urgent, could be in tension" flag from an abstract-only search was too cautious. Verdict: closely
related, needs citing prominently, does **not** preempt the core contribution.

### Qiu, Wang, Xu & Zanetti, "Monetary Policy in Open Economies with Production Networks"
*Journal of Monetary Economics* 159 (2026), 103918; WP since Oct 2024, LSE CFM DP2025-01. Derives an
open-economy DC index (three channels: CPI, expenditure-switching, profit) extending Rubbo (2023) to
cross-border + IO linkages; calibrated to WIOD (43 countries × 56 sectors).

Key differences from this project, all confirmed from the full text:
- **Static model** — one period, no dynamics, no persistence. The persistence/near-unit-root-NFA
  mechanism this project's headline result rests on is structurally impossible in their setup.
- **No UIP, no NFA, no debt-elastic risk premium** — the exchange rate is pinned by a static
  trade-balance condition only. Their own conclusion lists **"relax the assumption of financial
  autarky... study the interplay between incompleteness of the financial market and production
  networks"** as their *first, top-priority* future extension — i.e. exactly the piece this project
  already builds. This is the clearest evidence the FX-regime/UIP/NFA angle is still open territory.
- **No FX-regime choice** — money supply targets an inflation index; no peg vs. float vs. managed
  comparison anywhere in the paper.
- **They independently reach the same qualitative DC-breakdown result** — Section 5 states outright
  that "the divine coincidence... fails to hold in our multi-sector open economies," via a
  differently-structured model (Galí-Monacelli trade block + expenditure-switching/profit channels
  vs. this project's import-cost-share Γ vector). Corroboration from an independent derivation, not
  competition.
- Their WIOD 43×56 calibration is the disaggregation benchmark this project's own OECD TiVA
  multi-sector calibration (see `paper_context.md` future extensions) should aim to match or
  explain a deliberate departure from.

**Action taken (2026-07-17, complete):** added to (1) the Literature slide + appendix "How Our
Results Compare to the Literature" table in `soe_fx_presentation.tex`, (2) full entry in
`literature_survey.tex` right after Galí-Monacelli, (3) an insight box in
`rubbo_proofs_and_extension.tex`'s "Breakdown of Divine Coincidence" subsection noting the
independent corroboration. All three recompile clean.

**Still to do for the eventual paper draft:** engage their OG-weight/DC-index derivation directly in
the model section prose, not just as a lit-review citation.

### Alvaro Silva (Boston Fed), "Inflation in Disaggregated Small Open Economies"
arXiv 2410.00705, Boston Fed WP 24-12. Production-network SOE model, applied empirically to
**Chile** and UK COVID inflation via CPI-elasticity decomposition. Positive/empirical, not a
policy-regime comparison — lower competitive risk.

**Action taken (2026-07-17, complete):** full entry added to `literature_survey.tex` right after the
QWXZ entry, as the closest empirical precedent for a Chile-calibrated network pass-through
framework — noted as a cross-check candidate for the Γ vector's Chile magnitudes. Not added to the
presentation slides (empirical/positive paper, lower priority for the talk itself).

---

## Literature check 2026-11-19 (before the Dec 2 Bonn seminar)

### Substantive (may change claims, not just citations)
1. **Itskhoki & Mukhin, "Optimal Exchange Rate Policy"** (NBER WP 31933, Dec 2023; revised draft dated
   July 2026, itskhoki.com/papers/ERpolicy.pdf). Their "open-economy divine coincidence": if the natural
   real exchange rate is stable, fixing the exchange rate achieves both output-gap stabilization and UIP.
   UIP deviations (financial shocks) are what create the policy trade-off, and the efficient allocation
   needs a second instrument (FX interventions); optimal policy = managed float / crawling peg plus FXI.
   Companion work ("Exchange Rate Puzzles and Policies"; Mussa puzzle): the UIP-shock volatility is
   ENDOGENOUS to the regime (falls under a peg). Our model holds sigma_RP fixed across regimes, which
   probably OVERSTATES Peg's loss. Must discuss; possible robustness: lower sigma_RP under Peg.
2. **Output-gap definition / DC breakdown.** Our Lemma 1 and ytilde (App. B) use Rubbo's CLOSED-economy
   natural output (TFP only). In the open economy, flexible-price output and e also respond to P^F, D*,
   P^X. Under PCP (Gali-Monacelli) efficient terms-of-trade movements belong in the natural allocation, so
   part of Gamma*De is not a true cost-push relative to the efficient allocation. QWXZ define the open-economy
   natural allocation and find closing THAT gap is near-optimal. Risk: Prop. "DC breaks generically" is
   partly an artifact of the gap definition for real foreign shocks; it is robust for UIP/risk-premium
   shocks (inefficient wedge, consistent with Itskhoki-Mukhin). Check: build a flex-price twin of the model
   and define the gap as y - y_flex. Also: welfare loss is the closed-economy form; open-economy losses
   carry a currency-misalignment / demand-imbalance term (Corsetti-Dedola-Leduc 2010; Engel 2011).
3. **Errico, "Domestic Wedges and the (In)Sensitivity of CPI to Exchange Rates"** (Feb 2025; Chile,
   180x180 product-level IO table). Domestic wedges cut CPI sensitivity to FX by ~60% (distribution costs
   alone 35%) and weaken IO amplification. Same country, same channel; offers an ALTERNATIVE to DCP as the
   fix for our overstated pass-through (0.12 vs 0.065): distribution margins (Burstein-Neves-Rebelo 2003).

### Citations to add (no change to claims)
- Kalemli-Ozcan, Soylu & Yildirim (2025), "Global Networks, Monetary Policy and Trade", NBER WP 33686 /
  CEPR DP 20168: multi-country NK with IO networks and sector-specific stickiness (tariffs, FX).
- Casas, Diez, Gopinath & Gourinchas (2017), "Dominant Currency Paradigm: A New Model for Small Open
  Economies" (IMF WP 17/264): DCP + imported inputs; no divine coincidence under DCP.
- Gopinath et al. (2020, AER) "Dominant Currency Paradigm"; Engel (2011, AER) currency misalignments;
  Egorov & Mukhin (2023, AER) optimal policy under dollar pricing.
- Basu, Boz, Gopinath, Roch & Unsal (2020/2023) Integrated Policy Framework.
- Wei & Xie (2020, JIE) "Monetary Policy in an Era of Global Supply Chains" (closest older precedent:
  imported inputs along the chain -> optimal weights on PPI/CPI).
- Afrouzi & Bhattarai, "Inflation and GDP Dynamics in Production Networks: A Sufficient Statistics
  Approach" (network Phillips curves).
- Drechsel, McLeay, Tenreyro & Turri (2026), BoE SWP 1186 / NBER 35164, "How should central banks respond to
  commodity price shocks?": exporters should stabilize domestic prices; economies using commodities as inputs
  should largely LOOK THROUGH their direct and indirect effects (corrected 2026-11-19; an earlier note here said
  'peg-like response', which was wrong).
- Burstein, Neves & Rebelo (2003, JME) distribution costs.
Verify exact bibliographic details before adding (from search snippets only).

### Done 2026-11-19
All of the above added to dissertation.tex (lit review 2.2/2.3, references). Flexible-price gap check run
(see CLAUDE.md update 2026-11-19): DC breakdown now scoped to inefficient (UIP-driven) FX movements; the
real-shock FX-term value vanishes under the correct gap; regime-dependent RP table in Sec 8.3.
