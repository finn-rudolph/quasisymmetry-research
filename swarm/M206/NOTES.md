STATUS 07:31 | now: DONE, all three witnesses (02, 03, 04) PROVED, no sorry, no GAP, check.sh PASS at 29b46c5, result.md written | since last: hasCoreData_rot_smul (F₀ = μ², A₀ = μ), 41 fit test | next: none

# M206 notes

Assignment: prove `QS.RegularAngularAction_witness`, `QS.AngularDefect_witness`, `QS.AxialStrength_witness`
(lean-pressure). Helper modules `QS/Proofs/RotationExample*.lean`, namespace `QS.RotationExample`.

## Done (commits 0c4ce34, 51c6a0e)
- `RotationExampleAction`: rotation about `e_z`, generator `cross north`; free circle action on any
  rotation-invariant set with `q ≠ 0` (`isFreeCircleAction_rot`), `DΦ_v = rotCLM v`, `det = 1`,
  `div K = 0`, `fderiv_invariant` (invariant scalar ⇒ `K f = 0`), `fderiv_equivariant`
  (`DB K = K × B`), `lieBracket_equivariant`, `strengthSq_equivariant`, `field_invariant_rot`.
- `RotationExampleOrbit`: `orbit_of_rep` (one chart per leaf suffices), `orientation_of_orbit`,
  `hasAngularOrbit_chart` (rotation = `φ ↦ φ + v` in M192's `chart r A g`), and the assembly
  `isRegularAngularAction_rot` (all clauses but the pointwise profile identities).
- `RotationExampleFillings`: `extended_resonant`, `extended_varying`, `parallelCurrent_ne`,
  `axial_of_equivariant` (`F = 1`, `DB B = -x`, curvature `-x` on Γ), `hasAxialStrength_*`.
- `RotationExamplePoloidal`: the 02 band `varying - resonant`, its chart `polChart r` (weight
  `gdenom/ρ³`, rows `(-κ/4, 0)`, `(0, -1)`, phase `(1, 0)`), `regular_poloidal`.
- Axioms of the three `X.proof`: propext, Classical.choice, Quot.sound.

- `RotationExampleCore` (fa8d11c, 29b46c5): `hasCoreData_rot_smul` / `hasCoreData_rot`,
  `hasCoreProducts_rot`, `hasCoreProducts_varying_sub`; fit to 05/06/07/41 conjuncts typechecked in
  `QS/Tests/RotationExampleInterfaces.lean`.

## Checks
- `swarm/sw lean-pressure M206 check.sh` at 51c6a0e: PASS, 115 rows, 86 frozen, 0 forbidden, 4121 decls.
- Again at 29b46c5 (final): PASS, 287 files, 0 forbidden, 4145 decls; output in `check.txt`.
- `#print axioms` via `lean-pressure/scratch/M206.lean` (not in git).
