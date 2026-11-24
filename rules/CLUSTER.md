Last updated 2026-11-24 08:34 by the orchestrator (Claude Opus 5.5)

# Cluster rules (orchestrator only)

Lanes request jobs as in `rules/LANE.md` (Cluster requests). This file is how the orchestrator runs them.

## Access

- MIT Engaging: `ssh engaging` (ControlMaster, ControlPersist 24 h; lands on a login node). A new login needs Duo,
  which only the user can answer: when ssh says "Permission denied (publickey,keyboard-interactive)", ask the user to
  run `! ssh engaging true`. Always `timeout 60 ssh -o BatchMode=yes engaging '...'`.
- During the monthly maintenance the login may hang; slurm commands work once it answers; jobs wait for the end of
  the reservation.
- Orchestrator checkout: `~/orcd/scratch/orch/mhd` (branch `swarm`; `git pull -q --ff-only origin swarm` before
  submitting). Inputs `~/orcd/scratch/orch/in/`, outputs `~/orcd/scratch/orch/out/<lane>/`. Conda env `qs`
  (python-flint, sympy, numpy, scipy, Singular); msolve 0.11 builds in `~/opt` (picked per CPU by the drivers).
- Strip user names and home paths (`sed -E 's#/home/[^ ]*#~#g; s#/orcd/scratch/orcd/[0-9]+/[a-z0-9]+#~/orcd/scratch#g'`)
  from anything copied into the repository.

## Partitions and limits

- Cost: Engaging is free for the project; its only cost is the user's slurm fair share (later jobs wait longer). Use
  it whenever a run helps: briefs need not ration cluster requests, and a census or a second prime needs no special
  justification. AWS costs money ("When to spend more").
- `mit_normal`: 96 cores / 386 GB / 12 h per user, never preempted. Its queue can be days long on priority (start
  estimates of days, even for small jobs, while mit_preemptable started within hours): check `squeue --start -j <id>`
  after submitting.
- Lessons: (a) push lane commits and pull the cluster checkout BEFORE every submission (a job runs the scripts
  at start time); (b) users cannot raise a pending job's time limit: cancel and resubmit with the same dependencies;
  (c) a running job's node-local /tmp can be reached with `srun --jobid=<id> --overlap -n1 -c1 --mem=200M bash -c '...'`
  (used to salvage outputs from a job whose code had a known bug); (d) an `afterany` dependency also fires when the
  parent failed: the child must check the parent's output (e.g. G4's "CHECK OK").
- `mit_preemptable`: 1024 cores / 4 TB per user, at most 48 h; a preempted job is requeued and restarts from scratch,
  unless it checkpoints (below). Nodes up to about 1.5 TB. Exclude node1305; jobs died within 1 s at start on node4802,
  node4803 and node4100-c1 (11-23, exit 0:53): exclude them too. A restarted job runs whatever the checkout holds at
  the restart, not the code it was submitted with (M81/ARCS ran two versions of `arcs.py` across 6 restarts):
  `shell_job.sbatch` logs the commit at every start, and a cluster-result check compares it with the submission's;
  a resumable job whose code may change meanwhile is submitted from a pinned worktree (`git worktree add --detach
  ../mhd_<name> <commit>`, then submit from there: `../out` resolves the same).
- At most 256 queued or running jobs per user, every array task counted (QOSMaxSubmitJobPerUserLimit): split large
  censuses into waves, or let one task handle several points / primes (`index_wave.sh`).
- A user may raise the time limit of a PENDING job (`scontrol update JobId=<id> TimeLimit=2-00:00:00`), not of a
  running one. To continue after a likely timeout, queue a replacement with `--dependency=afternotok:<id>`.
- Scheduling: after a maintenance reservation the oldest pending jobs start first (age priority, about 4e4, outweighs
  Nice 500): before the window ends give low-priority jobs Nice >= 20000. Jobs whose time limit reaches into a
  reservation do not start before it. Requeueing or lowering running jobs needs the user's permission.
- Jobs that may be preempted must not repeat the same work on restart: drivers that sample use `SLURM_RESTART_COUNT`
  (new seed, new output names; example `swarm/M38/search.py`, `swarm/M38/cluster/cal_job.sh`).

## Submitting

