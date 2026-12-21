# X327 · Dead text in the pressure proof

**Cleanup complete on `dbf053c` from `17997bb`. The integrated cluster check is pending.**
This lane had no new statements to prove. I found no mathematical GAP, change of meaning or open proof obligation in the checked material. I propose no changes to frozen statements. All 26 statement and witness proofs audited locally are proved with the three permitted axioms. [Checks and proof names](checks.txt) give the individual results.

## What changed

I removed the ten modules marked dead in the [R25 census](../../rounds/R25/lean_redundancy_census/README.md), replaced imports with the dependencies actually needed, and removed **276 of the 409** `mentioned=no` rows. The table includes rows from the dead modules. The 27 in those modules count only once.

| Disposition of the 409 rows | Number |
|---|---:|
| Removed with dead modules | 27 |
| Removed from surviving proofs and libraries | 214 |
| Removed by regenerating data | 35 |
| Kept for intermediate proofs, witnesses or tests flagged by the census | 23 |
| Kept in files of 23, 25, 26 and 29 | 37 |
| Kept in the join families assigned to X326 | 29 |
| Kept for further callers listed below | 44 |

I left the new ending, the join families and the retiring files alone. In particular, the historical reference to `ParticularAlgRational` in the comment in `ClockCurveExclusionRational` remains. It is not an import. No changes to Defs, Statements or Tests. The Lean source diff is 4,215 lines shorter. I make no claim of a speedup.

- The dead modules contain eight `yes` and 33 `tactic` rows. I treated whole-module deletion as taking precedence within those ten files, preserving definitions still needed by retained declarations. No `yes` row in a surviving file was removed. I left the census's 308 projections and constructors in used modules alone.
- `ParticularAlgCurve` now houses `FastEquations` and `Comparison`, needed in the type of `Tests`. `ParticularAlgShift` now houses `Tangent` and `Scaled` (one of the 33). The surviving `Earlier.ik` uses the coefficient formula for a monomial multiple and the regularity of a constant directly. The unused structure `Initial` left with `ParticularAlgResonance`.
- Outside those modules, 21 `tactic` declarations in proof files were part of the removed chains, including consumers of deleted helpers. Two more were the generated `v7` solution and its use in the triangular solve. [Checks](checks.txt) lists the names. Their files and available callers passed local Lean checks. Some checks use older compiled imports as detailed below. The combined build must still verify the complete downstream use.
- I changed the transverse generator, regenerated seven files in `QS/Data`, updated seven registered hashes and the [calculation index](../../lean-pressure/CALCULATIONS.md). All 117 generator outputs matched on `--check`. The solve keeps the full moment input. The slice generator follows the uses of whole-row and individual weight bounds back through products and changes of cutoff. It keeps the exact coefficient identities. No new certificate method.

### Additional callers

The census marked 25 declarations as used by intermediate proofs, witnesses or tests, including 23 of the 409. I kept all 25. I also kept these 44 of the 409, following callers and their dependencies in source. This includes uses in examples, files outside the six top import closures, surviving declarations in the other two mention classes and the archived pressure replays.

| Caller | Retained names with module prefix omitted | Count |
|---|---|---:|
| `ClosedFrenetCircleChecks`, `PropagateInterfaces`, `RankSliceInterfaces` | `exists_nat_period`, `eqOn_and_symmetry_of_tube`, `binormalSliceRigidity_of` | 3 |
| `PressureRowModelControls` | `δ_lift`, `reduced_of_inputs`, `C_of_inputs`, `M_of_inputs`, `N_of_inputs` | 5 |
| `AngularDetOrder` | `firstFactor_firstRow_homog`, `firstFactor_firstRow_eq_zero_iff`, `fastDelta_pos` | 3 |
| `RankDiskFrameMatch` | `jet_speed_one_zero`, `jet_speed_zero_one`, `hasFDerivAt_speed_center` | 3 |
| `FlatFrontierRowsDet` | `Ls`, `c_s`, `K5_q` | 3 |
| `PressureRowModelPhysical` | `model_of_hasPressureRows`, `eval_point_eq_zero`, `inputValue_eq_zero` | 3 |
| `Face.c_reg` (yes) | `regModel`, `regResult` | 2 |
| `FlatFrontierComponents.uniform` (yes) and `FrontierMarked.profile` (tactic) | `IsShearProfile`, `phaseJ`, `X_linear`, `J_linear`, `uniform_linear`, `uniform_of_form`, `phase_uniform_C`, `phase_uniform_G`, `phase_uniform_J` | 9 |
| `cert/M220/RouteM213.lean` and `cert/M213/Axioms.lean` | `c43_of_checksS`, `repU_eqv`, `rep_pu_split'`, `rep_pv_split'`, `rep_F`, `aStage`, `bStage` | 7 |
| `cert/M213/Axioms.lean` and `cert/M220/Axioms.lean` | `inputIdentification`, `physical_reduced_identified`, `InputIdentification`, `InputsIdentifiedOn`, `physical_reduced`, `reduced_of_P5` | 6 |

## Verification and handoff

The [commands, targets, census counts and axiom output](checks.txt) refer to the Lean tree at `dbf053c`. These are internal checks.

- The register check covered 407 rows, including all 193 frozen hashes. I checked the seven changed data hashes, used `lean/check.py` for forbidden constructs on all 162 surviving changed Lean files, and checked the project imports for missing modules and cycles. The source diff matched the planned deletions, with two implicit declarations from one removed `deriving DecidableEq` in `AlgFastBranchRank`.
- Six targeted cached Lake builds (57 named targets) passed. Their logs confirm recompilation of 126 changed modules. All nine relevant tests passed, including every test that imports an edited file directly. Of 36 distinct declarations checked with `lake lean` and `#print axioms`, 26 were statement or witness proofs. All used only `propext`, `Classical.choice`, and `Quot.sound`.
- Lake could not reuse some pressure dependencies. Rebuilding them would require more than the assigned 4 GB. I also ran direct Lean elaboration with both implicit options disabled, using cached imports and scratch outputs. This passed for 31 of the other 36 changed modules, plus seven supporting files. Four additional axiom checks in that environment, including `Earlier.ik`, passed with the same three axioms. These checks do not verify the freshness of the imported modules. I checked the archived replay references in source and did not run the archived replays.
- Five changed modules still need their first build on the cluster. `QS.Data.TransverseEndSliceFour` peaked at 12.32 GB in the census. `QS.Proofs.RankMixedRows` needs `RankMixedQuartic` (15.42 GB). `QS.Proofs.AlgFixedVertical`, `QS.Proofs.TransverseCenterBridge` and `QS.Proofs.TransverseCenterSectionRows` lack cached dependencies including `AngularHOneCheck` (33.34 GB). No local clean build or cluster-only root was attempted.
- **ORCH** should run the integrated `swarm/sw lean-pressure ORCH check.sh` on the combined revision with the verified donor cache before merging. It covers the 36 targets listed in [checks.txt](checks.txt), all witnesses, 41, 43, 44 and `QS.Proofs.Rigidity`.

The sandbox denied the redundant Git staging step inside `swarm/sw sync X327`. I committed directly on X327 before invoking sync and checked the worktree separately.
