# X227 · PAUSED for targeted job 33272449

No mathematical GAP found. **ORCH submitted proof revision `15b93956cb982c1c25da8c6de093bde30a0992b2`** for the same cluster targets as job 33144391. The corrected chart passed a local Lean check. The assembled five-root verification is pending at integration.

## Correction

The stripped log of 33144391 on `be732a7` records successful builds of `TransverseEndSliceR40` and `TransverseEndSliceR42` in 424 and 194 seconds. The first target build then failed in `TransverseEndBounded.lean` at line 68. The job elapsed time was 38 min 14 s and batch MaxRSS was 20,182,256 KiB. It did not reach the second build.

In `Matching.chart`, the adjusted-spin jets obtained from `w.data.jets` have derivative multiplier \(Y\). The required `PairTop.snd` has multiplier \(XU\). The proof now applies the existing equality \(XU=Y\) to that last field before supplying the jets. This is the only pressure change from the previous pin. All hypotheses, statements, generated calculations and frozen files are unchanged.

## Statement 13

At the new pin I ran `SW_MEM_GB=5 SW_TIMEOUT=600 swarm/sw lean-pressure X227 lake lean scratch/X227Chart.lean`. The scratch module copied the corrected chart and three independent root declarations verbatim with their cached dependencies. It exited 0. Each of the four `#print axioms` queries gave only `propext`, `Classical.choice`, and `Quot.sound`. See [the reproduction and cluster commands](cluster/README.md).

| Assigned root in QS.RankTransverse.V.Path | Status |
| --- | --- |
| `zero_bounds` | Proof and axiom closure checked in isolation with `PlaceData.zeroLimit`. |
| `bounded_decay` | Written. `Matching.chart` and its axiom closure checked in isolation. Rebuild `TransverseEndBounded` with the two raw rows and check the root in `TransverseInvTests`. |
| `fast_test` | Written. The local argument through `TransverseEndFastLocal` still needs the second cluster build, including the N equation and final residue. |
| `linear_test` | Proof and axiom closure checked in isolation with `PlaceData.linearLimit`. |
| `lift_test` | Proof and axiom closure checked in isolation with `Path.lifted`, using the supplied `Moving` hypothesis. |

No new named obligations. The five bodies and all `TransverseEnd*` sources contain no `sorry` or `admit`. The inherited `Path.norm_algebraic` and `Path.tilt_algebraic` in `TransverseInvPath` supply the power rule at arbitrary places for the separate stronger global argument in `TransverseEndFastGlobal`. The assigned fast test uses the local route. Confirm the remaining two dependency closures and recheck all five on the assembled module.

## Route and observations

[ROUTE.md](ROUTE.md) details the proof changes from the source. Normalized angular coefficients and the shifted spin \(T-r/2\) permit direct projections in the two raw rows at the exceptional bounded exponents. The zero argument gives the speed bound before branching and the stronger exceptional order \(3o(K)/2\). The local fast argument uses \(DW+K/4\) for \(W=p-X\). The linear calculation needs only the corrected equations once the place is given. The pure lift fixes one trial and transports it to every allowed orientation at every pole. No proposed changes to frozen statements.

## Integration

At 10:56 EST ORCH submitted job 33272449 and requested a pause. The [targeted retry](cluster/README.md) uses a private copy of the `ORCH/targetsX227/run-33144391-0` cache. Its first build covers `QS.Proofs.TransverseEndFastGlobal QS.Proofs.TransverseEndForceLast`, followed by `QS.Proofs.TransverseInvTests` and the five axiom lists. On resumption use those logs, beginning with any first failing target. I left JOBS to integration and ran no package check or comparator.

Named Git commits succeeded. The local sync wrapper reported a read-only worktree index and nothing left to commit.
