# X291 · Ordinary curvature poles in statement 25

**PAUSED for ORCH.** Try the balanced calculation at `1b6575d7d7570ab0f2ddd3140982515ca86a40c3` before increasing memory. Job 33408938 at `1f4912d3bbba0e0fe65259103fe21701583145fb` reached about 256 GiB with paging per ORCH. That pin remains available if it succeeds. See [memory.md](memory.md) for the calculation, comparison and limits of the measurement. No local run remains active.

## Status per statement

* `ordinary_table` has a complete source derivation. Its preliminary argument passed with the permitted axioms. It uses no divergent tests, but its shared comparison module imports their proofs. The actual unconditional root still awaits the build and axiom query.
* `ordinary_partner` has a complete source derivation. The conditional application passed the preliminary check. The direct equalities `Divergent.frac_verified` and `Divergent.verified` and the unconditional root still need verification. No new named admissions. Unfinished surrounding statements are inherited and outside these derivations.

The [mathematical proof map](result_3.md#proof-map-and-departures-from-x151-and-x152) and [previous pins and accounting](result_4.md) remain applicable. The positive linear comparison and steep exclusion reuse the earlier verified checks. The divergent shortcut uses only Q₂, C, M and N and merits fresh review. The partner derivation only needs `Full` and uses cancellation pairs (−1/2,1) and (20/583,0) with Lean's normalization of F. The provisional mod 29 test in `result_2.md` missed (1,0) since 29 divides 143492. The verified mod 31 correction over all 961 pairs is preserved. No GAP found in the cited sources. No frozen statement change proposed.

## Local checks

With the required lock and a single Lean thread, the cached builds of `QS.Lib.ClockOrdinaryPoleDivergentData` and `QS.Lib.ClockOrdinaryPoleDivergent` passed, including Jets, Plan, Sound and Profile. At the new proof pin, `#print axioms` for `scalar_val`, `collect_row`, `row_root` and `exclude` returned only `propext`, `Classical.choice` and `Quot.sound`. The latter theorem takes both Boolean equalities as hypotheses. No expensive local check, package audit, clean build or comparator. No generated files, frozen changes, vacuum edits or JOBS updates. Named Git commits succeeded. The sync helper reported a read-only index lock after those commits.

## Cluster request

Use `lean-pressure/` at `1b6575d7d7570ab0f2ddd3140982515ca86a40c3` with the 33403263 cache and let Lake check freshness. The target module and its two theorems are unchanged.

```sh
LEAN_NUM_THREADS=1 lake build QS.Lib.ClockOrdinaryPoleDivergentCheck
printf '%s\n' 'import QS.Lib.ClockOrdinaryPoleDivergentCheck' '#print axioms QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent.frac_verified' '#print axioms QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent.verified' | LEAN_NUM_THREADS=1 lake env lean -j1 --stdin
```

Once ORCH supplies successful matching artifacts, check both roots from the worktree root at the successful source pin.

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X291 lake build QS.Proofs.ClockCurveExclusionLocal
printf '%s\n' 'import QS.Proofs.ClockCurveExclusionLocal' '#print axioms QS.ClockCurve.Curve.ordinary_table' '#print axioms QS.ClockCurve.Curve.ordinary_partner' | LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X291 lake env lean -j1 --stdin
```

For the orchestrator at restart or after compaction, follow AGENTS.md and swarm/ORCH/WORKING_MEM.md, reread the repository rules and full lean/README.md including memory and generated data, the full current pressure guide via `git show swarm:lean-pressure/README.md` and current user decisions. Retain the targeted workflow, shared local lock, 5 GB local scheduling share, 10 GB aggregate cap, cluster-first direct checks, 256 GB assessment threshold and unchanged frozen files and (N). No project file size limit or splitting for workstation limits. Keep JOBS at integration.
