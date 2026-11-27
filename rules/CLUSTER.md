Last updated 2026-11-27 16:34 by the rules cleanup agent of round 11's close (Claude Opus 5.5)

# Cluster rules (orchestrator only)

Lanes request jobs as in `rules/LANE.md` (Cluster requests). This file is how the orchestrator runs them.

## Access

- MIT Engaging: `ssh engaging` (ControlMaster, ControlPersist 24 h; lands on a login node). A new login needs Duo,
  which only the user can answer: when ssh says "Permission denied (publickey,keyboard-interactive)", ask the user to
  run `! ssh engaging true`. Always `timeout 60 ssh -o BatchMode=yes engaging '...'`.
- During the monthly maintenance the login may hang; slurm commands work once it answers; jobs wait for the end of
  the reservation.
- Orchestrator checkout: `~/orcd/scratch/orch/mhd` (branch `swarm`). Before every submission push the lanes' commits,
  then `git pull -q --ff-only origin swarm` there: a job runs the scripts the checkout holds at its start. Inputs
  `~/orcd/scratch/orch/in/`, outputs `~/orcd/scratch/orch/out/<lane>/`. Conda env `qs` (python-flint, sympy, numpy,
  scipy, Singular); msolve builds in `~/opt`, one per CPU type (picked by the drivers): master and 0.11.0.
- Storage: scratch and pool (`~/orcd/pool`) have 1 TB per user each, which `df` does not show (a full quota shows only
  as "Disk quota exceeded" on a write, and every job writing there fails). Checkpoint images fill it (K90).
  A third place, given by the user: `~/orcd/scratch/orch/gpool`, a symlink (on the cluster, not in git) to the user's
  own directory in their group's shared pool (5 TB, shared with other people), for checkpoint images when scratch and
  pool are tight. Ours is only what lies below the link's target: never read, touch or delete anything outside it
  (the other directories belong to other people). Write at most 4.5 TB there. Never write the target path into a
  committed file (it names people): the strip below turns it into `GPOOL`.
- Deleting on the cluster (orchestrator only): `swarm/ORCH/cluster_rm.sh [--dry-run] <path> ...` (paths under
  `~/orcd/scratch/orch`, `pool/<path>`, or `gpool/<path>`, which must lie below the gpool link's target; worktrees
  with `--worktree mhd_<name>`). It refuses top levels, checkouts, files git tracks, and whatever a queued or running
  job names (inside a job's directory only with `--inside-job-dir`, never in a live `<tag>.ckpt`). Delete without
  asking: images of runs that ended and will not be continued (also cancelled ones), partial `.temp` images, a copy
  made redundant by a verified copy, regenerable scratch of ended lanes (generator in git), worktrees no job uses. Ask
  the user first for anything else, above all results or certificates outside git that a fact or a README cites (e.g.
  `out/M55/L1CERT`). A NOTE row in `JOBS.md` for each deletion (what, size, why); the script logs to
  `swarm/.state/cluster_rm.log`.
- Strip user names and home paths from anything copied into the repository (`swarm/ORCH/cluster_out.py` does):
  `sed -E 's#/home/[^ ]*#~#g; s#/orcd/pool/[0-9]+/[a-z0-9]+_shared/[a-z0-9]+#GPOOL#g; s#/orcd/scratch/orcd/[0-9]+/[a-z0-9]+#~/orcd/scratch#g; s#/orcd/pool/[0-9]+/[a-z0-9]+#~/orcd/pool#g; s#[a-z0-9]+@orcd-login#USER@orcd-login#g'`.
  `ls -l` on the cluster prints the user name as owner: use `ls -lgG`. `reports/notes.md` is the user's: never commit
  it (the user).

## Partitions and limits

- Cost: Engaging costs the project no money. Its costs are the user's slurm fair share (later jobs wait longer) and
  the per-user caps (4 TB of memory for running jobs, 256 jobs): a large request delays the other lanes' jobs. A
  second prime for a decisive mod-p step needs no special justification. AWS costs money (`rules/ORCH.md`, standing
  rules).
- `mit_normal`: 96 cores / 386 GB / 12 h per user, never preempted. Its queue can be days long on priority (start
  estimates of days, even for small jobs, while mit_preemptable started within hours): check `squeue --start -j <id>`
  after submitting.
- Users cannot raise a pending job's time limit: cancel it and resubmit with the same dependencies. A running job's
  node-local /tmp can be reached with `srun --jobid=<id> --overlap -n1 -c1 --mem=200M bash -c '...'`. An `afterany`
  dependency also fires when the parent failed: the child must check the parent's output (e.g. G4's "CHECK OK").
- `mit_preemptable`: 1024 cores / 4 TB per user, at most 48 h; a preempted job is requeued and restarts from scratch,
  unless it checkpoints (below). Nodes up to about 1.5 TB. Exclude node1305, node4802, node4803, node4100-c1,
  node5702-c1 and node5800-c1 (jobs died there within 1 s of the start, exit 0:53, with no Slurm log; add a node that
  does the same). A command-line `--exclude` replaces the drivers' `#SBATCH --exclude` (which lists them all): pass
  them all.
