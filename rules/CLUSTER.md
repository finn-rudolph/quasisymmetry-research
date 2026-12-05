# Cluster (orchestrator only)

Lanes in the repository request jobs (`rules/LANE.md`, Cluster); independent lanes have no cluster. This file is
how the orchestrator runs them. Commands: `swarm/ORCH/HOWTO.md`, Cluster.

## Safety

- Never commit cluster user names, cluster home paths or e-mail addresses. `swarm/ORCH/cluster_out.py` strips copied
  logs and refuses if anything survives. By hand: `sed -E 's#/home/[^ ]*#~#g;
  s#/orcd/scratch/orcd/[0-9]+/[a-z0-9]+#~/orcd/scratch#g; s#/orcd/pool/[0-9]+/[a-z0-9]+#~/orcd/pool#g'`.
- Delete on the cluster only with `swarm/ORCH/cluster_rm.sh`. Without asking: images of ended runs, partial images,
  redundant copies, regenerable scratch of ended lanes, unused worktrees. Ask the user first for anything else, above
  all results or certificates outside git that a fact cites. A `NOTE` row in `JOBS.md` for each deletion.

## Access and places

- `ssh engaging`, always as `timeout 60 ssh -o BatchMode=yes engaging '...'`. A new login needs Duo, which only the
  user can answer. During the monthly maintenance the login may hang; jobs wait for the end of the reservation.
- Checkout `~/orcd/scratch/orch/mhd` (branch `swarm`): push, then pull there before every submission; a job runs the
  scripts the checkout holds when it starts. Inputs `~/orcd/scratch/orch/in/`, outputs `~/orcd/scratch/orch/out/<lane>/`.
- Conda env `qs`: python-flint, sympy, numpy, Singular, FLINT headers. msolve builds in `~/opt`, one per CPU type.
- Scratch and pool (`~/orcd/pool`) have 1 TB per user each; `df` does not show it, a full quota shows only as "Disk
  quota exceeded" and makes every job writing there fail. Checkpoint images fill it.

## Partitions and limits

- `mit_preemptable`: 1024 cores and 4 TB per user, at most 48 h, nodes up to about 1.5 TB. A preempted job restarts
  from scratch unless it checkpoints. The default for our jobs.
- `mit_normal`: 96 cores, 386 GB, 12 h per user, never preempted, but its queue can take days: check
  `squeue --start -j <id>` after submitting.
- At most 256 queued or running jobs per user, array tasks counted: split censuses into waves (`index_wave.sh`).
- Running jobs share 4 TB of memory per user, so a large request delays the other lanes' jobs. The cluster costs no
  money; the cost is the user's fair share.
- Exclude the nodes where jobs died at once: node1305, node4802, node4803, node4100-c1, node5702-c1, node5800-c1,
  node2629; and node2016 (NUMA nodes without memory: a 32-worker census ran 3x slower, M141/C17b, 4 Dec). The drivers do; a
  command-line `--exclude` replaces their list, so pass them all.
- A restarted job runs whatever the checkout holds at the restart. A resumable job whose code may change meanwhile is
  submitted from a pinned worktree (`git worktree add --detach ../mhd_<name> <commit>`).
- Users cannot raise a pending job's time limit: cancel and resubmit. To continue after a likely timeout, queue a
  replacement with `--dependency=afternotok:<id>`. An `afterany` dependency also fires when the parent failed.

## Submitting

- Drivers in `swarm/ORCH/cluster/` (usage at the top of each): `shell_job.sbatch` (any command line, as one quoted
  string; logs the commit at every start), `msolve_job.sbatch`, and the generic `qslib/cluster/gen_solve.sh`
  (generator, then msolve on each target with timeout, lint and answer parsing). Never edit a driver that queued or
  running jobs use: add a mode or copy it.
- A job that runs many single-threaded workers (`xargs -P`) pins one worker per CPU: `. swarm/ORCH/cluster/pin.sh`,
  then `xargs -P <n> --process-slot-var=PIN_SLOT -L 1 swarm/ORCH/cluster/pin_run.sh <command>`. Unpinned workers pile
  onto a few CPUs on nodes with memoryless NUMA nodes (node2016: 17 of 32 CPUs busy). A `PIN WARNING` in the log
  names such a node: add it to the exclude list.
- msolve:
  - The master build (commit 0ae16f24) for every run; the tooling uses a binary only after it has passed the master
    suite, per CPU type. It cannot see scale: a decisive mod-p step gets a second prime.
  - Expected answer `[1]` at a prime in (2^15, 2^16): `-l 44`. Where a non-unit answer is read: exact `-l 2`.
  - Exact Gröbner runs: `-g 2 -m 2000`.
  - Two or more symbolic parameters, or expected above 32 GB: weight the guards, g = 4 by default; before a run of
    128 GB or more, compare g = 1, 4, 16 on a line with `python -m qslib.calibrate` and send the winner.
    Never weight solve mode; read a weighted run's bases, leading ideals and vdim as the weighted ideal's
    (`qslib/README.md`, "Weighted inputs").
  - For `-e` runs set `--elim-drl` explicitly. Record the binary's path (master's `msolve -V` prints 0.11.0).
  - Over about 12 h: the checkpointing driver `swarm/M84/cluster/msolve_ckpt.sbatch`, images every 2-4 h, room for
    two images. Delete `<tag>.ckpt/` after the run, also after a cancel.
  - Lint every input.
- When an answer gates a lane or a statement, submit both primes at once.
- Heavy (AX)-type runs: 32 cores, 380 GB, 24-48 h on `mit_preemptable`.

## After a job

- `swarm/ORCH/cluster_out.py` drafts the `OUT` row and copies the stripped logs into
  `rounds/<current>/cluster_out/<lane>_<request>/`; check the draft, add what it means, append it.
- `JOBS.md` rows: `| time | request | event | job IDs | details |`, events `REQ`, `SUB`, `OUT`, `NOTE`; append only.
- A result that arrives after the lane's review is checked by a referee before the graph merge uses it.
- Cancel, requeue or deprioritise without asking when there is a good reason (no longer needed, superseded, wrong,
  stuck, or blocking more important work): `swarm/ORCH/cancel.sh`, then a row in `JOBS.md` and a line to the lane.

## Watcher

`swarm/ORCH/watch_cluster_local.sh` runs as a background task and exits when one of our jobs leaves the queue, a new
`REQ` row appears in `JOBS.md`, a lane pauses or ends, a lane's status line is older than about 90 minutes, or a
status line contains `URGENT:`. On each exit:
read its output, act, restart it. It retries silently while ssh is down and keeps its state in
`swarm/.state/watch_*.txt`; `WATCH_IGNORE` (a regex) leaves out jobs such as a census's array tasks.
