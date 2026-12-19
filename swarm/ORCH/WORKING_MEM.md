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

## Active work · 19 Dec 2026, 06:20 EST

**No lane or cluster job running.** X261 ended complete on branch `X261` at `458f73c`.
Both cluster stages passed (33577967 stage 1 at `fc8f27f`, 33677465 stage 2 at `1c07432`).
After `1c07432` it only deleted 290 unregistered `QS/Proofs` modules (no remaining imports)
and updated one draft register row and the calculation index. Exactly five inherited
obligations remain in statement 13. No referee needed. The cluster login expired once
overnight and needed the user's Duo: check ssh at every check-in.

1. Keep run-33577967-3, run-33677465-0, attempt 2 of 33577967 and donors 33362312,
   33394430 and 33398643-3 until the joint audit passes. All five inherited obligations
   must close in it.
2. **Done 06:30:** join branch `join261` in worktree `~/Code/mhd_wt/join261` (local only,
   not pushed). `301b462` merges final X261 `458f73c` into trial `5d9d712` (one prose conflict
   in CALCULATIONS.md, X261's text kept); `375a79e` merges current `swarm` (clean). Checked:
   93 X261 and 15 X263 Data rows, no M232 row, 136 frozen rows with identical content and
   hashes, R24 record, `rules/` and administration identical to `swarm`. No `sorry` in any
   Lean source; the five X261 obligations are proved there (X272, X292, X307).
   **X311** (Astra xhigh tooling agent, not a lane; the user's go 19 Dec) ended 06:52 after
   12 min, 4,319,585 tokens. [Report](../X311/result.md): `pressure_merged.sh` path for
   `X261 375a79e… final` only, helper `pressure_join.py`, read-only `pressure_preflight.sh`,
   39 fake-tree tests passed. It recommends 8 cores, 1024 GiB, 24 h. Next: run the preflight
   (it hashes three cached-build tars; set TMPDIR to scratch), then archive and submit.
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
