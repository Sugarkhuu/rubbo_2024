# Speech Notes — "Exchange Rates and Production Networks"

## >>> Bonn internal seminar, 2 Dec 2026 — 45 min slot (read this first) <<<

**Audience:** three supervisors plus other faculty and students, so not everyone has seen
the July talk. **Plan:** a 33–35 minute talk with about 10 minutes for questions.
**Deck:** 25 main slides, then a "Backup slides" divider and 17 backup slides.
The previous 40-slide deck is in git commit 4a553d8a.
The per-slide scripts further down still apply; this run sheet sets the order and the time budget.

| # | Slide | Time | One-line job |
|---|---|---|---|
| 1 | Title | 0:20 | |
| 2 | Motivation | 1:30 | Open economies are networked; FX moves costs |
| 3 | This Paper | 1:30 | **Thesis: the value of FX stabilization depends on structure; the network is part of it** |
| 4 | Production Network | 1:15 | Ω^H: row = buyer, column = supplier |
| 5 | Price Setting (PC) | 2:00 | Γ = V·1: import price is cost-push in every sector; no index nets it out (DC breaks whenever imported inputs are used) |
| 6 | Foreign Sector | 1:00 | UIP + debt-elastic risk premium |
| 7 | Regimes | 0:45 | Float / Managed (φ_s) / Peg |
| 8 | Calibration: Chile | 1:00 | 3 sectors; Services sticky, low direct imports |
| 9 | **Shocks (NEW)** | 1:15 | Demand vs. cost-push; units; ratios not levels |
| 10 | Why Services? | 1:30 | Christian's point: inherited exposure (41% indirect) |
| 11 | Which channel drives Services | 1:00 | Real, but risk premium is bigger |
| 12 | Welfare Ranking (baseline rule) | 1:30 | Peg ≫ Float > Managed **at a weak baseline rule** |
| 13 | What Drives Each Regime's Loss | 1:30 | Peg = 75% risk premium; Float = sectoral TFP |
| 14 | Peg vs. risk-premium size | 1:15 | Off → Peg ≈ Float; bracketed by data later |
| 15 | Optimal FX Weight (TFP-based gap) | 1:15 | Old metric: 0.4% → 12% with density for real shocks — set up the twist |
| 16 | **Measuring the Gap Correctly (NEW)** | 1:45 | **Core result:** vs. flex-price output, FX term = 0 for real shocks; 1.2% → 4.4% with density for the financial shock (φπ≤50; <1% near strict targeting); 8–22% at φπ=5 |
| 17 | Regimes at Optimized Rules | 1:00 | Managed vs. Float only a few %; Peg 16–20× (≈50× with correct gap) |
| 18 | Which Structure Is Crucial | 1:00 | Ablations (TFP-based gap; say so) |
| 19 | Disciplining the Shock Process | 1:15 | RP 0.1% (spread) to 1.1–1.4% (FX vol) |
| 20 | Ranking at Data-Based Sizes | 1:00 | Same ranking in all 24 scenarios |
| 21 | Structure-dependence at data sizes | 1:00 | TFP-based gap; level 1.5–4% |
| 22 | Full Native Resolution | 1:00 | 12/33/81 sectors: same ranking; Peg's loss unchanged |
| 23 | Validation (Chile) | 1:15 | Inflation volatility matched; too much FX–price co-movement → DCP or distribution costs |
| 24 | Conclusion | 1:30 | Efficient vs. inefficient FX moves; gap definition matters |
| 25 | Limitations & Next Steps | 0:45 | Ask for their priority (FX intervention, endogenous risk premium) |
| | **Total** | **≈31:00** | Leaves ~4 min of slack for interruptions plus ~10 min Q&A |

**If you run long:** shorten slides 11, 20 and 22 to one sentence each. Never cut 3, 5, 15, 16 or 17.

### Script for the new slide 16: Measuring the Gap Correctly
"So far I measured the output gap the closed-economy way: output against productivity. In an open
economy that is not the right benchmark. With flexible prices, the exchange rate would still move
when foreign demand or the export price moves, and those movements are efficient. So I solve a
flexible-price twin of the model and measure the gap against it. Two things happen. Against real
shocks, the value of leaning against the exchange rate drops to zero, at every network density:
those movements are efficient, so don't resist them. Against the financial shock, leaning still
pays, and more so the denser the network, from 1.2 to 4.4 percent at an inflation coefficient of 50 — and below one percent if the inflation response is near-strict — because the network spreads
inefficient exchange-rate movements into the sticky sectors. If the inflation response is only
moderate, the FX term is worth 8 to 22 percent against any shock — then it is standing in for
the missing inflation response. This is the line Itskhoki and Mukhin draw: inefficient
exchange-rate movements are what create a trade-off. The network decides how costly those are."

**Benny's order** (mechanics → intuition → welfare) is how the main deck now runs: slides 4–9, then 10–11, then 12 onward.

### Script for the new slide 9: Shocks — Which Are Demand, Which Are Cost-Push
"Before any welfare number, here is what hits the economy. There are seven shocks. Productivity
and imported-input prices are cost-push, as in a closed network economy: they move marginal cost, and closing the
output gap cannot undo them. Foreign demand and the export price are demand shocks; they also
move the exchange rate, but mostly in the way a flexible-price economy would, so — as I'll show —
they create little trade-off. The risk premium is a financial shock: it acts only through UIP,
and the exchange-rate movements it causes are the inefficient ones. All of them start at 1%. Later
I replace the sizes with data. One thing on units: losses are in units of 10⁻⁴ of consumption, and
because levels scale with shock variances, please read ratios, not levels."

### Hard questions: short answers to rehearse
1. **"1–4% is tiny. Why should I care?"** — The regime choice is first-order: a peg is many times
   worse than a good rule. The FX term is a correction, and its size is *predictable from
   structure*: zero against real shocks, positive against the financial shock and rising with
   network density (1.2% → 4.4% at φπ=50; under 1% with near-strict targeting); and when inflation policy is only
   moderately aggressive, the realistic case, it is worth 8–22% against any shock. And it is a lower bound: with FX
   intervention as a second instrument the financial shock could be offset directly.
2. **"Your peg result is just the risk-premium shock."** — Yes, and that is the finding: the cost
   of a peg in this model is financial, not terms of trade. With the shock off, Peg ≈ a weak float.
   I bracket its size with data: 1.1–2.9× Float at the spread-based lower bound, 2–14× at the size
   that matches Chile's exchange-rate volatility.
3. **"The loss levels depend on how you normalize sectoral shock volatility."** — Agreed. No IO
   table disciplines it. That is why I report ratios and the *value* of the FX term. Rescaling TFP
   to match 3-sector aggregate variance raises Float/Managed several-fold but leaves the ranking intact.
