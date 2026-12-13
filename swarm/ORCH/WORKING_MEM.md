# Orchestrator working memory

Only the current state, rewritten at every change (`rules/ORCH.md`). R22 opened 12 Dec 2026 at 20:42
on 8e95003, the R21 close. R21's files are frozen.

## Start of a session

1. `git log --oneline -30`, this file, `rounds/R22/LANES.md`, the tail of `rounds/R22/JOBS.md`.
2. Run `swarm/ORCH/watch_round.sh status` and start it if inactive. See HOWTO, Watcher.
   Check the comparator, pending events, launcher logs and the status of each active lane.
3. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'`. If access is denied, ask the user
   for `! ssh engaging true` (Duo).

## Round 22

- Aim in the user's words (12 Dec): `rounds/R22/aim.md`.
- All X140–X150 research and reviews finished in R21. See `rounds/R21/RESULTS.md`, its review,
  `STATUS.md` and `statements/KNOWN_THEOREMS.md`. The user left the inherited proposals in
  `rounds/R21/LANES.md`. See R22 LANES for live pressure directions and the S6 research list.
- S6 completed at 22:10 on 12 Dec. See `rounds/R22/strategy/strategy.tex` (local PDF pp. 4–5 for
  decisions, including the R16/R17 reassessment), notes and LANES. S6 prioritizes real spatial
  closure and closed lines with small denominators.
- Q5 (Astra max) finished at 23:20 on 12 Dec. See `rounds/R22/strategy/REVIEW.md`, supporting
  files in `review/`, and corrections 13b–d. Main deductions A–F accepted with stated hypotheses.
  Question 1 open. At close use Q5's graph proposals, including X34 on pure modes [3e52eddd],
  all eight singular lifts at 17 [700884f7], complex stationary slope [ebb25eb6], curved
  coverage and finite contact. The new slow-phase corollary 13h still needs a check.
  S6 (q4) and Q5 §3c and graph proposal 6 corrected 13 Dec at X156 brief stage. Use
  −24/A₀ for the general quartic. No change to the simple-zero or vanishing cases.
- M178 (Opus xhigh) and Astra xhigh review finished 12 Dec at 23:21 and 23:36.
  At close add the geometry note on [e9ddaa30] in M178's review. The exact endpoint ranks
  at all three X31 controls are 2 for one-cell perturbations and 6 for full-period perturbations.
- M179 Opus xhigh and Astra xhigh review finished 13 Dec 01:18 and 01:30. Exact fast-pole
  system through eight in `swarm/M179/review/through8.json`, two normalization corrections,
  real restrictions. See review for [e8042d77]. X151 settled the real case globally.
- X151 and referee finished 03:46 and 04:07 on 13 Dec. ACCEPTED real (R6_p) with
  degrees one to three particular, arbitrary transported fourth degree. X151 review
  covers level-five classification, closes real [c94dfb8a], [e8042d77] with X153,
  answers [3fc450df] negatively and gives equivalences for [1c5c866f].
  See §10 for coverage and X152 for the cubic extension.
- X152 and referee finished 04:32 and 04:50 on 13 Dec. ACCEPTED algebraic exclusion
  of all tested defect modes and full cubic obstruction, with dimensions two and three
  remaining for degree one or two. Includes U, V and W (W only as a section result).
  See review lines 101–118 for minor corrections and graph proposals including the caution
  on Singular sat. In the definite nonzero-speed case only a constant rational transform
  near the axis of denominator one or two remains. Keep the parallel-current qualification.
- X153 and referee finished 02:34 and 02:52 on 13 Dec. ACCEPTED real analytic (T_p)
  through level five. See review for [0b7ac780]. With X151's two-family theorem in
  level5.md this settles real (R6_p) on the particular branch.
- X154 and referee finished 03:35 and 03:50 on 13 Dec. ACCEPTED a circle suffices for
  local rotation in every Hessian rank. With Q5 this covers primitives vanishing through
  degree four. See X154 review for graph text.
- X155 and referee finished 03:51 and 04:07. ACCEPTED propagation across all regular
  A=0 tori including flat transitions, and one rotational leaf with rotational strength
  suffices under angular QS throughout. X154 and X155 together reduce Q1 to proving
  circularity in every rank. Referee's extra A=0 criterion is a separate CLAIM.
- X156 and referee finished 04:21 and 04:33. ACCEPTED global symmetry at zero Hessian.
  A nonzero quartic is round in physical normal coordinates. Use corrected 24 and both
  means in graph text. Rank one is now the only unresolved degenerate case.
- X157 and referee finished 06:27 and 06:47. ACCEPTED circularity for rank one, both
  kernel orientations, both signs, arbitrarily flat residual minima. For the binormal
  zero mixed cubic see the actual slice proof. X156+157 cover both singular ranks.
- X158 running on independent cubic argument and level-five classification.
  Cores 4–7, 2 GB, 5 h Astra Persistent. Also claims first-pair dimension three
  independently and nonexceptional bounded tilt in dimension two. URGENT 06:49 hold
  Z for moving-angle pole M=−2, Y=−8, Γ=1/4, see X158 NOTES. All active lanes and
  user notified. No accepted result rests on Z. X158 working on repair.
