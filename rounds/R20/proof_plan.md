# R20: proof lanes, draft for the user's go (orchestrator, 9 Dec evening)

Aim: "Prove QS.N in Lean" (`aim.md`), `Bridge` included (the user, 9 Dec: option (a)). Proof lanes follow
`rules/lean/PROOF_LANE.md`, briefs from `rules/templates/LEAN_BRIEF.md`; the sources are the register's `source`
column and the handoff table in `rounds/R19/RESULTS.md` §2. At most 4 lanes at a time, 9 GB together. Proof lanes:
Astra (Codex) xhigh unless marked. A proof referee only when a `sorry` lemma or a GAP is left (ORCH.md).

The 79 open proofs (files with `sorry` in `QS/Proofs/`) fall into the lanes below. `GenuineRows` is off `QS.N`'s
path (M175 REVIEW §4): no lane.

## Wave 1 (from 08:39): ready now, pure Lean

| lane | proves | notes | h | GB |
|---|---|---|---|---|
| P1 compositions | `N`, `NOfInputs`, `NOfInputsOfTopInputs`, `TStar4`, `TCurve`, `TConstCurv`, `Level2`, `Bridge`, `QZero` | each from its frozen parts' `.proof` (`*OfLeaves`, `*OfHierarchy`, `Level2OfLevels`, `TStar4OfParts`, `N_of_inputs_of_flowBox`; X96 REVIEW gives one). Afterwards the status table of `QS.N` lists exactly the leaves. `TCore` waits for S1 | 1 | 2 |
| H1 levels | `ProfileRelation`, `Multipoles`, `QuadrupoleIsC2`, `LevelTwo`, `Level2OfLevels` | track H early (the user). M171, M175 REVIEWs | 4 | 2 |
| H2 the expansion | `Hierarchy`, `ChartIdentities`, `BridgeOfHierarchy` | H3, the largest analytic item; may need H1's lemmas (uses their frozen statements) | 4 | 2 |
| C78 checkers | `CertResultantSound`, `CertCoprimeSound`, `CertMinorSound`, `CertDetSound` | M177 REVIEW; X94 is the model (855 lines in 14 min) | 2 | 2 |

## Wave 2: as slots free

| lane | proves | notes | h | GB |
|---|---|---|---|---|
| C1011 checkers | `CertCurveCoeffSound`, `CertRegularCoeffSound`, `CertTwistClearSound`, `CertWeightedSound`, `CertWeightedBlocksSound` | X99 REVIEW (`CertTwistClearSound` uses `PlaceTwisted.proof`) | 3 | 2 |
| H3 Q = 0 | `QZeroJets`, `QZeroOfHierarchy`, `QZero_witness` | H4 of S5's plan | 3 | 2 |
| M1 top layer | `TopInputs` | field step, flow box, arclength reparametrization (X96 REVIEW) | 4 | 2 |
| K2a place lemma | `PlaceGraded`, `PlaceInduced`, `PlaceShift`, `PlaceRamified`, `PlaceStatic`, `PlaceLeading`, `PlaceCurve`, `PlaceRegular`, `PlaceTaylor`, `PlaceTwisted`, the 4 place witnesses | careful statements (M174); maybe two lanes | 4 | 2 |
| K4a surfaces | `PlaceShiftTX`, `PlaceLeaf`, `NoTransversalTX`, `NoLogPoleTX`, `OneSlopeSurface`, `NoSurfaceAlgCentre`, `GermTypeIIFirst`, `NoSurfaceOfLeaves`, `NoSurface` | X98 REVIEW §8 | 4 | 2 |
| K4b regular leaves | `RegularSlope`, `RegularBoundedCentre`, `RegularSubwall`, `RegularWallMoving` | X98 REVIEW | 3 | 2 |
| K3 threefolds | `ThreefoldDimension`, `ThreefoldDominance`, `CollisionFirstLayer`, `CollisionBoundaryOrders`, `RadialDepths`, `VelocityBoundary` | X95 REVIEW hints; steps that rest on certificates become named `sorry` lemmas until D1 | 4 | 2 |
| CA Theorem A | `CertA2`, `CertA3`, `CertA4`, `EightRowsAreFour` | Opus pilot first: time one DR_1 block (X97 REVIEW); then the rest | 3 | 4-5 |
| K2b curves | `CurvePoleCells`, `CurveNoPoleI`-`III`, `ConstCurvAlgebraic`, `ConstCurvNoPole`, `TCurveOfLeaves`, `TConstCurvOfLeaves` | rest on stored certificates: after D1 | 4 | 2-3 |

## Statement, data and research lanes the proofs need (statement and proof from different lanes)

| lane | what | review |
|---|---|---|
| S1 K5 | `TCore` from its parts (`NoSurface`, the threefold statements) as a composition statement | light |
| D1 certificates | the stored certificates (M152, M155, M160/M165, M164) in the Lean formats as `QS/Data/`; form 8a's tie check (M177 REVIEW) | light |
| S2 formats | kinds 9 (N = 0's C5), 13, 15, 16; kind 12, the fan, needs a design first | light |
| M176-a (Opus, research) | cell (ii) for germs; then `GermCellII` is provable | referee |

Order: S1 takes P1's slot when P1 ends (about an hour); D1 next, since K2b, K3 and N = 0 wait for it.
