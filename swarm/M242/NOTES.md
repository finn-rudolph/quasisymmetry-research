STATUS 17:20 | now: done, result.md written | since last: part (a) proved sorry-free (quartic_forcing_V/Z), substituted into the trace identity (fderiv_traceRest_V/Z, first/second_moment_of_traceRest); check.sh PASS on 6459431 | next: none (part (b) is M243's)

# M242 notes

## State

All four new modules build; every public theorem has axioms `propext, Classical.choice, Quot.sound`
(`#print axioms` via `swarm/sw lean-pressure M242 lake lean scratch/M242.lean`).

| Module | Content |
|---|---|
| `QS/Proofs/MomentForcingAlgebra.lean` | `IsSymmFour` (adjacent swaps), `words`, `diag_expand`, `coeffs` (polarization of the binary quartic), `frame_sum`, `forcing_V`, `forcing_Z`, `sum_frame_bilin_real`, `sum_frame_four` |
| `QS/Proofs/MomentForcingJet.lean` | `iteratedFDeriv_three_bilin_flat` (Leibniz with a flat factor), `iteratedFDeriv_three_mul_flat`, `iteratedFDeriv_three_apply_flat`, `fderiv_fderiv_slice`, `isSymmFour_fderiv` (new swap `2 3`), `fderiv_frame_trace` |
| `QS/Proofs/MomentForcing.lean` | `forcingField` (`Y = ½∇F × B`), `accel_mul_pairing` (`ζA = dΨ(Y)`), `forcingField_core` (`Y = -V`), `fderiv_four_field`, `accel_field_flat`, `fderiv_three_accel_field` (`A₀D³ζ(a,b,c) = -D⁴Ψ(a,b,c,V)`), `quartic_diag`, `fderiv_frameTrace_accel`, `frame_core`, **`quartic_forcing_V`**, **`quartic_forcing_Z`** |
| `QS/Proofs/MomentForcingTrace.lean` | `traceRest` (R), `traceRest_eq`, `fderiv_traceRest`, **`fderiv_traceRest_V`**, **`fderiv_traceRest_Z`**, **`first_moment_of_traceRest`**, **`second_moment_of_traceRest`** |

## Route (as built)

1. `A·BF = dF(B × ∇Ψ)` on `U` (`PrimitiveRank.pairing_mul_strength_deriv`), `ζ = BF/2`, so
   `ζA = dΨ(Y)` with `Y = ½ ∇F × B`; `Y(x) = -V(x)` on the core.
2. Leibniz bound (third order) with flat factors: `D³(ζA)(x) = A₀ D³ζ(x)` (ζ flat to order 2),
   `D³(dΨ(Y))(x)(m) = D⁴Ψ(x)(m, Y x)` (dΨ flat to order 2).
3. Hence `A₀ D³ζ(x)(a, b, c) = -D⁴Ψ(x)(a, b, c, V)`.
4. Symmetry of `D⁴Ψ(x)`, slot vanishing with `B x` (M216 `iteratedFDeriv_four_last`),
   polarization of the binary quartic on `span(Z, V)` (five evaluation points).
5. Frame invariance of `Σ_u G(u, u)` for real bilinear `G`; evaluate in `(T, N, L)` with
   `N = k(Z + mV)`, `L = V/k`.

Pitfall: writing the type `E3 →L[ℝ] E3 →L[ℝ] E3 →L[ℝ] E3 →L[ℝ] ℝ` needs
`set_option maxSynthPendingDepth 3` (only in `MomentForcingAlgebra`); types inferred from `fderiv`
need nothing.
