# Reproducing the formal checks

The formal entry point is [Main.lean](../lean/Main.lean). Its first declaration expands the two-sided inequality using Mathlib's real number π, the factorization of natural numbers, and real exponentiation. Opening the four imported modules reveals the arithmetic proof, the identification with real base expansions, the binary comparison example, and the counterexample with prescribed weak limits.

## Standard Lake build

Use Lean's Elan toolchain manager and Git. From a fresh clone, run the following in the project root. The checked-in manifest selects the Mathlib revision.

```sh
lake exe cache get
lake build
```

To check the statement and see its axiom reports after the build, run `lake env lean lean/Main.lean`. A single module can also be checked with e.g. `lake build +MixedMargin:olean`.

## Reproduce the release audit

The release audit rebuilt the entire project dependency graph against the compiled dependencies of a pinned Mathlib checkout. The output directory started empty. Python 3, Git, and Elan with the pinned toolchain are required. On Linux, use a fresh output path for a cold run. For example, from the project root after downloading the Mathlib cache above:

```sh
out="$(mktemp -d)"
python3 scripts/verify.py --mathlib .lake/packages/mathlib --out "$out" --jobs 4 --replay
```

Alternatively supply an existing standalone checkout of Mathlib at commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` with its dependencies installed and its cache obtained by running `lake exe cache get` in that checkout. If using a nested checkout that does not have its own Lake dependencies installed, run that command inside it as well. The checker asks Lake for that checkout's search path. It uses Lean `4.36.0` and puts the project output ahead of Mathlib on that path.

| Release record | What to inspect |
| --- | --- |
| [Build log](../verification/build.log) | The compiler version, the initial number of cached project modules, and each compiled module |
| [Declaration audit](../verification/axioms.log) | The transitive axioms reported by Lean for the 37 declarations listed in Main |
| [Kernel replay](../verification/replay.log) | An independent leanchecker invocation for each of the 64 follow-up modules, including Main |
| [Manifest](../verification/manifest.json) | All 927 project source hashes, toolchain and revision identifiers, the list of replayed modules, and the axiom sets |
| [Inherited modules](../verification/inherited-modules.txt) | The subset from the fixed-base paper at its pinned revision |

Run `python3 scripts/check_release.py` to compare the current source files, recorded replay list and axiom records against the release manifest. This quick check uses Python alone. To verify the actual proofs, use the Lean build above.

The compiler check forbids declarations compiled with a `sorry` warning. The declaration audit permits only `propext`, `Classical.choice`, and `Quot.sound`. Mathlib and its upstream packages supply the compiled dependency base. The paper's classical literature citations and historical comparisons are documented separately from the formal statements.

## From the manuscript to Lean

| Manuscript | Entry point |
| --- | --- |
| Theorem 1.1, including unreduced fractions | [pi_prime_parts_expanded](../lean/Main.lean), [pi_two_sided_ridout](../lean/RidoutApplications.lean) |
| Sections 2–4, the mixed valuation gain and the interpolation comparison | [TwoSidedArithmetic](../lean/TwoSidedArithmetic.lean), [TwoSidedProfile](../lean/TwoSidedProfile.lean), [TwoSidedConclusion](../lean/TwoSidedConclusion.lean) |
| Section 5, convergents and digit repetitions | [RidoutApplications](../lean/RidoutApplications.lean), [BlocksComplexity](../lean/BlocksComplexity.lean), [DigitSemantics](../lean/DigitSemantics.lean) |
| Section 5, the finite binary enumeration | [BlocksCertificate](../lean/BlocksCertificate.lean), [Python reproduction](../research/verify_block_certificate.py) |
| Theorem 1.2 and Section 6, every invariant measure and every finite-prime bound | [AllInvariantDigitLimits and exists_joint_outside_countable](../lean/OrbitJoint.lean) |

Run `python3 research/verify_block_certificate.py` to check the recurrence patterns and all 32,768 length-fifteen binary words independently of Lean.
