# Orchestrator working memory

Only the current state, rewritten at every change (`rules/ORCH.md`). Round R21 (`rounds/R21/LANES.md`), opened 12 Dec
11:44 (ff41b88) on df06e05 (R20's close). Rewritten 12 Dec 14:25 for a fresh orchestrator session.

## Start of a session

1. `git log --oneline -30`, this file, `rounds/R21/LANES.md`, the tail of `rounds/R21/JOBS.md`.
2. Watcher: `pgrep -a -f watch_cluster_local` (listing only); kill a stale one by PID, start yours (below). It also
   reads the status lines (first line of `swarm/<ID>/NOTES.md`) of lanes in the main checkout.
3. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'`; on "Permission denied" ask the user for
   `! ssh engaging true` (Duo).

## Round 21

- Aim (`rounds/R21/aim.md`, the user, 12 Dec): "Find examples for section 2 in OPEN_QUESTIONS.md or evidence that none
  exist." Section 2 now requires the field itself to be non-axisymmetric (the user, 12 Dec, 2bf7c03): an
  axisymmetric field with a non-symmetric choice of flux surfaces does not count.
- S5, the strategy agent (the user's choice: Astra max, 81 min, 39.1M tokens): `rounds/R21/strategy/strategy.tex`
  (37 pp., unrefereed; its PDF committed at the user's request, the one exception to "no PDFs"), ten ordered lanes in
  its last section. Its force-free example and lane 1 are dropped (the field stays axisymmetric). Lanes 6-10 are
  candidates in `LANES.md`, Next lanes.
- **Next: launch X140-X143** (S5's lanes 2-5; the user's go, 12 Dec: Astra xhigh, in the repository, 4 h, 3 GB each,
  the cluster available). Their brief writers (Opus, `rules/BRIEF_REPO.md`) were started 12 Dec about 13:50 by the
  previous session and write `swarm/<ID>/BRIEF.md`, `BRIEF_NOTES.md`, `brief/`, uncommitted:
  - X140, cores 0-3: vacuum shell continued with its normalized witness (2.a; 2.b by accumulation);
  - X141, cores 4-7: one analytic vacuum surface by a moving Neumann boundary (Question 2);
  - X142, cores 8-11: do two QS traces destroy the vacuum kernel (2.b);
  - X143, cores 12-15: a transverse QS constraint in the analytic pressure series (Question 2, maybe 2.b).
  Cores are written in `swarm/.state/X14[0-3].cores`. If a brief writer's agent is gone (it belonged to the old
  session), check that its files are complete. Read each brief and its notes critically; if a writer recommends not
  to launch, or you disagree with it, ask the user. Then per lane: a LANES row (about 20 words and a pointer), commit
  the brief, launch in the main checkout (research lanes default to `rules/LANE.md` and `$ROOT`; no worktree, so
  `swarm/sw sync` works, which failed in 13 worktree lanes of R20):
  `CODEX_MEM_GB=3 CODEX_HOURS=4 setsid nohup swarm/ORCH/codex_lane.sh <ID> <a-b> 3 >/dev/null 2>&1 & echo $! > swarm/.state/<ID>.pid`
  (the last argument is max turns; model gpt-6.3-astra and effort xhigh are the launcher's defaults); check with `ps`
  that the PID is `codex_lane.sh`. At the end: a referee (Opus, Agent tool, `rules/REFEREE.md`), usage into LANES (the
  last `total_token_usage` in `~/.codex/sessions/*/*/*/*<thread>*`, thread id in `swarm/.state/<ID>.thread`), tell
  the user.
- Graph item for R21's close: M158's entry in [58f63063] lacks "delta" in its `covers` (R20's record referee).

## The comparator on QS.N (running)

- The user (12 Dec): one `lake comparator --paranoid` job on the cluster: **32790516**, `mit_preemptable`, 48 h, 8
  cores, 300G, fast nodes only. Started 12 Dec 10:58 on node3612; preempted about 12:29 and requeued by Slurm
  (Restarts=1); running again from scratch since 12:35 on node2437 (14:30: in the first kernel). A preemption restarts
  all six kernels and the 48 h. If it keeps being preempted, ask the user (another partition, or parallel jobs, one
  kernel each, below). Exit 0 = all six kernels (Lean paranoid, lean4lean,
  nanoda, con-leche, con-ron, Lean default, one after another) accept `QS.N.proof` against the frozen statement with
  only propext, Quot.sound, Classical.choice. Result: `~/orcd/scratch/orch/out/ORCH/final/slurm-32790516-paranoid.out`
  (summary) and `~/lean/final_dc8f180/comparator.txt` (full log). JOBS row in `rounds/R21/JOBS.md`; open item in LANES.
- On acceptance: tell the user; LANES and JOBS rows; for R21's close, a line in QS.N's note on [a221f893] (the user:
  Lean proofs need not be graded evidence). On a 48 h timeout: split the kernels into parallel jobs (one extra kernel
  per job via `external_kernels` with absolute toolchain paths; `swarm/ORCH/final/run.sh` at a2c85b2 had that mode).
- Setup (all in the repository): `swarm/ORCH/final_tree.sh <commit> <dir>` makes the tree (lean/ without the three
  sorry lemmas, which nothing imports; `comparator.json`; the challenge `swarm/ORCH/final/Challenge.lean` as
  `QS/Challenge.lean`, the standard layout with its placeholder sorry; the user dropped the no-sorry rule since the
  comparator's axiom check covers it); `swarm/ORCH/final/run.sh <dir>`; `swarm/ORCH/final/bwrap_noclearenv.sh` as
  COMPARATOR_BWRAP (the cluster's bwrap 0.4.0 lacks --clearenv; /home is a symlink on compute nodes).
  The tree lives in the cluster's home `~/lean/final_dc8f180/` because the sandbox hides home: Mathlib's packages must
  be real files in the project (hard links from `~/lean/mathlib_base`); exports in TMPDIR `final_tmp/paranoid` on
  scratch. `cluster_rm.sh` deletes there with `home:lean/final_<name>` (the user, 12 Dec). Exclude list of the slow
  nodes: `~/lean/final_dc8f180/exclude.txt` (from the user's ORCD page `ORCD_resources.html`, gitignored).
- For publication (the user's call, not decided): the challenge in a separate library outside the default build; the
  tree without the three sorry lemmas.

## Lean state

- `QS.N` PROVED (X138's merge 17e5eca; check PASS, 105,992 declarations, standard axioms only; output in
  `rounds/R20/check_17e5eca.txt`). `QS.Bridge` proved. `sorry` only in `GenuineRows`, `Multipoles`,
  `QuadrupoleIsC2` (off `QS.N`'s tree). Register `lean/STATEMENTS.md`, check `lean/check.sh`, conventions
  `lean/README.md`.
- Boozer form (the user, 11 Dec): no Lean statement in Boozer coordinates; the user's write-up explains the
  translation Boozer form -> (B, u) pair.
- The recipes for Lean lanes (worktrees, merges, cluster-built builds, option (a) copies, name clashes): this file
  at 7373d11 (`git show 7373d11:swarm/ORCH/WORKING_MEM.md`) and `swarm/ORCH/HOWTO.md`.

## Cluster

- Our jobs: only 32790516. On scratch (`~/orcd/scratch/orch/`): `lean_X134f` (the base Lean build cache), `mhd` (the
  checkout), `mhd_m85a`, `mhd_m85c`, `final_tmp`, `out`, `gpool`, `in`. In home: `~/lean/final_dc8f180/`,
  `~/lean/mathlib_base` (home quota 195 GB, 1M files; about 65 GB, 407k used).
- Scratch's quota is a file count (about 1M). A lane's Lean cluster worktree: lean-only, its build hard-linked from
  `lean_X134f`; then make every `*.trace` and `*.setup.json` a private copy: Lake rewrites them in place, which
  corrupts shared copies.
- Job driver `swarm/ORCH/cluster/shell_job.sbatch <lane> "$cmd"` from the checkout; its exclude list (node1305,
  node4802, node4803, node4100-c1, node5702-c1, node5800-c1, node2629, node2016) for every submission.
  `mit_normal` queues to 24 Dec; `mit_preemptable` allows 2 days but jobs there can be preempted and requeued. Delete there only with `swarm/ORCH/cluster_rm.sh` (`--dry-run` first; its ssh can
  drop on long deletions: then check what is left).
- Watcher, restarted after every exit (run_in_background):
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig' bash swarm/ORCH/watch_cluster_local.sh`

## Decisions of the user (standing)

- At most 6 lanes at a time. Cores: blocks 0-3, 4-7, 8-11, 12-15 for lanes; 16-19 the orchestrator's.
- Every lane on Astra (Codex, `gpt-6.3-astra`, always passed explicitly by the launchers), effort xhigh unless the
  user says otherwise; every review on Opus; brief writers, referees and the round's close on Opus (Agent tool).
  Research and tooling lanes get a brief writer; Lean briefs do not.
- New lanes need the user's go (R21: X140-X143 have it). Freezes and reopening frozen rows need the user's go.
- Memory shares follow what is free (`free -m`); `swarm.slice` caps all runs at about 9 GB together. Checks over
  about 8 GB go to the cluster.
- Codex lane prompts say only what the lane's rules do not. Watch the Codex usage: on 11 Dec the account hit its
  limit (lanes end with rc 1, `usage_limit_exceeded` in `swarm/.state/codex_<ID>.jsonl`); the user can reset it.
- Lean proofs need not be graded evidence in the graph (12 Dec). PDFs are never committed (except R21's strategy PDF,
  at the user's request). `pre-squash-swarm` is never pushed. No new certificates through M152's or M155's Python
  checkers. (T0) parked as M166-a.

## Notes

- Edit `swarm/sw` and any script agents run atomically (write a new file, `mv` it over).
- Take every time from `date` or git. Record a thing before saying it is recorded. Commit named paths only.
- Next free IDs: M178 (Claude), X144 (Codex; X140-X143 taken), S6 (strategy agents), Q5 (checking agents).