- Drivers in `swarm/ORCH/cluster/` (usage at the top of each): `msolve_job.sbatch <input.ms> <outdir> <tag>
  [timeout_s]` (env `G=1|2`, `MSOLVE_EXTRA`), `shell_job.sbatch <lane> '<command line>'` (runs `bash -c "$*"`: pass the
  whole command as ONE quoted string, quotes inside escaped; it exits with the command's status), the generic
  `qslib/cluster/gen_solve.sh` (run through `shell_job.sbatch`: a generator, then msolve on each target with timeout,
  lint and answer parsing; exit 1 if any target has no answer, so `afternotok` fires; `qslib/README.md`). Use
  `gen_solve.sh` for new requests. Other generic drivers: `python_job.sbatch`,
  `singular_cert.sbatch`, `gen_then_solve.sbatch`, `index_wave.sh` (several consecutive indices in one array task,
  for the 256-job limit); `watch_jobs.sh` is a watcher to run ON the cluster.
- Never edit a driver that queued or running jobs execute (bash reads scripts lazily; git replaces files, which is
  safe, but in-place edits are not): add a mode or copy to a new name.
- Exact Gröbner runs: `msolve -g 2 -m 2000` (pair cap; without it exact runs were OOM-killed at 380 GB in the symbolic
  preprocessing of a new degree). Heavy (AX)-type runs: 32 cores, 380 GB, 24-48 h on `mit_preemptable`.
- Long msolve runs (over about 12 h on `mit_preemptable`): use the checkpointing driver
  `swarm/M84/cluster/msolve_ckpt.sbatch` (DMTCP in `~/opt`; usage at its top; images every 2-4 h; a requeue or a
  resubmission of the same command resumes from the newest image, also past the 48 h limit; restores only on the same
  CPU type, so restrict the nodes if the run matters; one `<outdir>/<tag>` per command: the driver records input,
  build and options in `<tag>.ckpt/cmd` and refuses another command there (exit 4); lint the input first; it does
  not parse the answer: read it with `python -m qslib.msolve answer <tag>.answer --mode g2`; delete `<tag>.ckpt/`
  after the run).
  M84, 11-23 (`rounds/R10/algorithms/INFRA.md`; review `swarm/M84/REVIEW.md`); the user adopted it 11-23.
- msolve master (`~/opt/msolve-master-<cpu>`, commit 0ae16f24; M84) is 4-6x faster than 0.11.0 on our inputs (same
  answers and pair counts on known cases; other reducer rows, so not the same F4 statistics): use it for new long F_p runs, through `swarm/M84/cluster/with_master.sh
  <command>` inside `shell_job.sbatch` or `MSOLVE_VER=master` with the checkpointing driver. It is unreleased: a `[1]`
  from master is a CLAIM like any other and is cross-checked with 0.11.0 before it changes a fact; record the binary
  path (master's `msolve -V` still prints 0.11.0; `qslib.msolve.msolve_version` reports it as 0.11.0+dev); for `-e` runs set `--elim-drl` explicitly (`--elim-drl 0` = 0.11.0's
  computation). Keep the lint: 10 silent misreadings remain in master (`swarm/M84/runs/pitfalls_master.txt`).
- After submitting: an `SUB` row in `rounds/<current>/JOBS.md` (request, job IDs, resources) and, for a lane, a bulletin
  line with the IDs. When a job ends: read its output on the cluster, add an `OUT` row (outcome, time, peak memory),
  copy its small logs into `rounds/<current>/cluster_out/<lane>_<request>/` (stripped), resume a paused lane. A decisive
  result changes the knowledge graph only after the cluster-result check (`rules/REFEREE.md`); until
  then it stands in `JOBS.md` (and as a `CLAIM` on the bulletin). `swarm/ORCH/cluster_out.py <lane>/<request> <job IDs>
  [-o <dir under out/>]` drafts the OUT row (sacct state, times, restarts, batch peak memory; gen_solve's answers with
  seconds, GB and F4 tails) and copies the stripped logs to `rounds/<current>/cluster_out/<lane>_<request>/` (read-only
  on the cluster; refuses if a user name, `/home/` path or e-mail survives); check the draft, then rerun with `--meaning
  "<what it means>" --append`.
- When an answer gates a lane or a statement, submit both primes at once, not the second after the
  first has answered.
- Rows of `JOBS.md`: `| time | request | event | job IDs | details |`, events `REQ` (lane, via `swarm/sw ask`),
  `SUB`, `OUT`, `NOTE`. Append only; never edit earlier rows. Times from `date '+%m-%d %H:%M'` or `cluster_out.py`
  (`rules/COMMON.md`, Files; hand-written times were wrong twice). Jobs of earlier rounds are logged in the current
  round's `JOBS.md` when they report.

## Watcher

`swarm/ORCH/watch_cluster_local.sh` (from the repository root, as a background task): exits when one of the
orchestrator's jobs leaves the queue or a new `ASK` line appears on the current bulletin. On each wake: read its
output, act, restart it. It retries silently while ssh is down.

## When to spend more (agreed with the user)

1. Let the 380 GB runs go. 2. Move what fails there to the 1.5 TB nodes or to 48 h limits. 3. AWS only for a run
whose F4 log (degree reached, matrix sizes, memory per round) shows it would finish; machines with several TB cost
roughly $10-30 per hour; ask the user before the first spend. Gröbner runs fail unpredictably (matrices grew about
threefold per degree in failed runs).
