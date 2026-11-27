# Deliverables: everything to open, send or present

| File | What it is |
|---|---|
| `1_paper.pdf` | The paper (draft for supervisors). Self-contained: the introduction has the question, main findings, a results-at-a-glance table and a "how to read the numbers" guide, so no separate cover note is needed. |
| `ExchangeRates_ProductionNetworks_draft.pdf` | Working draft (34 pp. incl. references): intro, literature, model, theory with proof sketches, calibration, results, robustness, data comparison, policy implications and conclusion. Less polished than the full paper. Source: `working_draft.tex`. |
| `ExchangeRates_ProductionNetworks_slides.pdf` | Seminar deck for 2 Dec 2026, 4:3, single-column, 31 main + 11 backup slides (question, model, impulse responses to each shock by regime, propositions, regimes and the peg's margin, value of FX stabilization, structural features, upstream vs downstream imports, the wrong output gap, conclusion with policy implications). Slide order in `presentation_structure.txt`. Source: `draft_slides.tex`. |
| `2_presentation_Dec2.pdf` | Slides for the Bonn internal seminar, 2 Dec 2026 (main slides + backup) |
| `3_speech_notes.md` | Run sheet with timings, talk script, hard-question answers |
| `3b_supervisor_talking_points.md` | Open points to raise with supervisors in person (removed from the working draft) |
| `4_framework_anatomy.pdf` | 6-page "what each model piece does" crib sheet |

These are **copies**. Edit the sources in the repo root (`dissertation.tex`,
`soe_fx_presentation.tex`, `speech_notes.md`, `framework_anatomy.tex`), then refresh this folder with:

```
bash update_deliverables.sh
```

That recompiles everything and overwrites the copies here. `LAST_UPDATED.txt` shows when that last ran.
(The old 2-page cover note, `cover_note.tex`, is retired: its content now lives in the paper's introduction.)
