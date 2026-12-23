# Orchestrator working memory

Rewritten 21 Dec 04:40 at the user's request: only what the future needs. History lives in `git log`, the round's
[LANES](../../rounds/R25/LANES.md) and [JOBS](../../rounds/R25/JOBS.md), and the lanes' results and reviews.

## State

- **R25 is being closed** (the user, 23 Dec 08:58); the comparator runs on. The user is writing `rounds/R26/aim.md`.
- **`QS.Rigidity` is proved on `swarm`, the only top theorem, on X313's shorter ending** (merged 22 Dec 04:16, X338).
  - Audit PASSED at 19cf36c (ORCH/clean 34053817): 132 statements, 192 frozen rows, 4,646 modules, standard axioms.
  - Clean build of it and its witness: 4 h 8 min on 16 cores (32 threads; Slurm counts threads there), 38 CPU h, largest process 383 GiB, job peak 833 GiB (34005336;
    [guide](../../lean-pressure/README.md)). `ClockProfileSteps` then `ClockProfileIdentity` are 3.5 of the 3.9 h chain.
  - Retired with the user's go (21 Dec): 23, 25, 26, 29 and witnesses, the Lean witnesses of 20-22, 43, 44
    (`QS.PressureRigidity`). The register lists them with their last proofs (last checked: 43, 44 at 713cbdf; the others at 7f753b7).
  - Call it `QS.Rigidity`, never "45": the register numbers 01–44 only (the user).
- **Published to the remote** (the user asked, 23 Dec): `~/Code/quasisymmetry-lean`, commits 18539df and the AI notice, pushed to
  `main` of finn-rudolph/quasisymmetry-lean (private then; the user makes it public). Every file equals snapshot 81a525f
  (`swarm/.state/ship/c/x`) except README.md and PROOF.md. Its clean build PASSED (ORCH/ship 34079161), so its Lean files must stay as
  they are. README line 8 still has the placeholder for the paper link, which the user fills in. Later commits and
  pushes there only when the user asks.
- **Comparator** on the shipped code (no lane, one job per kernel, from pool `out/ORCH/ship/export-81a525f`): statement and
  axioms match. Running since 22 Dec: Lean's own kernel 34104995, paranoid 34105000, lean4lean 34105002, con-leche
  34105007. nanoda and con-ron cannot hold the proof (size limits, no rejection; JOBS). Name a kernel in the paper only
  after it accepted. Then the round closes; the simplifications come later.
