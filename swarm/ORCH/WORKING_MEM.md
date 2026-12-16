# Orchestrator working memory

Keep only decisions, unfinished work and pointers needed to resume. Remove resolved
items. Record lane history and job accounting in the round registers.

## First action after every context compaction or fresh start

Read `AGENTS.md` (`git show HEAD:AGENTS.md` if missing locally). Complete these
steps before making decisions. Carry this restart instruction into every handoff.

1. Reread [ORCH](../../rules/ORCH.md), [COMMON](../../rules/COMMON.md),
   [CLUSTER](../../rules/CLUSTER.md), applicable role rules and user decisions below.
   Read **all of [lean/README.md](../../lean/README.md)**, including memory and data.
   For pressure work also read `rules/lean/*.md` and the full
   [pressure guide](../../lean-pressure/README.md). Avoid truncated reads.
2. Run `git log --oneline -30` and `git status -sb`. Check `rounds/CURRENT`.
   Read the current round’s `aim.md`, `LANES.md` and the tail of `JOBS.md`.
   Check each active worktree’s status, `NOTES.md`, pending requests, launcher
   exit and referee log.
3. Run `swarm/sw status` and `swarm/ORCH/watch_round.sh status`. Start the service
   if inactive. Process pending events before acknowledging them. During monitoring
   block on watcher events. Check worktree requests too. See [HOWTO](HOWTO.md#watcher).
4. Run `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'`. Reconcile jobs
   with the register, including preemptions. Only the user can renew Duo.

## Decisions of the user

- Continue the pressure formalization autonomously. Use Astra xhigh for every
  role. Up to six concurrent agents including referees. Reserve cores 16–19 for
  ORCH and check lane slots on 0–15. Automatically referee research and tooling.
  ORCH writes Lean briefs. Follow the [pressure checks](../../lean-pressure/README.md#proof-checks)
  to decide when a proof needs a referee.
- Freeze faithful statements and reviewed definitions after checks without asking.
  Reopening a frozen careful statement requires the user's approval. Preserve
  `lean/` for (N). Keep the pressure package and its caches independent.
  The pressure target is smooth. Leave the C⁶ route aside.
- Proof writers may take a shorter route to the same target. Look for a common
  argument before expanding cases. Separate large certificates from the lemmas
  that apply them. Keep bulky generated checks in `QS/Data/` with generators,
  hashes and links from [the calculation index](../../lean-pressure/CALCULATIONS.md).
- Make proofs easy for a fresh agent to trace. No line-count target.
- Prefer the simplest check that passes on an academic cluster. Try a direct
  check there before splitting. A few hundred GB is acceptable. Local caps are
  for scheduling. Optimize only for a real obstacle and raise costly tradeoffs
  with the user. During outages defer large checks and use slots for other work.
- Trust incremental builds. No local clean build. Run one cached
  `swarm/sw lean-pressure ORCH check.sh` per combined revision before merging.
  Reserve the full six-kernel `--paranoid` comparison for the final cluster run
  covering all 44 proofs and 44 witnesses, including the frozen public theorem.
- Preserve numbered open questions. Keep status notes concise. No PDF commits.
  Never push `pre-squash-swarm` or M197's private history. Do not issue new
  certificates via M152 or M155's Python checkers. Edit shared scripts atomically.

## [R24](../../rounds/R24/aim.md) on branch `swarm`

[LANES](../../rounds/R24/LANES.md) lists assignments, remaining time, proposals and
next IDs. [JOBS](../../rounds/R24/JOBS.md) records submission IDs and results. Use the
[proof plan](../../rounds/R24/formalization/README.md), [dependencies](../../lean-pressure/DEPENDENCIES.md)
and [register](../../lean-pressure/STATEMENTS.md) for proof scope. Earlier rounds are frozen.

### Integration and handoffs

- Check the X256 batch at `81d5825` with X227, X243 and X242 before merge.
  The six X256 targets passed in 33280268. Track the four new finite
  obligations in [X242](../../rounds/R24/LANES.md#lean-proof-organization).
- Last merged audit at `82cd0f9` closed 29 proofs and 33 witnesses. The 11
  remaining witnesses are 20–30. For controls see X178–X181 reviews.
- X221 uses X220’s eight lift modules from `7f75351` at `fc88b08`. X242
  has X243’s direct expansion from `4e5c76f` at `e992da2`. Keep identical
  copies in sync until integration. X229 uses all 27 X220 lift modules
  from `773271e` at `52f3205`. X220 has X257’s C42 data and proof through
  `045294c` at `46a258a` and `ebe3bf5`. Merge each file and draft row once.
- X224 at `6226c2e` awaits integration. The register matches main. Use
  its [handoff](../X224/result.md#what-remains-on-20) for X223’s remaining steps.
- For 13 track X226’s remaining norm estimates. Use X227’s data move notes.
  For 25 use X211’s division of work and X241’s `certificates.md` with its
  referee’s qualification for A and shortcut for C. X257 owns the shared rows.
  For 28 use X214’s `slow.md` and first review.
- X238/link uses X238/jets attempt 1. The older X238 worktree lacks
  X251's proved `cut_span`. Check the full closure of 27 on the combined revision.
- Combine X257/c42, q4 and five caches for the applications at `9e8082f`.
  X257/weights at `41c4515` is separate. X220 and X219 need X257/c42. X219 has X218 and X257 at `7c82298`.
  X245 has X257’s inputs through `027ae49` except the weight modules at
  `01b51e1`. Supply the q4 and five caches to both worktrees.
  Keep the three X219 proofs staged at `177652e` and their cache (`X219stage`).
- For X240 collect Slurm **batch step** CPU records for all trials.
  X254 takes 23 after the relevant comparisons. Follow its
  [brief](../X254/BRIEF.md). Never regenerate X209 endpoints in place before
  repairing the generator. It can replace two proofs with admissions.
  Defer X250's projection shortcut unless blocked. Then migrate 13 together
  across X204, X226 and X227, followed by 14. Defer X236 until full profiling.

### Recovery

- Use [HOWTO](HOWTO.md#pressure-formalization) for launches and caches.
  Resume paused threads with the time in LANES. Preserve provisional reports
  under the next numbered name. Keep the main append-only JOBS register when
  combining branches after checking all requests are recorded.
- Preserve the base cache `out/ORCH/checkX190/run-33126660-0/project/lean-pressure`
  and successful attempts needed for pending merges. Check file counts in
  `~/orcd/.quota`. Use [cluster rules](../../rules/CLUSTER.md) for cleanup.
  Local `swarm/.state/<ID>.artifacts` holds verified builds. X256 and X256lift
  cover 13. X257c42 and X224end hold the latest tests of 21 and 20.
  Check source hashes and let Lake verify freshness. Reclaim redundant
  private builds promptly. The quota report may lag by half an hour.
- For the final sandbox see [the replay driver](cluster/pressure_replay.sh).
  Keep `~/lean/mathlib_base` and `~/lean/final_pressure_436` available.
- The [vacuum comparator diagnosis](../../rounds/R24/N_comparator.md) is separate.
  Standard Lean passed. Independent replay ran out of memory. Preserve
  `out/ORCH/final/export-32790516/` and `~/lean/final_dc8f180/`. No retry requested.

### Before closing R24

- Use X169 and X170 reviews for graph qualifications. Keep the general pair
  questions open. Use M187's corrected interior proof. Review M187's product
  extension and the M188 and M189 referee extensions before relying on them.
- Use [X186's review](../X186/REVIEW.md) for the smooth isodynamic extension.
  Update `cb833b77`, `347df7d1`, `9bf982ee` and `8ecf4f4c` within its scope.
  Keep this extension separate from the frozen theorem. Qualify the real
  zero-norm subcase of `c85d154f` per [X180](../X180/REVIEW.md).
- For publication distinguish (N), the resonant axis and shell or accumulation
  results. See X140's review. Before reusing X161's pole test, check the
  duplicate symbols in [X165's review](../X165/REVIEW_1.md).
