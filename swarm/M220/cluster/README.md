# M220 cluster requests

## matched

**What.** The matched comparison that the brief asks for, on one node: M213's four whole-table checks of degree 4
(`a4_check`, `b4_check`, `pvWN_check`, `pvWL_check`, 21-29 GB each) against M220's eleven keyed check modules that
replace them (`QS/Lib/PressureQuarticKey{XN,XL,XT,PN,PL,PT,A,M,B,WN,WL}.lean`), each elaborated alone by
`lake env lean <file>`, one after the other, with the same imports already built; then the project check of the
integrated revision with the whole job's memory, and the axiom audit of `c43_input`.

**Revision.** Branch `M220`, the commit named in the `REQ` row of `JOBS.md` (`swarm/sw jobs M220`). Its
`lean-pressure/` is that of commit `33d6edf`, the integrated revision (`c43_input` from the keyed route; M213's four
heavy modules out of `QS/`, kept as the replays `cert/M213/Stage{A,B,PvWN,PvWL}.lean` and the whole route
`cert/M220/RouteM213.lean`); later commits of the lane change only `swarm/M220/`. No patch. (The testing revision
`cdbaf61`, both routes in `QS/`, is not needed: the integrated revision contains every file of both routes.)

**Command** (from the repository root of a checkout of that commit, the project's Mathlib cache in
`lean-pressure/.lake/packages`, `PATH` with `~/.elan/bin`, `SW_*` unset):

    export LEAN_NUM_THREADS=1
    swarm/M220/bench/run_matched.sh ../out/M220/matched/files
    cd lean-pressure
    /usr/bin/time -v ./check.sh > ../../out/M220/matched/M220_full_check.log 2>&1; echo "exit $?" >> ../../out/M220/matched/M220_full_check.log
    lake env lean cert/M220/Axioms.lean > ../../out/M220/matched/M220_axioms.log 2>&1; echo "exit $?" >> ../../out/M220/matched/M220_axioms.log
    /usr/bin/time -v lake env lean cert/M220/RouteM213.lean > ../../out/M220/matched/M220_route_m213.log 2>&1; echo "exit $?" >> ../../out/M220/matched/M220_route_m213.log

`run_matched.sh` (usage at its top) first builds the imports (`lake build QS.Lib.PressureQuarticKeySound
QS.Lib.PressureQuarticTables`, timed separately), then for each of the 15 files writes `<name>.log` (`time -v`) and
one line of `summary.txt`: `rc`, elapsed, user seconds, maximum RSS of the lean process, and the maximum of the job
cgroup's `memory.current` sampled every 0.5 s during that file (the whole job). The four M213 files come first.
Then `check.sh` builds every file of `QS/` (lake in parallel, as in M213's job 33064148, 8 threads): its `time -v`
block and the job's `MaxRSS` (`sacct`) are the whole-job figures to compare with job 33064148 (7:31 wall, 611 s
user, 27.5 GB largest process, 44.5 GB `MaxRSS` of the batch step). `RouteM213.lean` replays M213's whole route
(the four heavy checks and `c43_identified` through the unchanged `c43_of_checksS`) to show that it is still
available after the integration.

**Resources.** 8 cores, 128 GiB (as job 33064148: the M213 files need up to 30 GB, one at a time here; `check.sh`
no longer contains them), 4 h, `mit_preemptable` (restart from scratch is fine: no state).

**Expected answer.**
- `summary.txt`: every line `rc=0 ... error_lines=0`. M213's four lines about 21-29 GB maximum RSS, 2-4 min each
  (jobs 33061312, 33062416); M220's eleven lines each at most about 3.5 GB maximum RSS (workstation, `lake build`
  of each module: 1.6-3.3 GB, the largest `KeyM`) and about 2 min or less (workstation: 20-106 s user). A `rc≠0` with `(kernel) deterministic timeout` in M213's `cert_StageB` would mean the replay lost its
  `maxHeartbeats` (it is in the file); any `error:` in a Key file means the keyed literal disagrees with the Lean
  recomputation (the generator's `--check` says they agree).
- `M220_full_check.log`: `exit 0` (on the workstation, 5 GB cgroup, LEAN_NUM_THREADS 1, it passes with 3.27 GB
  maximum RSS and a 4.0 GB peak of the whole cgroup); the `time -v` block (elapsed, user, maximum RSS of the
  largest process).
- `M220_axioms.log`: `QS.PressureInput.c43_input`, `inputIdentification`, `c43_identified_keys` depend on
  `[propext, Classical.choice, Quot.sound]` only.
- `M220_route_m213.log`: exit 0, no `error:`, the same three axioms for `M213Replay.c43_identified`.

**Return.** Everything under `../out/M220/matched/` (the 15 `*.log`, the `*.mem` samples may be dropped,
`summary.txt`, `deps.log`, the three `M220_*.log`) and `sacct -j <job> --format=JobID,Elapsed,MaxRSS,TotalCPU`.

**Done.** Job 33071365 (node2409, 38:47, COMPLETED): every file exit 0; results in `swarm/M220/result.md` §3.1.
The logs are not committed (`swarm/M220/scratch/matched/`, from ORCH).
