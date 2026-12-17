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

- Last merged audit at `1210782` (merge `f2f4386`) verified 32 proofs
  including 21 and 34 witnesses. The public theorem still has 25 named
  open dependencies. All 136 frozen hashes and the audit of 146,645
  declarations passed. The X257 C42 calculation through `045294c` is
  already integrated here. Keep only one copy.
- Witnesses 21, 22, 24, 25 and 27–30 passed their targeted checks.
  The X296 worktree at `17ac020` stages X296 (`83d58ba`), X295, X298,
  X300, X302, X303, X297 and X301. The new data row, calculation
  index and matching artifacts are included. X300's contraction proof
  was reviewed at `9dc93fa`. X301 used it with the corrected denominator
  at `8219824`. No merge into swarm yet.
- Only witnesses 20 and 26 remain. X299 at `c6f7f64` registered the
  profiles in `727a795` and checked both applications conditional on the
  six rows at `40597a5`. Await 33409625. Review the polynomial check.
  Combine with X296, preserve one copy of X299's geometry at `17c4cc3`
  and formulas at `440e801`, and add X299's calculation index entry.
  The four completed example caches are archived as described below.
- After recent disk contention the three active agents were given one
  workstation build at a time for small targeted checks. Use
  `LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure ID lake build ...`.
  Use this only for targeted Lake commands, since check.sh takes the lock
  itself. Check all worktrees share that lock before resuming.
  Keep large builds on the cluster.

#### Statements 13 and 20

