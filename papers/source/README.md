# Paper sources, build note

This directory mirrors the LaTeX sources of the omegacentauri.me paper set. Every `.tex` file
here is byte-identical to the file in the private working repository, and the `.bib` files it
draws on are all in this one directory.

Two of the mirrored files, `axi-note.tex` and `census-paper.tex`, live one directory deeper in
the working repository (`paper/axi/` and `paper/g/`), so their `\bibliography` lines point at
`../references`, `../masstension-extra` and `../engineered-extra`. Those parent-relative paths
do not resolve here, where the `.bib` files sit alongside the `.tex`.

To build either of those two files from this directory, either run BibTeX with the search path
set to this directory:

    BIBINPUTS=.:..: pdflatex axi-note.tex && BIBINPUTS=.:..: bibtex axi-note

or drop the `../` prefixes for a local build:

    \bibliography{references,masstension-extra,axi-extra}     % axi-note.tex
    \bibliography{references,engineered-extra,census-extra}   % census-paper.tex

The mirrored `.tex` is deliberately left unedited so it stays a faithful copy of the source
that produced the published PDF. The seven other papers build here without any adjustment.

## Papers K and L and the three notes

These keep the directory layout of the working repository, so they build in place:
`ds01/mnras/` (Paper K, with its own `ds01-mnras.bib` and figure file `fig_lc.pdf`, which the full-text page serves
as `/papers/figs/fK_lc.png`, and the analysis code is in `/papers/ds01/`), `gamma/` (Paper L;
its `\bibliography{../references,gamma-extra}` resolves to `references.bib` in this directory),
`ds01-rnaas/` (K-RN note), `j/` (J-RNAAS note) and `msp-jwst-note/` (Paper M, a Markdown note; the PDF is
rendered by `build_pdf.sh` with pandoc and AASTeX 7). The two RNAAS-format notes build with the
AASTeX 7.0.1 class (`aastex701`).
