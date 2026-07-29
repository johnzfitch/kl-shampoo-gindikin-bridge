# Building `gindikin-rank.tex`

Requires LuaLaTeX (TeX Live 2023+) and the Etch & Sketch kit, **v5 or later**.

```bash
export TEXINPUTS=".:/path/to/etch-and-sketch:/path/to/etch-and-sketch/vendor/texmf/tex/lualatex/lualatex-math:"
export OSFONTDIR="/path/to/etch-and-sketch/fonts//"
lualatex gindikin-rank.tex
lualatex gindikin-rank.tex   # second pass for cross-references
```

Figures are pre-built vector PDFs in `figs/`. To regenerate:
`OSFONTDIR=".../fonts//" python3 figs/make_figures.py` (matplotlib, PGF backend, LuaLaTeX).
`figs/wallach_locus.py` independently recomputes every locus in Section 8.

## Environment notes

1. **`luaotfload` + `lualibs` must be present**, or no OpenType font loads.
   On Debian/Ubuntu: `apt-get install texlive-luatex`, then build the font DB once with
   `texlua $(kpsewhich luaotfload-tool.lua) --update`.
2. **Put only the `lualatex-math` leaf on `TEXINPUTS`**, not the whole vendor tree, or the
   vendored `luaotfload` shadows the system copy.
3. **Install the bundled fonts** so the math-font autodetect finds Libertinus Math:
   `cp etch-and-sketch/fonts/libertinus/*.otf etch-and-sketch/fonts/kalam/*.ttf ~/.fonts/ && fc-cache -f`.
   Body text is TeX Gyre Schola; math is Libertinus Math (Scale=MatchUppercase). Both are the
   kit's intended pairing.

## Kit-version note

This document targets Etch & Sketch v5. Building against v4 or earlier reintroduces a rendering
fault: under v4 the two `\underbrace`s in the proof of the cocycle (Section 4) typeset as the
literal characters `z { | }` with solid black bars, because `mathtools` overwrites
`unicode-math`'s `\underbrace`/`\overbrace` with a plain-TeX construction that reads brace
pieces from family-3 slots holding different glyphs under an OpenType math font. Kit v1.12
restores the correct meanings. Two further workarounds needed under v3 are also no longer
required and have been removed from the preamble:
- v4's `etch-schematic` self-loads `decorations.pathreplacing` (brace decorations); v3 did not,
  and braces failed silently.
- v4 makes inline `\tfrac` content-aware, so a `\tfrac` inside a display no longer collapses to
  a script-size slashed fraction.

One preamble line is still needed: the kit gives `definition` its own per-section counter, so
`\Definition 8.1` and `\Lemma 8.1` would collide in a section with both. The preamble aliases
the definition counter onto the shared theorem/lemma counter.

## Revision note (this build)

Built and verified with Etch & Sketch v6 under TeX Live 2023 (`lualatex`), two passes:
0 errors, 0 undefined or multiply-defined references, 0 overfull boxes, 0 underfull
boxes, 39 pages. On a stock Debian/Ubuntu TeX Live the only extra package needed was
`texlive-luatex` (for `lualibs`/`luaotfload`); the vendored `lualatex-math` leaf on
`TEXINPUTS` and `OSFONTDIR` pointing at `fonts/` were otherwise sufficient.

`verify_edits.py` re-checks the revision: it asserts that each targeted defect string is
absent from the source and present in the pre-revision source (so the check is not
vacuous), and that each specified repair is present. Run it with the pre- and
post-revision `.tex` paths set at the top of the file.

`verify_section8.py` is an independent exact-rational audit of the Section 8 results
(Lemmas 8.5-8.7, Propositions 8.4 and 8.13, Theorems 8.3 and 8.8-8.12). It recomputes
positivity loci by exact cell decomposition of the real line -- Fraction arithmetic
throughout, no floating point -- and checks each stated closed form, the lattice
criterion, the stabilization cutoff, and the transpose duality against brute force over
all partitions up to the relevant degree. It also reproduces both tables. All checks pass.