- See [X224’s remaining steps](../X224/result.md#what-remains-on-20)
  and X226’s norm estimates. X307 has all seven branches at `c6d28e1` and 175 matching
  compiled modules. X307 assembles `Path.no_other` after closing
  the five inputs of X293. Add X305’s index entry at integration. Include X278, X284, X285 and X295 at `ee7a72f`
  with the verified small moving conic. Keep the main JOBS register.
  X294 at `0f4507a` proved both fixed vertical exclusions given X292 rigidity.
  Its result explains the two applications and the shared tilt premise.
  X293 and X294 received 73 and 76 modules from X292 at `298b5e3`.
  X304 verified both charts. Test 33408596 at `1188c4f` passed after
  zero coefficients were removed. X304 completed at `ea09133`.
  Both applications and all five axiom checks passed.
  X305/series 33411289 passed at `768625e`. X305 at `94cad0c` proved
  the unconditional classification. Use its calculation index entry and
  the one Data/LargeTiltSeries.lean row at `e4fdb47`. X305’s referee
  accepted all four X304–X306 inputs at `1edfdf9`.
  X306 handles the second endpoint using X293’s guard reductions at
  `e4e1ba6`. X306/endpoint 33407398 at `cd78af9` passed.
  The unconditional endpoint classification passed at `769e0a9`.
  Both use the common frame at `9c7b21c` and share the X305
  Rows, Unique and Jet modules from `acffd05`. X293’s review at `318428f` accepts
  the reduction conditional on five inputs. X307 connects them.
- X271/direct2 33392623 at `1db30a1` uses 33341256 after the direct
  eleventh-order test exhausted 768 GiB. X271 at `96383e8` applied X275’s mixed
  products and X276’s four N modules. 33392623 began paging at
  1280 GiB at 08:05. X271/index 33416685 at `0cce738` tests the same
  direct comparison with shared coefficient reads. If this succeeds
  instead, supply AlgStarDirect.lean from that pin and its matching cache.
  Preserve result_2.md and review the new method.
  Return X271’s completed signed tests
  to X272 after comparing all signed modules. Review any new admissions.
- X272 at `2d499bb` already has X276, X280’s signed seventh and X281’s
  projected quadratics. Orders 33392407 and RightDirect 33359854 passed,
  both installed. Await X271. Retain X280’s report at `6a4dfc3` and X281’s
  at `1421cfd`. Preserve both X281’s quadratic and X271’s separate changes
  to AlgFastBranchStarTests.
- X286 at `6480b3f` applies RightDirect and the 33360212 archive. Both
  applications and all 13 axiom queries passed locally with the matching
  caches. X286 completed at `ecbb009`. Its two unproved lemmas are
  imported unchanged from X272 at `9f19ad1`. Integrate with X272.
  X292 includes X281’s 60 shared modules and six X271 modules through `7163269`.
  X292/tilt 33402889 passed at `a05f818` using 33341256. Keep the
  verified build for the joint audit. X292’s two applications and
  all twelve axiom checks passed, accepted at `3d14f22`.

#### Statement 25

- Use X211’s division of work and X241’s `certificates.md` with its
  referee’s qualification for A and shortcut for C. X289 has X290’s
  ramification modules at `81bd74a`. See X283’s reuse notes.
  X289 removed zero coefficients from exact comparisons. All four
  arithmetic modules in 33402585 built and were installed and checked.
  The seven arithmetic axiom tests passed at `82bfbb6`. Signed passed at `b332986` after generalization.
  X289/disk 33416267 at `477267b` passed the zero classification after
  three shorter substitutions at the default budget. All 32 compiled
  modules installed along with the four direct checks. X289 resumed to
  check Witness and the local applications. Keep 33416267, 33402585
  and 33285112.
  X290 cleared an inverse square before substitution
  in both lift identities. All twenty checks and the two unconditional applications
  at `2af08d3` passed. Integrate X290 at `1b28943` with X289 and X291.
  All three change distinct proofs in ClockCurveExclusionLocal. Keep 33392957.
- X291’s linear, steep and integer checks passed and are installed.
  Its draft homogeneous cubic claim was false modulo 29. X291 corrected
  it to 31 and Lean accepted that test. Preserve the correction to the
  report. Plan passed. X291/divergent 33403263 at `0f788ea` hit the
  default heartbeat limit on the combined check at line 11. Await X291/fourRows
  33408938 at `1f4912d`. Preserve result_4.md. Keep 33403263. X291's application prerequisites passed
  at `246fd2a`. Run the two final applications on the local warm cache.
  Review the new four-row elimination.
- X273 proved Steps.advance symbolically at the default budget.
  Await X273/symbolic 33403879 at `abcd6dc`. Preserve result_6.md.
  The triangular recurrence uses the solved increments
  at `e9cbdc6` after two 768 GiB failures. Keep 33358756 and the 33358497
  archive. X273 has all ten X274 modules. X274’s
  shared determinant tests and two conditional applications passed at
  `afd6075` using X273’s seven polynomials per profile. Resume X274 after
  the joint check. Review the certificate method together.
- X257/fiveSteps 33394723 at `36ff150` checks four shared corrections of
  the pre-solve shape once, then both original terminal coefficients.
  Direct 33352105 exhausted 1 TiB. Shape registered at `11ab002`.
  X257 matched 117,857 terms and paused at `a73ca8e` without a provisional
  report. Keep X257/c42 33285112 for reuse.
- Return the matching modules to X245 and X270. Keep X257’s documented
  WeightFour and Five at `e8579f3` verified by 33313184. X270 already
  has both, plus the 33346558 comparisons. X266’s `inputs.md` supplies
  X270. X245 has X257’s earlier rows through `35d6fde` and its own matched
  Q5 check at `4035d0c`. Keep 33343084 for the combined cluster build.
  X245’s Taylor simplification requires specialized p and Y. Refer X245
  and X257 together after both applications pass.

#### Integration of large calculations and witnesses

- Combine the changes for 13, 14 and 23 with X262 in a cached cluster
  audit. X262 at `3af5bb3` replaces 33 draft rows with 25. Include the
  [quartic input index entry](../X262/result.md#grouping-and-reuse).
- X254 at `97d5d8b` and its X254pair branch at `6a1dd4d` passed the
  production and witness checks. Use X254pair’s QuarticExampleLower.lean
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
  X300/rows and X296/rows caches are in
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
