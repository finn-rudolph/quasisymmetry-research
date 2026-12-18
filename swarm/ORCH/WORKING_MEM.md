# Orchestrator working memory

Keep only decisions, unfinished work and pointers needed to resume. Remove resolved
items. Record lane history and job accounting in the round registers.

## First action after every context compaction or fresh start

Complete these steps before making decisions. Carry the restart instructions
and current user decisions into every handoff.

1. Reread [ORCH](../../rules/ORCH.md), [COMMON](../../rules/COMMON.md),
   [CLUSTER](../../rules/CLUSTER.md), applicable role rules and user decisions below.
   Read **all of [lean/README.md](../../lean/README.md)**, including memory and data.
   For pressure work also read `rules/lean/*.md` and the full
   [pressure guide](../../lean-pressure/README.md). Avoid truncated reads.
2. Run `git log --oneline -30` and `git status -sb`. Check `rounds/CURRENT`.
   Read the latest round’s `aim.md`, `LANES.md` and the tail of `JOBS.md`.
   Between rounds use the live registers below for current work.
   Check each active worktree’s status, `NOTES.md`, pending requests, launcher
   exit and referee log.
3. Run `swarm/sw status --tsv rounds/pressure-verification/LANES.md` and
   `swarm/ORCH/watch_round.sh status`. Start the service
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
- When a cluster check takes more than 15 minutes, ask its author whether
  there is a simple way to speed it up. Separate the cost of the calculation
  from its imports and queue time. Keep the existing proof available and
  measure a promising small change on the same target. Skip elaborate work.
- **Cluster memory guidance, clarified 17 Dec.** Roughly 256 GB prompts
  a quick assessment. The user expressly accepts X271 at 364 GB and
  X257 at 706120692 KiB (673 GiB) if the simple alternative is unhelpful. Keep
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

## Pressure verification between rounds on branch `swarm`

- The user closed [R24](../../rounds/R24/RESULTS.md) and expressly left
  R25 unopened. Keep `rounds/CURRENT` at R24 for the watcher. **Freeze
  R24, including LANES, JOBS and logs.** Use the [live lanes](../../rounds/pressure-verification/LANES.md)
  and [job log](../../rounds/pressure-verification/JOBS.md). Collect new
  results with `cluster_out.py --jobs-md rounds/pressure-verification/JOBS.md`
  and an explicit `--dest rounds/pressure-verification/cluster_out/<ID>_<tag>`
  with `--append` for the final OUT. Use both registers for the history.
  The watcher still tracks Slurm and exits. Check active worktree requests
  directly and copy them only to the live log. Next unused ID X311.
- Keep the user's local deletion of `AGENTS.md` untouched. Its former
  instructions no longer apply. Do not stage it. Follow the user’s
  instructions above on every restart.
