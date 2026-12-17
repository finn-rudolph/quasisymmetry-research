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
- **Shared local cap.** The user set a 10 GB ceiling across the local agents and
  their builds together. Keep the existing stricter `swarm.slice` cap, 9 GiB
  (9.66 GB) with swap disabled, including ORCH Lean audits. Check the effective
  limit after restart. Reduce concurrent local builds if disk contention slows the workstation.
  Send expensive checks to the cluster as before.
- **No workstation memory target for proof design.** The old 4 GB and 64 GB thresholds are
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

- Last merged audit at `c9afdea` closed 31 proofs and 34 witnesses.
  The public proof has 32 named open dependencies. The audit checked 142,527 declarations and all 136 frozen hashes. Witnesses 20–22 and 24–30 remain. For controls see X178–X181 reviews.
- 21 shares C42 with X257. Keep the X257 data and proof through
  `045294c` once. The combined X229 tree already resolves the X220/X221 overlaps.
- See [X224’s handoff](../X224/result.md#what-remains-on-20) for X223’s remaining steps.
- For 13 track X226’s remaining norm estimates. Use X227’s data move notes.
  For 25 use X211’s division of work and X241’s `certificates.md` with its
  referee’s qualification for A and shortcut for C. X257 owns the shared rows.
- For X289 see X283/result.md §Reuse. X264 proves witness 23 with projections to 22, 26 and 29. X267’s report gives additional suggestions for the moving conic in 13. Assemble the 13 cases from X278, X284 and X285 into no_other after the other directions. X292 includes X281’s shared 60 modules, its star quadratic and six X271 modules through `7163269`.
- X229/det 33342476 at `fbab67f` verified all eight checks including 21. Keep the successful cache. X229 at `1210782` includes X285, X288 and X287 and all eight new draft rows. The combined audit should remove seven public dependencies. X292 is testing the isotropic directions, X290 and X291 the ordinary units and poles. X289 has ClockUnitPlaceOrder and ClockUnitPlaceJets from X290 at `81bd74a`. X291/linear 33370357 at `ec40c7a` and X290/faces 33370356 passed, both installed. X291 has the four unit place modules through signed at `ecffdbd`. X291/combo 33392397 at `c5a4959` passed, installed in X291. X291/corrections 33396372 at `e9f2289` verifies the two revised intermediate modules. Preserve 33370357 and 33392397. If State passes check ClockOrdinaryPoleIntegerCheck at `31ab5aa`, otherwise ask X291 for the next pin. Test both targets in ClockCurveExclusionLocal with ComboCheck after X291 finishes, see NOTES.md. X290 cleared an inverse square before substitution in both rejected lift identities. 33392957 passed at `a2e27d4` and the matching module is installed. Await X290/unit 33395462 at `2af08d3` with that cache. Keep cache 33285112 for both. X292/tilt timed out. Await 33392593 at `a05f818` using 33341256.
- X273’s direct test exhausted 256 GiB and then 768 GiB in 33346602. X273 paused at `8df6c52`, now has all verified X274 modules at `45d859d`. X273/shared 33358756 at `47f5d04` built Reuse and Cached (both installed) but ClockProfileIdentity exhausted 768 GiB. X273/stages 33396370 at `a49849e` checks the triangular recurrence from the solved increments at `e9cbdc6` using 33358756 and the 33358497 archive. X273 paused at `7123f22`. Preserve result_4.md. Keep 33331043 for that job. X274/direct at `8fa270f` exhausted 256 GiB then 768 GiB in 33342434. X274 paused at `8cca40f`. Both initial Data rows registered. X273’s QS/Data/ClockProfileShared.lean at `884026f`, 597 terms per profile, registered `11e29d2`. X274 uses Kind.cachedRow on the same inputs to avoid rebuilding them across tests. X274/shared 33358497 at `afd6075` passed all four checks including both conditional applications at 44 GiB. Await X273. Review their certificate method together.
- X263 verified full fourth degree and slice checks, 28 axiom checks. All 15 generated files registered at `4ab98c9`. X274’s Data row is at `8fa270f`.
- X271’s [interface](../X271/INTERFACE.md) at `e89498e` and registered inputs at `fda8a08` supplied to X272 at `86a9c73`. X272 also has AlgStarJet, AlgStarField and AlgStarVariation at `7f435af`. Use the V and N handoff at `36e3fe6` for X280 and X276. X280’s interface is TransverseCenterBand at `a98b4f8`. Use X272’s 19:27 projection handoff at `9242679` for X281. X271’s second row registered at `47c117f`. X271 is paused at `0a216f0`, X272 at `3d0219a`. X280 proved Signed.seventh at `6a4dfc3`. X272 has it at `9f19ad1`. X281 proved both projected quadratics at `1421cfd` with 33345990. X272 has 27 AngularHOne modules and the actual projection at `2d499bb`. Merge X281’s AlgFastBranchStarTests quadratic with X271’s separate hunks, retain X281's report and X272’s matching TransverseCenter modules. X276 finished at `5c66fb3`. Its four modules are in X271 at `be9cb19` and X272 at `55504b4`. X275/mixed 33343829 at `3cda252` verified both products. Both caches are installed, row registered at `ce038ae`. X275 finished at `41ec5ba`. X271 now has X275 at `1db30a1`. Transfer the complete argument to X272 after comparing all signed modules. Review their new obligations.
- X272/orders 33392407 at `2d499bb` passed with the revised TransverseCenterCubic and Odd. Installed Orders in X272. Await X271. X272/right2 33359854 at `9f19ad1` passed with propext only. Installed RightDirect in both X272 and X286. X286 has 61 matching X271 and X272 modules including RightCompare at `dbcad2a`. X286/extra 33360212 at `7181fbe` passed and both modules are installed. X286 paused at `6480b3f`, both applications built conditionally. Await X286/secondary 33396375 at `6480b3f`, using 33359854 and the 33360212 archive. X271/direct2 reached 768 GiB. Await 33392623 at `1db30a1`, using cache 33341256. The 11th-order check is unchanged. X254 finished at `97d5d8b`. See its report for the exact X254pair production and witness combination at `6a1dd4d`. Use its QuarticExampleLower.lean at integration and retain the verified cache archive.
- X257 consolidated the fifth degree rows at `c684289`. Four preliminary checks passed. ClockDiskInputFiveCompare exhausted 1 TiB in 33352105. X257/fiveSteps 33394723 at `36ff150` checks four shared corrections of the pre-solve shape once, then both original terminal coefficients. Inputs unchanged. Shape registered at `11ab002`. X257 matched all 117,857 terms and paused at `a73ca8e` without a provisional report. X245 and X270 are informed.
  The five weight checks at `e8579f3` passed in 33313184. X270 uses those sources at `a2649ae`. X270/bounded 33346558 at `dd02ce8` passed. Both modules installed in X270. Include X270 when returning the comparison modules. X245 has X257’s
  earlier rows and proofs at `35d6fde`. X266 took only the shared
  quartic portion at `c7ff9ab`. Use the later documented X257 version
  for WeightFour and Five. X266/jets 33313899 passed. Merged the three divergent integer tests with X257’s current generator and its documented WeightFour. X266’s inputs.md supplies X270. Keep X257/c42 through the X245 and X257 calculations.
  X245’s matched Q5 comparison passed in 33343084 at `4035d0c`. The three modules are installed and fresh. Keep 33343084 for the combined cluster build. Report the comparison to a fresh reviewer with X245’s two proofs after X257. The Taylor reduction does not apply to the free p,Y case in X257. For bounded integer tests see X266’s `inputs.md` at `5833061`.
- X262 finished at `3af5bb3` after 33300010 passed. The 25 draft rows
  replace 33. At integration add the index entry from [the report](../X262/result.md#grouping-and-reuse).
  Recheck with the downstream calculations on the cluster. X261 has 93 verified Data rows. X261/direct 33301253 timed out in the fourth attempt. The combined X261/targets job 33362312 at `3187573` has 24 hours. It already logged two deterministic heartbeat limits in TransverseInvPole at lines 409 and 694. X261 corrected the generator and pole settings at `0e78989`, registered `7ee87dc`. Await X261/pole 33394430 at `0e78989` with 33321193. Reuse 33362312 after it stops plus the result of the new pole comparison for a joint check. Keep the 290 originals until the new checks pass. Return the two additional Flow.val_R43 and Flow.identity_N axiom checks in X261/cluster/README.md after success. It uses the X263/quartic cache 33321193 and includes X263/circle through 16. The three inverse rows feed the direct target too.
- [X240’s review](../X240/REVIEW.md) supports both endpoint constructions after the direct checks timed out. Use the direct transfer. X254/prod at `af7e725` fixes the application syntax in `faa55ae`. Use X254’s tested patch at `fc17aaa` for X264’s QuarticExampleLower with unchanged assumptions. See X254/joint.md and verify the witness with the production proofs.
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
  private builds promptly. After file quota failures on 17 Dec, the
  X229/det, X254/pair, X274/shared and X286/extra caches are in
  `.lake/cached-build.tar` beside the old build paths with hashes in JOBS.
  Extract only as needed. Allow for the project files plus the build per job. The quota report may lag by half an hour.
  Avoid duplicating old builds. Use small batches. Live counts via `du --inodes` beat the delayed quotas.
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
