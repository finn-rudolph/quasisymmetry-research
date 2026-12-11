# X126 — the two curve compositions and the fixed-curvature leaves

| Frozen statement | Result |
| --- | --- |
| `QS.TCurveOfLeaves` | Proved. A place over the zero of the nonconstant curvature coordinate gives the four alternatives of `CurvePoleCells`. The identity for spin converts their bounds to those of the three no-pole hypotheses. |
| `QS.TConstCurvOfLeaves` | Proved. At fixed curvature, a moving prime has nonconstant mean. Algebraicity bounds its transcendence degree by one, and degree zero contradicts motion. A place over the zero of the inverse mean contradicts the no-pole leaf. |
| `QS.ConstCurvAlgebraic` | Proved by the chart specialization below. |
| `QS.ConstCurvNoPole` | Proved by coefficient extraction from the four Bishop rows below. |

## Algebraicity

Put `x = c+d`, `h = 1/x` and `q = c/x`. If `q` is algebraic over ℂ(h), the relative algebraic closure contains the positions and the derivative of h. Differentiating a separable algebraic relation keeps the derivative in that closure. The differential-field generation lemma for t and a then includes every chart coordinate.

If h and q are independent, a valuation subring specializes them simultaneously to 0 and 2. Projectivize the velocity variables, with weight two for η. The first two derivatives of the fixed-curvature tangency constrain the normalized velocities. Row R0_Xi and row R2_W21 then give a quartic and a quintic in the remaining velocity. The packed chart rows give the two claimed polynomials by kernel reduction. A coprimality certificate modulo 101 excludes a finite common root, and the homogeneous equations exclude the point at infinity.

This replaces X73’s level-four resultant by a level-five test available in the frozen four-row statement. The proof uses only R0 and R2 from those four rows. The two coefficient lists, their source hashes, and their generator are registered in `lean/STATEMENTS.md`.

## The pole

Use the place embedding into ℂ((s)) and normalize the leading coefficient of x to one. Choose y from c and d with larger valuation. Write n for the negative order of x and m for the order of y, clipped from above at −n. The exponent is p = m/n. Clipping lets the leading amplitude at p = −1 be zero.

The normalized jets in the K = 1 section give C3 and W11 identically from the chart field. The packed division identities recover W12 and W21 at every complex point of a prime containing the chart rows. The chart is of finite type, so its closed points detect membership in that prime. After the Laurent embedding, the two opposite connection terms recover the unnormalized Bishop jets.

The derivation acts as (Dx/x) times the Euler derivative with respect to x. The boundary lemma includes the case of a vanishing derivative coefficient. Two supporting linear forms check the full range of each open interval. Both choices of y are checked directly.

- For −1 < p < 1, 1 < p < 2, and p > 2, the C3 coefficient contains, respectively, (p−1)(2p+3), (p−1)(4p+1), and p(3p−1). All other factors are nonzero in the indicated cases.
- At p = 2 put L = ±A t δ, where A is the amplitude of y and the sign records the orientation. The C3 and W11 equations reduce to 80L²+57L+9 = 160L²+176L+49 = 0. Subtraction forces L = −1/2, which fails the first equation.
- At p = 1 both quadrupoles have nonzero leading coefficient. W11 forces the amplitude of y to be 1/2. The W12 coefficient there is 2880 i t, which is nonzero.
- At p = −1 put z = A t and B = ±t δ ω_G. The trace and the two mixed rows require 256z−20B−5 = 40z+4B+5 = 20120z−556B−55 = 0. Their integer linear combination gives −9240 = 0, including when z = 0.

This proof keeps the original curvature and profile parameters and uses the frozen Bishop rows with both orientations. It follows X73’s order split, without a dilation or a separate helical case. The twenty finite face identities are checked directly against the registered tables in `QS.Proofs.ConstantCurvaturePoleChecks`.

## Scope and reuse

No frozen statement changes, source gaps, or open proof lemmas arose in this lane. The three other curve no-pole leaves and `CurvePoleCells` enter the first composition as hypotheses. Their proofs belong to the later lane.

The lemma `QS.independent_valuation_specialization` works for an algebraically independent family in an ambient field. The lemma `QS.LaurentBoundary.polynomial_face` extracts a boundary coefficient over a two-dimensional cone, including a ray with coinciding supports. Recovering X73’s sharper level-four algebraicity directly from the chart is an unpursued question.

## Verification

`swarm/sw lean X126 lean/check.sh` passed. It checked 200 frozen hashes, found zero forbidden constructs, and audited 14,579 declarations. Its status table marks each of the four assigned proofs **proved**. For each proof the axiom list consists exactly of `propext`, `Classical.choice`, and `Quot.sound`. The two generated coefficient lists have eleven entries in total, each smaller than 2³² in absolute value.

The proof commits are on the shared worktree branch `X126`. Direct Git commits record the lane files because the sandbox makes the sync wrapper’s redundant index-lock attempt read-only.
