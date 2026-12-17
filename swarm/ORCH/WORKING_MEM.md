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

- Continue launching and monitoring pressure lanes until the formalization
  is complete. Launch only work needed to finish it. Once the combined
  audit verifies all 44 proofs and 44 witnesses with no holes, stop launching
  lanes and submit the full final comparator on the cluster. Report its result.
- Use Astra xhigh for every
  role. Up to six concurrent agents including referees. Reserve cores 16–19 for
  ORCH and check lane slots on 0–15. Automatically referee research and tooling.
  ORCH writes Lean briefs. Follow the [pressure checks](../../lean-pressure/README.md#proof-checks)
  to decide when a proof needs a referee.
- Freeze faithful statements and reviewed definitions after checks without asking.
  Reopening a frozen careful statement requires the user's approval. Preserve
  `lean/` for (N). Keep the pressure package and its caches independent.
  The pressure target is smooth. Leave the C⁶ route aside.
- **Every pressure proof and handoff, including inherited work.** Before
  generating, moving or merging a large calculation, ask whether the files
  are needed at all. Prefer a shorter mathematical proof or compute directly
  from the inputs in Lean. Remove unnecessary intermediate tables and splits.
  Check whole families, including existing files on main and older branches.
  Record why any large generated family must remain. Check this in every brief.
- **No workstation memory target.** The old 4 GB and 64 GB thresholds are
  obsolete. Local caps only schedule jobs. Try the simplest direct check on
  the cluster first. A few hundred GB is fine. Split a calculation only for a
  demonstrated obstacle. During outages defer large builds. Take simple speedups.
  Larger optimization needs a measured benefit that justifies complexity.
- **No project file size limit.** The user removed the 2 MB rule on 16 Dec.
  Group by mathematical identity. Consolidate past size-only partitions in
  the pressure proof, including pending branches and generators. The user
  explicitly excludes (N) from this audit and cleanup.
- Put all remaining bulky generated algebra and checks in `QS/Data/` with
  generators in `gen/`, commands and hashes in the register and links in
  [the calculation index](../../lean-pressure/CALCULATIONS.md). Keep short
  applications in `QS/Proofs/`. This overrides old brief prefixes. Aim for
  proofs a fresh agent can trace. No line-count target.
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

- Last merged audit at `f8b9706` closed 31 proofs and 34 witnesses.
  The public proof has 37 named open dependencies after 28. The audit checked 140,307 declarations and all 136 frozen hashes. Witnesses 20–22 and 24–30 remain. For controls see X178–X181 reviews.
- 21 shares C42 with X257. Keep the X257 data and proof through
  `045294c` once. The combined X229 tree already resolves the X220/X221 overlaps.
- See [X224’s handoff](../X224/result.md#what-remains-on-20) for X223’s remaining steps.
- For 13 track X226’s remaining norm estimates. Use X227’s data move notes.
  For 25 use X211’s division of work and X241’s `certificates.md` with its
  referee’s qualification for A and shortcut for C. X257 owns the shared rows.
- X283 proved both exceptional cases for 25, prepared joint branch at `b220ce4`. X284 proved the two isolated direction tests. X282 is with both on joint branch `c9afdea`. Audit against `f8b9706` then merge all three. For X289 see X283/result.md §Reuse. X264 proves witness 23 with projections to 22, 26 and 29. X267’s report gives additional suggestions for the moving conic in 13. X278 at `759aa5d` proves both moving vertical tests. X285 at `02edb95` proved both pure beta exclusions. Assemble the 13 cases from X278, X284 and X285 into no_other after the other directions.
- X229 includes X220 at `5c68d40`, using X220’s more general fitAt with its original specialization. X229/joint 33315515 built half and line. detMain and detExc timed out at six million heartbeats. X229/det 33342476 at `fbab67f` reuses that cache for the same roots with a higher limit.
- X273/direct 33331043 at `1ab9c7a` failed to reduce both comparisons at shear.plug. Retry 33341965 at `ab47aa8` reached 256 GiB. Await 33346602 at 768 GiB with the same higher recursion limit and the 33331043 cache. X273 paused at `8df6c52`. Await X273/shared 33358756 at `47f5d04` on cache 33331043 and X273/retry 33346602. X274/direct at `8fa270f` exhausted 256 GiB then 768 GiB in 33342434. X274 paused at `8cca40f`. Keep 33342434 for its prerequisites. Both initial Data rows registered. X273’s QS/Data/ClockProfileShared.lean at `884026f`, 597 terms per profile, registered `11e29d2`. X274 uses Kind.cachedRow on the same inputs to avoid rebuilding them across tests. X274/shared 33358497 at `afd6075` uses cache 33342434, new digest and the same X273 modules. Test both direct grids and conditional applications. Share the verified X273 and X274 modules, check the two applications and review their certificate method together.
- X263 verified full fourth degree and slice checks, 28 axiom checks. All 15 generated files registered at `4ab98c9`. X274’s Data row is at `8fa270f`.
- X271’s [interface](../X271/INTERFACE.md) at `e89498e` and registered inputs at `fda8a08` supplied to X272 at `86a9c73`. X272 also has AlgStarJet, AlgStarField and AlgStarVariation at `7f435af`. Use the V and N handoff at `36e3fe6` for X280 and X276. X280’s interface is TransverseCenterBand at `a98b4f8`. Use X272’s 19:27 projection handoff at `9242679` for X281. X271’s second row registered at `47c117f`. X271 is paused at `0a216f0`, X272 at `3d0219a`. X280 proved Signed.seventh at `6a4dfc3`. X272 has it at `9f19ad1`. X281 proved both projected quadratics at `1421cfd` with 33345990. X272 has 27 AngularHOne modules and the actual projection at `2d499bb`. Merge X281’s AlgFastBranchStarTests quadratic with X271’s separate hunks, retain X281's report and X272’s matching TransverseCenter modules. X276 finished at `5c66fb3`. Its four modules are in X271 at `be9cb19` and X272 at `55504b4`. X275/mixed 33343829 at `3cda252` verified both products. Both caches are installed, row registered at `ce038ae`. X275 finished at `41ec5ba`. X271 now has X275 at `1db30a1`. Transfer the complete argument to X272 after comparing all signed modules. Review their new obligations.
- X272/eighth timed out at one hour. Retry 33348417 tests the eighth coefficient at `4644005`, X272/right2 33359854 the six-slot comparison after 33353090 reached 128 GiB at `9f19ad1` with the cache of 33341383 which timed out in its prerequisites. X286 has 61 matching X271 and X272 modules including RightCompare at `dbcad2a`. X286/extra 33360212 at `7181fbe` uses 33353090 as cache. X286 also needs X272 RightDirect on success. X271/direct reached 256 GiB. Await X271/direct2 33353747 at `1db30a1`, using cache 33341256. The 11th-order check is unchanged. X254/prod 33337154 passed at `af7e725`, 17 clean axiom queries and the exact inherited dependencies. X254pair at `6a1dd4d` adds X264 and X254’s pre-P5 adaptation. Keep 33337154 for X254/pair 33352580 and the integrated build.
- X257 consolidated the fifth degree rows at `c684289`. Four preliminary checks passed in 33314448. The fifth comparison reached the five-hour limit. Await 33352105 at the same pin with 16 hours and 1 TiB.
  The five weight checks at `e8579f3` passed in 33313184. X270 uses those sources at `a2649ae`. X282/direct 33350317 at `b5cfcce` rejected the conjunction of both leading matches in 25. User notified. X282 found two incomplete reductions. Paused at `4fa415c`. Guards unchanged. X282/corrected 33357121 at `d894257` passed, three Lean modules installed and verified. X282 proved both applications at `bc6674f`. Referee accepted both and all guards at `eee71f1`. X270/bounded 33346558 at `dd02ce8` passed. Both modules installed in X270. Include X270 when returning the comparison modules. X245 has X257’s
  earlier rows and proofs at `35d6fde`. X266 took only the shared
  quartic portion at `c7ff9ab`. Use the later documented X257 version
  for WeightFour and Five. X266/jets 33313899 passed. Merged the three divergent integer tests with X257’s current generator and its documented WeightFour. X266’s inputs.md supplies X270. Keep X257/c42 through the X245 and X257 calculations.
  X245/Q5 at `94d8a1a` exhausted 800 GiB after 3 h 16 in 33313838. X245/trim 33343084 at `4035d0c` checks the same three Q5 projections via a matched Taylor specialization. The one revised draft row matches. It does not apply to the free p,Y case in X257. Prior four and five groups passed. Keep 33313838 until 33343084 and 33346558 pass. For bounded integer tests see X266’s `inputs.md` at `5833061`.
- X262 finished at `3af5bb3` after 33300010 passed. The 25 draft rows
  replace 33. At integration add the index entry from [the report](../X262/result.md#grouping-and-reuse).
  Recheck with the downstream calculations on the cluster. X261 has 93 verified Data rows. X261/direct 33301253 timed out in the fourth attempt. The combined X261/targets job 33362312 at `3187573` now has 24 hours. Return the two additional Flow.val_R43 and Flow.identity_N axiom checks in X261/cluster/README.md after success. It uses the X263/quartic cache 33321193 and includes X263/circle through 16. The three inverse rows feed the direct target too.
- [X240’s review](../X240/REVIEW.md) supports both endpoint constructions after the direct checks timed out. Use the direct transfer. X254/prod at `af7e725` fixes the application syntax in `faa55ae`. Keep 33144386 through successful production checks. Use X254’s tested patch at `fc17aaa` for X264’s QuarticExampleLower with unchanged assumptions. See X254/joint.md and verify the witness with the production proofs.
  X254’s half-speed direct trial exceeded 320 GiB. Keep the checked fallback.
  Defer X250's projection shortcut unless blocked. See the [pressure inventory](../../rounds/R24/LANES.md#lean-proof-organization)
  for X254, X257, X262 and the subsequent work on 13 and 14. Defer X236 until full profiling.

### Recovery

- As of 16 Dec 21:02 the additional GitLab push URL rejected SSH authentication. GitHub is current and the cluster pulls from it. The user was notified. Keep Git settings intact and use the working primary destination. Confirm the branch tip.

- Use [HOWTO](HOWTO.md#pressure-formalization) for launches and caches.
  Resume paused threads with the time in LANES. Preserve provisional reports
  under the next numbered name. Keep the main append-only JOBS register when
  combining branches after checking all requests are recorded.
- Preserve the base cache `out/ORCH/checkX190/run-33126660-0/project/lean-pressure`
  and successful attempts needed for pending merges. Check file counts in
  `~/orcd/.quota`. Use [cluster rules](../../rules/CLUSTER.md) for cleanup.
  Local `swarm/.state/<ID>.artifacts` holds verified builds including
  X257c42, X257q4 and X257weights for the input checks and X224end for 20.
  Check source hashes and let Lake verify freshness. Reclaim redundant
  private builds promptly. The quota report may lag by half an hour.
  Use small batches. Live counts via `du --inodes` beat the delayed quotas.
  Pool refused file creation at 120k entries. Only use it for the two
  submitted jobs X262/inputs and X238/joint. Their `project` links to
  `pool/out/<id>/<tag>/run-<job>-<attempt>/project`. Logs stay on scratch.
- For the final sandbox see [the replay driver](cluster/pressure_replay.sh).
  Keep `~/lean/mathlib_base` and `~/lean/final_pressure_436` available.
- The [vacuum comparator diagnosis](../../rounds/R24/N_comparator.md) is separate.
  Standard Lean passed. Independent replay ran out of memory. Preserve
  `out/ORCH/final/export-32790516/` and `~/lean/final_dc8f180/`. No retry requested.

### Before closing R24

- Redirect the old scratch paths in `84837dc3` and `7be14893` to the
  [pool archive](HOWTO.md#archived-certificates). Filenames and file hashes are unchanged.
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
