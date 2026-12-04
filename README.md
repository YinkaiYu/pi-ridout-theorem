# A two-sided Ridout theorem for π

**Yin-Kai Yu** · Institute of Physics, Chinese Academy of Sciences · Research preprint, December 4, 2026

[Read the paper (PDF)](paper/main.pdf) · [Read on GitHub](paper/main.md) · [HTML edition](https://yinkaiyu.github.io/pi-two-sided-ridout/paper/main.html) · [TeX source](paper/main.tex) · [Formal statements](lean/Main.lean) · [中文导读](docs/zh.md)

For a positive integer $n$, let $s_S(n)$ be its largest divisor supported on the finite set of primes $S$. For every pair of finite prime sets $P,D$ and every $\varepsilon>0$, the paper proves

$$
\left|\pi-\frac pq\right| > \frac{s_P(|p|)s_D(q)}{q^{2+\varepsilon}}
$$

for all sufficiently large positive denominators $q$ and every nonzero integer $p$. The two prime sets may overlap and the fraction may be unreduced.

## Results

* For the simple continued-fraction convergents $p_j/q_j$ of π, the product of the two fixed prime parts is $q_j^{o(1)}$.
* In each integer base, the first repeated starting position of a length-$k$ digit word, counted from zero, has normalized limsup at least 2. At all sufficiently large scales, fifteen consecutive nonoverlapping blocks of the same length near the start of the expansion cannot use only two templates.
* Uncountably many transcendental real numbers satisfy all the same arithmetic inequalities while exhibiting every invariant digit law as a subsequential limit in every integer base. Each digit frequency then has subsequences tending to zero and one. This identifies a limitation of finite-prime estimates as a route to the normality of π.

The arithmetic theorem extends [the fixed-base and smooth-denominator results](https://github.com/YinkaiYu/pi-base-b-irrationality-exponent). The change of variables exposing numerator valuations, the choice of a simultaneous valuation profile, and the count of low labels are in Sections 2–4. The counterexample has its own changing-base probability construction. See [provenance and contributions](docs/provenance.md).

## Reproduction

The [verification guide](docs/verification.md) gives commands for the Lean 4.36.0 source build and kernel replay with pinned Mathlib. The [manifest](verification/manifest.json) identifies the inputs and the transitive axioms for the paper's audited declarations. Use [the certificate checker](research/verify_block_certificate.py) to reproduce the small finite combinatorial enumeration with Python alone.

Rebuild the manuscript with TeX Live and BibTeX:

```sh
cd paper
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

To regenerate the HTML and GitHub Markdown editions from TeX, run `python3 scripts/export_paper.py` from the repository root. Add `--check` to compare existing editions byte for byte.

The formal sources are under `lean/`, the manuscript editions under `paper/`, and the build and export tools under `scripts/`. The inherited files retain the upstream license and notices. [License](LICENSE) · [Notice](NOTICE) · [Citation metadata](CITATION.cff)
