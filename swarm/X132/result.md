# X132 · RegularBoundedCentre

All six named lemmas of the frozen `RegularBoundedCentre` statement are proved. The proof treats every regular bounded centre with the stated residue independence, including the parabolic profile and ramified places.

| Named lemma | Status | Proof |
| --- | --- | --- |
| `bounded_leading_profile` | Proved | The leading H₃ row makes the sum affine in x. The trace rules out slope 3/4. In the zero-sum branch three coefficient comparisons give the twelve profile identities. [Residue-field proof](../../lean/QS/Proofs/BoundedLeadingProfile.lean) |
| `bounded_mixed_cubic` | Proved | C₃ and W₃₁ give the mixed cubic in the valuation ring modulo t. On the profile it factors by the sum. [Mixed cubic and trace](../../lean/QS/Proofs/BoundedResidueAlgebra.lean) |
| `bounded_trace` | Proved | Substituting the profile and the vanishing sum modulo t into W₁₁ gives the stated second derivative of the difference. [Trace proof](../../lean/QS/Proofs/BoundedResidueAlgebra.lean) |
| `bounded_transverse` | Proved | After writing S=ts, the first even and odd coefficients reduce by the trace and its first two derivatives. In the even row the residual coefficient is −64x²Y². The odd row gives eight times the target expression. [Transverse proof](../../lean/QS/Proofs/BoundedTransverse.lean) |
| `flat_radial_order` | Proved | At cutoff μ=min(ν(t),ν(Y)), the radial pivot puts S/t in the cutoff ideal. At cutoff 2μ the pivot gives x(S/t)=tβ². Differentiation and C₃/t give 2βY=0 in this quotient. [Flat radial proof](../../lean/QS/Proofs/BoundedFlatRadial.lean) |
| `flat_mixed_order` | Proved | If Y belongs to t²O, the first pivot gives S in t²O. For y=Y/t² the trace gives y″=9xy′−24x²y modulo t. Its derivatives eliminate all y-jets from the final mixed coefficient, leaving −32β³ modulo t in the normalization of the statement. [Flat mixed proof](../../lean/QS/Proofs/BoundedFlatMixed.lean) |

## Differences from the source

Completing the square in H₃ gives w²=V(x) of degree at most three and Dw=−3xw+U(x). Differentiation gives 2Uw=N(x). If U vanishes, the four coefficients of V vanish in descending order. Otherwise (2U)² divides N² in ℂ[X], hence 2U divides N. The polynomial square bound now makes w affine. This replaces X75's growth arguments at the places over infinity. In the exceptional affine branch the mixed-minus-trace row makes 60x²Y a cubic polynomial. Its first two derivatives in the trace give constant coefficient 900β, which is nonzero. [Differential square](../../lean/QS/Lib/ShortDifferentialSquare.lean) · [Affine cases](../../lean/QS/Proofs/BoundedAffine.lean) · [Exceptional branch](../../lean/QS/Proofs/BoundedVaryingSum.lean)

The ordinary jet tables are linked to X124's normalized rows by kernel-checked substitution in O/(tⁿ). The stage substitutions give twelve checked projections, including the linear terms in the flat chart. For the radial order, reduction by valuation cutoffs handles arbitrary relative orders of Y and t. This avoids choosing a uniformizer or expanding in its powers. [Ordinary coordinates](../../lean/QS/Proofs/BoundedCoordinates.lean) · [Coefficient checks and transfer](../../lean/QS/Proofs/BoundedCoefficients.lean) · [Differential valuation quotients](../../lean/QS/Lib/DifferentialValuationCutoff.lean)

The leading-profile proof recovers its radial congruence from the rows. The two flat order bounds hold for arbitrary β, and the radial bound also holds when ν(Y)=0. Nonvanishing of β enters the final contradiction. X124's Frenet motion, jets, and raw letter substitutions also extend to z=0 by D0=0. No mathematical gap was found. The frozen statement requires no change.

## Checks

Both generators reproduce the SHA-256 digests registered in `lean/STATEMENTS.md`. The M173 hash lint found maximum coefficient 2-adic valuations of 10 and 8, respectively. No coefficient reaches 2⁶⁴. Among the larger monomial codes the largest low-64-bit classes have 18 and 5 members. Every required substitution ran within the lane allocation. [Ordinary generator](../../lean/gen/bounded_centre.py) · [Coefficient generator](../../lean/gen/bounded_coefficients.py)

The full project check passed on proof revision `8210a55` with 838 project files, zero forbidden-construct hits, and 19,096 declarations audited. The status table lists `QS.RegularBoundedCentre.proof` as `frozen   proved`. Its axiom row contains exactly `propext`, `Classical.choice`, and `Quot.sound`. The final revision restores the original argument names on the compatibility lemmas. The check command is `SW_CORES=8-11 swarm/sw lean X132 lean/check.sh`.

The sync wrapper reported a read-only Git index. Explicit Git commits recorded the work on branch X132. A merge-tree check against the concurrent swarm revision `745577f` completed without conflicts.
