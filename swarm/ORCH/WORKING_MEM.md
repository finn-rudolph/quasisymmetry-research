# Orchestrator working memory

R24 opened 13 Dec 2026 at 20:30. The branch is `swarm`. R23 and earlier rounds are frozen.

## Start of a session

1. Read `rules/ORCH.md`, `git log --oneline -30`, this file, `rounds/R24/aim.md`,
   `rounds/R24/LANES.md` and the tail of `rounds/R24/JOBS.md`.
2. Check `swarm/ORCH/watch_round.sh status` and start it if inactive. See HOWTO.
   Check pending events, brief writers, lanes, referees and the comparator.
3. Check `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'`. Login was
   available at R24 opening.

## Round 24

- The agreed aim is to determine the restrictions imposed by exact QS on finitely
  many flux surfaces of a real-analytic MHD equilibrium. Spatial analyticity of B
  includes the axis. Smooth nested regular tori fill the punctured solid.
- All four Opus xhigh briefs passed the launch check. The repository lanes
  started 13 Dec 2026, each capped at 1 GB locally with cluster access.
  See rounds/R24/LANES.md. Each lane has an automatic Astra xhigh referee
  via launch_research.sh. Check swarm/.state/codex_referee_<ID>.log
  before any manual intervention. Leave further C⁶ work aside.
  - X169, two isolated QS tori (Astra persistent, 0-3, 21:14, 5 h).
    M183's stronger referee extension still needs a referee grade.
  - X170, shear on one QS torus (Astra persistent, 4-7, 20:56, 5 h).
  - M187 ended 22:34. Analyticity of the four X144 and X148 physical examples accepted
    with corrections. Use M187/review/interior.md. The general form of Prop 6.1 fails.
    review/product.md needs another referee.
  - M189, Fable 5.2 xhigh from 23:27, 8-11, 1 GB, 4 h. Review and develop the
    analytic shortcut in the Opus first test (R24 proposal 5). Fresh Astra queued.
  - M188 ended 23:39. Partial exclusions and conditional formal shear accepted. Keep 3c2a0e8c open. The two referee extensions need review.
- Separate Astra overview (user request, not a lane) in
  rounds/R24/Q1_proof_overview/Q1_proof_overview.tex. Six pages, including
  the reader's guide to methods, estimates (200–300 pages at current detail) and
  history of (N). Verified 82 source files and clean two-pass rebuild. PDF local,
  ignored by git.
- Last merge 7ed0637. Prior summary and corrections in rounds/R23/RESULTS.md
  and RESULTS_REVIEW.md. Record prospective lanes in R24 LANES.

## Lean formalization of Question 1

- User decision 13 Dec 23:10. Preserve the entire existing (N) project. Use a
  separate build for the smooth general pressure theorem with selective porting
  of clean general code only. The no-Boozer choice for (N) does not apply to Q1.
- Astra xhigh plan complete. Read rounds/R24/formalization/README.md,
  companions.md and implementation.md. Use lean-pressure/DEPENDENCIES.md for
  the conceptual structure. 44 statements, named aggregate QS.PressureRigidity.
  Early estimates 615k–1.43M Lean lines plus 2–12M generated, 12–36 h and
  30–100 GiB ordinary project-cold on cached Mathlib. Calibrate early.
  Astra xhigh writes statements with English, Fable 5.2 xhigh reviews carefully
  and Opus xhigh writes proofs. No further start approval needed.
- M190 reserved for the finite computation pilot. M191 reserved for the independent
  X155 determinant proof pilot. All certificate benchmarks run on Opus xhigh (user 23:28).
  User authorizes optimizations and creative research where the measurements
  support them. Keep certificates and their representations behind the mathematical
  statements. Use python3 lean-pressure/interfaces.py --files on statement worktrees.
  See swarm/ORCH/HOWTO.md, Pressure formalization. The scripts
  launch a writer and automatic blind review in a private worktree. A
  statement review belongs to the writer's lane. Worktrees are tracked in
  the watcher, checks use swarm/sw lean-pressure, with separate build and no
  vacuum imports. The user asked for time and memory estimates, costs of
  smaller certificates and improvements over (N).

