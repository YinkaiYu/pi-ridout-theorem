# Reviewing the paper

Comments on the mathematical argument, historical references, and formalization are welcome in the repository's issues. When reporting a gap, identify the theorem number in the release PDF or the Lean declaration, state the disputed implication, and give the smallest example or missing hypothesis that you know.

For changes to the formalization, include the Lean and Mathlib versions and the relevant axiom report. The public release records correspond to the exact source hashes in [the manifest](verification/manifest.json). The [verification guide](docs/verification.md) explains how to repeat the checks.

Edit the TeX source for manuscript corrections and regenerate the reading editions with `python3 scripts/export_paper.py`. Source attribution for inherited and new results is in [the provenance note](docs/provenance.md).
