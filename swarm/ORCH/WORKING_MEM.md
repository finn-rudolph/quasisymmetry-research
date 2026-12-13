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
  its last section. Its force-free example and lane 1 are dropped (the field stays axisymmetric). S5-2 through
  S5-5 went to X140–X143 and S5-6 through S5-10 to X145–X149. All viable recommended lanes launched.
  This exhausts the user's S5 authorization. Keep referee and other proposals in Next lanes with their sources.
- **X140 reviewed**. ACCEPTED vacuum Q1 yes, 2.a no, regular accumulation forces azimuthal field,
  also axis accumulation if some smooth label has a nonzero finite jet. The fully flat periodic case is open.
  Preserve the short proof and its dependence on (N), plus the independent integer theorem. At close apply
  REVIEW lines 155–176 to (18), (94) and the quartic coefficient (S5 line 656 also affected). Close
  [b43e3abd] in strict scope, update [f9b10ec8] and OPEN_QUESTIONS. REVIEW line 229 overlooks X141's
  resonant example. Only the transverse single vacuum torus remains open.
- **X144 reviewed**. ACCEPTED fully nested transverse QH for (1,2m) at sufficiently large m and (4,5m)
  at sufficiently large odd m, transform m in both. Separate resonant (1,3) cable. All have zero shear.
  Keep the scopes in REVIEW lines 223–230 at close. The two referee proposals in review/isolation.md
  are CLAIM. The sheared fields in flat.md are approximate MHD.
- **X150 reviewed**. ACCEPTED five matched negative shears at second order and arbitrary prescribed
  finite orders with adjustable pressure. Shear may depend on the order. The exact small-bend exclusions
  have restricted hypotheses. Use REVIEW lines 129–139 for corrections. Three referee extensions are CLAIM.
  Exact nonzero shear remains open. X150-a is the priority for the first different rational slope.
- **X145 reviewed**. Strengthen [2e5d241d] and [796115d9] for the specified regular tori at close.
  The broader rational normal-map argument is a separate CLAIM.
- **X147 reviewed**. Apply the derivative sign corrections in REVIEW lines 33–35 to proof.md and e1.md
  line 45 before reuse. Chart extension and stronger rank test are CLAIM.
- **X149 reviewed**. ACCEPTED transverse vacuum QP exclusions in specified classes. At close use (R)
  from REVIEW lines 74–83 in place of cyclic.md (5). The monotone extension is CLAIM. General vacuum QP is open.
- **X146 reviewed**. At close strengthen [2e5d241d] and [796115d9] within both undeformed Jacobi charts.
  Apply the scope qualifications in REVIEW lines 34–39. The weak and individual return extensions are CLAIM.
- **X148 reviewed**. ACCEPTED isolated transverse QH and QA tori with active pressure and zero shear,
  and arbitrary finite rank at fixed helicity with a free boundary (3 and 3.a). The shear extension is formal
  only. Preserve the angular analyticity and braid qualifications from REVIEW lines 35–40 at close. X150 informed.
- **X141–X143 reviewed**, see R21 LANES for usage and next-lane candidates. At the close preserve the exact
  hypotheses and referee corrections. X141 answers Question 2 in angular form (resonant, finite C fails) with
  isolation in thin examples. X142's two printed derivative errors in `second.md` lines 69–74 have replacements
  in its review. Use those before reusing the estimates. X143's pressure exclusions require the stated analytic
  bounds. Questions 2.a and 2.b remain open in general. The X141 and X143 referee extensions are CLAIM.
- **All X140–X150 lanes finished and reviewed**, with usage and future candidates in R21 LANES. No
  research jobs outstanding. Continue watching the comparator. No new lanes or round close agreed.
  For future launches see HOWTO.md. Check each handoff in `swarm/.state/codex_referee_<ID>.log`.
- Graph item for R21's close: M158's entry in [58f63063] lacks "delta" in its `covers` (R20's record referee).

## The comparator on QS.N (running)

- The user (12 Dec): one `lake comparator --paranoid` job on the cluster: **32790516**, `mit_preemptable`, 48 h, 8
  cores, 300G, fast nodes only. Started 12 Dec 10:58 on node3612; preempted about 12:29 and requeued by Slurm
  (Restarts=1); running again from scratch since 12:35 on node2437 (19:46: in the first kernel). A preemption restarts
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
- Always queue a fresh Astra xhigh referee at lane completion. Use `swarm/ORCH/launch_research.sh` for new
  main-checkout research lanes. See HOWTO for other launches and resumes.
- New lanes need the user's go. R21 has it for X140–X150, including the shear follow-up.
  Freezes and reopening frozen rows need the user's go.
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
- Next free IDs: X151, S6 (strategy agents), Q5 (checking agents).
