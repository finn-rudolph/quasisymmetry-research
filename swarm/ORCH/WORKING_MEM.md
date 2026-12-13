# Orchestrator working memory

Only the current state, rewritten at every change (`rules/ORCH.md`). R23 opened 13 Dec 2026 at 39eeb1f.
Round files through R22 are frozen.

## Start of a session

1. `git log --oneline -30`, this file, `rounds/R23/LANES.md`, the tail of `rounds/R23/JOBS.md`.
2. Run `swarm/ORCH/watch_round.sh status` and start it if inactive. See HOWTO, Watcher.
   Check the comparator, pending events, launcher logs and the status of each active lane.
3. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'`. If access is denied, ask the user
   for `! ssh engaging true` (Duo).

## Round 23

- See rounds/R23/aim.md. The user asked for two parallel review lanes with short
  briefs written by ORCH. Both have automatic fresh Astra xhigh referees.
- X165’s common four-row projection for independent curvature and clock and its P4
  examples were accepted. Split [41f4b452] at close. The P4 independent case and
  P5 spatial closure remain open. The referee’s extra P4 calculation is CLAIM.
  X161 review/test_poles.py uses duplicate symbols. X165's referee reproduced the
  original results after disambiguation. Do not use the helper unmodified for extensions.
  X165's regularity follow-up ended and was accepted at 12:05. See REVIEW.md
  for a universal finite order (no numerical threshold), C⁸ for P5 and C⁹ for
  definite local rotation. C¹ fields remain open. M184’s referee accepts C⁵/C⁶
  for the definite case, including continuation at C⁶ on the adjacent A≠0 interval.
  Keep the auxiliary kernel correction at beta=0 for singular cases. Keep the first result and REVIEW_1.md separate at close.
- X166 accepted for conditional order bounds in a fixed regular disk and uniform
  vacuum estimates under additional hypotheses. See REVIEW.md for quantifiers,
  corrected scope and proposed entries. Keep 358b7994 open. The circular QA case
  with zero transform allows arbitrarily late breaking in actual vacuum fields.
  M182 reviewed the frozen score at 71e6ad3. Its referee independently confirmed
  the X166 HSX correction. Use 16 of 38 fresh surfaces (14 pass the calculator guard).
  Drop the threshold. No held-out benefit established. All numerical evidence is CLAIM.
- M180 accepted for analytic B on a filling with a QS shell, all pressures. See
  REVIEW.md for the accumulation result and corrections. Reject both global cylinder
  examples. X167 verified the proposed replacements. At close repair the disputed
  scope of [88a3983a] (finite decomposition, determinate symmetric shells). No
  dependents at risk in revoke --dry-run. X166 and M181 do not use it.
  User suggested stating vacuum finiteness on compact subsolids. Include the outer
  boundary and axis hypotheses from [ff4c5d30] and the open flat-label exception.
- The user authorized filling the four slots as available from the six recommendations
  on 13 Dec. Use Astra persistent for long hard questions, Fable 5.2 xhigh for hard
  research and Opus xhigh for routine work. Queue fresh Astra xhigh referees.
  X166, M182 and X167 got 16 minutes back for system sleep at 13:35. See LANES.md.
  M183 reviewed. Accepted vacuum pair exclusions in the single-chart harmonic-morphism
  class and selection criterion. Resolve the rational part of fed719ab and c9eb1d1c at
  close per REVIEW.md. Correct the rapid-spin exceptions. The general fibres.md
  proposal is CLAIM. No isolated pair constructed.
  X167's referee accepted a filled QA interval with nonzero shear and a fixed-boundary
  family (2.a, 2.c, same-helicity 2.b, 3 and 3.a). Outward loss on a separate rational
  plateau, nonanalytic, vacuum core. Update 3899a3d5, 9e00924f, 5d304aae and
  OPEN_QUESTIONS at close. Keep QH with shear [6b43c62c] open. M183 notified.
  Both replacement cylinder examples accepted. Keep M180's originals rejected.
  X168 accepted at rank zero including flat primitives. Combined 6 locally at
  ranks zero and two, 64 locally in all ranks and 520 globally. User wants no
  more regularity work. Keep the smooth theorem central.
  M185 dropped after first test and short review. Keep b99627ae open. The helix route
  fails for the regular limit. Claims on genuine meetings and local finiteness in
  M185/REVIEW.md require a new check. Both original scans timed out.
  All R23 lanes and their referees finished. User requested closure. Follow
  rules/close, last merge 39eeb1f. Update the numbered questions concisely.
  The cluster login expired on sleep. Last comparator confirmation at 13:34.
