# Statements for the pressure theorem

The [plan](../rounds/R24/formalization/) identifies the mathematical statements
that receive paper-style English versions and independent review. Each row below
tracks a definition, statement or generated data file. See the [build guide](README.md)
for the review and freezing procedure.

The user gave standing authorization on 13 December 2026 to freeze statements
automatically after faithful review and successful checks. Record the review
revision, verdict and file digest at each freeze.

| file | declarations | source | review | state | sha256 |
|---|---|---|---|---|---|
| `QS/Defs/Space.lean` | `QS.E3`, `cross`, `partialDeriv`, `curl`, `divergence` | `lean/QS/Defs/Space.lean` at 20b5c1e, contract 1 | careful (41–44) | review X171 (64c1fcc) | — |
| `QS/Defs/Curves.lean` | `QS.IsClosedCurve`, `IsMagneticAxis` | `lean/QS/Defs/Curves.lean` at 20b5c1e, contract 3 | careful (41–44) | review X171 (64c1fcc) | — |
| `QS/Defs/Equilibrium.lean` | `QS.IsEquilibrium`, `ForceFreeProfileOn` | [9bf982ee], contract 1 and 9, X164/audit | careful (41–44) | review X171 (64c1fcc) | — |
| `QS/Defs/LeafAngles.lean` | `QS.SameAngle`, `HasBoozerCoefficients`, `IsJointChart`, `HasPrimitivePhase`, `IsPrimitiveRepresentation` | [5a3f3149], X162/geometry §1, contract 5–6 | careful (41–44) | review X171 (64c1fcc) | — |
| `QS/Defs/Filling.lean` | `QS.solidCover`, `IsOpenSolidTorus`, `leaf`, `inside`, `IsRegularLabel`, `IsAngularFilling` | [9bf982ee], overview pp. 1–2, contract 1–6 | careful (41–44) | review X171 (64c1fcc) | — |
| `QS/Defs/Rotation.lean` | `QS.IsAxisCircle`, `rotateVector`, `rotatePoint`, `IsRotationSymmetry` | [9bf982ee], X162/geometry §5, contract 7 | careful (41, 42, 44) | review X171 (64c1fcc) | — |
| `QS/Defs/Marking.lean` | `QS.HasWinding`, `HasWindingPair`, `coreProjection`, `azimuthProjection`, `IsPreferredMarking`, `HasPreferredHelicity` | [9bf982ee, 5a3f3149], X162/geometry §§1 and 5, contract 8 | careful (42, 44) | review X171 (64c1fcc) | — |
| `QS/Defs/FillingExamples.lean` | `QS.FillingExample` definitions for both prescribed examples | formalization plan, Scope and test cases | careful (witnesses) | review X171 (64c1fcc) | — |
| `QS/Statements/AngularRigidity.lean` | `QS.AngularRigidity` | [9bf982ee], X162/proof, X164/audit and reviews | careful (41) | review X171 (64c1fcc) | — |
| `QS/Statements/PreferredHelicity.lean` | `QS.PreferredHelicity` | [9bf982ee, 5a3f3149], X162/geometry §§1 and 5 and REVIEW 13 | careful (42) | review X171 (64c1fcc) | — |
| `QS/Statements/ForceFreeProfile.lean` | `QS.ForceFreeProfile` | [9bf982ee], X162/force_free, X164/audit §4 and REVIEW | careful (43) | review X171 (64c1fcc) | — |
| `QS/Statements/PressureRigidity.lean` | `QS.PressureRigidity` | [9bf982ee], companions 41–44 | careful (44) | review X171 (64c1fcc) | — |
| `QS/Statements/AngularRigidity_witness_resonant.lean` | `QS.AngularRigidity_witness_resonant` | `statements/AngularRigidity.md`, first test | careful (41–44) | review X171 (64c1fcc) | — |
| `QS/Statements/AngularRigidity_witness_varying.lean` | `QS.AngularRigidity_witness_varying` | `statements/AngularRigidity.md`, second test | careful (41, 44) | review X171 (64c1fcc) | — |
| `QS/Statements/ForceFreeProfile_witness.lean` | `QS.ForceFreeProfile_witness` | `statements/ForceFreeProfile.md`, variable multiplier test | careful (43, 44) | review X171 (64c1fcc) | — |