- **Verified cache and donor for later cluster builds:** pool `out/ORCH/clean/project-34005336/lean-pressure` (19cf36c).
  Copy its build, never build in it. Drivers: `swarm/ORCH/cluster/clean_build.sh` (node-local storage, saves to pool,
  `ORCH_RESUME=<job>`, `audit`) and `cached_check.sh` (`ORCH_THREADS`). Over NFS, Lean waits 9 tenths of the time.
  - Size the memory from the guide's peaks: 384 GiB killed ten modules of checkX327 after 8 h.
  - A cleanup that deletes or renames declarations must be re-checked against lanes merged after it (X327 deleted a
    lemma X329 used; X326 gave two theorems one name, which only the audit's axiom step sees).
- **Cluster requests of worktree lanes** sit in the lane's own JOBS.md; the watcher reports them (21 Dec). Serve one with a
  bundle of the branch, `git archive` on the cluster and the staged driver in `../in/` (compare the sha256 of both),
  copy the REQ row here with "(row copied from the lane's worktree JOBS.)", add the SUB row, write the lane's inbox.
- **Older copies to delete once the user agrees** (on the keep list until now): run 33884030-0, `run-33707756-0`, X315's
  weights project, and ORCH/checkX190 33126660-0 (`pressure_merged.sh` still checks it at every start).
- **Simplifications offered, not started** (X338's [REVIEW_1](../X338/REVIEW_1.md), in order of value): exclude Slow at
  level 3 (−31 modules); `Curve` at level 3 only; the unused Q₄ table path (−4 modules, 1.9 MB); one slope in the bounded
  cases; shared small lemmas. The build time would need work on the two ClockProfile modules.
- **The redundancy census** ([README](../../rounds/R25/lean_redundancy_census/README.md), 21 Dec): cleanups 1 and 3 done
  (X326, X327); 2, 4 and 5 open, for readability only.
- **X313's ending:** eight of its nine statements have English witnesses only (the user: "only 29"). 25E's high cubic
  and 25C's analyticity premise and disjunction on `d.Gc` are unused; dropping them reopens frozen rows (ask the user).
- **X335** (a concrete equilibrium that loses its symmetry) was stopped by the user, and stays unreviewed. Best result:
  [quartic.md](../X335/quartic.md) with [figure](../X335/pressure_surfaces.png), a CLAIM.
- **M293** (REVIEWED): the cluster runs gb_real_p and gb_real_q ended without an answer. The case of generic real g stays
  open; result.md l. 21 must not enter the graph unqualified (its REVIEW, Important).
- **Open with the user:**
  - An M301 lane on (W\*). It is off-aim, and its referee says the decisive computation must first be posed
    gauge-invariantly.
  - M328's exact certificate. I recommended skipping it.
- **M279** is set aside (the user, 21 Dec): route (a) is not ported. Branch M279 is kept unmerged, and its local
  worktree remains.

## For the round's close (in no REVIEW on `swarm`)

**The graph** (it changes only at the close): `knowledge/graph/9bf982ee.md`, "Formalization in round 24", names
`QS.PressureRigidity` as the Lean target. Say: proved in Lean, retired 21 Dec (last passed at 713cbdf, X337/top, job 33974470); the Lean theorem is
now `QS.Rigidity`, which implies the node on paper (swarm/M274/REVIEW.md, flag 9: relabel the flux function by a
diffeomorphism onto (0,1)); that implication is not checked in Lean.

The close reads every changed `REVIEW.md` on `swarm` ([GRAPH_MERGE](../../rules/close/GRAPH_MERGE.md)). Add these
too:
- **The strict definition** (the user, 20 Dec): "fourth-order QS" means M278's strict definition. Literal-order
  counting gets a note in the graph.
- **ad58b373 and dca0c785** hold at zero transform derivatives. That is justified for fields by 75fd8d98 and open for
  jets at fourth order.
- **OPEN_QUESTIONS 2.a–2.c:** the smooth "yes" and "no" rest on X167, which is axisymmetric on its QS interval. Say
  so.
- **M289's REVIEW**, lines 242–249: correct them as M311's referee says.
- **M279's REVIEW**: copy on `swarm` in `swarm/M330/m279/swarm/M279/` (branch M279 is not merged). It holds the b₀₃ = 0 gap and an optional fact: 23's lower tests ↔ X313's
  F, D.
- **M293**: its cluster runs gb_real_p and gb_real_q ended without an answer, so generic real g stays open; its
  result.md l. 21 must not enter the graph unqualified (its REVIEW, Important).
- **71397e8e** is marked disputed; the M275 review asks for an audit of 93d5fe31, f362d280 and the references from
  b4e9106f, cd3e43ce and bfb4fc4c.
- **The Lean theorem `QS.Rigidity`** formalizes the extension fc0f10e6 (swarm/M274/REVIEW.md, for what it covers). Proved
  at 19cf36c: audit PASSED (ORCH/clean 34053817, `rounds/R25/JOBS.md`). Public repository: `rounds/R25/LANES.md`, Outside
  the lanes. No verdict of an external kernel yet.
- **X335** was stopped by the user and stays unreviewed: a CLAIM, nothing of it in the graph.
- **M328's REVIEW:** add the pivot 88g²−74g−13 to the exceptional list before its proposed open fact.

## Standing decisions of the user

**Lanes and agents**
- Referees run on Opus by default (Agent tool, opus).
- Freeze a statement on a FAITHFUL careful review without asking. Reopening a frozen row needs the user's go.
- **X335's goal** (the user, 21 Dec 12:00): something concrete for the paper, more than an existence theorem. A few
  readable power series count as a good partial result, readability beats a ghastly closed form, as physical as
  possible, best case a plot of flux surfaces that doesn't look crazy. Tell the referee.
- **Cleanup lane M332 on Opus xhigh** (the user, 21 Dec 10:26): launch it once `int-end` (ORCH/int-end 33938807) has
  passed and is merged into `swarm`. Brief `swarm/M332/BRIEF.md`, launch with `PRESSURE_ALLOW_CLAUDE=1`.
- **Claude lanes run in full yolo mode** (the user, 21 Dec 09:25): `claude_lane.sh` uses `bypassPermissions`, no
  sandbox, no allow list. `pressure_review.sh` (blind phase) and `independent_lane.sh` keep their read limits for
  blindness, pending the user's view.
- **Proof writers go on Astra xhigh** (the user, 21 Dec 06:35), started without asking: X numbers, `pressure_lane.sh`
  without `PRESSURE_ALLOW_CLAUDE`. M331 (26C) is the last Opus one. Hard analytic cores go on Astra persistent.
- `rules/lean/PROOF_LANE.md` (the user's edit, 20 Dec): a step becomes a named lemma after about 1 h, and the lane
  works until about 20 min before its limit. A lane that ends early with lemmas left is resumed in its own thread, not
  replaced.
- Cores don't restrict which lanes start; pass `LANE_LIMIT=40/48` at launch.
- Fable lanes continue on Opus max. A Fable lane over 4 h needs the user's go.
- No d975806e lane.
- An agent that is not a lane (planner, census) is an Agent-tool run with no brief, row or referee; it writes only its
  own directory.

**Mathematics and Lean**
- "Fourth-order QS" is M278's strict definition.
- Cauchy–Kovalevskaya lives in `QS/Lib` as one general theorem, with no English statement.
- Readability is a goal in its own right. Lines don't matter; build time and peak memory do. X313's shorter ending
  is wanted (21 Dec).
- In every brief and merge, reassess the calculations. Justify retained bulk in `QS/Data/` with generators, commands,
  hashes and `CALCULATIONS.md`.
- Keep (N) (`lean/`) and its caches separate.

**Operations**
- Agents share 11 GB: `slice_reserve_gb` is 4 in main and in every worktree. For a new worktree:
  `echo 4 > ~/Code/mhd_wt/<ID>/swarm/.state/slice_reserve_gb`.
- Long cluster jobs need no permission. No NOTE rows for cluster deletions.
- No local clean build of lean-pressure. The local cache lacks 25's clock modules, so 41, 43, 44 and
  `QS.Proofs.Rigidity` build only on the cluster.
- Preserve numbered questions. Never commit PDFs or issue certificates via M152 or M155. Never push
  `pre-squash-swarm` or M197's private history. Edit shared scripts atomically.

## Gotchas
- `.git/config.lock` (empty, read-only, 06:18 on 21 Dec) is from no script of ours: probably a lane sandbox's guard. It
  blocks git config writes only (branch deletion leaves its config section). Leave it unless it gets in the way.

- **Harvests and ports (the user, 21 Dec):** whoever brings code in checks that it is clean and efficient.
- **The user, 21 Dec: I underestimate what agents can do.** A few 10k lines of Lean in about 12 h are doable. Plan
  boldly, but with no deadline: take the time the work needs.

- Run `date` before writing a time into a note or a row.
- A Lean merge also runs `check.forbidden` on the lane's changed files: an uncommented `maxHeartbeats` fails step 2 of
  `check.sh`.
- Claude lanes cannot read worktrees: copy drafts into `swarm/<ID>/`.
- After a login outage, `watch_round.sh wait` fails at once on the stale poll stamp. Restart it once the worker has
  polled (`swarm/.state/watch_queue.txt` is fresh).
- `cluster_rm.sh --worktree` takes only `mhd_<name>` or `lean_<name>`.

## After every compaction or restart

1. Before deciding anything, reread [ORCH](../../rules/ORCH.md), [COMMON](../../rules/COMMON.md),
   [CLUSTER](../../rules/CLUSTER.md), the applicable role rules, `rules/lean/*.md`, and **all** of
   [lean/README.md](../../lean/README.md) and [the pressure guide](../../lean-pressure/README.md). The user retired
   `AGENTS.md`; leave its deletion untouched.
2. Run `git log --oneline -30`, `git status -sb` and `swarm/sw status`. Check the launcher logs and the worktrees'
   requests.
3. Reconcile `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'` with JOBS. Check
   `swarm/ORCH/watch_round.sh status`, and keep the [watcher](HOWTO.md#watcher) armed. Process events before
   acknowledging them.
