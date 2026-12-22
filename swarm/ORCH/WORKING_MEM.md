# Orchestrator working memory

Rewritten 21 Dec 04:40 at the user's request: only what the future needs. History lives in `git log`, the round's
[LANES](../../rounds/R25/LANES.md) and [JOBS](../../rounds/R25/JOBS.md), and the lanes' results and reviews.

## State

- **R25 is open** (19 Dec): [aim and decisions](../../rounds/R25/aim.md). The watcher watches R25.
- **Both top theorems are proved on `swarm`.**
  - `QS.PressureRigidity`: by the pressure verification (audit 33707756).
  - `QS.Rigidity`: batch25 (M318, X323, M282) was merged at fe45c18. The integrated check 33884030 passed the whole
    `check.sh` at 7f753b7, and the Lean tree is identical to it.
  - Call it `QS.Rigidity`, never "45": the register numbers 01–44 only (the user).
- **Verified cache:** `out/ORCH/checkM282/run-33884030-0`. Its project is in pool:
  `~/orcd/pool/orch/out/ORCH/checkM282/run-33884030-0/project`. Never build in it.
  - Use it as the donor for every later cluster build. `pressure_merged.sh` still names X315's weights project in its
    M282 case: add a case for 33884030 before the next build.
- **Keep on the cluster:**
  - ORCH/checkX190 33126660-0: `pressure_merged.sh` checks it at every start.
  - Run 33884030-0.
  - `run-33707756-0` and X315's weights project, until a build from 33884030 has worked; they are redundant after that.
