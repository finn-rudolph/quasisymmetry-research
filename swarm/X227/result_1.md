# X227 · PAUSED for cluster verification

No mathematical GAP identified. ORCH stopped the workstation build at 12:19 EST and requested the cluster handoff. All five proofs are written at `be732a73c6b9fa0e4a48f8b399a1a42fbe265faf`. There are no named or inline sorries in the assigned file or the new modules. **The final build and axiom audit remain unverified.**

## Statement 13

| Path lemma | Evidence and remaining work |
| --- | --- |
| `zero_bounds` | Checked in an incremental build of `TransverseInvTests`. The body still applies `PlaceData.zeroLimit`. |
| `bounded_decay` | Proof written. The two previously open reductions `Matching.third` and `Matching.corner` now have full proofs. The recurrence was checked through `Slicef4`, including all required N and L slots. `ThirdAlg` and `CornerAlg` compiled. Still need `SliceR40`, `SliceR42`, `MeetingR40`, `MeetingR42` and the revised `Bounded`. |
| `fast_test` | Proof written using only the place and `Correct`. Verified through `ForceBound`, the Q, C, M derivatives and `ForceLast`. Still need `ForceRawN`, `ForceCutN`, `ForceFirst`, `ForceSecond`, `ForceThird`, `ForceFinish`, `ForceFinal`, `FastLocal` and the revised application. |
| `linear_test` | The earlier application compiled and the generalization `PlaceData.linearLimit` compiled. Its final application with `h.toCorrect` awaits the build of the importing file. |
| `lift_test` | The earlier application compiled. The revised `Pure` and `Lift` compiled using `Moving.finite` for algebraicity. The new application supplying `m` awaits the importing file. |

Names above omit the common `QS.Proofs.TransverseEnd` prefix. Also recheck `FastGlobal`, a separate stronger result, and `QS.Proofs.TransverseInvTests` itself. The last successful incremental build of the latter, at `20f5354`, still had the two named bounded reductions open. Do not use that build as evidence of the final result.

The pre-existing `Path.norm_algebraic` and `Path.tilt_algebraic` in `TransverseInvPath` are outside this assignment. They support `Path.at_end` for arbitrary places. The separate global route to the sharper fast conclusion \(e=2\) uses them. The five final target bodies are intended to avoid both. Confirm this in the axiom file. No frozen changes proposed. The vacuum tree, frozen pressure files, X204 sources and all existing generators were left intact.

## Mathematical route

[ROUTE.md](ROUTE.md) maps the files to the cases. The local zero and infinity tests only need `Correct` once the place is supplied. At zero the speed inequality holds before the split, and the exceptional branch gives order at least \(3o(K)/2\) for G. For bounded infinity use the shifted spin \(T-r/2\) and retain homogeneous parts of the raw recurrence. In particular do not specialize the interior N calculation at \(-2/3\). The \(-1/2\) corner uses both extra raw equations.

At fast infinity the second speed defect and two differentiated combinations isolate \(60Y^4(e-2)(8e-23)\). For the mixed linear profile the third-order test suffices after the real and imaginary parts at order two. The pure lift uses reciprocal tilt for differentiation. One trial is fixed at one pole, then transported to every pole and every allowed orientation. The normalization in the first spin term is \(U_2/y\). The angular character construction, half-order truncation rules and reciprocal-tilt trial comparison are reusable.

## Checks and restart

[Cluster commands and requested outputs](cluster/README.md). The interrupted workstation command was

```sh
SW_MEM_GB=5 SW_TIMEOUT=3600 swarm/sw lean-pressure X227 lake build QS.Proofs.TransverseEndFastGlobal QS.Proofs.TransverseEndForceLast
```

The wrapper returned 143. `ForceLast` built in 95 seconds. The child checking `SliceR40` read 298 GB in about 42 minutes according to ORCH. The last log contained no new Lean error. The lane cgroup peak over all work was 4,832,194,560 of 5,368,709,120 bytes, with zero OOM events. The prior R40 attempt hit the elaboration heartbeat limit on the definition. The interrupted run included the raised positive limit. The earlier full `check.sh` passed hashes and the forbidden filter but failed at an integer index in `SliceW20`, since corrected and checked incrementally. Per ORCH no heavy local build was restarted after the stop.

The generator compared all 142 generated Lean modules byte for byte, followed by a second comparison of the projected recurrence after adjusting the two raw definition limits. Reproduce from the root with

```sh
SW_THREADS=1 PYTHONPATH="$PWD/swarm/X204:$PWD/swarm/X157" swarm/sw run X227 swarm/X227/rows.py ordinary QCMN signed ShiftQ,ShiftC,SQ,SC,SM first spin speed cancel pi outer tilt weakzero highN face minor slowproof lowspin excess fastgen fastprofile trial QC second tieproof interior mixedgen mixedproof cornerproof projects edgeraw force QCMN forceproof --check
```

The exploratory corner Gröbner run timed out without its final basis. The proofs use separate univariate certificates. Automatic approval failed for an optional early stop of that probe and for escalating sync. The probe has ended. The normal sync wrapper reports a read-only index, so the files were committed by named Git commands before sync.
