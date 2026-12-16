# X228 · Companion 21, affine poles

Both assigned theorems in
[ParticularPlaceTilts](../../lean-pressure/QS/Proofs/ParticularPlaceTilts.lean)
are proved with their original statements. Lean checked them at
`4ab8ae01eba41745629139ce6e314423059ebc2a`. No new admissions, mathematical
gaps or proposed changes to frozen statements. This is a targeted internal
verification. The combined audit belongs to ORCH.

| Root under `QS.PressurePlace` | Result of `#print axioms` |
|---|---|
| `Affine.Double.exclude` and `Orbit.double_test` | Only `propext`, `Classical.choice`, `Quot.sound` |
| `Affine.Linear.exclude` and `Orbit.linear_test` | Only the same three |
| `Orbit.no_linear` and the separate root `QS.ParticularPlaces.proof` | Also `sorryAx`, inherited |

At this revision `no_linear` obtains the common lift through `linear_coeff`
and uses finite and zero bounds through `n_projection`, `zero_slow` and
`zero_one_sided`. The full statement also has the inherited pole obligations
`fast_coeff`, `spin_fine`, `tilt_both`, `spin_lift`, `spin_test`,
`half_residual` and `finite_mixture`. See [X200, steps 1–7 and 10–13](../X200/result.md).
The present work closes steps 8 and 9. Neither assigned theorem depends on
any of those admissions.

## Argument and changes from X151

Use one pole of k. Put Z = x in [I](../X151/affine.md) and Z = z in
[L](../X151/algebraic_rigidity.md). The given leading term makes Z/k a unit.
`Model.Fits.rows` uses the motion to differentiate the exact substitutions,
pulls back the unrestricted Q, C and M rows and reduces Z². In
[PlaceAffineLaurent](../../lean-pressure/QS/Proofs/PlaceAffineLaurent.lean),
`Poly.Represents.coeff` separates every degree. Its contribution is a
scalar times kᵈ (Z/k)^(d mod 2), so a highest nonzero degree would dominate
all lower ones, even at a ramified pole. In both cases the degree-three Q
coefficient is 6n b₁₁. Thus `Vanishes.b11` gets b₁₁ = 0 without the lift.

* **Double.** For y = −1/9 and 5/583, scale by n. In k-degrees, use
  Q₂, Q₀, M₄, C₄, C₀, M₂ for E, B, c₃₀, c₁₂, F₄, H, then Q₋₂ for n².
  `Double.vanish` leaves C₂, M₋₂, M₀ of degrees 3, 6, 7 in I₂/n, t₀/n.
  The given x² identity suffices without reusing the norm or reality of t₀.
* **Linear.** For y = 5/583, `Linear.normalize` deduces e,c ≠ 0 from
  e²c = n² ≠ 0. Take ℓ = n/e, so ℓ² = c. Set i = I₂/ℓ, t = t₀/ℓ,
  U = ey/c and S = e². Then bU = 4 − 2t, S = 5 − 2t − 4U and
  339889 U² ℓ⁴ = 25 S. These identities work over ℂ. Once the shape and
  scalar identities are supplied, the final test needs neither the norm
  nor the extra reality, positivity or b ≠ 2 hypotheses.
  In L2 powers of h, Q₁ gives (2 − t) times a quadratic in U. At t = 2,
  C₁ recovers the same quadratic up to −S², a unit
  (`Linear.Normal.quadratic_zero`). Retaining M₁ alongside C₋₁ and M₀
  avoids the N₂ projection. `Linear.vanish` gives four polynomials of
  degrees 3, 3, 5, 6 in i, t, U.

Elimination multiplies through the pivots. Cancellation checks the product
back and requires a nonzero factor. Each branch replaces the final
resultants by one integer identity ∑ aⱼ pⱼ = N ≠ 0.
[PlaceAffineBezout](../../lean-pressure/QS/Proofs/PlaceAffineBezout.lean)
checks each sum directly with `Cert.checkSum_sound`.
[PlaceAffineChecks](../../lean-pressure/QS/Proofs/PlaceAffineChecks.lean)
checks all three lists against the actual row computations and applies
`inconsistent`. The generator's modular linear algebra only selects a
subsystem for finding multipliers. Lean verifies the identities over the
integers and applies them over ℂ.

## Targeted checks and cleanup

Cluster job 33289940 completed with exit 0. The stripped log in the main
checkout at `4921c95`, `rounds/R24/cluster_out/X228_affine/affine_33289940.txt`,
matches the returned log byte for byte. The cached build took 3563.61 s wall,
2206.33 s user and 140.29 s system, with largest process RSS 9,160,928 KiB.
The batch peak was 14,047,648 KiB. The earlier local run hit the 5 GiB
allocation and job 33280189 hit a scratch quota. Both were unfinished.
The retry used the same direct identities. No runs remain.

The [target list](cluster/README.md) and [axiom probes](Axioms.lean)
correspond to the following commands in `lean-pressure/`.

```sh
lake build QS.Proofs.PlaceAffineChecks QS.Proofs.ParticularPlaceTilts QS.Proofs.ParticularPlaces QS.Tests.ParticularInterfaces
lake lean ../swarm/X228/Axioms.lean
```

The only generated file,
[PlaceAffine.lean](../../lean-pressure/QS/Data/PlaceAffine.lean), holds
the three sets of final rows, multipliers and nonzero constants together.
The rows are the exact inputs shared by the coefficient comparisons and
the Bézout checks. The multipliers and constants witness inconsistency.
Lean evaluates all intervening substitutions directly. No file was
separated for size or local memory.

At `b14dd9d` I removed the obsolete generator size assertion. Running
`swarm/sw run X228 lean-pressure/gen/place_affine.py` and comparing with
`4ab8ae0` using `cmp` confirmed identical output, 191350 bytes, SHA-256
`1cf7dfa160edaf3a3325ac153f1057b42924c9aefc4ff922331684caac2691c2`.
All Lean sources match the verified revision. No repeated package audit or
comparator. The main JOBS register already records both jobs. The lane
has no net change to it.
