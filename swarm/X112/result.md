# X112 threefold proof lane

Two of the six frozen statements have complete kernel proofs. The four partial proofs have named remaining steps below. I found no gap in the written mathematics and propose no change to a frozen statement.

## ThreefoldDimension — partial

The position tangent bound uses only row zero and stability of the prime. The seven coordinate functions generate the function field. The positions and their derivatives recover the three velocity coordinates. The coefficient of the eta-square term of row zero is a nonzero position unit, so eta is algebraic. A derivation of the position field takes values in the position-linear span of its values on a transcendence basis. The tower law gives the bound by twice the position transcendence degree, with no profile or nonconstancy guard. At equality over a position surface, the derivatives of a two-element transcendence basis are algebraically independent over the position field. See `DerivationTrdeg`, `ChartVelocityField`, and `PositionTangentBound` in `QS/Lib`. The induced derivation comes from the frozen `PlaceInduced.proof`.

The outstanding local lemma is `fourfold_has_transcendental_boundary_slope`. X88 §5's tangent plane at infinity must yield an extension field point in the normalized chart with a transcendental velocity slope. The exclusion *after* obtaining that point is proved. Over any characteristic-zero extension the frozen face ideal forces one slope to vanish and the other to equal four thirds of G. The auxiliary lemma `exists_field_specialization_at_zero` proves specialization at zero for a faithful integral algebra over K[h] by lying over. `slopes_of_integral_boundary_family` applies it to the nine rows. Constructing that family from the fourfold is still open. For the second conjunct, `NineRowsGenericFibre.proof` supplies a nonzero position polynomial in the prime. This rules out dominance, so the stated rank implication follows directly, including the 21/23 split. There is no Hilbert polynomial computation. The other frozen input is `VelocityBoundary.proof`, described below.

## ThreefoldDominance — partial

Nondominance forces position transcendence degree at most two. If it is at most one, the proved tangent bound rules out an invariant threefold. The one local missing lemma is `no_threefold_over_position_surface`. This is the curve-fibre case. M148's boundary-place classification, leading tangency and subsequent Laurent coefficient contradiction at the surviving place still require a formal proof for the nine rows as in M160 §3. X106's `NZeroC2LiftsAccept` supplies the five indeterminate-profile syzygies on its branch. It does not supply the place argument. Frozen inputs here are `PlaceInduced.proof` and `VelocityBoundary.proof`.

## VelocityBoundary — proved

The velocity-degree bounds hold for all 24 universal rows. All seven leading vector-field formulas and all seven field-degree bounds hold without the profile guard. `chartSpecialization_nineRow` proves the universal-to-charged bridge on the position torus. `homogenizedAt_nine_velocity` computes the nine actual homogenized rows at the velocity boundary through table evaluation and two iterated derivatives, in any rational algebra with position inverses.

The normalized nine numerator polynomials generate the ideal with the three specified generators. `VelocityFaceCertificate` checks nine forward and three reverse ideal-membership certificates over the integers with rational scalings. Both inclusions hold for evaluation into any commutative rational algebra. The row-zero product on the other chart is checked by kernel reduction.

Lean checks all nine `faceOneValue_matches` evaluations and all eighteen `conicValue_matches` evaluations. This transfers the twelve model ideal-membership certificates to the actual frozen chart, and proves both conic substitutions on every row. The nine Laurent comparisons in `torusCompare_matches` also pass. They identify the actual leading rows at arbitrary position with their normalized forms times the position unit. The proof of this formula only needs invertible position coordinates. The combined check exited 137 under the original 3 GB cap. The split run started with that cap and completed after the orchestrator authorized 6 GB. The peak memory was not measured. The three second derivatives have separate proof modules.

## RadialDepths — proved

`QS.Proofs.RadialDepths` checks all three frozen conjuncts. The word bounds cover the seed tables, field and multiplier tables. Integer-weight filtrations propagate them through the charged derivatives. All 24 rows attain radial depth zero. No row contains depth one. The additive lower bound for the total profile depth holds both before and after the triangular substitution. For sharpness of all thirteen profile depths, two evaluations differing only in the indicated profile detect a monomial in the component at the claimed depth. Rows 0, 3 and 9 suffice. These are existence witnesses inside a proof of the universal support statements.

The depth-zero test uses the single rational state (t,c,d,a,u,v,eta) = (1,1,1,2,1,2,3) at delta = 1 and zero profiles. Evaluation on nested dual numbers checks all the required charged derivatives from the frozen word tables. The reusable filtered product, derivative and leading-component lemmas are in `PolynomialWeightFiltration`, `PolynomialLeadingComponent`, and `DualNumberDerivative`.

## CollisionFirstLayer — partial

The two rational witness vectors are explicit. The value at row one and the six-element zero set are kernel checked. Three named lemmas remain in `CollisionFirstCoefficients`.

- `collision_axis_equations` needs the general-position six-by-six pivot solution and all 24 residual identities on g = 0. The witnesses use M162's `q/axis_k.txt` and `review/q1_indep.txt`. X106's `NZeroC7AxisAccept` checks nine remainders on the narrower g = K = 0 axis.
- `collisionFormalPivot` needs the invertible leading pivot matrix and its formal-series solution at every torus position, under the frozen guards.
- `collision_centered_coefficients` needs the general-position Laurent coefficients through depth 9, including the nonzero depth-seven coefficient. M162 `q.md` §6 and REVIEW A1–A3 give the source calculations. The radial lower bounds justify the truncation but do not identify the coefficients.

## CollisionBoundaryOrders — partial

The norm is the product of the two factors in the split quadratic algebra. Convolution gives the vanishing ranges and the coefficients at orders 10 and 12. The proof derives the exact finite orders under their respective nonvanishing conditions and the infinite order on the axis. Pivot uniqueness on the two lines follows from the shared `collisionFormalPivot` above. Two additional lemmas remain in `CollisionLineFactors`.

- `lineFactor_coefficients` needs the order-five and order-six split-factor jets on both position lines. The D1 transfer inputs are X106's `NZeroVertex135Accept` and `NZeroVertex123Accept`, from M165's two vertex calculations.
- `lineFactor_axis` needs the nine all-series real-part identities, a common imaginary series with rational multiples, and the specified cubic coefficient 18. The axis remainders are in X106's `NZeroC7AxisAccept`. Passing to the common formal series and its normalization needs M165 `n0.tex`, Lemma 12.

## Remaining ideas within the original lane

Construct the rescaled eta as an integral element over the tangent-line parameter ring and specialize at zero to construct the missing fourfold boundary point. For dimension three, formalize the M148 place classification and connect X106's C2 identities to its Laurent argument. For the collisions, transport D1's accepted polynomials to the frozen row and pivot normalizations. I did not investigate new research questions.

## Reproducing the computations

From the repository root, run each of the four generators under the lane wrapper, then verify their generated Lean files against `swarm/X112/outputs.sha256`.

```sh
SW_CORES=12-15 swarm/sw run X112 swarm/X112/field_words.py
SW_CORES=12-15 swarm/sw run X112 swarm/X112/radial_samples.py
SW_CORES=12-15 swarm/sw run X112 swarm/X112/radial_tops.py
SW_CORES=12-15 swarm/sw run X112 swarm/X112/boundary_polys.py
sha256sum -c swarm/X112/outputs.sha256
swarm/sw lean X112 lean/check.sh
```

The repository check passed and audited 7,604 declarations. It reports `RadialDepths.proof` and `VelocityBoundary.proof` as proved. The six status lines and the audit result are in `swarm/X112/check.txt`. These are internal kernel checks of this lane. I stopped at the context limit after verifying the six assigned statements.
