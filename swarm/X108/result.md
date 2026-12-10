# X108 · Soundness of the place certificate checkers

| Frozen statement | Status in X108 | First successful targeted build (EST) |
|---|---|---|
| [CertCurveCoeffSound](../../lean/QS/Proofs/CertCurveCoeffSound.lean) | Proved | 15:29 |
| [CertRegularCoeffSound](../../lean/QS/Proofs/CertRegularCoeffSound.lean) | Proved | 15:47 |
| [CertTwistClearSound](../../lean/QS/Proofs/CertTwistClearSound.lean) | Proved except for the external named theorem `QS.PlaceTwisted.proof` | 15:14 |
| [CertWeightedSound](../../lean/QS/Proofs/CertWeightedSound.lean) | Proved | 15:21 |
| [CertWeightedBlocksSound](../../lean/QS/Proofs/CertWeightedBlocksSound.lean) | Proved | 15:18 |

## Arguments and departures from the source

- **Curve coefficients.** A realizing Laurent series differs from the finite sum of its listed monomials by a series of order at least the cut. Multiplication uses this order bound on the two error terms and tests the finite product one coefficient at a time. For a reciprocal, the head coefficient is a nonzero rational, so it stays nonzero under every specialization of the letters. Its order can then be subtracted from the certified product-error bound, including at infinite precision. [Window arithmetic](../../lean/QS/Lib/CertCurveWindow.lean) · [Reciprocal](../../lean/QS/Lib/CertCurveReciprocal.lean)
- **Regular coefficients.** The exact interpreter evaluates the checked table as a finite Laurent polynomial in $T$. Extending the declared letters by zero makes all undeclared letters have derivative zero. This lets the chain rule apply to intermediate polynomials without imposing an extra scope condition. After multiplying the residual by $T^{-m}$ and subtracting the expected coefficient, each remaining term contains at least one factor of $T$ and has an integral coefficient. The proof uses the declared derivative images and the positivity of the valuation of $T$. It does not use `IsDRegular` or the bound on the valuation of `δ T`. [Coefficient chain rule](../../lean/QS/Lib/CertRegularDerivative.lean) · [Congruence](../../lean/QS/Lib/CertRegularCongruence.lean)
- **Twisted clearing.** Checked substitution, including denominator scaling and inverse cancellations, preserves evaluation in every commutative rational algebra satisfying the declared inverse pairs. In the chart ring, `PlaceTwisted.proof` identifies the input letters with the substituted twisted jets. This frozen theorem belongs to X109 and its proof on X108's base commit is `sorry`. It supplies exactly the jet and `2η` identities specified by the brief. [Substitution](../../lean/QS/Lib/CertTwistedSubstitution.lean) · [Jet identities](../../lean/QS/Lib/CertTwistedLetters.lean)
- **Weighted forms.** The code cancellation subtracts the opposite exponent in each slot. Extending the resulting monomial map linearly identifies it with the frozen Laurent normalization even when distinct terms merge or cancel. The checked band determines every component at and above its bound. The valid nonempty form has a nonzero coefficient there, which gives the exact degree. At a place, each scaled monomial is integral and is congruent to its proposed leading term. [Cancellation](../../lean/QS/Lib/CertWeightedNormal.lean) · [Degree](../../lean/QS/Lib/CertWeightedBand.lean) · [Residue](../../lean/QS/Lib/CertWeightedResidue.lean)
- **Weighted blocks.** Linearity of normalization and of each homogeneous component lets the proof sum the individual band conclusions. Only the final form must be nonzero. Thus cancellation across blocks and zero contributions from individual blocks are covered. [Block proof](../../lean/QS/Lib/CertWeightedBlocks.lean)

## Gaps and handoff

No GAP found in the checker mathematics. No change proposed to a frozen statement or checker. The common expression induction can be reused by giving an interpretation of the primitive window operations. Discharging `PlaceTwisted.proof` and verifying stored certificates remain in their assigned lanes. [Expression induction](../../lean/QS/Lib/CertSeriesInterpreter.lean)

## Verification

The full `swarm/sw lean X108 lean/check.sh` passed at 15:49 EST in the 3 GB scope. It checked 189 frozen hashes, found zero forbidden constructs, built all 419 project files and audited 5,258 declarations. The curve, regular, weighted and weighted-block proofs use only the standard three axioms. The audit names `QS.PlaceTwisted` as the clearing's sole unfinished dependency. Verification is internal to this lane. [Check output and axiom rows](check.txt)

The assigned Lean sources are committed through `62ddec3` on branch `X108`. The sync wrapper encountered a read-only Git index in the sandbox. Direct Git commits recorded the handoff on the same worktree branch.
