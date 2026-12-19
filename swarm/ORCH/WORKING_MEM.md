# Orchestrator working memory

**Between rounds on `swarm`.** [R24](../../rounds/R24/RESULTS.md) closed at `aa79c34`.
Freeze its files and keep `rounds/CURRENT` at R24 for the watcher. Use only the live
[lanes](../../rounds/pressure-verification/LANES.md) and
[jobs](../../rounds/pressure-verification/JOBS.md) for verification work.
**R25:** the user agreed its [aim and decisions](../../rounds/R25/aim.md) on 19 Dec. Open it
with `open_round.sh 25` after the joint audit passes and the join is merged. The user's go (19 Dec):
start these two at the opening: a cost map by build time, peak memory and
past attempts (Opus); a careful statement of the X186 theorem (Fable, careful review);
then, to agree later, independent Fable lanes on new proofs of the costliest parts and a
build-speed lane (Opus). The new theorem's name: proposed `QS.PressureRigidityIsodynamic`.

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

## Active work · 19 Dec 2026, 08:35 EST

**Joint audit `ORCH/checkX261` = Slurm `33701935` FAILED after 54 min** (OUT row in JOBS):
six trial modules from the X278, X281 and X284 lines use `Jet.C_0..C_5`, `Jet.M_0..M_16` and
`Jet.Qd_0..Qd_2`, which X261's 2e3e3c4 removed. 86 modules depend on them, PressureRigidity
included. No sorry. **X261 resumed 08:32 for 2 h in worktree `join261`** (cores 2-3, 3 GB,
`swarm/.state/X261.worktree` points there) to adapt them and check statically for other removed
names. Then rerun the audit on the cached build of run-33701935-0 (12738 of 16218 jobs done; keep
it) by extending the join path in `pressure_merged.sh` to the new revision. Pass requires exit 0,
`  PASS`, "Verified all 44 statements and 44 witnesses…" and "Integrated check X261 <rev> passed."
Memory: 384 GiB suffices (peak 196 GB). The cluster login needs the user's Duo every few hours.

1. X261 ended complete at `458f73c`. Keep stage-2 run-33677465-0 and run-33701935-0 (caches of
   the audit) until the audit passes; the other X261 builds were removed as redundant (JOBS NOTE rows).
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

- R25 (19 Dec): see its [aim](../../rounds/R25/aim.md). Only `QS.PressureRigidity` and its
  witness stay frozen; the X186 theorem sits beside it; lines do not matter, build time does.
- Until R25 opens: continue only work needed to finish smooth pressure verification. Astra xhigh for all roles,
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
