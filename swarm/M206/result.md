# M206 result

All three assigned witnesses are proved. There are no `sorry` lemmas and no GAP. `check.sh` passes at 29b46c5
(see `check.txt`: 287 project files, 0 forbidden hits, build exit 0, 4145 declarations audited, and all three
rows read `frozen proved`). `#print axioms` gives `propext, Classical.choice, Quot.sound` for each of the three
`X.proof`s.

## Per statement

| # | statement | result | proof |
|---|-----------|--------|-------|
| 02 | `QS.RegularAngularAction_witness` | proved | `isRegularBand_poloidal`, `angularLeaves_poloidal`, `gradient_pressure_ne_zero`, `regular_poloidal` (`RotationExamplePoloidal`) |
| 03 | `QS.AngularDefect_witness` | proved | `isAngularFilling_*` (M192), `extended_resonant`, `extended_varying`, `parallelCurrent_ne` (`RotationExampleFillings`) |
| 04 | `QS.AxialStrength_witness` | proved | `regular_resonant`, `regular_varying`, `hasAxialStrength_*`, `fieldCurvature_*` (`RotationExampleFillings`) |

The three main proof files only contain the assembled terms. All work is in the new helper modules
`QS/Proofs/RotationExample{Action,Orbit,Fillings,Poloidal,Core}.lean` (namespace `QS.RotationExample`) and in the
test file `QS/Tests/RotationExampleInterfaces.lean`. No frozen module and no other lane's file was edited.

## GAPs

None.

## Route departures from the source

- I checked each action directly on the rotation and on exactly the prescribed domain (`U \ Γ` for the regular
  actions, `U` and `Γ` for the extended ones). I did not use theorem 02, 03, 04 or the main existence theorem
  for any property of the specified maps.
- **Orbit clause.** It reduces to one primitive representation per leaf (`orbit_of_rep`, through M196's
  `angular_description_transfer`). In M192's `chart r A g`, the rotation is the translation `φ ↦ φ + v`
  (`rot_chart`, `hasAngularOrbit_chart`), so M192's charts already carry the orbit with `(m, n) = (1, 0)`.
- **Axial data come from equivariance, not from component derivatives.** `B ∘ R_v = R_v ∘ B` gives
  `DB K = K × B` (`fderiv_equivariant`), and hence `[K, B] = 0`. An invariant scalar has `K f = 0`. On `Γ`,
  `B = μ K` then gives `F = μ²`, `DB B = -μ² x` and curvature `-x` (`axial_of_equivariant_smul`).
- **02 needs a new chart.** The band field `varying - resonant` is purely poloidal, so M192's charts (which
  carry an azimuthal shift) do not apply.
  - `polChart r = chart r (reparam (gdenom r / ρ³)) 0` has rows `(-κ/4, 0)` and `(0, -1)` and primitive phase
    `(1, 0)`.
  - The strength along a leaf is equal at `α = 0` and `α = π`, so the primitive phase compares `α = 0`
    (`16 r²`) with `α = π/2` (`4 r² + 4 r⁴`).

## Proposed changes to frozen statements

None. The three witnesses hold as stated.

## Noticed

- **`HasAxialStrength` is automatic for rotation-equivariant fields.** For any rotation-equivariant
  equilibrium that is `μ K` on `Γ` with `dp = 0` there, `HasAxialStrength Γ B p (μ²)` holds and the curvature
  is `-x` (`hasAxialStrength_of_smul`). No computation is specific to the field.
- **Reusable for later witnesses.** These lemmas cover later witnesses whose action is the vertical rotation
  (05, 06, 07, 11, 17, 41). Their fit is typechecked against those statements' conjuncts in
  `QS/Tests/RotationExampleInterfaces.lean`.
  - `isFreeCircleAction_rot`: a free circle action on any rotation-invariant set with `q ≠ 0`.
  - `det_fderiv_rot`, `divergence_cross_north`, `lieBracket_equivariant`, `strengthSq_equivariant`,
    `field_invariant_rot`: the rotation's Jacobian, divergence, bracket and invariance facts.
  - `isRegularAngularAction_rot`: assembles a regular rotation action from per-leaf representations and
    pointwise profile identities.
  - `hasCoreData_rot_smul` (`F₀ = μ²`, `A₀ = μ`) and `hasCoreData_rot` (`μ = 1`): `HasCoreData` for any
    extended rotation action of an equivariant equilibrium equal to `μ K` on `Γ`. For 41, the second
    conjunct of `ZeroHessianCircle_witness` follows from an equilibrium and an extended action of
    `b • resonant`.
  - `hasCoreProducts_rot` and `hasCoreProducts_varying_sub C`: orbit products `shiftedSolid` with `ρ = Ψ - Ψ₀`,
    for every constant shift of the primitive.
  - `hasCoreData_resonant`, `hasCoreData_varying`.
  - From 05's statement onward, the missing piece is only the extended action in the label `s²` on
    `Ioo 0 (1/16)` (see the test file).
- **02's band field.** As the source says, the field has no azimuthal component (`poloidal_apply`;
  `A = 0` in `regular_poloidal`) and vanishes on the omitted circle, so this example tests zero pairing on a band only.