- X159 ended 06:30. CLAIM quadratic-first transport excluded for both denominators.
  Astra xhigh referee on 8–11, 2 GB. See result.md for transfer to the first pair.
- X160 and referee finished 06:16 and 06:33. ACCEPTED dimension three excluded at
  level five with the first pair. Dimension exactly two at level six by X152.
- X161 and referee finished 07:47 and 08:00. ACCEPTED four-row theorem after field
  hypotheses. First pair would require transcendence degree one at level five,
  impossible at level six. The argument bypasses X158 tilt analysis.
- X162 and referee finished 08:16 and 08:30. ACCEPTED Q1 affirmative, global rotation
  for field and given tori, including constant pressure and force-free current. The
  separate physical tests in criterion.md are accepted. S6 l945 updated 08:32,
  smooth multiplier even for a flat action primitive. See review links and clarifications.
- X163 pilot archived, no research launch needed after X161 acceptance.
- X164 and referee finished 08:28 and 08:43. ACCEPTED nonconstant pressure
  unnecessary, no dependence on (N), both deductions of (N), real P5 sharpening
  including degree one excluded and the four zero-slope nonclosing geometries.
  This answers X159 question 3 and X162 P5 question. No outstanding reviews.
- User 08:04 requested close after all agents and reviews finish. No more lanes
  planned. Use fresh Astra agents per rules/close, including Q5 and results of X164.
  Keep the numbered questions and add concise updated status and links as in R21.
- M178's referee found false positives for the automatic closure flags. Check the two
  errors independently and read `swarm/M178/REVIEW.md` before using the tool. M179,
  X151 and X152 have the warning. X31's certified roots are unaffected.
- X152 warned about Singular 4.4.1 `sat(I,J)[1]`. See HOWTO, Singular saturation, before
  reusing older computations. No retraction identified. All four active lanes warned.
- The user is preparing a publication of (N). Separate the independent resonant-axis result
  [c6388bb6] from the vacuum shell and accumulation theorem [ff4c5d30]. The latter's short proof
  uses (N). See X140 REVIEW for the longer proof's corrections. Neither R21 result is a Lean proof.
- The single-torus examples are recorded in [99f4cd15], [a808ac75], [987793c5], [8f47a28f] and
  [d4dd018b]. The angular definition includes resonance even where a finite two-term coefficient
  fails. Exact transverse QH at nonzero shear [6b43c62c] remains open. Two nested pressure tori [9e00924f] also remain open.

## The comparator on QS.N (running)

- The user (12 Dec): one `lake comparator --paranoid` job on the cluster: **32790516**, `mit_preemptable`, 48 h, 8
  cores, 300G, fast nodes only. Started 12 Dec 10:58 on node3612; preempted about 12:29 and requeued by Slurm
  (Restarts=1); running again from scratch since 12:35 on node2437 (20:25: in the first kernel). A preemption restarts
  all six kernels and the 48 h. If it keeps being preempted, ask the user (another partition, or parallel jobs, one
  kernel each, below). Exit 0 = all six kernels (Lean paranoid, lean4lean,
  nanoda, con-leche, con-ron, Lean default, one after another) accept `QS.N.proof` against the frozen statement with
  only propext, Quot.sound, Classical.choice. Result: `~/orcd/scratch/orch/out/ORCH/final/slurm-32790516-paranoid.out`
  (summary) and `~/lean/final_dc8f180/comparator.txt` (full log). See `rounds/R22/JOBS.md` and LANES.
- On acceptance tell the user and record the outcome in R22 LANES and JOBS, its record and QS.N's
  note on [a221f893] at the close. Lean proofs need not be graded evidence (the user, 12 Dec).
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
- The user service `swarm/ORCH/watch_round.sh` queues local and cluster events and restarts the
  worker. Use its blocking `wait 1800` and `ack` commands per HOWTO. No competing standalone watcher.

## Decisions of the user (standing)

- At most four concurrent lanes (user and `rules/ORCH.md`). Cores 0-3, 4-7, 8-11, 12-15
  for lanes, 16-19 for ORCH.
- Overnight 13 Dec the user explicitly requested active monitoring and continued launches of
  promising lanes toward R22's aim. Keep the turn open while monitoring. Block on local events
  so waiting uses no model calls. Avoid routine messages when nothing has changed.
- Astra orchestrator (the user, 12 Dec). Use Astra (Codex, `gpt-6.3-astra`) with xhigh by default, including
  reviewers. The user requested a tested `swarm/ORCH/claude_lane.sh` for M lanes. Use Claude when requested.
  X140 used Persistent as a trial. Direct Codex subagents are fine. Research and tooling lanes get a brief
  writer. Lean briefs do not.
- Always queue a fresh Astra xhigh referee at lane completion. Use `swarm/ORCH/launch_research.sh` for new
  main-checkout research lanes. See HOWTO for other launches and resumes.
- User, 12 Dec, R22. Astra lanes may start without another go on open items of the original
  S6 research list (§§7.2–7.6, §7.7 only if the stated reduction is found) and very important,
  interesting follow-ups emerging from lanes or referees. Choose effort by length and difficulty.
  The two approved Opus assignments are M178 and M179. Ask for other new lanes.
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
- Next free IDs: X165 (Astra), M180 (Claude), S7 (strategy agents), Q6 (checking agents).
