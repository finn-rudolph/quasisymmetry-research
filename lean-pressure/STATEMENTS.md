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
| `QS/Defs/Space.lean` | `QS.E3`, `cross`, `partialDeriv`, `curl`, `divergence` | `lean/QS/Defs/Space.lean` at 20b5c1e, contract 1 | careful (41–44) | frozen 2026-12-14, [FAITHFUL](../swarm/X171/REVIEW.md) at 64c1fcc24b | 488fec5a0037a8a150faae85705a541314ba022ada713e7b038618cf0118ad41 |
| `QS/Defs/Curves.lean` | `QS.IsClosedCurve`, `IsMagneticAxis` | `lean/QS/Defs/Curves.lean` at 20b5c1e, contract 3 | careful (41–44) | frozen 2026-12-14, [FAITHFUL](../swarm/X171/REVIEW.md) at 64c1fcc24b | 614cd52b0c46f90cd83f1819a5b11b0a9cfa3fb3bd7baedca88f4b003667fbed |
| `QS/Defs/Equilibrium.lean` | `QS.IsEquilibrium`, `ForceFreeProfileOn` | [9bf982ee], contract 1 and 9, X164/audit | careful (41–44) | frozen 2026-12-14, [FAITHFUL](../swarm/X171/REVIEW.md) at 64c1fcc24b | f53082a6a9ac564bccafc87b68744bcc2feab3bde3507965acf3c7604f4647d8 |
| `QS/Defs/LeafAngles.lean` | `QS.SameAngle`, `HasBoozerCoefficients`, `IsJointChart`, `HasPrimitivePhase`, `IsPrimitiveRepresentation` | [5a3f3149], X162/geometry §1, contract 5–6 | careful (41–44) | frozen 2026-12-14, [FAITHFUL](../swarm/X171/REVIEW.md) at 64c1fcc24b | ab034e2993c4ee28e49e82f005f75ce75a577e5091383d2ff807d4b4938fdf47 |
| `QS/Defs/Filling.lean` | `QS.solidCover`, `IsOpenSolidTorus`, `leaf`, `inside`, `IsRegularLabel`, `IsAngularFilling` | [9bf982ee], overview pp. 1–2, contract 1–6 | careful (41–44) | frozen 2026-12-14, [FAITHFUL](../swarm/X171/REVIEW.md) at 64c1fcc24b | 6a8baf74007113cb48d85fd18454ebd3a70bba4622b7b0fd30a0d9d9e0a64209 |
| `QS/Defs/Rotation.lean` | `QS.IsAxisCircle`, `rotateVector`, `rotatePoint`, `IsRotationSymmetry` | [9bf982ee], X162/geometry §5, contract 7 | careful (41, 42, 44) | frozen 2026-12-14, [FAITHFUL](../swarm/X171/REVIEW.md) at 64c1fcc24b | 6cd95232309edfe1410d1c1b673c9913eec164fac2e291b683ec73c7e4eea6dc |
| `QS/Defs/Marking.lean` | `QS.HasWinding`, `HasWindingPair`, `coreProjection`, `azimuthProjection`, `IsPreferredMarking`, `HasPreferredHelicity` | [9bf982ee, 5a3f3149], X162/geometry §§1 and 5, contract 8 | careful (42, 44) | frozen 2026-12-14, [FAITHFUL](../swarm/X171/REVIEW.md) at 64c1fcc24b | b73778ca89d5f6f6b854390cc51cf7f2e5933992200584f1cf55350d15d9bc0d |
| `QS/Defs/FillingExamples.lean` | `QS.FillingExample` definitions for both prescribed examples | formalization plan, Scope and test cases | careful (witnesses) | frozen 2026-12-14, [FAITHFUL](../swarm/X171/REVIEW.md) at 64c1fcc24b | 89483426f53786296e1bc3962234f26722881c5f3c1bb937819c2128fcd36ac9 |
| `QS/Statements/AngularRigidity.lean` | `QS.AngularRigidity` | [9bf982ee], X162/proof, X164/audit and reviews | careful (41) | frozen 2026-12-14, [FAITHFUL](../swarm/X171/REVIEW.md) at 64c1fcc24b | f8589f0cc99409e320420284875c54349248ee5382b57c11aab208ddf31ae870 |
| `QS/Statements/PreferredHelicity.lean` | `QS.PreferredHelicity` | [9bf982ee, 5a3f3149], X162/geometry §§1 and 5 and REVIEW 13 | careful (42) | frozen 2026-12-14, [FAITHFUL](../swarm/X171/REVIEW.md) at 64c1fcc24b | c902159f8f54b9491b9ce8c7a6f29deaf1e2905b135300b4b6edfa9bc5ed732f |
| `QS/Statements/ForceFreeProfile.lean` | `QS.ForceFreeProfile` | [9bf982ee], X162/force_free, X164/audit §4 and REVIEW | careful (43) | frozen 2026-12-14, [FAITHFUL](../swarm/X171/REVIEW.md) at 64c1fcc24b | 6cd4fa92a62a2874250cf17d92bf0989479d5286d8ede862276bcea9637c9ccc |
| `QS/Statements/PressureRigidity.lean` | `QS.PressureRigidity` | [9bf982ee], companions 41–44 | careful (44) | frozen 2026-12-14, [FAITHFUL](../swarm/X171/REVIEW.md) at 64c1fcc24b | 9921dba7e96762fe6f5557eb49ae7d6160f83d2055ef1fab6f14fe3d3e71b1c6 |
| `QS/Statements/AngularRigidity_witness_resonant.lean` | `QS.AngularRigidity_witness_resonant` | `statements/AngularRigidity.md`, first test | careful (41–44) | frozen 2026-12-14, [FAITHFUL](../swarm/X171/REVIEW.md) at 64c1fcc24b | 0ba4a4344334e36c7420725c312fa96940a0f0682ac4ff80f57d1cc4925c6ddb |
| `QS/Statements/AngularRigidity_witness_varying.lean` | `QS.AngularRigidity_witness_varying` | `statements/AngularRigidity.md`, second test | careful (41, 44) | frozen 2026-12-14, [FAITHFUL](../swarm/X171/REVIEW.md) at 64c1fcc24b | a65ed0373d367e2da2420a5d04293583d1d526e336c19ef4b86b3ff399318b4b |
| `QS/Statements/ForceFreeProfile_witness.lean` | `QS.ForceFreeProfile_witness` | `statements/ForceFreeProfile.md`, variable multiplier test | careful (43, 44) | frozen 2026-12-14, [FAITHFUL](../swarm/X171/REVIEW.md) at 64c1fcc24b | 154345e330605915999539d35c537d52836f5dd0fa8c7bb58b262be5dc155bc8 |
| `QS/Defs/RegularBand.lean` | `QS.IsRegularBand`, `HasJointCharts`, `HasAngularLeaves`, `IsBandInterval`, `IsJointFamily`, `changeAngles`, `HasJointAtlas`, `HasFamilyPhase`, `HasFixedPhaseLine` | [5a3f3149], X162/geometry §1, X145/surface §1 | careful (01–03) | review X172 (47742ae) | |
| `QS/Statements/JointBoozerAtlas.lean` | `QS.JointBoozerAtlas` | [5a3f3149], X162/geometry §1, X145/surface §1, Q5 §1 | careful (01) | review X172 (47742ae) | |
| `QS/Statements/JointBoozerAtlas_witness.lean` | `QS.JointBoozerAtlas_witness` | `statements/JointBoozerAtlas.md`, resonant example of 41 | careful (01) | review X172 (47742ae) | |
| `QS/Defs/AngularAction.lean` | `QS.strengthSq`, `angularPairing`, `IsFreeCircleAction`, `IsActionPrimitive`, `HasRadialPrimitive`, `HasAngularOrbit`, `IsRegularAngularAction`, `IsExtendedAngularAction` | [5a3f3149], X162/geometry §§1–2, S6 lines 47–83 | careful (02–03) | review X172 (47742ae) | |
| `QS/Statements/RegularAngularAction.lean` | `QS.RegularAngularAction` | [5a3f3149], X162/geometry §1, S6 lines 47–83, X164/audit §1 | careful (02) | review X172 (47742ae) | |
| `QS/Statements/RegularAngularAction_witness.lean` | `QS.RegularAngularAction_witness` | `statements/RegularAngularAction.md`, poloidal example | careful (02) | review X172 (47742ae) | |
| `QS/Defs/ActionAverage.lean` | `QS.parallelCurrentCoeff`, `actionMean`, `meanMagneticForm`, `lieMagneticForm`, `currentDefect`, `defectPotential`, `labelDefect`, `HasAngularIdentities`, `HasRegularDefect` | [5a3f3149, a2d18233], X162/geometry §§1–2, X164/audit | careful (03) | review X172 (47742ae) | |
| `QS/Statements/AngularDefect.lean` | `QS.AngularDefect` | [5a3f3149, a2d18233], X162/geometry §§1–2, X165/fields §§1,6, X164/audit | careful (03) | review X172 (47742ae) | |
| `QS/Statements/AngularDefect_witness.lean` | `QS.AngularDefect_witness` | `statements/AngularDefect.md`, two fillings of 41 | careful (03) | review X172 (47742ae) | |
