#!/bin/bash
set -e
echo "🔄 Construyendo archivos Markdown desde cv_data.yaml..."
python3 src/build_cv.py

pdf() {
  pandoc "$1" \
  -H assets/disable_hyphens.tex \
  -V geometry:margin=0.5in,top=0.4in,bottom=0.45in \
  -V fontsize=10pt \
  -V colorlinks=true \
  -V urlcolor=blue \
  -o "$2"
  echo "  - $2"
}

echo "🔄 Generando PDFs en 'output/':"
pdf src/CV_Gonzalo_DiazAmor.md output/CV_Gonzalo_DiazAmor_ES.pdf
pdf src/english/CV_Gonzalo_DiazAmor_EN.md output/CV_Gonzalo_DiazAmor_EN.pdf
# Una versión por perfil (bloque 'variants' de cv_data.yaml)
for md in src/variants/*.md; do
  [ -e "$md" ] || continue
  pdf "$md" "output/$(basename "${md%.md}").pdf"
done
echo "✅ PDFs generados"