- X171 merged 7e30846. Statements 41–44 and three witnesses frozen at 64c1fcc24b,
  15 matching hashes, seven open proofs. X172 and X173 briefs prepared.
  The Fable sandbox hides ~/.elan. ORCH reran the actual check twice, both
  passed. The launcher now supplies a private Lean toolchain to each worktree.
  See the proposed witness charts and conventions in X171/REVIEW.md.

- M190 started 2026-12-14 00:20 EST. Opus xhigh, 12-15, 4 GB, 4 h, worktree. finite pressure identities and certificate performance. Opus xhigh proof pilot. Compare equivalent encodings and measure time and memory.

## Round 23

- All ten research or review lanes and their fresh referees finished. M185 was a
  brief and a short referee only. X165 has two sessions with separate reviews.
  No open R23 computations. Agent assignments and next proposals are in LANES.md.
  The R23 launch authorization is complete.
- R22 [9bf982ee] answers Question 1 for smooth full angular fillings at arbitrary
  pressure. R23 adds isolated isodynamic exceptions (M181, M186), including
  infinite transverse order. Arbitrary accumulations and intervals are separate.
  For the proof, see X165's common projection and X168's short zero-Hessian
  argument (swarm/X168/short.md, C¹⁶ variant, reviewed in X168/REVIEW.md).
  M184 and X168 give sufficient finite orders within their scopes.
- X167 answers 2.a positively in smooth MHD and 2.c negatively. A sheared QA
  pressure interval in a nonaxisymmetric filling gives same-helicity pairs for
  2.b. Loss of rotation is farther out, on a constant rational band. The field
  is nonanalytic at the join. Fixed-boundary families have arbitrary finite rank
  through one solution. M180 gives analytic-field rigidity for a shell.
  X167 checks the replacement cylinders proposed by M180's referee.
  M180's original examples were rejected.
- Two isolated tori and sheared QH are open. M183 gives partial pair exclusions.
  Its referee's stronger fibres.md requires another check. P5 closure with
  nonzero pressure slope remains open. M185's short review supersedes the
  brief's interpretation of the timed-out scans.
- X166's fourth-order vacuum bounds require the stated disk or uniform sampling
  hypotheses. Zero-transform circular QA can break arbitrarily late. On the
  numerical design question M182 and X166 found no established held-out gain
  for the frozen response score. Use 16 of 38 fresh surfaces after the HSX
  correction, 14 with the calculator's original guard.
- Preserve the numbered questions in OPEN_QUESTIONS.md and keep status notes
  concise. For publication of (N), separate the one-point vacuum theorem
  [2f15dd88] from the resonant-axis theorem [c6388bb6] and the shell and
  accumulation theorem [ff4c5d30]. The vacuum finiteness statement on compact
  subsolids needs the axis and outer boundary conditions in X140's review.
- X161 review/test_poles.py uses duplicate symbols. See X165 REVIEW_1 for
  disambiguation before reuse. Singular 4.4.1 saturation caution in HOWTO.

## Round 22

- Reviewed results in rounds/R22/RESULTS.md, RESULTS_REVIEW.md and STATUS.md.
  See X162/proof.md, X162/REVIEW.md and X164/REVIEW.md. The proof uses exact
  computer algebra and is independent of (N). X164/vacuum.md recovers (N),
  including its one-point C¹ witness version. This is distinct from Lean.
  S6 and Q5 are in rounds/R22/strategy, with corrections in strategy.tex.
- R21 single-torus examples are recorded in [99f4cd15], [a808ac75], [987793c5],
  [8f47a28f] and [d4dd018b]. Angular QS allows resonance even where a finite
  two-term coefficient fails. Exact QH at nonzero shear [6b43c62c] remains open.

## The comparator on QS.N (running at R24 opening)

- Read [the interim diagnosis](../../rounds/R24/N_comparator.md) by the Opus xhigh assistant and ORCH. No change to the (N) project. The comparator passed the frozen statement and axiom check. Lean4lean timed out at packed_supp.
- Dec 13 23:20, comparator.txt shows rejection by the first five kernels.
  Con-leche and con-ron explicitly exhausted WHNF fuel at mixed_raw_mem.
  Lean default still running, Slurm batch MaxRSS 314572072 KiB. User notified.
  Preserve (N) unchanged. Check the default kernel and final verdict at job end.
