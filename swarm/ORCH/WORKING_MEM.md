# Orchestrator working memory

Only the current state, rewritten at every change (`rules/ORCH.md`). Round R21 (`rounds/R21/LANES.md`), opened 12 Dec
11:44 (ff41b88) on df06e05 (R20's close). Updated 12 Dec for the first Astra orchestrator session.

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
- **X140–X143 running** in the main checkout on 12 Dec. X140–X142 (c227f03) run 15:09:59–19:09:59 EST,
  X143 (ffde96f) 15:19:30–19:19:30 EST. Each has 4 h plus 15 min grace, a 3 GB cap and cluster access.
  Verified gpt-6.3-astra and each effort in turn_context.
  - X140, Persistent, cores 0-3. Continue a vacuum QS shell to the axis, then accumulation.
  - X141, xhigh, cores 4-7. Seek one resonant vacuum QA torus under the angular definition. Report the finite-C
    verdict separately. The field-only symmetry test permits discrete rotations (09cae4a).
  - X142, xhigh, cores 8-11. Two QS tori near the toroidal field, starting with confocal circles.
    Reports a common linear kernel for general nested curves (0208448, CLAIM), under study.
  - X143, xhigh, cores 12-15. Test even modes with a moving pressure surface and both phase equations.
    The user asked the first-test referee to write the revised brief and approved launch. The earlier odd-mode
    test and its review are in `swarm/X143/BRIEF_NOTES.md` and `BRIEF_REVIEW.md`. Use a fresh referee for the lane.
  - Launchers: `swarm/ORCH/codex_lane.sh`, max 3 turns. PID files in `swarm/.state/<ID>.pid`. Before the launcher
    writes <ID>.thread, the thread id is in the first thread.started event of `swarm/.state/codex_<ID>.jsonl`.
    Watch `swarm/sw status` and JOBS.md. At completion give each lane a fresh Astra referee per `rules/REFEREE.md`.
    Record usage from the last total_token_usage in the session log and update LANES.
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

- The user allowed up to six lanes. `rules/ORCH.md` caps concurrent lanes at four. Cores 0-3, 4-7, 8-11, 12-15
  for lanes, 16-19 for ORCH.
- Astra orchestrator (the user, 12 Dec). No Claude agents. Use Astra (Codex, `gpt-6.3-astra`) with xhigh by default,
  including reviewers. X140 is a Persistent trial. Direct Codex subagents are fine. Research and tooling lanes
  get a brief writer. Lean briefs do not.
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
- Next free IDs: X144 (X140-X143 taken), S6 (strategy agents), Q5 (checking agents).
