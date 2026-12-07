#!/usr/bin/env bash
# Build reviews/reviewer_comments.pdf (status table + the three reports) and copy it to deliverables/.
# Run from the repo root: bash reviews/build_reviews.sh
set -e
cd "$(dirname "$0")"
{
  cat 00_status.md
  printf '\n# Part 1: Referee report\n\n'
  cat review1_referee.md
  printf '\n\n\\newpage\n\n# Part 2: Numbers and consistency\n\n'
  cat review2_numbers.md
  printf '\n\n\\newpage\n\n# Part 3: Language and presentation\n\n'
  cat review3_language.md
} > reviewer_comments_raw.md
"/d/anaconda3/python.exe" fix_md.py reviewer_comments_raw.md reviewer_comments.md
pandoc reviewer_comments.md -o reviewer_comments.pdf --pdf-engine=xelatex \
  -V mainfont="Cambria" -V mathfont="Cambria Math" -V monofont="Consolas" \
  -V geometry:margin=2.2cm -V fontsize=10pt -V colorlinks=true --toc --toc-depth=2
cp reviewer_comments.pdf ../deliverables/5_reviewer_comments.pdf
echo "built reviews/reviewer_comments.pdf -> deliverables/5_reviewer_comments.pdf"
