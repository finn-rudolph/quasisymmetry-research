# X275 · Both signed products proved

[Constraints.products](../../lean-pressure/QS/Proofs/AlgStarMixed.lean#L44)
proves both implications shared by 13 and 20 from X271's
[Constraints](../../lean-pressure/QS/Proofs/AlgStarSection.lean).
No GAP, no remaining named obligations, inherited or new, and no proposed
change to a frozen statement. The proof starts at the residual equations.
Deriving those equations from each actual series is outside this lemma.

| Hypotheses beyond the residual rows | Conclusion | Lean evidence |
|---|---|---|
| V = 0 | X⁸Y⁷ = 0 | [zeroV_check](../../lean-pressure/QS/Data/AlgStarMixed.lean#L883) and [pure_product](../../lean-pressure/QS/Proofs/AlgStarMixed.lean#L25) |
| V, X and Y all nonzero, giving W₀ = 0 by the pole law | X¹⁴Y² = 0 | [withPole_check](../../lean-pressure/QS/Data/AlgStarMixed.lean#L4593) and [pole_product](../../lean-pressure/QS/Proofs/AlgStarMixed.lean#L36) |

## Verification

Cluster job **33343829** passed at revision
`3cda2520339b83f8f307127579caa5e7704b00cf` with Lean 4.36.0 and cache
33126660. The [accounting and four axiom reports](checks.txt#L49-L67)
are excerpts from `ea5eb9e:rounds/R24/cluster_out/X275_mixed/mixed_33343829.txt`.
Both closed checks use only `propext`. The common soundness lemma
`Mixed.gives` and the public `Constraints.products` use only
`propext`, `Classical.choice` and `Quot.sound`.

The exact cluster entry point at launcher revision `39f949b19` was

```sh
swarm/ORCH/cluster/pressure_merged.sh X275 3cda2520339b83f8f307127579caa5e7704b00cf targets mixed
```

The X275 branch of `pressure_targets.sh` selected one Lean thread on
the two-CPU allocation. In the cached `lean-pressure/` project it ran

```sh
export LEAN_NUM_THREADS=1
lake build QS.Proofs.AlgStarMixed QS.Data.AlgStarMixed
lake lean scratch/TargetAxioms.lean
```

The [axiom file and local replay](checks.txt#L69-L85) show both imports and all four roots.
Lake found all three installed modules up to date at `555ede4`. The local
axiom output matched the cluster output exactly. X271 received the same
sources at `1db30a1`. The [provisional report](result_1.md) is preserved.

| Measurement | Result for the joint run |
|---|---|
| Slurm job | 01:00:49 elapsed, exit 0:0, no restart |
| Batch peak memory | MaxRSS 34,167,580 K, recorded as 34.2 GB by ORCH |
| Timed Lake build | 3,563.89 s elapsed, 2,247.77 s CPU comprising 2,073.30 s user and 174.47 s system |
| Largest build process | 26,719,672 KiB RSS |

The timer covered the build of both products together. The log gives
no separate CPU totals for each product or the subsequent axiom query.

## Why retain the two multiplier lists

The [input](../../lean-pressure/QS/Data/AlgStarInputs.lean) gives polynomial
equations. To deduce a product, the proof needs a combination of those
equations equal to a positive integer times that product. A search for a
shorter relation by cancelling powers of X or Y found no replacement.
The [generator](../../lean-pressure/gen/alg_star_mixed.py) solves systems
of orders 503 and 2165 once. Retaining their final multipliers lets the
kernel verify the two combinations directly with [Cert.checkSum](../../lean-pressure/QS/Lib/AlgStarMixedCheck.lean).
No pivot selection, rank assertion or rational solve enters the trusted
argument. The [one registered file](REGISTER.md) contains the witnesses
and their checks. It omits matrices, transformed inputs and intermediate
products. The [integer readback](checks.txt#L45-L47) also recovered zero
in every coefficient from the emitted literals.

| Degree | Multiplier terms | Positive scale in bits | Term products | Coefficients checked by readback |
|---|---:|---:|---:|---:|
| 15 | 835 | 5,158 | 71,697 | 882 |
| 16 | 3,668 | 20,463 | 554,185 | 3,811 |

## Connection to the equations

The variable order in increasing base-256 digits is X, Y, B, V, A, d, h.
Rows 0–11 are pressure residuals and rows 12–23 are differentiated N
residuals. Source order i corresponds to coefficient 2i of X271's series.
The order-five N equation loses its diagonal term. The pressure law has
its resonance at order six, where R₆ determines W₀. No step sets N₅ to zero.

We follow [X158 §3](../X158/algebraicity.md#3-the-last-surface) and restore
the full identities before checking them. For transformed rows Pᵢ,
multipliers Uᵢ and target T, divide ∑ UᵢPᵢ − T by P₄, whose A² coefficient
is 240. The remainder is zero. Set U₄ to the negative quotient and
replace the weighted variable by dX²Y for V = 0 or by dXY otherwise.
For the latter identity the coefficient of W₀ is
−∑ Uᵢ (∂ₕFᵢ / ∂ₕW₀), using exact polynomial quotients with
∂ₕW₀ = −8X²Y²V/3. This restores all h terms.

Divide the multipliers by the original positive row denominators,
including 2304 for W₀, and clear the remaining denominators together.
Lean checks the resulting integer identity on the original rows, dropping
terms containing V only in the first case. Both deductions work over
any characteristic-zero field. The complex algebra map supplies that
property in the public theorem. The second deduction needs only W₀ = 0
in addition to the rows. The three nonvanishing hypotheses serve solely
to obtain this equation.
