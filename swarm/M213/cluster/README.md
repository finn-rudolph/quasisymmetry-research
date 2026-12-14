# M213 cluster requests

## stages

**Update 09:20.** `pu_check` and `pv_check` are now proved locally from pieces (`QS/Lib/PressureQuarticSplit.lean`,
eight one-component checks within 4 GB), so only `StageA`, `StageB` are needed for `c43_input`; the replays
`StagePu`, `StagePv` of job 33061312 remain useful as measurements (the files are at ef7444c only).

**Result (ORCH 09:12, 09:21).** Job 33061312: `StageA` exit 0 (2:55, 20.9 GB), `StagePu` exit 0 (1:28, 9.5 GB),
`StagePv` exit 0 (2:25, 16.6 GB), `StageB` `(kernel) deterministic timeout` (4:00, 26.9 GB). Job 33062416: `StageB`
with `-DmaxHeartbeats=4000000` exit 0 (3:52, 29.2 GB). Since d115f5d the stubs are `a4_check`, `b4_check`,
`pvWN_check`, `pvWL_check`; see `full_check`.

**What.** Four kernel replays of degree 4 for the input row `C₄₃` (`QS.PressureInput.c43_input`). Each proves, by
`decide +kernel`, exactly the statement of one named `sorry` lemma of `lean-pressure/QS/Lib/PressureQuarticChecks.lean`
(the replay's `example` has the type `type_of% @<lemma>`):

| replay file (in `lean-pressure/`) | lemma | statement |
|---|---|---|
| `cert/M213/StageA.lean` | `a4_check` | `eqvO aStage a4L = true` |
| `cert/M213/StageB.lean` | `b4_check` | `eqvO (bStage a4L) b4L = true` |
| `cert/M213/StagePu.lean` | `pu_check` | `eqvO (puStage a4L b4L) pu04L = true` |
| `cert/M213/StagePv.lean` | `pv_check` | `eqvO (pvStage a4L b4L) pv13L = true` |

With all four, `c43_input` has no `sorry` left (the links and the final comparison `c43_final` are proved and build
on the workstation).

**Revision.** Branch `M213`, the commit named in the `REQ` row of `JOBS.md` (`swarm/sw jobs M213`).

**Command.** In a checkout of that commit with the project's Mathlib cache, from `lean-pressure/`, first

    LEAN_NUM_THREADS=1 lake build QS.Lib.PressureQuarticChecks

(about 1 min beyond M205's modules: the five data modules and the links), then the four replays, independent, in
parallel if possible (one core each):

    for s in StageA StageB StagePu StagePv; do
      ( /usr/bin/time -v lake env lean cert/M213/$s.lean > M213_$s.log 2>&1; echo "exit $?" >> M213_$s.log ) &
    done; wait

**Resources.** One core and 96 GiB per replay (4 cores, 384 GiB on one node, or four jobs of 96 GiB), 4 h. On the
workstation `StageA` was killed at the 4 GB cap after 57 s of kernel evaluation (memory grows during the single
`decide`); the Python mirror counts about 150k monomial products for `a4` and for `b4`, about 30 times M205's
degree-3 stages (12-16 s each locally), so tens of GB and minutes to an hour are expected. `StagePu`, `StagePv`
(the entries modulo `u²`, `u³`) are smaller: `StagePu` was killed at 3.9 GB max RSS after 52 s (33 s user). The
import alone (`cert/M213/Baseline.lean`, same import, no check) takes 3.2 GB max RSS and 13 s, so the local runs had
under 1 GB for the evaluation itself; `Baseline.lean` may be run first for the same baseline on the cluster.

**Answer.** For each replay: exit 0 and no `error:` line means the lemma holds (kernel-checked). An `error:` line
with `(kernel) deep recursion` means `maxRecDepth` is still too small (raise it in the file and rerun); a kill for
memory means more memory. Any other `error:` (a `decide` that evaluates to `false`) would mean the literal table
disagrees with the Lean recomputation; the mirror (`gen/pressure_quartic_tables.py --check`) says it agrees.

**Return.** The four logs `M213_Stage*.log` (the `time -v` block: elapsed time and maximum resident set size) under
`../out/M213/stages/`.

## full_check

**Result (ORCH 09:51).** Job 33064148 at 3a5e111 + `proofs.patch`: `check.sh` PASS (6082 declarations, 7:31 wall,
611 s user, 27.5 GB max RSS of the largest process, 8 cores, 128 GiB); `M213_axioms.log`: `c43_input`,
`inputIdentification` depend on `[propext, Classical.choice, Quot.sound]` only. The proofs are in the tree since
7e428fb (the four sources byte-identical to the patched ones); ORCH installed the cluster's build of the four
modules in the lane's `.lake`, and the workstation `check.sh` passes on that build. ORCH's log:
`rounds/R24/cluster_out/M213_full_check/full_check_33064148.txt`.

**Update 09:45 (supersedes the version of a0c52ce).** Revision: branch `M213` at the commit named in the
latest `full_check` ask (`swarm/sw jobs M213`) and in the `STATUS` line of `swarm/M213/NOTES.md`. Since d115f5d, `pu_check`
and `pv_check` are proved in the tree from 10 local one-piece checks (`QS/Lib/PressureQuarticSplit.lean`); four
named stubs remain, each the whole proof of a one-lemma module `lean-pressure/QS/Lib/PressureQuarticStage*.lean`:

| module | lemma | statement | replayed |
|---|---|---|---|
| `StageA` | `a4_check` | `eqvO aStage a4L = true` | job 33061312: exit 0, 2:55, 20.9 GB |
| `StageB` | `b4_check` | `eqvO (bStage a4L) b4L = true` | job 33062416 with `-DmaxHeartbeats=4000000`: exit 0, 3:52, 29.2 GB |
| `StagePvWN` | `pvWN_check` | `eqvO (comp (wPv a4L b4L) 0) wvNL = true` | not yet (new since ef7444c) |
| `StagePvWL` | `pvWL_check` | `eqvO (comp (wPv a4L b4L) 1) wvLL = true` | not yet (new since ef7444c) |

`pvWN_check`, `pvWL_check` are the normal and the binormal component of the weight `W` of the `Pv` entry, modulo
`u²`; each is part of the work of the whole-entry `pv_check` of ef7444c (job 33061312: exit 0 at the default
`maxHeartbeats`, 2:25, 16.6 GB), so the default limit is expected to suffice. On the workstation each was killed at
the 4 GB cap after about 50 s. Their replays are `cert/M213/StagePvWN.lean`, `cert/M213/StagePvWL.lean` (same form
as `StageA.lean`).

**What.** The patch `swarm/M213/cluster/proofs.patch` replaces each of the four `sorry` by `by decide +kernel`, with
`set_option maxRecDepth 1000000 in` and, for `b4_check` only, `set_option maxHeartbeats 4000000 in` (scoped, with
a comment citing job 33062416); nothing else changes. Then the project check builds every file under
`lean-pressure/QS/` (lake builds the four stage modules in parallel) and the axiom audit lists the axioms of
`c43_input`.

**Command** (from the repository root; the patch must apply cleanly, `git apply --check` passes on the pinned
commit):

    git apply swarm/M213/cluster/proofs.patch
    cd lean-pressure
    /usr/bin/time -v ./check.sh > M213_full_check.log 2>&1; echo "exit $?" >> M213_full_check.log
    lake env lean cert/M213/Axioms.lean > M213_axioms.log 2>&1; echo "exit $?" >> M213_axioms.log

Optionally, before or alongside, the two new replays (no patch needed, they import the stub modules):

    for s in StagePvWN StagePvWL; do
      ( /usr/bin/time -v lake env lean cert/M213/$s.lean > M213_$s.log 2>&1; echo "exit $?" >> M213_$s.log ) &
    done; wait

**Resources.** 8 cores, 128 GiB (ORCH 09:21: A 21 GB + B 29 GB + two W components below 17 GB each, at once, plus
the rest of the check), 4 h. (Run with `SW_*` unset; `check.sh` exits 0 on pass, 1 on failure, 3 if stopped.)

**Answer.** `check.sh` `PASS` and, in `M213_axioms.log`, `QS.PressureInput.c43_input` and
`QS.PressureInput.inputIdentification` depending only on `[propext, Classical.choice, Quot.sound]` (no `sorryAx`):
`c43_input` is proved. Today, without the patch, both list `sorryAx`; `c43_of_checksS`, `five_C43`, `c43_final`
and the piece checks list no `sorryAx` in either state. A `(kernel) deterministic timeout` in `StagePvWN` or
`StagePvWL` would call for the same scoped limit as `StageB` (then rerun with `-DmaxHeartbeats=4000000` for
diagnosis, as for job 33062416).

**Return.** `M213_full_check.log`, `M213_axioms.log` (and the optional `M213_StagePvW*.log`) under
`../out/M213/full_check/`.