- M186 accepted both primitive-line and rotation continuation at isolated
  infinite-order joins. Combine with M181 for the strengthened angular filling
  theorem allowing isolated isodynamic tori. See M186/REVIEW.md for the exact
  scope, reduced degree-37 coefficient and translation-invariance correction.
  Accumulating isodynamic levels remain open. No graph change until close.
- M180 and M181 used the explicit claude-fable-5-2 pin and fresh Astra xhigh referees.
  Sandbox Python fallback installed in swarm/.state/claude-python. See HOWTO.
- Keep proposals in rounds/R23/LANES.md. X165 resolved the fourth R22 proposal. Revisit closure at P5.
  The comparator remains on the watch list.

## Round 22

- All fifteen lanes and their independent reviews are complete. X163 was a reserve
  brief only. No outstanding R22 computations. The R20 comparator is still running.
  S6 and Q5 are in rounds/R22/strategy. Corrections to the quartic coefficient and
  smooth multiplier are in strategy.tex.
- The reviewed answer to Question 1 is yes for smooth nested angular fillings.
  See swarm/X162/proof.md, its review and swarm/X164/REVIEW.md. No pressure
  variation required, including general force-free fields. The proof uses exact
  computer algebra. It is independent of (N) and recovers (N) by either of the
  routes in swarm/X164/vacuum.md, including its one-point, C¹ witness version.
  This is distinct from the Lean proof of (N).
- Reviewed results in rounds/R22/RESULTS.md, RESULTS_REVIEW.md and STATUS.md.
  The graph records the angular theorem [9bf982ee] and project goal [8ecf4f4c] as proved.
- See rounds/R22/LANES.md for proposals. Interior QS shells with current remain open
  (Question 2.a). Keep separate from full angular fillings and vacuum shells.
- Singular 4.4.1 saturation caution in HOWTO and X152 review. M178 review warns
  about false closure flags. No accepted fact withdrawn.
- The user is preparing a publication of (N). Separate the independent resonant-axis result
  [c6388bb6] from the vacuum shell and accumulation theorem [ff4c5d30]. The latter's short proof
  uses (N). See X140 REVIEW for the longer proof's corrections. Neither R21 result is a Lean proof.
- The single-torus examples are recorded in [99f4cd15], [a808ac75], [987793c5], [8f47a28f] and
  [d4dd018b]. The angular definition includes resonance even where a finite two-term coefficient
  fails. Exact transverse QH at nonzero shear [6b43c62c] remains open. Two nested pressure tori [9e00924f] also remain open.

## The comparator on QS.N (running)

- The user (12 Dec): one `lake comparator --paranoid` job on the cluster: **32790516**, `mit_preemptable`, 48 h, 8
  cores, 300G, fast nodes only. Started 12 Dec 10:58 on node3612; preempted about 12:29 and requeued by Slurm
  (Restarts=1); running again from scratch since 12:35 on node2437 (13 Dec 10:06, lean4lean). A preemption restarts
  all six kernels and the 48 h. If it keeps being preempted, ask the user (another partition, or parallel jobs, one
  kernel each, below). Exit 0 = all six kernels (Lean paranoid, lean4lean,
  nanoda, con-leche, con-ron, Lean default, one after another) accept `QS.N.proof` against the frozen statement with
  only propext, Quot.sound, Classical.choice. Result: `~/orcd/scratch/orch/out/ORCH/final/slurm-32790516-paranoid.out`
  (summary) and `~/lean/final_dc8f180/comparator.txt` (full log). See `rounds/R23/JOBS.md` and LANES.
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
- While the user requests monitoring, keep the turn open. Block on local events to
  avoid model calls during idle waits. The service buffers events between turns.
- Astra orchestrator (the user, 12 Dec). Use Astra (Codex, `gpt-6.3-astra`) with xhigh by default, including
  reviewers. The user requested a tested `swarm/ORCH/claude_lane.sh` for M lanes. Use Claude when requested.
  X140 used Persistent as a trial. Direct Codex subagents are fine. Research and tooling lanes get a brief
  writer. Lean briefs do not.
- Always queue a fresh Astra xhigh referee at lane completion. Use `swarm/ORCH/launch_research.sh` for new
  main-checkout research lanes. See HOWTO for other launches and resumes.
- The overnight R22 authorization covered work toward that round's aim. The two
  approved Opus assignments were M178 and M179. Freezes and reopening frozen rows
  need the user's go.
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
- Next free IDs: X169 (Astra), M187 (Claude), S7 (strategy agents), Q6 (checking agents).
