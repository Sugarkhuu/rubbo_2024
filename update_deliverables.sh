#!/usr/bin/env bash
# Rebuild the paper, deck and cover note, then copy the finished files into deliverables/.
# Run from Git Bash in the repo root:  bash update_deliverables.sh
set -e
cd "$(dirname "$0")"
for f in dissertation soe_fx_presentation cover_note framework_anatomy; do
  if [ -f "$f.tex" ]; then
    echo "Compiling $f.tex ..."
    pdflatex -halt-on-error -interaction=nonstopmode "$f.tex" > /dev/null
    pdflatex -halt-on-error -interaction=nonstopmode "$f.tex" > /dev/null
  fi
done
mkdir -p deliverables
cp dissertation.pdf        deliverables/1_paper.pdf
cp soe_fx_presentation.pdf deliverables/2_presentation_Dec2.pdf
cp speech_notes.md         deliverables/3_speech_notes.md
cp cover_note.pdf          deliverables/4_cover_note_to_supervisors.pdf
[ -f framework_anatomy.pdf ] && cp framework_anatomy.pdf deliverables/5_framework_anatomy.pdf
echo "Updated deliverables/ on $(date '+%Y-%m-%d %H:%M')" | tee deliverables/LAST_UPDATED.txt