- **The redundancy census** (agent) reported 05:30: [README](../../rounds/R25/lean_redundancy_census/README.md), not
  refereed. A cleanup saves no time or memory for an outsider (unused material about 260 s; every heavy module is fully
  used); it is worth doing for readability. Ranked cleanups: one join library (34's `ZeroJoin*` rebuilt this round),
  one home for the geometric helpers, dead text, older parallel families, tables generated once. Outsiders should build
  the six top targets (saves 10 h CPU, not wall time). Its raw TSVs are on the cluster in `out/ORCH/census/main3`.
- **X313's shorter ending** ([plan](../../rounds/R25/X313_ending/plan.md)). The user, 05:15: decisions 1–6 of my summary
  accepted (plan §8): 19π by route (b), (a) as fallback; harvest M279's arithmetic modules into swarm; witnesses in
  English now; before retiring, a Lean witness for 29′ only (the user, 21 Dec 14:10: "only 29"; X336), the other eight optional later; NB: the 101 leave only 44's closure; the witnesses of 20–22 (17–19 of them) and 27–28 (14) still
  import them (X336, checked 14:20). Step R deletes only what no surviving root reaches, or frees those witnesses first;
  X337 (14:40) rewires 29′ and 30: then the top closures lose all 101 (static: 112 leave, 89 enter), no deletion needed
  for the top check. Keep X334's pool project (X337's cache) until X337 ends.
  M332 ACCEPTED 15:25: merge it WITHOUT d6ff0a5 (the Jacobian cutoff in PressureInputShape: 2,162 modules rebuild)
  together with X337, one cached check on X334's project. The cutoff after the deletion, refreshing the eight table
  headers that embed PressureInputShape's SHA (M332 REVIEW, replay issue 1); patch in swarm/X328/cluster/jac.patch.
  **Integration int-R** (worktree ~/Code/mhd_wt/ORCH-intR, branch int-R at 8da0830): swarm 6ccd363 + X337 + M332 without
  d6ff0a5 + X336 (29′ witness frozen there). X337/top PASSED (both top theorems on the ending). Next: when checkX327
  33932650 passes and X337's review accepts, merge int-X326 into int-R (merge-tree: no conflict), then ONE cached
  check of all 146 statement proofs + QS.Tests.PressureP5Interfaces on X334's project moved to ORCH/int-R/project
  (static: ~144+ modules rebuild, peak 237 GB QuarticRigidityFullFifth, no CubicExampleRows), then merge into swarm.
  Then pool cleanup: int-end project, X336/witness and M332/build projects.
  **The user, 21 Dec 17:01, away 10 h (until about 03:00): go for steps 1–4 to finish the plan:** (1) X337's review
  (ACCEPTED 16:59), (2) one integrated check and the merge, (3) retire 23, 25, 26, 29 and delete what no surviving root
  reaches, (4) a clean build from scratch of the two top theorems. The user, 17:03: **drop the Lean witnesses of 20, 21
  and 22** (English stays): retire these three frozen rows too and delete all 155 modules (static on int-R) that only
  the old route and these witnesses reach, CubicExampleRows included.
  The user, 17:05: **remove `QS.PressureRigidity` (44) and everything only it needs** (43 with its witness; 41 and its
  witnesses stay, `QS.Rigidity` uses 41). Lane X338 does the retirement, starting from int-RX (int-R + X326 + X327,
  0d466eb), then the cutoff. ORCH: update knowledge/graph/9bf982ee.md. checkX327 33932650 FAILED: out of memory in ten
  heavy modules (384 GiB was too little), no Lean error; its project is now ORCH/int-RX/project, the cache of the
  int-RX check of the 132 surviving proofs (24 cores, 1,200 GiB).
  18:25: X338 ACCEPTED and ended at 773661f. **ORCH/clean 33987179** (clean_build.sh: QS.Rigidity from no cache, timed,
  then check.sh on the package) is queued at 773661f. On PASS: merge X338 into swarm (JOBS ours), put the time and
  peaks into the pressure guide and CALCULATIONS, delete the X334, int-RX and older
  build projects in pool, keep the clean project as the new donor cache. int-RX 33982852 runs on as the fallback: it
  must fail at FullSpeedTestChain (eval_const, repaired in X338) and what depends on it; no other error is expected.
  For the user: X338's REVIEW_1 lists simplifications (Slow at level 3, -31 modules; Curve at level 3; the unused Q4
  table path, -4 modules; one slope; shared small lemmas).
  **At the round's close** (the graph changes only then, rules/ORCH.md): knowledge/graph/9bf982ee.md, "Formalization in
  round 24", names `QS.PressureRigidity` as the Lean target. Say: proved in Lean, retired 21 Dec (last at 431c975d402e);
  the Lean theorem is now `QS.Rigidity`, which implies the node on paper (swarm/M274/REVIEW.md, flag 9: relabel the
  flux function by a diffeomorphism onto (0,1)); that implication is not checked in Lean.
  20:30: ORCH/clean was preempted at 19:41 (2,155 modules done) and is I/O-bound on NFS (3 % CPU). clean_build.sh now
  works on the node's local storage and saves to pool every 15 min; after its smoke test, resubmit and cancel 33987179. retire 23, 25, 26, 29 and delete the 101 modules after the integrated check;
  `Curve3` coexistence on swarm; `CompatibleOn` in 23F, 23H, 19π. Keep 19; D0 only if the probe M4 shows rebuilds.
  - **X325** ENDED 06:11. Frozen and merged (07:04): D1–D4, the values, 26C, 19π, 23F, 23H, 29′, 25C, 26′ (Fable xhigh,
    `swarm/X325/REVIEW.md` and `review_batch1/REVIEW.md`). **25E and 25F wait for the user's decision 1** (REVIEW, "Decisions
    for the user"; split as NL2a recommended). Then freeze them and start A (assembly) and C1, Astra xhigh.
  - **X328** (T1: 26C, Astra xhigh, 12-13) since 06:42. FRAMEWORK READY at 5544a9a: its six `QS/Lib/Conic*` modules and
    two generators are on swarm (07:06). M330 merged into X328's branch (0601823). Cluster X328/jets 33925534 (M1).
  - **X329** (T2: 23F, 8-9) since 07:07 and **X330** (T3: 23H, 14-15) since 07:09, Astra xhigh, on the framework. Each
    writes `WAIT M330` when it needs M330's chains: merge M330 into its branch (as for X328), or swarm after M330's merge.
    REQ rows of worktree lanes sit in their own JOBS: they flag `URGENT: REQ` in the status line. Serve them with a
    bundle of the branch, `git archive` on the cluster, and the staged driver in `../in/` (sha256 both). Jobs:
    X328/jets 33925534 → X328/proof 33926360 (afterok), X329/jets 33926464, X330/jets 33926466. M330 merged into
    X328, X329 and X330. 33884030's `check.log` is in scratch, not in pool beside its project.
  - **X331** (A, assembly, 0-1) since 07:39 and **X332** (NL2b steps 1–2: splits and 25F, 2-3) since 07:41, Astra xhigh.
  - **25E's high cubic (`¬ActiveAt s 3 3`) is unused** by X331's assembly (25F disposes of both cubics). If its proof
    (NL2b N6) costs extra for that conjunct, dropping it reopens a frozen row: ask the user.
  - **m4 answered (b):** no early cutoff; merge 1 rebuilds all 610 modules (model 68,759 CPU s; m4 ran 1.5–3.4× slower
    than the model; critical path 3.6–4.7 h, not "≥ 5.4 h"). Peak unconstrained ~1.1–1.2 TB: a 1.2–1.5 TB node or a
    staged build keeping MatchedLast and ProfileIdentity apart; 12 h, in pool (M329 REVIEW). The user (09:13): `lvl` in `Curve`,
    no D0, two-stage build; merge 1 is lane X334. For C1: stage A
    (33 edited modules) before the heavy stage B; `regular_modes` needs a level split; FrameEnd's `delta_mem` bounds
    are missing from map.tsv.
  - **Next proof writers:** P19π when X324's NL1b is READY; merge 1 of NL2b (`lvl` in `Curve`, ≥ 5.4 h cluster) after m4
    (33921400) and the user's view (NL2b §5.4 departs from decision 5's wording "a weaker structure beside Curve");
    then NL2b steps 4–5 (25E, 25C, 26′).
  - **M330** ACCEPTED (Astra xhigh, `swarm/M330/REVIEW.md` on swarm = REVIEW_1 on its branch), merged 07:20. Resumed
    07:20 (Opus, own thread, 2 h) for the review's items 2, 4, 5, 6; items 1 and 3 wait for 19π's proof (NL1b §§7–8 may
    retire the slot tables). Then merge again, and tell X328–X330 to merge swarm. Before a second review of M330,
    move `swarm/.state/codex_referee_M330.*` aside.
  - **X324** (NL1, Astra persistent, 4-5) since 05:37: NL1a delivered (`swarm/X324/NL1a.md`), NL1b in progress.
    **M329** (NL2, Opus xhigh, 6-7) since 05:30: NL2a and NL2b written; cluster level5 33921845, m4 33921400.
  - **M330** (harvest of M279's arithmetic, Opus xhigh, 10-11, 3 h) since 05:20; told to keep it clean and efficient.
  - **Cleanups:** X326 ENDED 07:04 (−5,194 lines), X327 ENDED 07:32 (−4,187 lines). One combined integrated check
    (33926674 cancelled): branch int-X326 at 1358a96 in `~/Code/mhd_wt/ORCH-int` = swarm 81ea3a9 + X326 + X327, register
    and forbidden steps passed locally. **To submit (ssh login expired at 07:45):** bundle `int-1358a96.bundle` is in
    the scratchpad `int/int-b.bundle`; on the cluster fetch it into refs/lanes/int-X326, archive lean-pressure + lean/check.*
    as `../in/ORCH-X327-<rev>.tar` (local sha256 93838803…), then `pressure_merged.sh X327 <rev> audit r25 pool`
    (16 c, 384G, 12 h, preemptable, TMPDIR on pool). On PASS merge X326 and X327 into swarm; the run becomes the new
    verified cache.
  - **The user, 06:21:** 19π keeps P5, as drafted; its generated constants go in `QS/Defs/ConicFifthValues.lean`
    (one Defs register row). No redraft of 19π for this.
- **Cluster:** M293's gbp65521 33844568, gbp49157 33844570 and gbq 33844849 (48 h). M293 is REVIEWED; gb_real_q decides
  generic real g. Collect them, then update M293's row and its review.
- **Open with the user:**
  - An M301 lane on (W\*). It is off-aim, and its referee says the decisive computation must first be posed
    gauge-invariantly.
  - M328's exact certificate. I recommended skipping it.
  - A clean full build, for an outsider's time and peak (after the cleanup, the user).
- **M279** is set aside (the user, 21 Dec): route (a) is not ported. Branch M279 is kept unmerged, and its local
  worktree remains.

## For the round's close (in no REVIEW on `swarm`)

**Remind the user (the user, 21 Dec 06:24): remove `QS.PressureRigidity` (44) once the Lean work has settled.**
The user does it, later, not now. `QS.Rigidity` implies it mathematically (M274's referee, after relabeling the
label and the chart regularity argument) and does not use it. Removing 44 removes its own two modules. 43 with its
example and the witnesses of 41 and 43 (13 more modules outside `QS.Rigidity`'s closure) are register rows of their
own: ask whether they go too. Update the pressure guide's section on checking the two top theorems at the same time.
At the same time, update `knowledge/graph/9bf982ee.md` ("Formalization in round 24"), which names 44 as its Lean
target: say that it follows from `QS.Rigidity` on paper and is not checked in Lean. The alternative, offered: keep
44's statement and prove it as a short Lean corollary of `QS.Rigidity` (the relabeling and smooth Boozer angles,
from X_i = (b_i B + c_i ∇s×B)/|B|²), retiring 44's own proof.

The close reads every changed `REVIEW.md` on `swarm` ([GRAPH_MERGE](../../rules/close/GRAPH_MERGE.md)). Add these
too:
- **The strict definition** (the user, 20 Dec): "fourth-order QS" means M278's strict definition. Literal-order
  counting gets a note in the graph.
- **ad58b373 and dca0c785** hold at zero transform derivatives. That is justified for fields by 75fd8d98 and open for
  jets at fourth order.
- **OPEN_QUESTIONS 2.a–2.c:** the smooth "yes" and "no" rest on X167, which is axisymmetric on its QS interval. Say
  so.
- **M289's REVIEW**, lines 242–249: correct them as M311's referee says.
- **M279's REVIEW** is on branch M279 only. It holds the b₀₃ = 0 gap and an optional fact: 23's lower tests ↔ X313's
  F, D.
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
