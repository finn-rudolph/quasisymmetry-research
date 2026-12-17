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
  the cluster first. During outages defer large builds. Take simple speedups.
- **Cluster memory guidance, clarified 17 Dec.** Roughly 256 GB prompts
  a quick assessment. The user expressly accepts X271 at 364 GB. Keep
  moving with the simplest verified proof at this scale. Take easy
  simplifications or natural splits, especially if they also save time.
  Do not complicate a proof, block applications or launch tuning efforts
  just to get below a number. For substantially larger peaks with no easy
  fix, ask the user with measurements and alternatives. Distinguish requests
  from observed peaks and simultaneous jobs from individual checks.
  Include this guidance in handoffs. The local 10 GB ceiling remains firm.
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

### Memory reviews pending

- Compare the pending calculations of X291, X257, X245, X308 and X273
  with the earlier checks below. Favor the simplest passing versions.
  Compare time and memory. No more tuning for X271, X272 or X309.

### Integration and handoffs

- Last merged audit at `1210782` (merge `f2f4386`) verified 32 proofs
  including 21 and 34 witnesses. The public theorem still has 25 named
  open dependencies. All 136 frozen hashes and the audit of 146,645
  declarations passed. The X257 C42 calculation through `045294c` is
  already integrated here. Keep only one copy.
- Witnesses 21, 22, 24, 25 and 27–30 passed their targeted checks.
  X296 at `bef42a7` stages X289, X290, X292–X298 and X300–X307,
  including all matching caches, data rows and calculation index entries.
  X300’s contraction proof was accepted at `9dc93fa` and X301 used the
  corrected denominator at `8219824`. No combined audit or merge yet.
  Add X299 and X291 after their checks and reviews. Check that the
  three sets of applications in ClockCurveExclusionLocal survive the merge.
- Witnesses 20 and 26 are conditional on six rows. X299/rows hit its
  four-hour limit without Lean errors. Await X299/witnesses 33436240 at
  `a5e4a00` (X254stage3). This combines X299’s two proofs at `c6f7f64`
  with X296, X254 and X262. It updates the two imports, keeps the single
  registered profile table and checks all 14 roots. Use that pin for
  targeted checks after success. No local build on stale imports.
  Review the polynomial method and add X299’s calculation index entry.
  Retain X299’s geometry at `17c4cc3` and formulas at `440e801`.
- Use one workstation build at a time for small targeted checks. Use
  `LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure ID lake build ...`.
  Use this only for targeted Lake commands, since check.sh takes the lock
  itself. Check all worktrees share that lock before resuming.
  Keep large builds on the cluster.

#### Statements 13 and 20