- For research proposals use [R24's list](../../rounds/R24/LANES.md#next-lanes).
  No new research during verification. Ask for the next aim only when
  the user wants a new round. For pressure sources see the [plan](../../rounds/R24/formalization/README.md),
  [dependencies](../../lean-pressure/DEPENDENCIES.md) and [register](../../lean-pressure/STATEMENTS.md).
  The smooth isodynamic extension in [X186](../X186/REVIEW.md) is outside the frozen
  theorem. For publication distinguish (N), the resonant axis and the shell
  or accumulation results in X140. Check the duplicate symbols in
  [X165’s review](../X165/REVIEW_1.md) before reusing X161’s pole test.

### Finishing the proof

- The last merged audit `1210782` (merge `f2f4386`) verified 32 proofs
  and 34 witnesses. The public theorem still had 25 named open dependencies.
  All 136 frozen hashes and the audit of 146,645 declarations passed.
  All 44 witnesses now have targeted checks. Wait for the combined audit.
- Use **X310stage at `9de681f`**. This includes all completed pressure
  work except X261 and X263. It adds the two proof deletions for 25 and
  27 over X245stage2 at `964f873`. See [timings](../../rounds/R24/formalization/check_times.md).
  No further optimization planned. Full private trial `5d9d712` combines
  that stage with X261 at `fc8f27f` and omits the 290 originals. Join
  X261's final report and removals first, then current administration.
  Verify that the combined revision preserves the closed R24 files and
  the graph. Use only the selected applications and calculation index.
  Never merge an unchecked proof stage into swarm.
- X261 is paused with 237 minutes left. It includes X263. Pole passed
  33394430 at `0e78989`. Normal passed 33398643 attempt 3 at `fbed7e3`
  in 18 h 59 min. Retain both caches and 33362312 until X261/combined
  33577967 passes on `fc8f27f`. Preserve its preempted attempt 2 with
  three completed modules. Verify eight inputs, 12 axiom queries, the six path
  lemmas, interface tests and exactly five inherited dependencies at this private revision.
  Resume X261 with result_3.md to retire 290 outdated files. Use all
  93 X261 and 15 X263 Data rows, dropping the one prior M232 row.
  The final joint audit must close all five inherited dependencies.
- For the combined cluster audit use `pressure_merged.sh` argument 3
  `final`. Require the ordinary success, no admissions anywhere, and the
  success line after all 88 explicit Lean applications at the frozen types.
  Include lean/check.py and lean/check.sh in the archive with lean-pressure.
  Use the base and overlays below, verify digests and let Lake check freshness.
  Check the FullFifth and HalfLast modules separately with one thread as
  X308 advises. Run one joint incremental check before merging. No clean
  workstation build. Use `LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure ID lake build ...`
  only for small targeted checks. Never wrap check.sh in that lock.
- After the joint audit, merge the checked sources unchanged, stop launching
  lanes and submit the full cluster comparator on that exact pin. Pass all
  88 statement filenames without extensions, including PressureRigidity and
  all 44 witnesses. Reserve 48 h and 1536 GiB. This is a request only.
  Check six accepted kernels and the final pass. An interrupted or timed-out
  replay is inconclusive.

### Preserve for the joint audit

Use private copies from `out/<ID>/<tag>/run-<job>-<attempt>/project/lean-pressure`.
The [R24 register](../../rounds/R24/JOBS.md) has the archive hashes.

| Source | Job and attempt | Reuse |
|---|---|---|
| X270/clock | 33517375-2 | Base including direct X257 and X245 fifth-order calculations and original X291 recurrence |
| X261/combined | 33577967, successful attempt pending | Transverse and rank inputs including X263 |
| X310/section | 33547450-0 | HorizonSection, IndependentClockDimension and section checks |
| X310/clock | 33547453-0 | ClockUnitPlace only. Drop the series shortcut |
| X308/balanced | 33424971-1 | Place and ParticularPlace |
| X254/endpoints | 33459110-0 | QuarticRigidity |
| X299/application | 33527830-0 | Cubic and quartic examples and witness applications |
| X271/grouped | 33419023-0 archived | Alg |
| X272/reads | 33426199-0 archived | TransverseCenter |
| X309/reads | 33424912-0 archived | AlgIsotropicCheck |

### Recovery

- As of 16 Dec 21:02 the additional GitLab push URL rejected SSH authentication. GitHub is current and the cluster pulls from it. The user was notified. Keep Git settings intact and use the working primary destination. Confirm the branch tip.

- Use [HOWTO](HOWTO.md#pressure-formalization) for launches and caches.
  Resume paused threads with the time in LANES. Preserve provisional reports
  under the next numbered name. When combining branches, preserve closed registers and check that all
  new requests are recorded in the live job log.
- Preserve the base cache `out/ORCH/checkX190/run-33126660-0/project/lean-pressure`
  and successful attempts needed for pending merges. Check file counts in
  `~/orcd/.quota`. Use [cluster rules](../../rules/CLUSTER.md) for cleanup.
  Local `swarm/.state/<ID>.artifacts` holds verified builds including
  X257c42, X257q4 and X257weights for the input checks and X224end for 20.
  Check source hashes and let Lake verify freshness. Reclaim redundant
  private builds promptly. After file quota failures on 17 Dec, completed
  caches are often in `.lake/cached-build.tar` beside their old build
  paths. Search JOBS for the request, attempt, archive path and hash.
  Extract only as needed. Allow for project files plus build per job.
  The quota report may lag by half an hour. Use `du --inodes` for live counts.
  Pool refused file creation at 120k entries. Only use it for the two
  submitted jobs X262/inputs and X238/joint. Their `project` links to
  `pool/out/<id>/<tag>/run-<job>-<attempt>/project`. Logs stay on scratch.
- For the final sandbox see [the replay driver](cluster/pressure_replay.sh).
  Keep `~/lean/mathlib_base` and `~/lean/final_pressure_436` available.
- The [vacuum comparator diagnosis](../../rounds/R24/N_comparator.md) is separate.
  Standard Lean passed. Independent replay ran out of memory. Preserve
  `out/ORCH/final/export-32790516/` and `~/lean/final_dc8f180/`. No retry requested.
