# Orchestrator working memory

**Between rounds on `swarm`.** [R24](../../rounds/R24/RESULTS.md) closed at `aa79c34`.
Freeze its files, keep `rounds/CURRENT` at R24 for the watcher and leave R25 unopened.
Use only the live [lanes](../../rounds/pressure-verification/LANES.md) and
[jobs](../../rounds/pressure-verification/JOBS.md) for new verification work.

## After every compaction or restart

1. Before decisions, reread [ORCH](../../rules/ORCH.md), [COMMON](../../rules/COMMON.md),
   [CLUSTER](../../rules/CLUSTER.md), applicable role rules, `rules/lean/*.md` and **all** of
   [lean/README.md](../../lean/README.md) and [the pressure guide](../../lean-pressure/README.md).
   Carry the user decisions below into handoffs. The user retired `AGENTS.md`. Leave its deletion untouched.
2. Run `git log --oneline -30` and `git status -sb`. Check the round and live registers,
   `swarm/sw status --tsv rounds/pressure-verification/LANES.md`, active worktree notes,
   requests and launcher logs. Verify the local memory cap.
3. Reconcile `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'` with the job log.
   Check `swarm/ORCH/watch_round.sh status`. Keep the [watcher](HOWTO.md#watcher) and turn
   active. Check live worktree requests separately. Process events before acknowledging them.

## Active work · 18 Dec 2026, 18:20 EST

**One job running.** `X261/combined` at `fc8f27f`, Slurm job `33577967`, started attempt 3
at 18:06 on node2601 (36 h limit, expected 5–8 h). Its 12 h copy 33631594 started later and
exited by its guard. If 33577967 is preempted again, consider another guarded short copy.
22:50: stage 1 passed (all eight inputs, 12 axiom queries standard). Stage 2 failed in X261's
own draft `QS.Data.TransverseAlgTaylorRows` (first build ever, line 1959: `simp` max steps).
Let the job finish to collect every error, then send logs to X261 and resume it. Keep
run-33577967-3's build as the cache for the fixed revision.
Preserve attempt 2 (PoleLimits, Origin, Weights) and donors 33362312, 33394430 and
33398643-3 until it passes.
X261 is paused with 237 minutes left. Its notes predate the normal check, which passed.

1. Check eight transverse inputs, 12 axiom queries, six path lemmas, interface tests and exactly
   five inherited obligations on this pin. All five must close in the joint audit.
   Send stripped logs to X261, save its provisional report as `result_3.md` and resume it
   on cores 2–3. Retire the 290 originals only on success.
2. Join final X261 including X263 to `X310stage` at `9de681f`, then current administration.
   Trial `5d9d712` has the intended layout. Keep 93 X261 and 15 X263 Data rows, drop the old
   M232 row and verify frozen files and the R24 record are unchanged. The last merged audit
   covered 32 proofs and 34 witnesses. Targeted results do not advance those counts.
3. Run **one cached cluster audit** before merging. Archive `lean-pressure`, `lean/check.py` and
   `lean/check.sh`. Install the cache selection below in [pressure_merged.sh](cluster/pressure_merged.sh)
   for argument 3 `final`. Build FullFifth and HalfLast serially with one thread. Require ordinary
   PASS, no admissions anywhere and all 44 proofs and 44 witnesses at their frozen types.
4. Merge the checked sources unchanged and stop launching lanes. Preserve the
   separate [(N) export](../../rounds/R24/N_comparator.md).

### Caches needed for the joint audit

Keep ORCH/checkX190 33126660-0. Start from X270/clock 33517375-2. Overlay matching modules
from X261/combined when green, X310/section 33547450-0, X310/clock 33547453-0 (ClockUnitPlace
only), X308/balanced 33424971-1, X254/endpoints 33459110-0 and X299/application 33527830-0.
Verify the [archive hashes](../../rounds/R24/JOBS.md) for X271/grouped 33419023-0,
X272/reads 33426199-0 and X309/reads 33424912-0. Let Lake check freshness.
Check scratch file quota before submitting. Use explicit `--jobs-md` and `--dest` under
`rounds/pressure-verification/` with `cluster_out.py`. Push and verify the primary remote.
The GitLab mirror rejected SSH authentication. Leave Git settings intact.

## Decisions of the user

- Continue only work needed to finish smooth pressure verification. Astra xhigh for all roles,
  up to six agents including referees subject to available slots. Next ID X311. ORCH uses 16–19.
  Write Lean briefs, follow [proof review rules](../../lean-pressure/README.md#proof-checks)
  and automatically referee research and tooling. Freeze faithful statements after checks.
  Ask before reopening one. Keep (N) and its caches separate. No final pressure comparator
  run (18 Dec): the cached audit with `final` is the last check before merging.
- **10 GB total local cap** for agents and builds. Keep `swarm.slice` at 9 GiB with swap off.
  Serialize small targeted builds on the shared `pressure-slot-audit.lock` with one Lean thread.
  `check.sh` takes its own lock. No local clean build. Defer expensive checks during outages.
- In every brief and merge, reassess inherited and new calculations. Prefer shorter mathematical
  arguments or direct checks. Group by identity, with no file size or workstation memory target.
  Justify retained bulk in `QS/Data/` with generators, commands, hashes and the
  [index](../../lean-pressure/CALCULATIONS.md). Keep applications in `QS/Proofs/`.
- Ask authors about simple speedups over 15 minutes. Around 256 GB measured peak, assess easy
  simplifications. X271 at 364 GB and X257 at 673 GiB are approved. Ask about substantially
  larger peaks without a simple fix. Avoid elaborate tuning.
- Preserve numbered questions. Never commit PDFs or issue new certificates via M152 or M155.
  Never push `pre-squash-swarm` or M197’s private history. Edit shared scripts atomically.
