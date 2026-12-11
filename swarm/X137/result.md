# X137 — Exclusion of type III curve poles

**Proved** `QS.CurveNoPoleIII` with the frozen hypotheses, including `δ h_F ≠ 0`. The proof is in `lean/QS/Proofs/CurveNoPoleIII.lean`. There are no open named lemmas, mathematical gaps, or proposed changes to frozen statements.

## From a place to a contradiction

1. `place_germ` realizes the place as a complex Laurent germ with the same orders on chart functions. Choose a uniformizer q so that t = q²ⁿ, and write p = qⁿ. The valuation hypotheses make X = px, M = pℓ and W = p(c−d) power series in q, with X₀ nonzero. The induced derivative satisfies Dp = −M/2.
2. At a first possible index d with n ∤ d, let ρ = d/n. The first variations of the three cleared numerators C3, W11 and Da are evaluated at their pole orders 2, 3 and 2. Their 3-by-3 matrix acts on the three coefficients of qᵈ in X, M and W. The polar classification gives M₀ = −2X₀. The constant term of C3 then gives ω_F = 10W₀² − 40X₀². After these substitutions the kernel checks that the determinant is 8X₀³ times equation 2 of `M155Alt3FirstExponentClosing0`. A nonzero coefficient would therefore make that equation vanish. The classified residues also satisfy equations 0 and 1.
3. `M155Alt3FirstExponentClosings.proof` and `CertBranchSound.proof` now force the degree-15 exponent polynomial to vanish. Its only positive rational root is 5. In particular d = 5n contradicts n ∤ d. Strong induction gives X, M and W as power series in p. The image of ramification is stable under D, and the chart generators descend along with these three series.
4. For the descended chart, all twelve residuals vanish at a common Laurent point. The eight ordinary row comparisons use `EightRowsAreFour` and the twelve substitutions use the corresponding `M155Clearing*Accept` proofs with `CertTwistClearSound`. The twelve `M155Alt3FiniteSeries*Accept` proofs and `CertCurveCoeffSound` give exactly the concatenated numerator list at the root of the 671-node `M155Alt3FiniteTreeAccept` tree. Its two nonzero hypotheses are δ and X₀. `CertBranchSound` yields the contradiction.

## Departures from the source and reusable lemmas

The proof uses `GermPoleCells.proof` for the three possible residues. This avoids replaying the leading mixed-row eliminations. It computes the first-exponent minor directly from M155’s cleared rows, using the existing `SparseBelow.coeff_mul` product rule. The five nonlinear factors of the closing polynomial are excluded by testing homogeneous forms on primitive numerator–denominator pairs modulo 17, 17, 11, 7 and 31, respectively.

`RegularExpr.model` interprets the constant coefficient and the first possible fractional coefficient simultaneously, including Euler differentiation. `RamifiedChart.descend` descends the entire chart and its derivation once the three normalized inputs have support in multiples of n. These arguments also give the exclusion for any complex Laurent germ with the stated order conditions.

## Verification

The seven larger ordinary-row comparisons passed the Lean kernel on the cluster at `5f9d1ed`, job `32628646`. The full target subsequently built in the workstation share. The cluster report is in `swarm/X137/INBOX.md`.

The repository-wide axiom audit classifies `QS.CurveNoPoleIII.proof` as **frozen, proved**. Its axiom list is `propext, Classical.choice, Quot.sound`. In this checkout `QS.TCurve.proof` still depends on types I and II. The corresponding four remaining dependencies of `QS.N.proof` are `QS.CurveNoPoleI`, `QS.CurveNoPoleII`, `QS.NineRowsGenericFibre` and `QS.no_threefold_over_position_surface`. Reproduce the check with `swarm/sw lean X137 lean/check.sh`.
