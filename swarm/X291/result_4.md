# X291 · Ordinary curvature poles in statement 25

**PAUSED at proof pin `1f4912d3bbba0e0fe65259103fe21701583145fb`** for the direct kernel retry. ORCH submitted X291/fourRows as job 33408938 with 256 GiB and an eight-hour limit. No local run is active. The previous reports remain in `result_1.md`, `result_2.md` and [result_3.md](result_3.md).

## Status per statement

* `QS.ClockCurve.Curve.ordinary_table` has a complete source derivation. The table argument passed its preliminary Lean check with the three permitted axioms. It uses no divergent check. The module importing the shared comparison still needs to build before I can verify this unconditional root.
* `QS.ClockCurve.Curve.ordinary_partner` has a complete source derivation. The preliminary Lean check passed with the two divergent equalities supplied as hypotheses. Verification of the actual application still requires the kernel computations `Divergent.frac_verified` and `Divergent.verified` and the final root axiom query. No new named admissions. Inherited unfinished proofs elsewhere in `ClockCurveExclusionLocal` are outside the two arguments.

## Cluster retry

Job 33403263 at `0f788ea` built through `ClockOrdinaryPoleDivergentPlan`. Its sole error was a deterministic kernel timeout at line 11 of `ClockOrdinaryPoleDivergentCheck`, in `verified`. The log reported no equality mismatch. No successful module or axiom results can be inferred. Lake reported 172 s for the failed module. The build took 272.78 s wall, 168.72 s user, 13.38 s system, with largest process RSS 25,310,848 KiB. Slurm recorded 6 min 1 s for the job and 36,100,876 KiB batch MaxRSS.

At `1f4912d` only `verified` gets `set_option maxHeartbeats 1000000000 in`. This is the finite budget used by the related direct projection in `QS.Lib.ClockDivergentCheck`. Here one kernel reduction expands the four inputs through M₆ and N₃, performs the substitutions and projections, and checks the degree 8 and 11 pseudo-remainder descent. The default budget ran out before returning a verdict. The retry will establish whether this allowance suffices. The two proof terms, fractional check budget, inputs and all dependencies of the check are unchanged. The only other Lean difference from `0f788ea` is the previously tested `Complex.ext` step in the separate profile proof at `246fd2a`.

The requested cluster commands run in `lean-pressure/` at the proof pin with the retained 33403263 cache, letting Lake check freshness.

```sh
lake build QS.Lib.ClockOrdinaryPoleDivergentCheck
printf '%s\n' 'import QS.Lib.ClockOrdinaryPoleDivergentCheck' '#print axioms QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent.frac_verified' '#print axioms QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent.verified' | lake env lean -j1 --stdin
```

After ORCH supplies the successful matching module, run these from the worktree root at the same proof pin.

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X291 lake build QS.Proofs.ClockCurveExclusionLocal
printf '%s\n' 'import QS.Proofs.ClockCurveExclusionLocal' '#print axioms QS.ClockCurve.Curve.ordinary_table' '#print axioms QS.ClockCurve.Curve.ordinary_partner' | LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X291 lake env lean -j1 --stdin
```

The permitted axioms are `propext`, `Classical.choice` and `Quot.sound`. No package check, clean build or comparator was run. The source diff passed `git diff --check`. The sync helper encountered a read-only index lock after the named Git commits. Git recorded the changes directly.

## Mathematics and review

The [proof map and prior successful checks](result_3.md#proof-map-and-departures-from-x151-and-x152) still apply. The linear and steep comparisons are reused. The two-scale estimates, simultaneous lift of the normalized jets and the four-row elimination replace larger comparisons in X151 and X152. In particular, after multiplying N₂ by r to clear an odd power from q = 1/k, the last elimination uses only Q₂, C, M and N. It requires no division by W or a polynomial pivot. This shortcut merits fresh review. The partner proof uses `Full` without the early-mode disjunction. Its cancellation pairs are (−1/2,1) and (20/583,0), accounting for Lean's factor of 1/2 in F.

The provisional modulo 29 claim in `result_2.md` was false because 29 divides 143492, giving every (a,0) as a zero. The corrected cubic test verified in Lean uses all 961 pairs modulo 31, where only (0,0) vanishes. No GAP identified in the paper. No proposed change to frozen statements. No new generated files or split identities. Frozen sources, (N), the shared signed inputs and the integration JOBS register are preserved.

For the orchestrator at restart or after compaction, follow AGENTS.md including swarm/ORCH/WORKING_MEM.md, repository rules, lean/README.md in full, the pressure guide and current user decisions.
