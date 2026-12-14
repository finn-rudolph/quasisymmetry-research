STATUS 07:21 | now: all three witnesses (02, 03, 04) PROVED, no sorry, check.sh PASS at 51c6a0e | since last: RotationExample{Action,Orbit,Fillings,Poloidal} | next: HasCoreData/orbit products of the rotation for later witnesses (06, 05)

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

## Checks
- `swarm/sw lean-pressure M206 check.sh` at 51c6a0e: PASS, 115 rows, 86 frozen, 0 forbidden, 4121 decls.
- `#print axioms` via `lean-pressure/scratch/M206.lean` (not in git).
