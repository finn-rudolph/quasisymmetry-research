# Open obligations in the 88 checked closures

Each link points to the exact declaration still using `sorry`. Callers are immediate references within these closures. A root counts itself in the last column.

| Obligation | Direct callers | Affected roots |
|---|---|---:|
| [`QS.ActiveClockField_witness.proof`](../../../lean-pressure/QS/Proofs/ActiveClockField_witness.lean#L5) | root | 1 |
| [`QS.BinormalMixedRigidity_witness.proof`](../../../lean-pressure/QS/Proofs/BinormalMixedRigidity_witness.lean#L5) | root | 1 |
| [`QS.BinormalSliceRigidity_witness.proof`](../../../lean-pressure/QS/Proofs/BinormalSliceRigidity_witness.lean#L5) | root | 1 |
| [`QS.ClockCurveExclusion.proof`](../../../lean-pressure/QS/Proofs/ClockCurveExclusion.lean#L5) | root | 1 |
| [`QS.ClockCurveExclusion_witness.proof`](../../../lean-pressure/QS/Proofs/ClockCurveExclusion_witness.lean#L5) | root | 1 |
| [`QS.CoreZero.Background.critical_gain`](../../../lean-pressure/QS/Proofs/CoreZeroOpen.lean#L48) | `QS.CoreZero.Background.exclude` | 5 |
| [`QS.CoreZero.Background.pressure_elimination`](../../../lean-pressure/QS/Proofs/CoreZeroOpen.lean#L61) | `QS.CoreZero.Background.exclude` | 5 |
| [`QS.CubicFirstExclusion.proof`](../../../lean-pressure/QS/Proofs/CubicFirstExclusion.lean#L5) | root | 1 |
| [`QS.CubicFirstExclusion_witness.proof`](../../../lean-pressure/QS/Proofs/CubicFirstExclusion_witness.lean#L5) | root | 1 |
| [`QS.DefiniteBoozerDisk_witness.proof`](../../../lean-pressure/QS/Proofs/DefiniteBoozerDisk_witness.lean#L5) | root | 1 |
| [`QS.DefiniteCircle.proof`](../../../lean-pressure/QS/Proofs/DefiniteCircle.lean#L5) | root, `QS.AngularRigidity.proof` | 4 |
| [`QS.DefiniteCircle_witness.proof`](../../../lean-pressure/QS/Proofs/DefiniteCircle_witness.lean#L5) | root | 1 |
| [`QS.IndependentClockDimension.proof`](../../../lean-pressure/QS/Proofs/IndependentClockDimension.lean#L5) | root | 1 |
| [`QS.IndependentClockDimension_witness.proof`](../../../lean-pressure/QS/Proofs/IndependentClockDimension_witness.lean#L5) | root | 1 |
| [`QS.IndependentClockExclusion.proof`](../../../lean-pressure/QS/Proofs/IndependentClockExclusion.lean#L5) | root | 1 |
| [`QS.IndependentClockExclusion_witness.proof`](../../../lean-pressure/QS/Proofs/IndependentClockExclusion_witness.lean#L5) | root | 1 |
| [`QS.ParticularAlg.fast_branch`](../../../lean-pressure/QS/Proofs/ParticularAlgSurface.lean#L22) | `QS.ParticularAlg.fast_of_transcendental_norm` | 3 |
| [`QS.ParticularAlg.fast_early`](../../../lean-pressure/QS/Proofs/ParticularAlgSurface.lean#L43) | `QS.ParticularAlg.fast_tests` | 3 |
| [`QS.ParticularAlg.fast_pair`](../../../lean-pressure/QS/Proofs/ParticularAlgSurface.lean#L48) | `QS.ParticularAlg.fast_tests` | 3 |
| [`QS.ParticularAlg.signed_limits`](../../../lean-pressure/QS/Proofs/ParticularAlgRadial.lean#L91) | `QS.ParticularAlg.signed_endpoint` | 3 |
| [`QS.ParticularAlgebraicity_witness.proof`](../../../lean-pressure/QS/Proofs/ParticularAlgebraicity_witness.lean#L5) | root | 1 |
| [`QS.ParticularConics_witness.proof`](../../../lean-pressure/QS/Proofs/ParticularConics_witness.lean#L5) | root | 1 |
| [`QS.ParticularPlaces_witness.proof`](../../../lean-pressure/QS/Proofs/ParticularPlaces_witness.lean#L5) | root | 1 |
| [`QS.PressureP6Rigidity.proof`](../../../lean-pressure/QS/Proofs/PressureP6Rigidity.lean#L5) | root | 1 |
| [`QS.PressureP6Rigidity_witness.proof`](../../../lean-pressure/QS/Proofs/PressureP6Rigidity_witness.lean#L5) | root | 1 |
| [`QS.PressurePlace.Orbit.double_test`](../../../lean-pressure/QS/Proofs/ParticularPlaceTilts.lean#L47) | `QS.PressurePlace.Orbit.no_linear` | 3 |
| [`QS.PressurePlace.Orbit.fast_coeff`](../../../lean-pressure/QS/Proofs/ParticularPlaceFast.lean#L26) | `QS.PressurePlace.Orbit.fast_lift`, `QS.PressurePlace.Orbit.speed_pole` | 3 |
| [`QS.PressurePlace.Orbit.finite_mixture`](../../../lean-pressure/QS/Proofs/ParticularPlacePole.lean#L71) | `QS.PressurePlace.Orbit.pole` | 3 |
| [`QS.PressurePlace.Orbit.half_residual`](../../../lean-pressure/QS/Proofs/ParticularPlacePole.lean#L45) | `QS.PressurePlace.Orbit.half_mixture` | 3 |
| [`QS.PressurePlace.Orbit.linear_coeff`](../../../lean-pressure/QS/Proofs/ParticularPlaceOptions.lean#L33) | `QS.PressurePlace.Orbit.linear_lift`, `QS.PressurePlace.Orbit.tilt_profile` | 3 |
| [`QS.PressurePlace.Orbit.linear_test`](../../../lean-pressure/QS/Proofs/ParticularPlaceTilts.lean#L64) | `QS.PressurePlace.Orbit.no_linear` | 3 |
| [`QS.PressurePlace.Orbit.n_projection`](../../../lean-pressure/QS/Proofs/ParticularPlaceN.lean#L32) | `QS.PressurePlace.Orbit.linear_pole`, `QS.PressurePlace.Orbit.n_identity` | 3 |
| [`QS.PressurePlace.Orbit.spin_fine`](../../../lean-pressure/QS/Proofs/ParticularPlaceSpin.lean#L28) | `QS.PressurePlace.Orbit.spin_pole` | 3 |
| [`QS.PressurePlace.Orbit.spin_lift`](../../../lean-pressure/QS/Proofs/ParticularPlacePole.lean#L22) | `QS.PressurePlace.Orbit.no_spin` | 3 |
| [`QS.PressurePlace.Orbit.spin_test`](../../../lean-pressure/QS/Proofs/ParticularPlacePole.lean#L28) | `QS.PressurePlace.Orbit.no_spin` | 3 |
| [`QS.PressurePlace.Orbit.tilt_both`](../../../lean-pressure/QS/Proofs/ParticularPlaceOptions.lean#L26) | `QS.PressurePlace.Orbit.linear_pole` | 3 |
| [`QS.PressurePlace.Orbit.zero_one_sided`](../../../lean-pressure/QS/Proofs/ParticularPlaceZero.lean#L58) | `QS.PressurePlace.Orbit.zero_vanishing` | 3 |
| [`QS.PressurePlace.Orbit.zero_slow`](../../../lean-pressure/QS/Proofs/ParticularPlaceZero.lean#L50) | `QS.PressurePlace.Orbit.zero` | 3 |
| [`QS.PressureRows_witness.proof`](../../../lean-pressure/QS/Proofs/PressureRows_witness.lean#L5) | root | 1 |
| [`QS.Quartic.Ellipse.Half.pu23_check`](../../../lean-pressure/QS/Proofs/QuarticRigidityHalfPU23.lean#L5751) | `QS.Quartic.Ellipse.Half.pu23_rep` | 1 |
| [`QS.Quartic.Ellipse.Half.pv32_check`](../../../lean-pressure/QS/Proofs/QuarticRigidityHalfPV32.lean#L5683) | `QS.Quartic.Ellipse.Half.pv32_rep` | 1 |
| [`QS.Quartic.Ellipse.Half.transferRemainder`](../../../lean-pressure/QS/Proofs/QuarticRigidityHalfBasisC52.lean#L16) | `QS.Quartic.Ellipse.Half.transferC52` | 1 |
| [`QS.QuarticRigidity_witness.proof`](../../../lean-pressure/QS/Proofs/QuarticRigidity_witness.lean#L5) | root | 1 |
| [`QS.RadialTransport_witness.proof`](../../../lean-pressure/QS/Proofs/RadialTransport_witness.lean#L5) | root | 1 |
| [`QS.RankOneCircle_witness.proof`](../../../lean-pressure/QS/Proofs/RankOneCircle_witness.lean#L5) | root | 1 |
| [`QS.RankOneDisk_witness.proof`](../../../lean-pressure/QS/Proofs/RankOneDisk_witness.lean#L5) | root | 1 |
| [`QS.RankTransverse.V.Path.bounded_decay`](../../../lean-pressure/QS/Proofs/TransverseInvTests.lean#L45) | `QS.RankTransverse.V.Path.bounded_test` | 5 |
| [`QS.RankTransverse.V.Path.fast_test`](../../../lean-pressure/QS/Proofs/TransverseInvTests.lean#L56) | `QS.RankTransverse.V.Path.unbounded_test` | 5 |
| [`QS.RankTransverse.V.Path.lift_test`](../../../lean-pressure/QS/Proofs/TransverseInvTests.lean#L75) | `QS.RankTransverse.V.Path.common` | 5 |
| [`QS.RankTransverse.V.Path.linear_test`](../../../lean-pressure/QS/Proofs/TransverseInvTests.lean#L62) | `QS.RankTransverse.V.Path.unbounded_test` | 5 |
| [`QS.RankTransverse.V.Path.norm_algebraic`](../../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L45) | `QS.RankTransverse.V.Path.algebraic` | 5 |
| [`QS.RankTransverse.V.Path.tilt_algebraic`](../../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L49) | `QS.RankTransverse.V.Path.algebraic` | 5 |
| [`QS.RankTransverse.V.Path.zero_bounds`](../../../lean-pressure/QS/Proofs/TransverseInvTests.lean#L33) | `QS.RankTransverse.V.Path.zero_test` | 5 |
| [`QS.TransverseKernelRigidity_witness.proof`](../../../lean-pressure/QS/Proofs/TransverseKernelRigidity_witness.lean#L5) | root | 1 |