4. **"Producer-currency pricing gives too much pass-through."** — The validation shows it: impact
   pass-through 0.12 vs. 0.065, FX–price correlation 0.63 vs. 0.35. With one foreign currency,
   imports are already dollar-priced at the border; lower pass-through needs import prices sticky in
   pesos or distribution margins (Errico 2025). How that moves the welfare
   ranking is not established yet, and it is the first model change on my list.
5. **"Is the model over-identified (PC + LOP + UIP)?"** — No. The PC takes marginal cost as given,
   the law of one price sets the import cost given e, and UIP plus the rule determine e (or i under
   the peg). There is one equation per unknown (paper §3.5).
6. **"Where is the Chile table from?"** — An earlier vintage of the Central Bank IO table. The
   archived 2008 table gives the same ranking, with levels within 12%. I plan to rebuild on one archived table.
7. **"Why not Ramsey-optimal policy?"** — The question is about implementable rules with an FX term.
   Ramsey is the benchmark I plan next. The optimized rule (φπ≈20–50, φy≈1) is already near strict
   targeting of the divine-coincidence index.
8. **"Itskhoki–Mukhin: pegging lowers the UIP shock (Mussa puzzle). Doesn't that kill your peg result?"**
   — It shrinks the Peg-vs-Float margin, not the ranking. If the shock is half as big under a peg,
   Peg is 1.7× Float; at a quarter, 1.2×. Against a managed float the peg stays 3–4× worse,
   because the managed float's advantage comes from real shocks. A full answer makes the risk
   premium an equilibrium object — that's on my list (paper §8, "A Regime-Dependent Risk Premium").
9. **"Itskhoki–Mukhin have an open-economy divine coincidence. Isn't that the opposite of your result?"**
   — It's the same result from the other side. Their coincidence holds when the natural real exchange
   rate is stable and there are no UIP deviations. Mine breaks because of inefficient exchange-rate
   movements, and in my model those come from the UIP shock. I checked this by measuring the gap
   against flexible-price output: the risk premium's contribution barely changes, while foreign-demand
   and export-price shocks mostly disappear, because they move the exchange rate efficiently.
10. **"Why no FX intervention?"** — My managed float is the single-instrument case: an interest-rate
   response to the exchange rate. With FX intervention as a second tool (Fanelli–Straub,
   Itskhoki–Mukhin) the UIP shock could be offset directly, so my value of the FX term is a lower bound.
11. **"Your output gap is the closed-economy gap."** — Correct, and I now also measure it against
   the flexible-price allocation. Ranking unchanged; Peg 3.7× Float, 7.6× Managed (was 4.0×, 10×);
   Managed's advantage over Float falls from 2.5× to 2.1×.
12. **"You overstate pass-through — why not DCP?"** — In a one-foreign-currency SOE, producer-currency
   pricing of imports *is* dollar pricing, so border pass-through is already complete; DCP mainly changes
   exports. What lowers consumer-price pass-through is import prices sticky in pesos or distribution
   margins. Errico (2025), on Chilean data, finds distribution costs alone cut CPI sensitivity to the
   exchange rate by about a third. That is the next model change.
13. **"What about upstream vs. downstream?"** — Moving the import-heavy role onto Services (stickiest,
   downstream) raises the optimized loss by about 12%. The topology sweep (chain worst) is in backup.

Session: **1 hour**. Target: **~30 min prepared talk**, leaving ~30 min for
discussion/Q&A. Script below runs ~23 minutes read at a natural pace; the
extra ~7 minutes is slack for pauses, pointing at figures, and the audience
jumping in mid-slide (expect this most on the Model slides and on the
Results section — see the per-slide notes there, they're written to be
said with confidence, not read).

Each block = what to actually say, in full sentences, one block per slide,
in the current deck order (21 content slides + title, 22 pages). Say it in
your own words once you know it — this is a rehearsal script, not a thing
to read verbatim on the day.