- The user (12 Dec): one `lake comparator --paranoid` job on the cluster: **32790516**, `mit_preemptable`, 48 h, 8
  cores, 300G, fast nodes only. Started 12 Dec 10:58 on node3612; preempted about 12:29 and requeued by Slurm
  (Restarts=1); restarted at 12:35 on node2437 (default Lean kernel running from around 09:59 Dec 13). A preemption restarts
  all six kernels and the 48 h. If it keeps being preempted, ask the user (another partition, or parallel jobs, one
  kernel each, below). Exit 0 = all six kernels (Lean paranoid, lean4lean,
  nanoda, con-leche, con-ron, Lean default, one after another) accept `QS.N.proof` against the frozen statement with
  only propext, Quot.sound, Classical.choice. Result: `~/orcd/scratch/orch/out/ORCH/final/slurm-32790516-paranoid.out`
  (summary) and `~/lean/final_dc8f180/comparator.txt` (full log). See `rounds/R24/JOBS.md` and LANES.
- On acceptance tell the user and record the outcome in the active round's LANES and JOBS, its record
  and QS.N's note on [a221f893] at the next close. Keep frozen rounds unchanged. Lean proofs need not be graded evidence (the user, 12 Dec).
  On a 48 h timeout, split the kernels into parallel jobs (one extra kernel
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

- Job 32790516 confirmed running at 20:30 on 13 Dec. On scratch (`~/orcd/scratch/orch/`): `lean_X134f` (the base Lean build cache), `mhd` (the
  checkout), `mhd_m85a`, `mhd_m85c`, `final_tmp`, `out`, `gpool`, `in`. In home: `~/lean/final_dc8f180/`,
  `~/lean/mathlib_base` (home quota 195 GB, 1M files; about 65 GB, 407k used).
- Scratch's quota is a file count (about 1M). A lane's Lean cluster worktree: lean-only, its build hard-linked from
  `lean_X134f`; then make every `*.trace` and `*.setup.json` a private copy: Lake rewrites them in place, which
  corrupts shared copies.
- Job driver `swarm/ORCH/cluster/shell_job.sbatch <lane> "$cmd"` from the checkout; its exclude list (node1305,
  node4802, node4803, node4100-c1, node5702-c1, node5800-c1, node2629, node2016) for every submission.
  `mit_normal` queues to 24 Dec; `mit_preemptable` allows 2 days but jobs there can be preempted and requeued. Delete there only with `swarm/ORCH/cluster_rm.sh` (`--dry-run` first; its ssh can
  drop on long deletions: then check what is left).
- The user service `swarm/ORCH/watch_round.sh` queues local and cluster events and restarts the
  worker. Use its blocking `wait 1800` and `ack` commands per HOWTO. No competing standalone watcher.

## Decisions of the user (standing)

- At most four concurrent lanes (user and `rules/ORCH.md`). Cores 0-3, 4-7, 8-11, 12-15
  for lanes, 16-19 for ORCH.
- While the user requests monitoring, keep the turn open. Block on local events to
  avoid model calls during idle waits. The service buffers events between turns.
- Astra orchestrator (the user, 12 Dec). Use Astra (Codex, `gpt-6.3-astra`) with xhigh by default, including
  reviewers. The user requested a tested `swarm/ORCH/claude_lane.sh` for M lanes. Use Claude when requested.
  X140 used Persistent as a trial. Direct Codex subagents are fine. Research and tooling lanes get a brief
  writer. Lean briefs do not.
- Always queue a fresh Astra xhigh referee at lane completion. Use `swarm/ORCH/launch_research.sh` for new
  main-checkout research lanes. See HOWTO for other launches and resumes.
- Standing user authorization, 13 Dec 2026. Freeze faithful Lean statements
  and their reviewed definitions after the required checks, including the
  SHA-256 register update, without asking for a separate go. This applies
  across projects and rounds. Reopening an already frozen careful row is
  a separate decision under rules/ORCH.md.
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
- Next free IDs: X172 (Astra), M192 (Claude), S7 (strategy agents), Q6 (checking agents).
