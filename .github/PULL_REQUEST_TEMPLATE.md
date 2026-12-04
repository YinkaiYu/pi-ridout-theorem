## Summary

Describe the manuscript edit, translation update, exporter improvement, or formalization change cleanly.

## Checklist

- [ ] `python3 scripts/export_paper.py` and `python3 scripts/export_paper.py --check` pass
- [ ] `python3 scripts/check_release.py` and `python3 research/verify_block_certificate.py` pass
- [ ] `latexmk -pdf -bibtex -interaction=nonstopmode -halt-on-error main.tex` compiles in `paper/` with zero warnings and zero overfull boxes
- [ ] Temporary TeX build files (`main.aux`, `main.bbl`, `main.blg`, `main.fdb_latexmk`, `main.fls`, `main.log`, `main.out`, `main.toc`) have been cleaned from `paper/`
- [ ] Protected verification files (`lean/`, `verification/`, `scripts/check_release.py`, `scripts/verify.py`, `research/verify_block_certificate.py`, `LICENSE`, `NOTICE`) were not modified unintentionally
