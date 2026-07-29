#!/usr/bin/env bash
# Build reading-the-residual.pdf with the etch-and-sketch kit.
#
# Prerequisites, all present on this machine:
#   - LuaLaTeX (MiKTeX or TeX Live)
#   - the Kalam font visible to luaotfload.  If the build reports
#     'Font "Kalam" not found', install it once:
#       cp etch-and-sketch/fonts/kalam/Kalam-Regular.ttf \
#          "$(initexmf --report | sed -n 's/^UserInstall: //p')/fonts/truetype/public/kalam/"
#       initexmf --update-fndb && luaotfload-tool -u -f
#   - python with numpy/scipy/matplotlib, and torch+CUDA for the figure that
#     measures the shipped kernel.
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/.." && pwd)"
DOC="${1:-reading-the-residual.tex}"

if [ ! -d "$ROOT/etch-and-sketch" ]; then
  echo "error: the Etch & Sketch kit is not present at $ROOT/etch-and-sketch." >&2
  echo "It is not tracked in this repository; see README.md." >&2
  exit 1
fi

# MiKTeX is a native Windows program, so under Git Bash it cannot read the
# POSIX paths `pwd` returns.  Hand it Windows paths, and use ';' as the
# TEXINPUTS separator there.
if command -v cygpath > /dev/null 2>&1; then
  KIT="$(cygpath -m "$ROOT/etch-and-sketch")"
  SEP=';'
elif (cd "$ROOT" && pwd -W) > /dev/null 2>&1; then
  KIT="$(cd "$ROOT/etch-and-sketch" && pwd -W)"
  SEP=';'
else
  KIT="$ROOT/etch-and-sketch"
  SEP=':'
fi

export TEXINPUTS="$KIT/tex//${SEP}$KIT/vendor/texmf//${SEP}"
export OSFONTDIR="$KIT/fonts//"

if [ ! -f "$HERE/figs/fig-certificate.pdf" ]; then
  echo "== generating figures (needs CUDA) =="
  python "$HERE/paper_figures.py"
fi

cd "$HERE"
for pass in 1 2 3; do
  echo "== lualatex pass $pass =="
  lualatex -interaction=nonstopmode "$DOC" > /dev/null
done

echo
grep -c "Overfull" "${DOC%.tex}.log" | sed 's/^/overfull boxes: /'
if grep -q "Warning: Reference" "${DOC%.tex}.log"; then
  echo "UNRESOLVED REFERENCES:"; grep "Warning: Reference" "${DOC%.tex}.log"
fi
grep -o "Output written.*" "${DOC%.tex}.log"
