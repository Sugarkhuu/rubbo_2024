#!/usr/bin/env bash
# Rebuild the paper, deck and framework note, then copy the finished files into deliverables/.
# Run from Git Bash in the repo root:  bash update_deliverables.sh
set -e
cd "$(dirname "$0")"
for f in dissertation working_draft draft_slides draft_slides_backup soe_fx_presentation framework_anatomy density_note; do
  if [ -f "$f.tex" ]; then
    echo "Compiling $f.tex ..."
    pdflatex -halt-on-error -interaction=nonstopmode "$f.tex" > /dev/null
    pdflatex -halt-on-error -interaction=nonstopmode "$f.tex" > /dev/null
  fi
done
mkdir -p deliverables
cp dissertation.pdf        deliverables/1_paper.pdf
cp working_draft.pdf       deliverables/ExchangeRates_ProductionNetworks_draft.pdf
cp draft_slides.pdf        deliverables/ExchangeRates_ProductionNetworks_slides.pdf
cp draft_slides_backup.pdf deliverables/ExchangeRates_ProductionNetworks_slides_backup.pdf
cp soe_fx_presentation.pdf deliverables/2_presentation_Dec2.pdf
cp speech_notes.md         deliverables/3_speech_notes.md
cp supervisor_talking_points.md deliverables/3b_supervisor_talking_points.md
[ -f density_note.pdf ] && cp density_note.pdf deliverables/6_density_note.pdf
[ -f framework_anatomy.pdf ] && cp framework_anatomy.pdf deliverables/4_framework_anatomy.pdf
[ -f reviews/build_reviews.sh ] && bash reviews/build_reviews.sh > /dev/null
echo "Updated deliverables/ on $(date '+%Y-%m-%d %H:%M')" | tee deliverables/LAST_UPDATED.txt
