# X245 · Statement 25, harmonic filters

**PAUSED pending ORCH's cluster validation and X257's shared input.**
The memory assessment and exact targeted build request are in
[memory.md](memory.md). The new pin is
`06665a1e52fb6d10952cdcc4236af668c6f7f2ef`.
Fallback `4035d0c749b8990a128fa40e9d9a16148ecbf8c9` passed
`Matched.checkQ5` with propext only in job 33343084. The batch peak
was 657810988 KiB (about 627 GiB). No local runs remain.

## Status per root in QS.ClockCurve.Curve

* `Half.filter` is implemented and conditionally checked via
  `Harmonic.half_end`. The outstanding common input is X257's
  `QS.PressurePlace.Quintic.checked_five`.
* `Matched.filter` is implemented and conditionally checked via
  `Harmonic.matched_end`. It also needs the same common input. The
  fallback has passed all X245 checks. At the new pin the unchanged
  `Harmonic.Matched.checkQ5` requires a fresh kernel check because its
  input recurrence changed.

No new admissions, mathematical GAPs or proposed frozen changes.
Unconditional root checks await matching artifacts. The earlier reports
[result_1](result_1.md), [result_2](result_2.md) and [result_3](result_3.md)
are intact. They cover both phases, replacement of C₅₃[2,1] with
C₅₄[2,0], and the two Laurent identities giving contradictions without
the norm hypothesis or division by I₂.

## Small change and verification

The sole Lean change is in `QS.Lib.ClockHarmonicReduced`. Reuse the
existing all-orders Taylor congruence before evaluating the free
coefficient as well as after each solve. This leaves the original
interval data unchanged. The exact diagnostic reduced the fifth input
from 76774 to 24384 terms. All three original Q₅ projections matched.
The effect on peak memory is unmeasured.

Under the shared lock the targeted builds of `QS.Lib.ClockHarmonicReduced`
and `QS.Lib.ClockHarmonicFinish` passed. Axiom checks on
`Fifth.solvedAt_rep`, `Fifth.reduced_gives`, `matched_end` and `half_end`
in `QS.ClockCurve.Curve.Harmonic` reported only propext, Classical.choice
and Quot.sound. No costly local comparisons, package check or comparator.
The two coefficient and unit files still supply the independent panels
and elimination witnesses. No Data files, registers, generators or
frozen sources changed. Only named paths were committed. The sync
wrapper could not stage through the shared index, so the commits used
the approved Git commands directly. ORCH's INBOX edits remain separate.

## Handoff

ORCH manages the cluster, X262 grouping, registers and shared inputs.
Retain the main JOBS register at integration. On resume read INBOX and
NOTES. Confirm cache freshness with `lake build --no-build` on all six
dependencies listed in [result_3](result_3.md) before building
`QS.Proofs.ClockCurveExclusionFilters` and checking both root axioms.
Check for module name changes at integration. Prefix each local targeted
command with `LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X245`.
Keep total shared local usage within 10 GB. Local limits govern scheduling.
No file size limit or local memory splitting. Over roughly 256 GB cluster
usage, report measurements and choices before further engineering.
No additional optimization is planned without the user's decision.

For the orchestrator at session start or after compaction, follow
`AGENTS.md` and `swarm/ORCH/WORKING_MEM.md`. Reread the repository
rules and both full current guides, `lean/README.md` including memory
and generated data and `lean-pressure/README.md`, plus all current user
decisions in working memory. Carry these instructions into each handoff.
