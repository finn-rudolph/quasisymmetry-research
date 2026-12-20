# M313 result

GAP (X318, not mine to close in time): `IsoJoin.circularVacuum` for pairing `m = 1` is still
open. It is now the named lemma `IsoJoin.circularVacuum_one`
(`lean-pressure/QS/Proofs/IsodynamicJoinInputs_witness.lean`); `m = 0` is proved. Reason
below. No GAP in the natural-language construction for `circularVacuumCollar`.

Revision: Lean at 5c0c696 (branch M313). Checks: cached `lake build` of
`QS.Proofs.FiniteOrderFrontier_witness`, `QS.Proofs.IsodynamicZeroPairingJoin_witness`,
`QS.Proofs.IsodynamicJoinInputs_witness`, `QS.Proofs.IsodynamicJoinFixedModes_witness`,
`QS.Proofs.IsodynamicJoinTests_witness` and `QS.Proofs.IsodynamicNonzeroPairingJoin_witness`
(6395 jobs, success). The only `sorry` warnings in that closure are
`QS/Lib/CauchyKovalevskaya.lean:83` (`QS.CauchyKovalevskaya`, X320's statement, M312) and
`IsodynamicJoinInputs_witness.lean:13` (`IsoJoin.circularVacuum_one`).
`lean-pressure/README.md` "Proof checks" replace `check.sh` for this package, so I did not run it.

## Per statement

| statement | status |
|---|---|
| private `circularVacuumCollar` (`QS/Proofs/FiniteOrderFrontier_witness.lean`) | **proved**. Inherited obligation: `QS.CauchyKovalevskaya` only. No new `sorry`. |
| `QS.FiniteOrderFrontier_witness.proof`, `.below` (= `FiniteOrderCommonLine_witness`) | proved; inherited: `QS.CauchyKovalevskaya` only |
| `QS.circularVacuumCollar_of_solution` (the collar from any `IsCircularVacuumSolution`) | proved; standard axioms only |
| `QS.exists_circularVacuumSolution` | proved from `QS.CauchyKovalevskaya` (inherited `sorry`) |
| X318 `IsoJoin.circularVacuum` | proved except for the named `IsoJoin.circularVacuum_one` (m = 1, see GAP) |
| X318 `IsoJoin.circularVacuum_zero` (new) and `_zero_of_solution` | proved (`_of_solution`: standard axioms only; `_zero`: inherits `QS.CauchyKovalevskaya`) |
| `QS.IsodynamicZeroPairingJoin_witness.proof` | proved; now uses `IsoJoin.circularVacuum_zero`; inherited: `QS.CauchyKovalevskaya` only |
| `IsodynamicJoinInputs_witness`, `IsodynamicNonzeroPairingJoin_witness`, `…FixedModes…`, `…Tests…` | still depend on `IsoJoin.circularVacuum_one` |

`#print axioms` (scratch file, not committed):

- `[propext, Classical.choice, Quot.sound]`:
  - `QS.circularVacuumCollar_of_solution`
  - `QS.CircularVacuum.exists_collar`
  - `QS.IsoJoin.circularVacuum_zero_of_solution`
- `sorryAx` in addition:
  - `QS.exists_circularVacuumSolution`
  - `QS.IsoJoin.circularVacuum_zero`
  - `QS.FiniteOrderFrontier_witness.proof`, `QS.FiniteOrderFrontier_witness.below`
  - `QS.IsodynamicZeroPairingJoin_witness.proof`

  By the build warnings above, this `sorryAx` comes from `QS.CauchyKovalevskaya` only.

## Why `m = 1` is open

With pairing one, B·K = 1 forces a toroidal part B = ∇ψ × ∇φ + ∇φ. Unit strength on the join
then asks |∇ψ|² = R² − 1, so the meridian curve must stay in R > 1. My circle (2 + cos θ, sin θ)
touches R = 1. In hodograph form the same PDE ∂ₜY = ρ⁻¹(∂_θz, −∂_θρ) applies, but the join curve
must be parametrized by the poloidal potential, |∂_θY|² = c²R²/(R² − 1). For a circle that
parametrization comes from an ODE without closed form, so the Cauchy data are not explicit. Using
`QS.CauchyKovalevskaya` as is needs either analyticity of ODE solutions or an explicit analytic
closed curve with that speed law. Neither was in reach in the time left.

## Route and departures from the source

Source: statements/FiniteOrderFrontier.md, Witness, and the INBOX version: the Grad–Shafranov
Cauchy problem Δ*ψ = 0, ψ = 0, ∂ₙψ = R on the circle. X320's suggested route, in `fit.lean`,
recovers flux coordinates from ψ through `QS.CK.normalCoordinates`.

- **Hodograph form instead of ψ.** `QS/Defs/CircularVacuum.lean` (row `draft M313` in STATEMENTS.md)
  states the inverse flux map `Y(t, θ) = (ρ, z)`:
  - `∂ₜY = ρ⁻¹(∂_θz, −∂_θρ)`;
  - circle data `(2 + cos θ, sin θ)`;
  - 2π-periodic, with ρ > 0.

  The field is B ∘ G = ∂_θY/|∂_θY|², with G(t, θ, φ) = (ρ cos φ, ρ sin φ, z). The label is s ∘ G = t.
- **CK applied directly, without normalCoordinates.** `QS.exists_circularVacuumSolution` applies
  `QS.CauchyKovalevskaya` to a potential u with ρ²/2 = 9/4 + u_θ and z = u_t:
  - equation u_tt = −u_θθ/(2(9/4 + u_θ));
  - data g = 2 sin θ + sin 2θ/8, h = sin θ.

  Flux coordinates never have to be recovered from ψ. `QS.CK.normalCoordinates` (M315) is not used.
- **Geometry**:
  - local inverse of G by the inverse function theorem;
  - curl B = 0, since B is locally ∇θ;
  - div B = 0, since B = q⁻¹ ∇s × (e_z × x);
  - Boozer rows (1, 0) and (0, −1), quasisymmetry with (M, N) = (1, 0);
  - the rotation about e_z as the family translation.
- **Join.** On the join |B| = 1 and d|B|² = r ds with r = −2/(2 + cos θ). This is X317's −2/(aR)
  with a = 1.
- **Thin collar** (`exists_collar`):
  - |∂_θY| > 0 by the tube lemma;
  - injectivity modulo 2π by adapting the proof of Mathlib's `Set.InjOn.exists_mem_nhdsSet` to a
    relation (`exists_rel_nhds`), with local injectivity from the inverse function theorem.
- **X318, m = 0** (`QS/Proofs/CircularVacuumIsoJoin.lean`):
  - the same collar, thinned so that |B| is nonconstant on every leaf t ≠ 0, since
    ∂ₜ|∂_θY|⁻² = −2/(2 + cos θ) differs at θ = 0 and θ = π;
  - the field is reversed, −B: the collar's B has ∇s × B = −|B|² e_z × x, while `Vacuum` asks
    a = 1 and Ψ = s;
  - K = e_z × x, Φ = rotation, o = 0, e = north.
  - The regular action follows `RotationExample.isRegularAngularAction_rot`, but the `orbit` clause
    uses `orbit_of_rep` on I \ {0}. The join leaf is excluded by `no_rep_of_unit`: a
    constant-strength leaf has no primitive representation.
- **Edits outside my new modules (proof files only):**
  - `QS/Proofs/FiniteOrderFrontier_witness.lean`: the private proof, two imports and its docstring.
  - `QS/Proofs/IsodynamicJoinInputs_witness.lean`: `IsoJoin.circularVacuum` is now split by cases,
    with `IsoJoin.circularVacuum_one` new and named.
  - `QS/Proofs/IsodynamicZeroPairingJoin_witness.lean`: uses `IsoJoin.circularVacuum_zero`.
  - `QS/Proofs/CircularVacuumCollar.lean`: now an exposed public section.

New modules:
- `QS/Defs/CircularVacuum.lean`
- `QS/Proofs/CircularVacuumExistence.lean`, `…Map`, `…Field`, `…Join`, `…Collar`, `…IsoJoin`

## Proposed changes to frozen statements

None.

## Noticed

- `Set.InjOn.exists_mem_nhdsSet` (Mathlib) extends to "injective modulo an equivalence" with the
  same three-line proof (`exists_rel_nhds`). This is useful for any periodic chart.
- `isRegularAngularAction_rot` asks for a primitive representation on every leaf. That is never true
  for a band containing a constant-strength join. A variant with `hrep` on I \ {t₀} plus
  `no_rep_of_unit` at t₀ would serve every isodynamic-join witness.
- `IsCircularVacuumSolution` is the natural interface for a hodograph-type CK application. A
  version with general analytic join-curve data (ρ₀, z₀, speed) would also give m = 1, given an
  explicit admissible curve.
- `QS.CauchyKovalevskaya` sufficed as stated. The periodic strip, analyticity and the explicit
  trigonometric data were enough, and uniqueness was not needed.