**Data-provenance note, for you, not the audience:** every Results slide
uses the real **Chile calibration**. UPDATE 2026-10-19: the headline slides
(This Paper, Welfare Ranking, Counting the Cross-Sector Term, What Drives Each
Regime's Loss) now use the SAME model as the dissertation
(`open_economy_network_chile.mod`, aggregate export block): output gap + within
+ cross-sector = Float 26.23, Managed 10.97, Peg 107.39 ($\times10^{-4}$); gap +
within only = 25.47 / 10.17 / 102.05. The older sweep slides (Isolating the
Network Channel, openness, risk-premium volatility, etc.) were produced on the
sector-specific-export variant (`open_economy_network_chile_exp*.mod`, Float
25.15, Managed 10.96, Peg 90.45); ranking and mechanism are identical, but the
levels differ slightly — if someone compares across slides, that is why.

---

## Title (0:20)
"Thanks for having me. This paper is about exchange rates and production
networks: how much a central bank in a small open economy should lean against
the exchange rate when firms buy inputs from each other and from abroad. I'll take
about thirty minutes, then I'd love to hear your questions."

---

## Motivation (1:30)
"Let me start with the picture that motivates everything. [point at the
diagram] Firms don't just hire labor — they buy inputs from other domestic
firms. A cost shock to one sector mechanically hits everyone downstream of
it, and then everyone downstream of *them*. That's the production-network
idea, and the closed-economy literature has shown how much it matters for
monetary policy (Rubbo; La'O and Tahbaz-Salehi).

Now add one more fact. Imported inputs are the norm, not the exception — in
Chile's data, Manufacturing spends up to almost twenty percent of its costs
on imports. So when the exchange rate moves, that is not some abstract
macro aggregate. For the firm, it is a domestic cost shock, exactly like a
productivity shock — and it propagates through the exact same network.

Here's the gap. Network models get the propagation right but ignore the
exchange rate. Open-economy models get the exchange rate right but ignore
the network. This paper puts both together, and asks one question: how
much should a central bank lean against the exchange rate — and does the
production network change the answer?"

---

## Literature (1:00)
"Quickly on where this sits. On one side, the closed-economy network
literature — Rubbo, La'O and Tahbaz-Salehi, Pasten-Schoenle-Weber. On the
other side, open-economy macro without a network — Galí-Monacelli,
Schmitt-Grohé-Uribe, Gopinath-Itskhoki. A couple of papers combine network
and open economy — Gnocato-Montes-Galdón-Stamato at the ECB, and especially
Qiu-Wang-Xu-Zanetti, the closest paper: they independently derive an
open-economy divine-coincidence index and also find it breaks down. But
their model is static — no persistence, no UIP, no net foreign assets — and
they don't compare exchange-rate regimes at all. So the gap is: network,
plus open economy, plus an actual regime choice, together. That's what I
do."

---

## This Paper (1:00)
"Here is the thesis, and the rest of the talk is the evidence. How much
exchange-rate stabilization is worth depends on the economy's structure —
its imported inputs, its production network, its price stickiness, and the
mix of shocks it faces. Why? Because once inefficient exchange-rate movements
are a second cost-push channel, the single index that closes the output gap in
a closed network economy no longer does — divine coincidence breaks. What is
left after targeting that index
is a single import-price term, scaled by the economy's total import
intensity: direct plus inherited imports, so the network raises it. So the question is: which structure is crucial, and is the network
one of them? I measure it by the value of an explicit exchange-rate term in
a near-optimal policy rule. Result one: that value rises with network density
against real shocks, from under half a percent to twelve percent; it is about
eleven percent against financial shocks whatever the network; it falls by
thirty to fifty percent without imported inputs or heterogeneous stickiness;
and the network raises the loss of a near-optimal rule by sixty to eighty
percent. Result two, the corners: a peg is sixteen to twenty times worse than
an optimized rule, and Managed beats Float by only three to six percent once
both are optimized. I calibrate to real input-output tables for Chile,
Korea and Czechia — and to my knowledge this is the first paper to put the
network, the open economy and the regime question together."

---

## Households (0:45)
"The household side is a standard small-open-economy setup. Representative
household holds a domestic bond and a foreign bond, and the foreign bond's
return carries a debt-elastic wedge — that's the Schmitt-Grohé-Uribe device
that makes net foreign assets stationary, more on that shortly. Consumption
is CES across home and foreign goods, and Cobb-Douglas across the domestic
sectors. Nothing exotic here — the interesting content starts on the firm
side."

---

## Firms: Technology (0:45)
"Firms in each sector combine labor, domestic inputs from other sectors,
and imports, Cobb-Douglas, and price under monopolistic competition.
Marginal cost is a function of the wage, domestic input prices, and the
imported-input price — which is the exchange rate times the foreign price.
That's the whole point of this slide: marginal cost moves with productivity
*and* with the exchange rate. Two cost-push channels instead of one. And to
be upfront about scope — the theory holds for any number of sectors, but
the quantitative results use three: Resource, Manufacturing, Services,
collapsed from Chile's twelve-sector national accounts."

---

## Firms: Price Setting (1:15)
"Calvo pricing through this network delivers a vector Phillips curve — one
inflation equation per sector, linked to each other through the network.
Here's the one idea to take away from this slide. In the closed economy
only *relative* productivity shocks are cost-push: the rows of the cost-push
matrix sum to zero, and that is why one weighted index can net them out. With
imported inputs the rows no longer sum to zero, and the missing row sum is
exactly the exchange-rate loading, Gamma. The import price raises costs in
every sector at once, so no positively weighted index can net it out: the
divine coincidence breaks whenever firms use imported inputs. Gamma itself is
the network amplifier applied to the import shares — direct plus inherited
imports — plus a wage channel. And if you target the closest analogue of the
closed-economy index, what is left is one term: the economy's total import
intensity, which the network raises, times the real price of imports."

---

## Firms: Production Network (1:00)
"Here's the machinery behind that operator. The Leontief inverse sums
direct and indirect linkages — sector $i$ buying from $j$, who buys from
$k$, and so on. Apply it to consumption shares and you get each sector's
Domar weight — its total weight in final demand, network-adjusted, and
notice this can exceed one for a downstream sector. Apply the same inverse
to import or export shares instead, and you get import or export
centrality — total, not just direct, exposure. You'll see these three
numbers again in a couple of slides, so keep the definitions in mind:
Domar weight, import centrality, export centrality."

---

## Foreign Sector (1:00)
"The exchange rate is pinned down by two conditions: law of one price for
the imported good, and uncovered interest parity. There are actually two
separate objects in that UIP condition, worth keeping apart. The $\psi$
term is a debt-elastic premium — a small, endogenous function of net
foreign assets, the standard Schmitt-Grohé–Uribe device, and it's there
purely for stationarity, so NFA doesn't wander on a unit root. Then,
separately, there's an exogenous shock to the country risk premium
itself — a genuine stochastic innovation, unrelated to the debt level.
That second one is the one that turns out to matter enormously for Peg, in
the shock decomposition later. Net foreign assets accumulate the trade
balance, and exports are genuinely sector-specific — each sector has its
own export equation, its own price, its own scale parameter, calibrated to
match Chile's actual export pattern, which is Resource-heavy. Two channels
into the domestic economy: a cost-push channel — exchange rate into
marginal cost into inflation — and a demand channel — exchange rate into
exports into the output gap into inflation."

---

## Monetary Policy Regimes (0:45)
"Three regimes. Free float: standard Taylor rule on inflation and the
output gap, exchange rate moves freely. Hard peg: the exchange rate is
fixed, full stop — the interest rate becomes whatever's needed to keep it
fixed; it isn't chosen for stabilization at all. Managed float: same Taylor
rule, plus a term that leans against exchange-rate movements. Notice Float
and Peg are really the same rule family at two extremes — $\phi_s$ equal to
zero, or $\phi_s$ going to infinity. Managed sits in between."

---

## Equilibrium System (1:00)
"Putting it together: the Phillips curve I just showed, an IS curve with an
extra term for the real exchange rate, the UIP condition, and the policy
rule, which takes one of those three forms depending on the regime. Seven
shocks drive everything from here on: TFP in each of the three sectors,
import price, foreign demand, export price or terms-of-trade, and the risk
premium — each a persistent AR(1), one-percent standard deviation, all the
same size. That's the full list you'll see broken down in the shock
decomposition later — worth remembering that none of them is calibrated
bigger than the others."

---

## Calibration: Chile Data (1:00)
"Calibration. Three sectors — Resource, Manufacturing, Services — collapsed
from Chile's twelve-sector national input-output table, Banco Central de
Chile. Labor shares, import shares, consumption shares, export shares:
straight from the data. Stickiness from the literature, euro-area
price-change frequencies — no Chile-specific price microdata exists, so
that's a genuine, acknowledged limitation, not hidden. Then the key
mechanism parameters: $\psi$, the debt-elastic NFA stabilizer, and the
three Taylor-rule coefficients. To be precise about $\psi$: it's calibrated
small on purpose, purely to pin down a stationary steady state — it's the
*exogenous risk-premium shock*, a separate object, that turns out to matter
a lot, in the shock decomposition later. Everything else — discount factor,
risk aversion, elasticities — standard literature values, nothing
paper-specific."

---

## Network Properties: Import & Export Exposure (1:00)
"One picture before the results. [point at the chart] For each sector,
three network objects: Domar weight, import centrality, export centrality —
next to their raw, non-network-adjusted counterparts. The point of this
chart: the network amplifies exposure well beyond each sector's direct
share. Import exposure roughly doubles for every sector once you count
indirect, network-propagated exposure, not just each sector's own imports.
Keep this picture in mind — it's the reason a sector's own trade share
turns out not to predict its welfare cost later on."

---
---

# RESULTS SECTION — the core of the talk

**General advice for this block:** these eight slides are where the
audience decides whether the paper is right. Each one below is written with
the *causal story*, not just the number, because that's what survives
questions. Say the ranking once, early, and then spend your words on *why*,
not on re-reading bullet points the audience can already see.

---

## Welfare Ranking at the Baseline Rule (1:30)
"Here's the headline. [point at the chart] At the common baseline rule,
Managed beats Float, which beats Peg by a wide margin — 10.97, 26.23,
107.39, times ten-to-the-minus-four, adding up all three terms of the welfare
formula. (Flag now that Managed's edge over Float shrinks to three-to-six
percent once both rules are optimized — a later slide.)
Two things to notice beyond the ranking itself. First, look at *what*
drives each regime's loss — the bars split it into the output gap in red,
within-sector price dispersion in blue, and the cross-sector term in green.
Float and Managed's losses are almost entirely price dispersion — 92 and 78
percent — sticky prices failing to adjust uniformly, concentrated in Services.
Peg's loss is mostly the output gap instead — 74 percent — a completely
different failure mode. The cross-sector term is small everywhere, three to
eight percent on top. Second — and this is the paper's second
result, not just the first — without the network at all, the same ranking
survives, but every regime's loss is half to two-thirds smaller. So the
network isn't just decoration on top of an open-economy story; it's roughly
doubling the stakes of getting the FX regime right. I'll show you exactly
why in a few slides."

---

## Counting the Cross-Sector Term (1:15)
"Christian's last comment after the first round: 'I really need to count
for that,' about a piece of Rubbo's welfare formula I'd been flagging as
missing — the between-sector term, relative-price misallocation across
sectors, as opposed to the within-sector dispersion I'd already built. So
I actually built it. The key move: both of this model's cross-sector
aggregators — how households combine consumption across sectors, how
firms combine inputs across sectors — are Cobb-Douglas. Cobb-Douglas has
an elasticity of substitution of exactly one, by the definition of the
functional form, not an estimate. That collapses Rubbo's general formula,
which needs a whole matrix of cross-sector substitution elasticities I'd
have had to make up, into something I can actually compute: a weighted
variance of the markup gap across the three sectors. I added that markup
gap as a reporting variable to the model — doesn't change anything else,
it's a pure definition — reran the three regimes, and did the sum.
Answer: it adds three to eight percent on top of what I already had (3.0 for
Float, 7.9 for Managed, 5.2 for Peg). [point at the right-hand table] And here
it is by shock: under Float and Managed it comes from Services and
Manufacturing productivity; under Peg, from the risk premium and the import
price — 76 percent of it.
Real, not zero, but small — and the ranking doesn't move at all. So the
honest update is: I was missing a term, now I'm not, and it doesn't
change the story, it just makes the accounting complete. I want to flag
one caveat honestly — the domestic-versus-import piece of this uses the
outer nest's elasticity as a stand-in for the exact cross-elasticity in a
nested CES structure, which is a standard practical shortcut, not an
exact derivation."

---

## What Drives Each Regime's Loss? (1:30)
"What's actually driving these numbers, shock by shock — and which part of
the welfare formula each shock hits. [point at the three panels] All seven
shocks are kept separate, including the three sectoral productivity shocks,
and each bar is split into the three terms of the welfare formula: output
gap in red, within-sector price dispersion in blue, the cross-sector term in
green. I get each bar by switching off the other six shocks and re-solving,
so the pieces add up exactly. For Peg, one shock explains three-quarters of
the loss — 75 percent: the exogenous country-risk-premium shock from the
Foreign Sector slide, not the small debt-elastic stabilizer. And it hits the
output gap: 81 percent of Peg's output-gap term. The import-price shock and
Services productivity add about ten percent each; the export price — the
terms-of-trade channel — is two percent. This isn't because I gave the
risk premium a bigger kick: all seven shocks have the same size, one percent.
It's structural: a peg removes the exchange-rate buffer, so the shock goes
straight into the interest rate and the output gap. For Float it's
completely different: sectoral productivity is 91 percent of the loss —
Services alone is 75 — and it is almost all blue, price dispersion. The
risk premium is only eight percent of Float's loss, but it is 94 percent of
Float's small output-gap term. Managed sits in between: Services
productivity 61 percent, Manufacturing 18, the import price ten, the risk
premium eight. And the cross-sector term, in green, is small everywhere and
follows the same shocks as the within-sector term. This is not a
terms-of-trade story — if someone asks about Galí-Monacelli here, the
answer is: their model has complete markets and no risk-premium channel at
all, so this mechanism couldn't exist in their setup to begin with."

Q&A: "Why does the risk premium matter so little for Float's total but so
much for its output gap?" Because Float's loss is dominated by sticky-price
dispersion from TFP, which dwarfs everything; the output gap itself is tiny
under Float, and the risk premium is nearly all of it.

---

## How Much Does Peg's Loss Depend on the Risk-Premium Shock? (1:15)
"I want to show you something uncomfortable, because it should be said
plainly rather than buried. The last slide showed risk-premium driving
seventy-five percent of Peg's loss. That shock is calibrated at one
percent standard deviation — same as every other shock in the model. So
the natural question is: how much is that one number doing? [point] If I
switch the risk-premium shock off entirely, Peg is only 1.08 times
Float, so it is essentially a weak float. The peg's large disadvantage
rests on this one shock. At half strength Peg is about twice Float's
loss; at the baseline, four times; at three times the baseline,
seventeen times. Managed stays cheapest the whole way and its ratio to
Float hardly moves. So how big is the shock really? I take that to the
data in a few slides: the sovereign spread gives a lower bound of 0.1%,
and matching Chile's exchange-rate volatility gives 1.1 to 1.4%. The
ranking survives across that range; the margin is what the data have to
pin down."

[Figure on this slide is from `figs/make_rp_vol_current.py`, on the
paper's model; the older figure was on the sector-specific-export variant
and showed 0.95 / 1.7 / 3.6 / 14.5×.]

---

## Isolating the Network Channel (1:00)
"Does the network's effect scale *continuously*, or was the ON/OFF
comparison a special case? [point] This scales all six cross-sector
$\Omega^H$ entries by a density dial, $\rho$ — one is the real calibration,
zero means each sector only uses its own output and imports, no domestic
cross-buying. Losses rise monotonically with density in every regime, and
Managed stays best throughout the whole range. So the previous slide's
ON/OFF comparison wasn't a special case sitting at some knife-edge — it's
one point on a smooth, monotonic curve."

---

## How the Network Amplifies Shocks (1:30)
"Now the mechanism — why does the network do this at all? [point at table]
Peak impulse response, network on divided by network off, for two shocks
across all three regimes. Read it this way: less than one, the network
shrinks that peak; greater than one, it amplifies it. One-line summary: the
network dampens the inflation peak everywhere, but amplifies the
output-gap peak, in every single cell of this table. This is not the
network inventing new volatility from nothing — it's redirecting it.
Here's the intuition: more network density means a cost shock cascades
through more firms before it becomes a final price, and each of those firms
is only partially sticky, so some of the shock gets absorbed into markups
at every hop instead of passed into prices. That flattens the aggregate
Phillips curve — prices respond less to a given disturbance. But the
disturbance still has to be resolved somewhere, because markets still have
to clear — so with prices responding less, *quantities* have to move more.
That's the redirection: sharper on paper as a smaller price response, but
it shows up as a bigger output swing. Read the two extremes: import-price
hits Peg hardest, no FX buffer at all; risk-premium hits Float hardest, and
Managed blocks that one almost entirely — essentially no amplification,
zero point nine eight."

---

## Why Services? Direct vs. Indirect Import Exposure (1:15)
"Christian's question after the last presentation: Services is the
stickiest sector and has the *lowest* direct import share — so why does it
end up carrying most of the network's welfare cost? [point at left panel]
This decomposes each sector's total import exposure — the object that
governs FX pass-through — into a *direct* part, just its own import cost
share, and an *indirect* part, imports it inherits by buying from other
domestic sectors. At zero network density that indirect part is exactly
zero by construction. As density rises, it grows — and for Services, it
ends up being 41% of its *total* exposure, almost as large a share as
Resource's 50%, even though Services' total exposure is the smallest in
levels. [point at right panel] So Services looks insulated only if you
look at its own import bill. Once you follow the network — it buys 5.8% of
its cost from Manufacturing, the most import-intensive sector in the
economy — a meaningful chunk of whatever FX shock hits Manufacturing
shows up on Services' books too. And because Services can't reprice
quickly — that's the stickiness — whatever cost-push it inherits this way
doesn't clear in a quarter, it lingers: its inflation is the single most
persistent series in the model, autocorrelation around 0.82. Rigidity
doesn't create the exposure, the network does that; rigidity is what turns
a transient inherited shock into a persistent one."

---

## Which Channel Actually Drives Services' Exposure? (1:30)
"After the last talk, Christian wasn't even sure which story he meant —
was it the import network, or something about the peg forcing a monetary
stance that's just wrong for a big sticky sector, or was rigidity beside
the point and it's really just about size? Turns out the honest answer is
all three, and they compound rather than compete. [point left] This is
Dynare's own variance decomposition of Services' output gap, by shock —
not my construction. The import-price channel, the network story from the
last slide, is real but it's *secondary* — two to twenty-two percent of
the variance depending on regime. What actually dominates is the
risk-premium shock — a purely aggregate, financial shock with no import
content in it at all — sixty-three percent under Float, seventy-eight
percent under Peg. [point right] So why does a non-import shock land so
hard on Services specifically? Because of its Domar weight — how central
it is as a supplier to final demand — and that weight is ninety-two
percent already there before the network is even switched on, just from
Services being a huge share of consumption and reusing a lot of its own
output as an input. The cross-sector network adds another nine percent on
top. Compare that to Resource, where the network more than doubles its
weight from a tiny base. So: size explains who gets hit by a generic
shock, rigidity explains why that turns into a lot of welfare cost once it
lands, and the network's role is smaller and more indirect than the first
slide might have suggested on its own — it amplifies an already-large
sector rather than being the primary reason Services is exposed at all."

---

## Persistence, Not Just Size: Why UIP Losses Are So Large (1:30)
"Christian had another comment I want to address directly: persistence of
inflation leading to higher cost, and how that connects to why the UIP
welfare loss is so large. He's right, and I can show you exactly how much
it matters. [point] This is the risk-premium shock's persistence,
crossed with network density. Variance of an AR(1) process scales as
sigma-squared over one minus rho-squared — that's mechanically convex,
not linear. Moving persistence from zero to 0.4 to the calibrated 0.8
raises Peg's loss only gradually. But going from 0.8 to 0.95 — a change
of 0.15 — explodes it five-fold. That's not a bigger shock, it's the
*same* shock lasting longer. And this is exactly the same logic as
Services' own inflation persistence from a few slides back — a rigid
sector hit by a persistent shock doesn't get one bad quarter, it gets a
slow-moving elevated path, and the welfare metric, which is a variance,
prices in the whole path, not just the peak. I want to flag one honest
caution here: at persistence 0.95 I'm right up against a near-unit-root
region, and combined with this model's already-near-unit-root net
foreign asset dynamics, the linear solution starts behaving oddly — at
that one point, and only that one point, having the network on actually
*lowers* Float's loss, which is the opposite of every other result in
this deck. I think that's a numerical fragility symptom near the
knife-edge, not real economics, and I'm flagging it rather than hiding
it. Below 0.8, everything is well-behaved and the persistence story holds
cleanly."

---

## Does the Optimal Managed-Float Response Depend on the Network? (1:15)
"Christian's other question: if the network changes welfare *this* much,
maybe it also changes what the *right policy parameter* is, not just how
costly it is to get wrong. [point at figure] Same welfare-minimizing
$\phi_s$ search as the appendix slide, but now repeated at three network
densities instead of just the baseline. And the answer is yes — the
optimal $\phi_s$ moves: 0.15 with no network, 0.20 at baseline, 0.30 once
the network is twice as dense. That's monotonic and economically sensible
— more network density means more of a shock reaches you indirectly, so
leaning harder against the exchange rate pays off more. But look at the
shape of each curve near its own minimum — it's flat, within two or three
percent across a pretty wide range. So the finding is real: the network
does shift the optimal parameter, not just the loss level. But practically,
being close to right matters far more than being exactly right — you don't
need to know your network density to three decimal places to run a good
managed float."

---

---

## Network Exposure & Sector Welfare Preferences (1:15)
"Do different sectors actually want different regimes? [point at tables]
Short answer: no — every sector, on its own, ranks Managed below Float
below Peg, same as the aggregate. Nobody disagrees with the ranking. What
differs enormously is the *size of the stakes*. Resource barely notices —
all three regimes are cheap for it. Manufacturing has a real but moderate
stake. Services' stake in avoiding a peg is enormous, and it's mostly
network-driven: its output-gap cost goes from about nine to about
thirty-five once the network is switched on. So the heterogeneity in this
paper isn't about *which* regime is optimal — it's entirely about *how
much* each sector has riding on getting it right."

---

## Import Openness & Import Concentration (1:00)
"Two more dimensions of trade structure, and this is where Peg and Float
actually start behaving very differently from each other. [point] Sweep how
open the economy is to imports overall, and how concentrated that exposure
is across sectors. Ranking survives throughout, but look at the direction:
more overall import openness *narrows* the Peg-Float gap — Peg's loss
falls, Float's rises. Here's why: under a peg the exchange rate never
moves, so the direct FX-cost-push channel is switched off regardless of how
big import shares get — Peg can't use it, so more imports can't hurt it
through that channel. What imports *do* to Peg is shrink the labor share,
which flattens the whole Phillips curve a little and slightly helps. Under
Float, the exchange rate genuinely moves every period, so bigger import
exposure means every FX movement now carries a bigger cost-push punch —
Float's own stabilization tool gets more expensive to use. Concentration is
the opposite: same total openness, just less evenly spread across sectors,
and that specifically *widens* the gap and hurts Peg. So it isn't import
volume that's dangerous for a peg — it's how concentrated that exposure is."

---

## Export Openness & Export Concentration (0:45)
"Same exercise on the export side, different mechanism entirely. Exports
don't touch the cost side of the model at all — scaling the export
parameter doesn't change any cost share, so it never touches the Phillips
curve. It's a pure demand-side channel: a bigger, more price-responsive
export sector is a real buffer, letting relative-price shifts reallocate
demand internationally instead of through the exchange rate. Every regime
benefits from more of this buffer, but Peg benefits most, because Peg is
the one regime with no FX-based stabilizer at all — bigger exports are a
partial substitute for the margin it structurally lacks. Concentrating
exports toward the flexible-price sector, Resource, helps Peg a little more
and mildly hurts Float and Managed. Bottom line: the export side matters
much less than the import side, and it pushes all three regimes the same
direction instead of pulling Peg and Float apart."

---

## Robustness: South Korea & Czechia (0:45)
"Does this hold outside Chile? [point] Same exercise, two more real
input-output calibrations, South Korea and Czechia. Same ranking every
time — Managed below Float, well below Peg. Korea's numbers are higher
across the board — denser network, higher import exposure — which is
itself more evidence this is a network story, not a Chile-specific quirk."

---

## Full Native Resolution: Same Ranking, Bigger Margin (1:00)
"One more check: everything so far collapses each country to three sectors.
[point] Here I re-solve at each country's full input-output resolution --
12 sectors for Chile, 33 for Korea, 81 for Czechia. The ranking is exactly
the same: Managed, then Float, then Peg far behind. What changes is the
margin -- Peg's loss relative to Float goes from about three or four times
to seven to ten times. But look at *why*: Peg's loss barely moves, within
six percent. It's Float and Managed that get cheaper."

---

## Why the Margin Grows: Diversification of Sectoral Shocks (1:00)
"The risk-premium shock is one aggregate financial shock -- it enters
through UIP once, however finely I slice the real side -- so Peg's loss
doesn't depend on N. Float's loss is mostly sectoral productivity shocks,
and with every sector getting the same one percent volatility, many small
independent shocks diversify -- the Gabaix granularity argument. The sum of
squared Domar weights falls to roughly a tenth to a quarter. [point] As a
test I scaled sectoral volatility back up to match the three-sector
aggregate: Float and Managed jump several-fold, Peg's output-gap term
moves under seven percent. The test over-corrects, so read it as an upper
bound. The honest caveat: the *level* of Float and Managed losses depends
on a shock-volatility normalization no IO table pins down, so the exact
Peg-to-Float ratio needs an estimated risk-premium process and estimated
sectoral volatilities.

Q&A: "Is this a reversal?" No -- ranking identical in all three countries.
"Why is Peg unchanged?" Its loss is the aggregate risk-premium channel.
"Is the 10x ratio a result?" No; it is a joint product of two
un-estimated normalizations -- the ranking is the result.

---

## Optimal FX Weight: With vs. Without the Network (1:15)
"This is the question Christian and Adam asked: what's the optimal weight on
the exchange rate, and does it depend on the network? [point] I optimize the
whole rule jointly. The optimum is very aggressive on inflation -- close to
strict targeting of the divine-coincidence index -- and the exchange-rate
term is a small correction on top. How much it's worth depends on the shock.
Against real shocks, the network is what makes it worthwhile: nearly
worthless with no network, twelve percent of the loss with a dense one,
optimal weight rising from 0.1 to 1. Against the risk-premium shock the
network is irrelevant -- the shock moves the exchange rate directly, and
leaning against it is worth about eleven percent whatever the network.
At baseline shock sizes the gain is only three to eight percent, and the
loss is flat in the weight, so I'd stress the value, not the exact number."

---

## Regimes at Optimized Rules: What Survives (1:00)
"This changes how I'd read my own headline. The 'managed beats float by
2.5 times' result compared a weak float rule with an exchange-rate term that
was partly substituting for the missing inflation response. [point] Optimize
both, and managed beats float by three to six percent. What survives is the
peg: sixteen to twenty times worse than an optimized rule, with or without
the network, and still four times worse with the risk-premium shock off,
because a peg gives up the policy rate against real shocks too.

Q&A: "So is managed float pointless?" No -- never hurts, helps most with a
dense network or big UIP shocks. "Why does the network matter for real shocks
only?" The DC index cannot remove the exchange-rate cost-push; its size is
w'Gamma, which grows with inherited imports. UIP shocks hit the exchange rate
directly. Christian's two-sector example is the intuition: exposure is
inherited through suppliers. Full crib sheet: framework_anatomy.pdf.

---

## Disciplining the Shock Process with Chilean Data (1:15)
"One thing I was uncomfortable with all along: every shock had the same one
percent standard deviation, because I had no target. So I took Chilean and
world data. [point at the table] For the risk premium I get three numbers.
The Chile–US ten-year spread is persistent, rho of 0.9, but small — about
0.1 percent: a lower bound, because it only measures the sovereign premium.
The ex-post UIP wedge is about 4.8 percent: an upper bound, because it's
mostly exchange-rate forecast error. The number I use is the one that makes
the float model reproduce the observed volatility of the exchange rate,
5.1 percent a quarter — that's 1.1 to 1.4 percent. So my baseline one
percent was not an outlier. The real shocks are another story: sectoral
productivity from the Groningen database implies several times one percent,
and the same for copper and import prices. Labor productivity overstates TFP
volatility, so I also run a half case.

Q&A: "Is this an estimate?" No — it's moment matching, not structural
estimation; that's on the next-steps slide. "Why copper times one half?"
Roughly half of Chile's goods exports; it's an approximation and I say so."

---

## Ranking at Data-Based Shock Sizes (1:15)
"Here's what happens to the ranking. [point at the three panels] Loss by
regime against the size of the risk-premium shock, for the baseline real
shocks and the two data-based sets; the dotted line is the sovereign-spread
value, the grey band the volatility-matched range. Four things. The ordering
Managed, Float, Peg holds in all 24 scenarios — 72 solves — so the ranking
does not depend on how I calibrate the shocks. The levels do: Float and
Managed losses rise two to eight times with data-sized real shocks. Peg's
disadvantage is a range, not a number: Peg over Float is 13.5, 6.7 or 2.0
at the matched risk premium, depending on how big the real shocks are, and
only about 1.1 to 2.9 at the tiny spread value. And the risk premium is 94,
61 or 47 percent of Peg's loss. So 'Peg is ten times worse' — I would now say
'two to fourteen times'."

---

## Does Structure-Dependence Survive Data-Based Shocks? (1:15)
"A fair objection to everything so far: those numbers use one-percent shocks.
So I redo the exercise with shock sizes from the data — three real-shock
sets, three risk-premium sizes, four network densities, forty scenarios.
[point at the table] Read each row left to right: network density going up.
Against real shocks the value of the exchange-rate term rises steeply with
density in every shock set: twelve percent at one and a half times Chile's
density in the baseline set, ten-point-seven with full productivity
volatility, three-point-eight with half. With the volatility-matched risk
premium it still rises — one-and-a-half to four, point-eight to eight — and
is flat only where the financial shock dominates, in the baseline set. So the
structure-dependence survives. What changes is the level: at Chilean density
it is one to four percent in the benchmark data case — modest. Two more
facts: going from no network to the Chilean network raises the loss of a
near-optimal rule by sixty to eighty percent; and if the central bank's
inflation response is weaker — phi-pi of five instead of twenty — the
exchange-rate term is worth eleven to thirty-five percent.

Q&A: "Why does the level differ across real-shock sets?" It is a ratio: it
depends on how big the shocks that load on the exchange rate are relative to
the rest. I have not decomposed it further."

---

## Which Structure Is Crucial? (1:15)
"Putting it together. [point at the table] Each row removes or changes one
structural feature; the columns are baseline shocks, data-based shocks, and
data-based shocks with a weaker inflation response. Imported inputs are the
necessary condition: without them the value falls forty, fifty-two and
seventy-seven percent. The network scales it: from no network to one and a
half times Chile's density the value goes up by about two-and-a-half times in
all three columns. Heterogeneous stickiness is second order — it matters, but
less. And the shock mix matters: financial shocks make the term valuable
whatever the network, real shocks only through it. I want to be honest about
scale. At a good inflation response this is a correction worth one to twelve
percent of the loss — not a first-order determinant of welfare. The
first-order choice is the regime: a peg is sixteen to twenty times worse. So
the answer to 'does accounting for the network matter?' is: yes, it changes
how much exchange-rate stabilization is worth and how big the loss is — but
it does not overturn the case against the peg."

---

## Does the Model Match Chile? Validation (1:15)
"A weaker but more direct check: does the model reproduce moments I did not
calibrate to? [point at the table] It passes one: inflation volatility, 0.94
percent against 0.96 in the data, not targeted — and that is better with
the data-sized real shocks than with one percent. It fails on co-movement:
the correlation between depreciation and inflation is 0.63 in the float
model against 0.35 in the data, impact pass-through is 0.12 against 0.065,
and the policy rate is twice as volatile as in the data. The Managed regime
matches impact pass-through but understates the volatilities; neither is
meant to be Chile's actual rule. My reading: the data show more disconnect
between the exchange rate and prices than my model, which is what
import prices sticky in pesos or distribution margins would give — lower
pass-through, and so a smaller value for an explicit exchange-rate term. That is the
first extension I would do.

Q&A: "Does this overturn the ranking?" No — the validation is of moments,
not of the regime comparison, which no single country can test."

---

## Robustness: Is Indirect Exposure a General Pattern? (1:00)
"Adam asked whether the Services story — low direct import, high indirect
import — is a general downstream-sector pattern or a one-off. Honestly:
with only three sectors this is a weak test, and I want to say that
plainly rather than oversell a correlation from nine data points. [point]
Pooling all three calibrations, three sectors each, there's a moderate,
noisy relationship between how much a sector sources domestically and how
much of its import exposure is indirect. What I can say with more
confidence, because it holds in Chile, Korea, and Czechia separately, not
just pooled: Services sources the *least* domestically of any sector in
every single one of these calibrations, and yet still picks up a large
share of its exposure indirectly — because the little it does buy
domestically is concentrated in Manufacturing, the most import-heavy
supplier, not spread evenly across sectors. So it's not the *volume* of
domestic sourcing that predicts inherited exposure, it's *who you buy
from*. That's a real, consistent pattern across three independent
datasets, even if I can't yet call it a general law — that needs a
properly disaggregated calibration, which is on the list as a next step,
not something I have today."

---

## Conclusion (1:30)
"Let me close with five points.

One: structure determines how much exchange-rate stabilization is worth.
Imported inputs are the necessary condition; the network scales it — the
value rises from under half a percent to twelve percent for real shocks as
density rises, is about eleven percent for financial shocks whatever the
network, and the network raises the loss of a near-optimal rule by sixty to
eighty percent. Stickiness is second order.

Two: be honest about scale. The exchange-rate term is a correction, worth one
to twelve percent of the loss at a good inflation response, and more if the
inflation response is weak. With data-based shocks it is one-and-a-half to
four percent in the benchmark case, with the same dependence on density.

Three: the regimes. A peg is far worse — sixteen to twenty times an optimized
rule, two to fourteen times a float depending on the risk premium — because
of the financial UIP shock, not terms of trade. Managed beats Float by only
three to six percent once both are optimized.

Four: this is robust across three real-data calibrations, a second-order
solution, and full native resolution, where the peg's loss is invariant and
the float's falls with diversification.

Five: against Chilean data the model matches inflation volatility but
overstates the link between the exchange rate and prices — so
sticky import prices or distribution margins are next.

Thank you — happy to take questions."

---

## Limitations and Next Steps (0:45)
"Where this stands, honestly. The shocks are disciplined by moments, not
estimated; a structural estimation is next. The network is domestic only —
a cross-border multi-sector calibration, like Qiu and coauthors' WIOD one, is
the other big step. Border pass-through is complete; the validation points
to import prices sticky in pesos or distribution margins first. And the optimal-rule exercise should be
redone at full resolution and under the estimated shocks, and ideally with
fully optimal policy. One data note: the Chile three-sector numbers come from
an earlier table vintage; with the archived 2008 table the ranking is
identical and levels move by at most twelve percent."

---

## Timing check
(2026-10-19: the deck now has 38 pages; the new slides — Disciplining the Shock
Process, Ranking at Data-Based Shock Sizes, Validation, Limitations — add
about 4 minutes. For a 30-minute slot cut the robustness-extension slides
before the new ones: Import/Export Openness and Indirect-Exposure robustness.)
Read the whole script once, out loud, before the day — target 23 minutes.
If you're running long, the first cuts should be the second half of
"Firms: Price Setting" and "Firms: Production Network" (the audience can
absorb the punchline without the full derivation walk-through) — never cut
into the Results section, that's the part they came for.

---

## Post-talk feedback (2026-07-22, Christian & Benny) — what changed and what to watch

Two new Results slides added, both live in the main deck (not gated behind
the currently-uncommented-out appendix `\input`):
**"Why Services? Direct vs. Indirect Import Exposure"** and **"Does the
Optimal Managed-Float Response Depend on the Network?"** — see their notes
above, inserted right after "How the Network Amplifies Shocks" and "Isolating
the Network Channel" respectively.

**Christian's two points, and what actually answers them:**
- *"Services is rigid + low import, but buys from Manufacturing which has
  high import — with/without network comparison of how rigidity and import
  intensity interact."* → the new import-exposure-decomposition slide:
  Services' total import centrality $M_i$ splits 59% direct / 41% indirect;
  indirect is mechanically zero at $\rho{=}0$ and grows with density. This
  is a **pure accounting decomposition of the network object already used
  everywhere else in the deck** ($M_i$ is the same import-centrality vector
  on the "Import Openness" slide), not a new model.
- *"How does the optimal regime parameter change with/without network — if
  welfare changes so much, maybe the parameter is quite different too."* →
  the new $\phi_s$-vs-$\rho$ slide: $\phi_s^*=0.15/0.20/0.30$ at
  $\rho=0/1/2$. Confirms his hypothesis directly — this required 36 fresh
  Dynare solves (`code/sweep_phi_s_netdens_chile.m`,
  `code/drive_phi_s_netdens_chile_sweep.sh`), not just relabeling existing
  output.

**What to be careful about if asked (caveats behind these two new slides):**
1. **$\rho=0$ is not "no trade with these sectors," it's "no domestic
   cross-sector cost share."** Scaling $\Omega^H$'s off-diagonal by $\rho$
   forces $\alpha_i$ (own value-added/labor share) to absorb the freed-up
   cost share so shares still sum to one (`sweep_netdens_chile.m`,
   `sweep_phi_s_netdens_chile.m`). So $\rho=0$ answers "what if this sector
   used only labor and imports as inputs," not "what if these specific
   trade relationships vanished and nothing replaced them." Both are
   defensible counterfactuals, but they're not the same question — say
   this explicitly if a referee-type question probes what $\rho=0$ "means."
2. **Found and fixed a latent bug while building this**: the *existing*
   `analysis_netdens_chile.py` (behind `figs/isolating_network.pdf`, "Isolating
   the Network Channel" slide) computed welfare using $\lambda_{D,i}$ fixed
   at its $\rho{=}1$ value for *every* $\rho$ in the sweep — but
   $\lambda_D=\bm\beta^{H\top}(I-\Omega^H)^{-1}$ is itself a function of
   $\rho$. Corrected version:
   `code/network_exposure_decomposition.py` (closed-form $\lambda_D(\rho)$,
   validated against Dynare's own `LAMBDA_D_i` output to <1% at $\rho=1$)
   and `code/analysis_netdens_chile_v2.py`. Effect: **the network welfare
   premium is understated in the current `isolating_network.pdf`**, not
   overstated — e.g. Float's premium (loss at $\rho{=}1$ minus $\rho{=}0$)
   is +\$3.6$ under the old fixed-$\lambda_D$ calc vs +\$6.1$ corrected
   ($\times10^{-4}$), about 70% bigger. Ranking and monotonicity are
   unaffected; exact levels on that specific slide are a slight
   underestimate. Worth regenerating that figure before a paper draft;
   didn't touch it for this revision since it doesn't change any
   conclusion, just a magnitude.
3. **Same "optimal simple rule, not Ramsey" caveat as the existing appendix
   $\phi_s$ slide applies here too** — this is the best $\phi_s$ *within*
   the fixed linear rule $\hat\imath_t=\phi_\pi\pi_t^{DC}+\phi_y\tilde
   y_t+\phi_s\log S_t$, on a 12-point grid, not a continuous or
   unconstrained optimum. "$\phi_s^*=0.30$ at $\rho=2$" means 0.30 beat its
   grid neighbors (0.20, 0.40), not that 0.30 is exact to the third decimal.
4. **This has not been crossed with the $\psi$ (risk-premium elasticity)
   sweep** flagged in `CLAUDE.md`'s future-extensions list — the risk-premium/
   UIP channel is untouched by $\rho$ in this exercise (it doesn't run
   through $\Omega^H$ at all), so the $\phi_s^*(\rho)$ result should be read
   as "robust to network density," not yet "robust to every calibration
   knob." Don't overclaim this in Q&A as the final word on $\phi_s$
   robustness.
5. **New MATLAB/Python artifacts, for reproducibility**: 
   `code/sweep_phi_s_netdens_chile.m`,
   `code/drive_phi_s_netdens_chile_sweep.sh`,
   `code/network_exposure_decomposition.py`,
   `code/analysis_phi_s_netdens.py`,
   `code/analysis_netdens_chile_v2.py` → `results/phi_s_netdens_chile_sweep.csv`,
   `results/phi_s_netdens_chile_welfare.csv`,
   `results/import_exposure_decomposition.csv`,
   `results/netdens_chile_welfare_v2.csv` →
   `figs/phi_s_netdens.pdf`, `figs/import_exposure_decomposition.pdf`.

**Christian's follow-up reply (undated, appended to
`speech_feedback_20260722.txt`) — confirms the existing slide, no deck
change needed:** He sent a concrete 2-sector numeric example to make sure
his indirect-exposure point had landed: Sector 1 (no direct imports, sticky
prices) buys 55 from Sector 2 (imports 50, flexible prices) out of a
30-labor + 55-from-S2 cost base; a 10% FX shock hits S2's price, so S1's
marginal cost rises by $0.10 \times 55/(30+55) \approx 6.47\%$ purely
*through the network* — S1 has zero direct FX exposure by construction, so
without the IO table you'd wrongly conclude the shock has no effect on its
markup. **This is exactly the mechanism the "Why Services? Direct vs.
Indirect Import Exposure" slide already shows with real Chile numbers**
(Services: 41% of its total import centrality $M_i$ is indirect, inherited
from buying 5.8% of its cost from Manufacturing) — his toy example is the
2-sector, hand-computable version of the same $M_i(\rho) = [(I-\rho\,
\Omega^H_{\text{off-diag}})^{-1}\Omega^F\mathbf{1}]_i$ object. **Useful as a
ready-made Q&A answer** if anyone asks "can you show me a simple example of
indirect exposure without the full model" — walk through his S1/S2 numbers
first, then point to the real Chile decomposition as "the same calculation,
9 sectors instead of 2, done automatically by the linear algebra." No slide
edit needed; the mechanism is already correctly represented.

**Benny's point — not yet acted on, flag for next revision:** "go through
mechanics, shocks, and model intuition, then show welfare." Right now
Results *opens* with the welfare-ranking slide (numbers first), and the
mechanism slides ("How the Network Amplifies Shocks," the new
import-exposure-decomposition slide, "Network Exposure & Sector Welfare
Preferences") come *after* it. Reordering the whole Results section to lead
with mechanism and land on welfare as the payoff is a bigger, riskier edit
(slide-count/appendix numbering, transitions, timing script) than the two
additions above, and wasn't done here under the July 22 deadline. For the
next pass: candidate reordering is Network Properties (already early, stays)
→ How the Network Amplifies Shocks → the two new mechanism slides → THEN
Welfare Ranking / Shock Decomposition / Isolating the Network Channel /
$\phi_s$-vs-network as the payoff sequence. Worth 15 minutes with a fresh
eye before the next external presentation, not urgent for this internal
revision.
