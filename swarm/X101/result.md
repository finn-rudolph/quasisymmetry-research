# X101 · Compositions on the path to `QS.N`

Lean checked all nine assigned proof terms. `QS.NOfInputsOfTopInputs.proof` is proved with the standard axioms alone. `QS.N.proof` is proved except for 18 named input proofs. The table lists every dependency by branch. Each name denotes the corresponding `QS.X.proof`.

| Frozen statement | Proof term or composition used | Remaining named `sorry` proofs |
|---|---|---|
| `NOfInputsOfTopInputs` | `QS.N_of_inputs_of_flowBox` has the required type by definitional equality. | None |
| `NOfInputs` | Apply `NOfInputsOfTopInputs` to `TopInputs`. | `TopInputs` |
| `Level2` | Apply `Level2OfLevels` to the profile relation and level two. | `Level2OfLevels`, `ProfileRelation`, `LevelTwo` |
| `Bridge` | Apply `BridgeOfHierarchy` to its four inputs. | `BridgeOfHierarchy`, `ProfileRelation`, `LevelTwo`, `Hierarchy`, `ChartIdentities` |
| `QZero` | Apply `QZeroOfHierarchy` to its four inputs. | `QZeroOfHierarchy`, `ProfileRelation`, `LevelTwo`, `Hierarchy`, `QZeroJets` |
| `TCurve` | Apply `TCurveOfLeaves` to the pole classification and the three exclusions. | `TCurveOfLeaves`, `CurvePoleCells`, `CurveNoPoleI`, `CurveNoPoleII`, `CurveNoPoleIII` |
| `TConstCurv` | Apply `TConstCurvOfLeaves` to its two leaves. | `TConstCurvOfLeaves`, `ConstCurvAlgebraic`, `ConstCurvNoPole` |
| `TStar4` | Apply the proved `TStar4OfParts` to `TCore`, `TCurve` and `TConstCurv`. | `TCore` and the eight proofs in the two curve rows |
| `N` | Apply `NOfInputs` to `Level2`, `Bridge`, `QZero` and `TStar4`. | The union of their dependencies with `TopInputs`, 18 distinct proofs |

The 18 are open inputs on this branch. M1 owns `TopInputs` (field step and flow box). H1–H3 own the eight distinct inputs to `Level2`, `Bridge` and `QZero`. K2b owns both curve implications and their six leaves. `TCore` awaits the S1 composition statement. Each assigned proof term fits its frozen consumer directly. There were no gaps, changes to propose, or further questions from these compositions.

The proof changes are in `c4631d5`. Run `SW_MEM_GB=2 swarm/sw lean X101 lean/check.sh` from the worktree root to reproduce the check. All 189 frozen hashes matched and the checker inspected 4,222 declarations. The excerpt includes the full dependency row for `QS.N.proof`. [Checker output](check.txt)
