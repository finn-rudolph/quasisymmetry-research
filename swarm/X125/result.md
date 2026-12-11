# X125 threefold proof lane

## Frozen statements

| Statement | Kernel status on this branch |
| --- | --- |
| `CollisionFirstLayer` | Proved. The axiom audit reports no transitive `sorry`. |
| `ThreefoldDimension` | The position-surface exclusion is proved. The second conjunct calls the permitted upstream `QS.NineRowsGenericFibre.proof`, whose body is still `sorry`. |
| `ThreefoldDominance` | Open at the unassigned `QS.no_threefold_over_position_surface`. This is the curve-fibre obstruction of M148 §§2–6 and M160 §3. |
| `CollisionBoundaryOrders` | Open at the unassigned `QS.TStar.Grading.lineFactor_coefficients` and `lineFactor_axis`. They supply the order-five and order-six factor coefficients on the two position lines and the full double-root axis identity. The dependency on formal pivot uniqueness is discharged. |

## Boundary slope and pivot

`FourfoldBoundarySlope.lean` constructs X88 §5's field point from the actual nine rows. Choose a position basis using the nonconstant time coordinate and one other position. Equality in the tangent bound gives two independent velocities over the position field B. Their slope s is transcendental, and h = 1/a is transcendental over B(s). The three scaled velocity coordinates belong to B(s)[h]. Extend the specialization h = 0 to a valuation ring of an algebraic closure. The a = 0 face exclusion forces the scaled square root of eta into that valuation ring. Taking residues in the nine row equations leaves the original slope s in the residue field. The construction uses no profile nonvanishing assumption. [Boundary-slope proof](../../lean/QS/Lib/FourfoldBoundarySlope.lean)

`CollisionPivotSystem.lean` expresses the six first variations as an affine system in the six corrections. `CollisionPivotJacobian.lean` reads the three seed polynomials in a dual quadratic algebra, checks all 36 integer Jacobian entries and proves the determinant is 8230118400. The radial origin and the full G = 0 axis have that determinant. The determinant is a power-series unit, which gives existence and uniqueness in `collisionFormalPivot` for every G. [Pivot Jacobian](../../lean/QS/Lib/CollisionPivotJacobian.lean)

## The 24 first layers

The table proof follows M162 §6 and REVIEW A1–A3. The two nominal degrees determine every power of z and h in the frozen table words. Charged differentiation preserves the calculation modulo h², including on the three inverse coordinates. `BigradedRowHomogenization.lean` identifies this evaluator with the original Laurent-normalized homogenization. Its identity on the unit torus extends to polynomial arguments over complex algebras, including nilpotents.

The generator derives the two raw velocity bands of the four lower and four upper seeds and their first two charged derivatives. For each row it emits a sparse coefficient list for differentiation and a Horner polynomial for substitution. Lean checks their agreement over the generic position torus. The lower seed H04 has 99 original chunks. Lean checks their word decoding in groups of eight before collecting the two full bands. To differentiate a row, it multiplies ten sparse partial derivatives by the frozen field components, then adds the charge term. The projection onto the square-zero ideal is a derivation on dual numbers, which proves this sparse calculation gives the actual first variation. This includes the two uncharged W derivatives used in the upper basis. Substitution in the dual quadratic algebra keeps all six corrections free. Real and imaginary comparison with the published affine data determines all seven input coefficients in each component. [Frozen-row evaluation](../../lean/QS/Lib/CollisionFrozenEvaluation.lean) and [source comparisons](../../lean/QS/Lib/CollisionSourceChecks.lean)

The six pivot equations determine a finite candidate modulo z¹⁰. The kernel comparisons modulo G z¹⁰ prove the complete axis identities and the centered formulas through depth nine. Pivot uniqueness identifies the finite candidate with the reduction of the actual formal solution. A common witness is d₇ = −1/(10 t² c² d²), witnessed at (1,1,1). `frozen_affine_at` itself only requires delta = 1 and the three nonzero position coordinates. [First-layer coefficients](../../lean/QS/Lib/CollisionFirstCoefficients.lean)

## Artifacts and checks

The ten X112 generated files are in `lean/QS/Data/`. Their four generators are in `lean/gen/`. Generator commands, frozen input hashes and output hashes are in the generators and `lean/STATEMENTS.md`. The hash-pitfall measurements are in `lint64.txt` and `collision_lint64.txt`. Two reproducible rational tests compare the stored sparse and Horner evaluations with the separate signed-exponent implementation in `collision_rows.py`.

The whole-project check passed at the registered Lean tree in `check.txt`. It built all 765 project files, found zero forbidden constructs and audited 20,395 declarations. All 200 frozen hashes matched. The 6 GB workstation scope sufficed, including separate rebuilds of W12Second and W21Second. The two-point cross-check built in 2.8 seconds. These are internal kernel and generator checks. [Audit extract](check.txt) and [data register](../../lean/STATEMENTS.md)

The direct nested-dual audit at `be2535a` exceeded the local memory cap on row 23. In cluster job 32582681, row 23 alone built in 33 min 24 s at 156 GB peak. The parallel build exhausted its 256 GB allocation on rows 19 and 20 at 22:17. The source aggregator never ran in that job. The final proof uses the sparse and Horner comparisons checked locally within 6 GB. The orchestrator recorded the job outcome in the R20 job ledger at 22:25.

I found no mathematical gap and propose no change to a frozen statement. The deferred work is the three certificate-dependent lemmas listed above. The upstream generic-fibre proof is also outside this lane.
