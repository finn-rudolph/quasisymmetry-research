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
  - X169 reviewed 02:34. Use C1 for 8f47a28f, distinguish bare disk and
    spacing constraints for d63ddb2c. See REVIEW.md, Important. Both
    general versions of the analytic pair question remain open.
  - X170 reviewed 02:16. Close 0d9f7da2 negatively at merge, regular
    tube and fillings of B1 only. Partial restrictions on resonant bandwidth
    and 68692fe3. Preserve 4638890e and general 2.c, both open.
  - M187 ended 22:34. Analyticity of the four X144 and X148 physical examples accepted
    with corrections. Use M187/review/interior.md. The general form of Prop 6.1 fails.
    review/product.md needs another referee.
  - M189 finished and reviewed 14 Dec 00:50. Analytic shortcut accepted
    (circle to field and tori). One nonclosed line removes links 7–11.
    Keep particular P6. See REVIEW.md for qualifications to D and §5.5.
    Referee extensions need fresh checks.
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
- All certificate benchmarks run on Opus xhigh (user 23:28).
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
  15 matching hashes, seven open proofs. M192 uses those statements.
  The Fable sandbox hides ~/.elan. ORCH reran the actual check twice, both
  passed. The launcher now supplies a private Lean toolchain to each worktree.
  See the proposed witness charts and conventions in X171/REVIEW.md.

- M190 merged 266129e, integrated check PASS with M191, X171 and X172.
  All eleven draft data hashes match. No new sorry lemma or math gap.
  lean4lean accepted the plain exports. The link to physical input rows
  needs proof, see M190/result.md. M193 addresses cost of the guarded row N.

- M191 merged 3cd6bd8, no new sorry or gap, verified check and the
  four-theorem comparator on saved exports, all six kernels. M191 §5
  proposes an eight-row determinant test. This pilot covers part of 34.

- X172 merged 9c36a43. Statements 01–03 and three witnesses frozen.
  All nine hashes matched 47742ae. See X172/REVIEW.md for proof suggestions.

- M192 merged 0f27fd0. Integrated check passes, both explicit X171
  witnesses (resonant and varying) proved with only standard axioms.
  ORCH replayed both from source. All six kernels accepted, 418.83 s.
  See swarm/M192/replay/verified.txt and the challenge and solution modules.

- X173 merged 0bb8b97. Nine frozen files on 08, 10 and 31 after faithful
  review at b77534a. Integrated check PASS on 1,397 declarations. M200 later replaces the M190 draft tables.

- M193 merged ac420cd. 1,936 declarations checked, all 14 paper interfaces
  identical, all 13 draft data hashes match. Same N identity and hypotheses.
  Six replays at 4 GiB of address space. See M193/result. Preserve ac420cd as
  the reproducible comparison when M200 reorganizes the active generators.

- X174 merged 0381959. Companions 04–07 and witnesses frozen, 15
  matching hashes. Integrated PASS on
  1,836 declarations. The geometric winding condition of 05 and the
  explicit marking in 42 are distinct. See X174/REVIEW.md, Important.

- M194 merged 34d2291. Companion 03 proved. Reconciled the duplicate names
  in Vector3 and FrenetCross. Integrated check PASS on 1,699 declarations.
  All six replays passed, 444.88 s. Reuse the band lemmas and the dense
  complement theorem. Witness for 03 open.

- M195 merged bed5052. Companion 08 and witness proved. Integrated check PASS,
  1,531 declarations. Replayed with all six kernels, 315.71 s. Use
  swarm/ORCH/pressure_replay.sh on a completed proof worktree. For 36 and 40 see M195/result, orbit corollary.

- X177 for statements 12–16.
  Use pressure_proof_review.sh for any completed proof lane with new open lemmas.

- M196 merged d003c8c. Witness for 01 proved. The chart transition laws,
  phase line and reduction to smooth flows passed review at 5fe147d. 01
  completed by the flow theorem in M198.
  Integrated PASS on 2,173 declarations.

- M197 integrated 7587e0c, verified identical to a98e12f, 3,019 declarations.
  Use 7587e0c to reproduce instead of the local benchmark commits. This
  keeps a transient workstation path off the remote. No history rewrite.
  One jet only. Reuse the weighted leading coefficient lemmas for 34.

- X175 in review. Drafts 17–19 and witnesses at befe367. Astra 14,045,374 tokens. Fable 5.2 xhigh since 03:56. 17 draft files.

- M200 merged 731507e. X151's C, M and N now use the Laurent method.
  All 898 statement dependencies identical, combined export passed all
  six kernels at 4 GiB address space. Build of changed modules 40–41 s,
  max RSS 2.12–2.17 GB. Integrated check PASS on 2,882 declarations.
  Use ac420cd for the old benchmark. Model and physical inputs remain
  separate obligations.

- M198 merged 3683d72. Smooth dependence and 01 proved with the standard
  axioms. Integrated PASS on 2,638 declarations. Companions 01, 03, 08 done.

- X176 in review. Drafts 09 and 11 and witnesses at c24f09c. Astra 9,045,565 tokens. Fable 5.2 xhigh since 04:55. 5 draft files.

- M202 started 2026-12-14 05:09 EST. Opus xhigh, 4-7, 4 GB, 5 h, worktree. the smooth angular action on a regular band. Prove 02 using the atlas of 01 now verified.

- M199 started 2026-12-14 05:11 EST. Opus xhigh, 8-11, 4 GB, 5 h, worktree. a force-free example with nonconstant multiplier. Prove the witness for 43 and 44, including the charts and physical hypotheses.

- M201 started 2026-12-14 05:15 EST. Opus xhigh, 12-15, 4 GB, 5 h, worktree. the algebraic model from smooth pressure profiles. Link the rates and inverse relations of the optimized proofs to 19.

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

## The comparator on QS.N

- Job 32790516 ended 14 Dec 00:25 EST after 35 h 50 min. Slurm OUT_OF_MEMORY,
  peak 300 GiB and three kills. No successful independent replay. Frozen
  statement match and axiom whitelist passed. No mathematical error identified.
  User notified. [Final diagnosis](../../rounds/R24/N_comparator.md) and
  [log](../../rounds/R24/cluster_out/ORCH_comparator/final_32790516.txt).
  Keep (N) unchanged. The original request was for one comparator job.
- Retained identical exports from first attempt by hard link in scratch
  out/ORCH/final/export-32790516/ with SHA256SUMS. For future investigations,
  test reduced declarations and measure kernels separately without silent mode.
  See the full log at `~/lean/final_dc8f180/comparator.txt`.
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

- No active cluster jobs as of 14 Dec 00:30. On scratch (`~/orcd/scratch/orch/`): `lean_X134f` (the base Lean build cache), `mhd` (the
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
- Next free IDs: X178 (Astra), M203 (Claude), S7 (strategy agents), Q6 (checking agents).