- A restarted job runs whatever the checkout holds at the restart, not the code it was submitted with:
  `shell_job.sbatch` logs the commit at every start (the cluster-result check compares it with the submission's).
  Submit a resumable job whose code may change meanwhile from a pinned worktree (`git worktree add --detach
  ../mhd_<name> <commit>`, then submit from there: `../out` resolves the same).
- At most 256 queued or running jobs per user, every array task counted (QOSMaxSubmitJobPerUserLimit): split large
  censuses into waves, or let one task handle several points / primes (`index_wave.sh`).
- To continue after a likely timeout, queue a replacement with `--dependency=afternotok:<id>`.
- Scheduling: after a maintenance reservation the oldest pending jobs start first (age priority, about 4e4, outweighs
  Nice 500): before the window ends give low-priority jobs Nice >= 20000. Jobs whose time limit reaches into a
  reservation do not start before it.
- Jobs that may be preempted must not repeat the same work on restart: drivers that sample use `SLURM_RESTART_COUNT`
  (new seed, new output names; example `swarm/M38/search.py`, `swarm/M38/cluster/cal_job.sh`).

## Submitting

- Drivers in `swarm/ORCH/cluster/` (usage at the top of each): `msolve_job.sbatch <input.ms> <outdir> <tag>
  [timeout_s]` (env `G=1|2`, `MSOLVE_EXTRA`), `shell_job.sbatch <lane> '<command line>'` (runs `bash -c "$*"`: pass
  the whole command as ONE quoted string, quotes inside escaped; it exits with the command's status), the generic
  `qslib/cluster/gen_solve.sh` (run through `shell_job.sbatch`: a generator, then msolve on each target with timeout,
  lint and answer parsing; exit 1 if any target has no answer, so `afternotok` fires; `qslib/README.md`). Use
  `gen_solve.sh` for new requests. Other generic drivers: `python_job.sbatch`, `singular_cert.sbatch`,
  `gen_then_solve.sbatch`, `index_wave.sh` (several consecutive indices in one array task, for the 256-job limit);
  `watch_jobs.sh` is a watcher to run ON the cluster.
- Never edit a driver that queued or running jobs execute (bash reads scripts lazily; git replaces files, which is
  safe, but in-place edits are not): add a mode or copy to a new name.
- Exact Gröbner runs: `msolve -g 2 -m 2000` (pair cap; without it exact runs were OOM-killed at 380 GB in the symbolic
  preprocessing of a new degree). Heavy (AX)-type runs: 32 cores, 380 GB, 24-48 h on `mit_preemptable`.
- **A run whose expected answer is `[1]`, at a prime in (2^15, 2^16) (65521, 65519): `-l 44`** (the user;
  probabilistic linear algebra: a `[1]` is sound, and exact `-l 2` was 3-4x slower, K60). Exact `-l 2` (msolve's
  default) only where a non-unit answer is read: bases, eliminations, leading monomials, dimension counts, controls
  that must come out consistent. Name it in every request: `gen_solve.sh -l 44`, `msolve_ckpt.sbatch ... -l 44`,
  `run_msolve(..., linalg=44)`; none of them sets it by default.
- **Weights of msolve runs with two or more symbolic parameters, or expected above 32 GB** (K70; the user). The
  request names its weights: the unknowns' vector and scale, and the guard weight g (each Rabinowitsch variable
  z -> z^g; `python -m qslib.msolve reweight IN OUT --guards g` in the generator step, printing both sha256).
  **The default is g = 4.** Before a run requested at 128G or more, the line check decides (`python -m qslib.calibrate
  IN --par ...` in the run's own mode: g = 1 against g = 4 on one generic line; minutes):
  - WEIGHTED: g = 4 alone.
  - PLAIN or plain+twin (g = 1 takes less CPU by more than 1.2x): send g = 1 and g = 4 as twins; g = 1 alone only if
    g = 4's largest line matrix is not smaller (it was 3.8-114x smaller on every line pair so far, and memory is what
    stops planes).
  - BOTH (the line does not finish on the workstation): send g = 4 and run the same check on the cluster
    (`--print-cluster`; 16 cores, 64-128G, hours at most); send g = 1 only if that check says PLAIN or does not
    finish either. Where the plane run itself should take less than the cluster check, send both forms at once.
  - **A run that decides a statement also tries a higher weight:** `--guards 1,4,16` on the line. When the line
    cannot rank g = 4 and 16 (all variants in seconds), compare them on a generic plane that fits the workstation and
    send the plane's pick (M106: g = 16 ran 3.8x faster than g = 4 on a plane where the lines could not rank them,
    and was the only weight whose volume fit).

  The thresholds (1.2x above; the calibrator's 1.5x between PLAIN and plain+twin) are provisional (about ten line
  pairs; no plane has yet tested a line that favoured g = 1): revise them, and K70, as plane pairs answer. A line's
  memory says nothing about its plane's; its largest matrix is the only memory signal. Keep the previous weighting as
  a twin only when the run decides a statement and the per-user memory allows. Never weight solve mode. Read bases,
  leading ideals and vdim of a weighted run as the weighted ideal's; a `[1]`, a membership of a power of an
  unsubstituted variable (M93's tau^3) and an elimination to unsubstituted variables are the input's
  (`qslib/README.md`, "Weighted inputs").
- Long msolve runs (over about 12 h on `mit_preemptable`): the checkpointing driver
  `swarm/M84/cluster/msolve_ckpt.sbatch` (DMTCP; usage at its top; K82). Take images every 2-4 h. A requeue or a
  resubmission of the same command resumes from the newest image, also past the 48 h limit, but only on the same CPU
  type: restrict the nodes if the run matters. One `<outdir>/<tag>` per command (the driver refuses another command
  there, exit 4). Lint the input first; the driver does not parse the answer: read it with `python -m qslib.msolve
  answer <tag>.answer --mode g2`. Delete `<tag>.ckpt/` after the run, also after a cancel. Each checkpoint write needs
  room for a second image (about the run's memory peak) and a failed write stops msolve (K90): before submitting, add
  the running runs' images (`find ~/orcd/scratch -name '*.dmtcp*' -size +1G`) and twice the new one's; put a run that
  does not fit in an `<outdir>` on pool or gpool (Storage), or submit it with `CKPT_ONE=1` (room for one image; no
  image while a write runs). The interval cannot be changed once the run has started.
- **msolve master (commit 0ae16f24) is the build for every run**, trusted like a release: 4-6x faster than 0.11.0
  on our inputs and the same F4 computation (K81), so its answers need no 0.11.0 run. The tooling uses a master
  binary only after it has passed the master suite (lane M91: master against 0.11.0 on systems with known answers;
  K81), per binary (each CPU type has its own build, `~/opt/msolve-master-{v3,spr,znver4}` and the workstation's)
  and again after any rebuild; 0.11.0 stays installed as the suite's reference. The suite cannot see scale (runs of
  100+ GB): a decisive mod-p step gets a second prime. `qslib.msolve` and the drivers use the node's admitted master
  build by default (`python -m qslib.msolve which`; registry `qslib/msolve_passes.jsonl`) and refuse an unadmitted one
  (exit 5); name 0.11.0 explicitly where it is wanted (`MSOLVE_VER=0.11.0`, `executable=`). A checkpoint directory
  started before 25 Nov is continued only with `MSOLVE_VER` given (exit 4). Record the binary path (master's
  `msolve -V` prints 0.11.0); for `-e` runs set `--elim-drl` explicitly (`--elim-drl 0` is 0.11.0's computation).
  Lint every input: master still misreads some forms silently (`qslib/README.md`, "msolve format pitfalls").
- After submitting: a `SUB` row in `rounds/<current>/JOBS.md` (request, job IDs, resources) and, for a lane, a
  bulletin line with the IDs. When a job ends: read its output on the cluster; `swarm/ORCH/cluster_out.py
  <lane>/<request> <job IDs> [-o <dir under out/>]` drafts the `OUT` row (sacct state, times, restarts, batch peak
  memory; gen_solve's answers with seconds, GB and F4 tails) and copies its small logs, stripped, into
  `rounds/<current>/cluster_out/<lane>_<request>/` (read-only on the cluster; it refuses if a user name, `/home/`
  path or e-mail survives); check the draft, then rerun it with `--meaning "<what it means>" --append`. Resume a
  paused lane. A decisive result changes the knowledge graph only after the cluster-result check (`rules/ORCH.md`,
  "A lane's life" 6); until then it stands in `JOBS.md` (and as a `CLAIM` on the bulletin).
- When an answer gates a lane or a statement, submit both primes at once, not the second after the
  first has answered.
- Rows of `JOBS.md`: `| time | request | event | job IDs | details |`, events `REQ` (lane, via `swarm/sw ask`),
  `SUB`, `OUT`, `NOTE`. Append only; never edit earlier rows. Times from `date '+%m-%d %H:%M'` or `cluster_out.py`.
  Jobs of earlier rounds are logged in the current round's `JOBS.md` when they report.
- Cancel, requeue or deprioritise a job whenever there is a good reason, without asking: it is no longer needed (its
  question answered or dropped, its lane asks), superseded, wrong (input, code, node), stuck (a bad node), or it holds
  resources that more important work waits for (the per-user memory limit). Use `swarm/ORCH/cancel.sh [--requeue |
  --nice <n>] <job IDs>` (the jobs' state before and after, a line per job in `swarm/.state/cancel.log`). A requeue
  restarts a job without checkpoints from scratch. Then a row in `JOBS.md` stating the reason (a cancel: the OUT row
  with `cluster_out.py --meaning`; a requeue or a new nice value: a NOTE row) and a line to the lane whose job it was.

## Watcher

`swarm/ORCH/watch_cluster_local.sh` (from the repository root, as a background task): exits when one of the
orchestrator's jobs leaves the queue or a new `ASK` line appears on the current bulletin. On each wake: read its
output, act, restart it. It retries silently while ssh is down. It keeps the last queue and `ASK` count in
`swarm/.state/watch_*.txt` across restarts; `WATCH_IGNORE` (a regex) leaves out jobs such as a census's array tasks:
watch a sentinel job for them instead.