- X307 at `78a5d06` proved all four exceptional cases and both
  large tilt applications. All 19 axiom checks passed. It includes the
  seven branches joined at `c6d28e1`, X292’s signed rigidity accepted at
  `3d14f22` and X304–X306’s four inputs accepted at `1edfdf9`. See X307’s
  [handoff](../X307/result.md#inherited-obligations-and-handoff) for
  adjacent obligations. Preserve the existing TiltCurve.quadratic when
  adding X271. Retain the X292/tilt 33402889 cache.
- [X271’s referee](../X271/REVIEW.md) at `783d0ee` accepted both signed
  products of 20, the common test for 13 and 20 and the reuse in X309.
  The user approves the direct proof at `fb229e0` even with the 364 GB
  peak in 33419023. The optional split 33423796 failed in 240 GiB
  after more time than the successful combined proof. Keep the latter.
  Include AlgStarDirect, AlgStarAxes, X275’s mixed test and generators
  in the calculation index. Preserve X276 and both signed imports.
  X272 received all twelve common modules from `4639910` at `f745a98`.
  Both draft rows match and Lake found AlgStarTests fresh.
- [X272’s referee](../X272/REVIEW.md) at `0320f2c` accepted the center
  of 13 and X286’s two secondary cases in 20. Use X272’s center files,
  including RightDirect at `4cf858b` (33426199, 198 s versus 1851 s on
  the same grouped inputs). Retain X286’s six AlgSecondary files and
  consumer at `ecbb009`. Its 33360212 cache predates X262. Rebuild any
  stale modules on the cluster. Keep 33392407 and both signed products.
- Trial X254stage2 at `3381ca0` applies X254 and X262 to the X296 batch.
  X272stage at `3906c0c` adds the accepted signed proofs, X309, X280
  and X281 reports and index. No missing imports. Only statement 25
  and witnesses 20 and 26 still contain admissions on that trial.
  No combined build yet. Repeat after X299, including the moved import
  of QuarticRigidityHalfRaw in CubicExampleSubstitution. Use the same
  X272 resolution for the three obsolete X286 copies of center files.
  Preserve the distinct resonances in 20. See the referee’s integration
  advice. Use the combined cluster audit with X261 for both 13 and 20.

#### Statement 25

- Use X211’s division of work and X241’s `certificates.md` with its
  referee’s qualification for A and shortcut for C. X289 has X290’s
  ramification modules at `81bd74a`. See X283’s reuse notes.
  X289/disk 33416267 passed at `477267b` with the three shorter
  substitutions. Both ordinary zero applications and the witness passed
  all three axiom checks at `735d0c2`. Use the integration section in
  X289’s report and keep 33416267, 33402585 and 33285112.
  X290 cleared an inverse square before substitution
  in both lift identities. All twenty checks and the two unconditional applications
  at `2af08d3` passed. Integrate X290 at `1b28943` with X289 and X291.
  All three change distinct proofs in ClockCurveExclusionLocal. Keep 33392957.
- X291’s linear, steep and integer checks passed and are installed.
  Its draft homogeneous cubic claim was false modulo 29. X291 corrected
  it to 31 and Lean accepted that test. Preserve the correction to the
  report. Plan passed. X291/divergent 33403263 at `0f788ea` hit the
  default heartbeat limit on the combined check at line 11. X291/fourRows
  33408938 was cancelled at 256 GiB during paging. Await X291/balanced
  33423701 at `1b6575d` after preemption. Preserve result_5.md. Keep 33403263. X291's application prerequisites passed
  at `246fd2a`. Run the two final applications on the local warm cache.
  Review the new four-row elimination.
- X273 proved Steps.advance symbolically at the default budget.
  X273/symbolic 33403879 at `abcd6dc` passed eight targets and all 29
  axiom checks including the four callers. Identity took 7672 s with a
  401794724 KiB process peak. Retain the simpler proof unless the new
  version has a worthwhile advantage. Compare with X273/parameter
  33424951 at `d94bb28` with X262. This stages `d513403` and its fourth
  draft row from X273/REGISTER.md. Preserve result_7.md.
  The triangular recurrence uses the solved increments
  at `e9cbdc6` after two 768 GiB failures. Keep 33358756 and the 33358497
  archive. X273 has all ten X274 modules. X274’s
  shared determinant tests and two conditional applications passed at
  `afd6075` using X273’s seven polynomials per profile. The [joint
  review](../X274/REVIEW.md) at `cb75ed9` accepted both exclusions at
  `abcd6dc`. The optional split is sound on inspection only. Compare the
  sum of Tail and Identity times. Use X273symbolic for the eight modules
  on the original X273 pin. Include X274’s folder from `cb75ed9` and all
  ten determinant modules in the integrated proof.
- X257/fiveSteps 33394723 at `36ff150` checks four shared corrections of
  the pre-solve shape once, then both original terminal coefficients.
  Direct 33352105 exhausted 1 TiB. Shape registered at `11ab002`.
  X257 matched 117,857 terms and assessed the peak at `9a2a980` without a provisional
  report. FiveShape passed all four checks. Await FiveCompare. The
  alternative at `a7571e1` uses the final X262 inputs. Keep X257/c42 33285112 for reuse.
- Return the matching modules to X245 and X270. Keep X257’s documented
  WeightFour and Five at `e8579f3` verified by 33313184. X270 already
  has both, plus the 33346558 comparisons. X266’s `inputs.md` supplies
  X270. X245 has X257’s earlier rows through `35d6fde` and its own matched
  Q5 check at `4035d0c`. Compare `06665a1` with X262. Keep 33343084 as fallback. X257/fiveKeys 33424527 and X245/pretrim
  33424579 test the new versions at `36d025c` with X262.
  Preserve result_4.md for X245. X245’s Taylor simplification requires specialized p and Y. Refer X245
  and X257 together after both applications pass.

#### Integration of large calculations and witnesses

- The X254stage branch at `0607579` is a trial combination of X254
  and X262 on the X307 inputs. Do not merge it directly. X262/impact
  33417896 rebuilt AlgStarField and AlgStarJet in 109 seconds and
  Lake confirmed the signed check requires recompilation with X262.
  Include the regrouping when scheduling the costly calculations
  individually before the combined cluster audit. Keep 33300010 and
  the new 33417896 cache. X292/grouped 33419056 was stopped to make
  room for X309/reads 33424912 at `2a6e901`. X309 passed the same
  theorem and cut the module from 7976 to 38 seconds. The artifact is
  installed. At integration take only AlgIsotropicCheck.lean and the
  X309 lane folder from `1670f69`. All seven axiom checks passed, one
  application tested in isolation. Keep 33424912. The earlier 33402889
  remains archived. X308/balanced 33424971 tests `3991304` on the same
  X262 inputs at `4fccae1`. Reuse the successes on the
  combined revision. Apply the same dependency check to remaining jobs. Use the source and
  toolchain checks in [pressure_cache.py](cluster/pressure_cache.py).
  X262 at `3af5bb3` replaces 33 draft rows with 25. Include the
  [quartic input index entry](../X262/result.md#grouping-and-reuse).
- X254 at `97d5d8b` and its X254pair branch at `6a1dd4d` passed the
  production and witness checks. The branch now includes `89d96ea`
  which runs the first two builds for 23 sequentially per X308. Use
  separate invocations with one Lean thread when rebuilding those targets. Use X254pair’s QuarticExampleLower.lean
  with the pre-P5 premise and X254’s calculation index section. Retain
  the cache archive. [X240](../X240/REVIEW.md) supports both endpoints
  and direct transfer. Defer X250’s shortcut unless blocked.
- X261/targets 33362312 at `3187573` combines X261’s 93 rows with
  X263’s 15 rows verified through 15. It also checks X263’s witness 16.
  Only TransverseInvPole and TransverseInvRawNormal failed on heartbeat
  limits. X261/pole 33394430 passed at `0e78989`, registered `7ee87dc`.
  Await X261/normal 33398643 at `fbed7e3`. All six revised hashes are
  registered at `fc8f27f`. Rerun the eight inputs together on that pin
  with both caches. Include all 12 roots, the driver and five inherited
  obligations per X261 NOTES. Keep 33362312, 33321193 and all 290 originals
  until the checks pass.
- Group witnesses by shared example as in LANES. X264 proves witness 23
  with projections to 22, 26 and 29. Defer X236 until full profiling.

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
  X229/det, X254/pair, X274/shared, X286/extra, X297/rows, X301/rows2,
  X300/rows, X296/rows, X304/prepared, X305/series, X306/endpoint,
  X289/disk, X290/cleared, X292/tilt, X289/direct (33402585),
  X271/direct, X272/right2 (33359854), X309/reads, X271/grouped and X263/quartic
  caches are in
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
