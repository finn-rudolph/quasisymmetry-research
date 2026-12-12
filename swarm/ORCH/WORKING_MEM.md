# Orchestrator working memory

Only the current state, rewritten at every change (`rules/ORCH.md`). Round R20 (`rounds/R20/LANES.md`), opened 9 Dec
21:17 on ccdc9cb (R19's close). Written 9 Dec 21:21 for a fresh session on 10 Dec; updated 10 Dec 15:35.

## Start of a session

1. ORCH.md's start: `git log --oneline -30`, this file, `rounds/R20/LANES.md`, the tail of `rounds/R20/JOBS.md`.
2. Watcher: `pgrep -a -f watch_cluster_local` (listing only); kill a stale one by PID, start yours (under Running).
3. Cluster: `timeout 60 ssh -o BatchMode=yes engaging 'squeue --me'`; on "Permission denied" ask the user for
   `! ssh engaging true` (Duo).
4. Wave 1 runs (below): read `head -1` of each worktree's `swarm/<ID>/NOTES.md`.

## Aim of round 20

`rounds/R20/aim.md` (the user, 9 Dec): "Prove QS.N in Lean". `Bridge` (H3, the verified expansion) is included, and
track H starts early (the user, 9 Dec: option (a) of `rounds/R19/RESULTS.md` §2). Agents read the aim through
`rules/COMMON.md`.

## The plan: `rounds/R20/proof_plan.md`

- 79 files in `lean/QS/Proofs/` still hold `sorry` (`grep -rl sorry lean/QS/Proofs`); the plan puts them into about
  13 proof lanes, plus 4 statement, data or research lanes the proofs need.
- **Wave 1 runs** (the user's go, 10 Dec 14:00): X101 = P1 (compositions), X102 = H1 (`ProfileRelation`,
  `LevelTwo`, `Level2OfLevels`; `Multipoles` and `QuadrupoleIsC2` dropped, off `QS.N`'s tree, the user), X103 = H2
  (`ChartIdentities`, `BridgeOfHierarchy`, then `Hierarchy`, order by the user), X104 = C78. When X101 ends, S1
  (statement: `TCore` from its parts) takes cores 0-3; D1 (the stored certificates in the Lean formats, form 8a's tie
  check) next. Wave 2: the rest of the plan, agreed with the user.
- What each review hands the proof lanes: `rounds/R19/RESULTS.md` §2 (a table by layer). Name the relevant reviews in
  each brief. `NOfInputsOfTopInputs.proof` is `fun h => QS.N_of_inputs_of_flowBox h` (X96 REVIEW).
- Speed seen on 9 Dec: Astra proved `CertBranchSound` (855 lines) in 14 min (X94); statement lanes took 4-60 min.
- Codex: Astra's usage ran out at 19:35 on 9 Dec after a day of lanes; it resets 10 Dec 08:39. A lane stopped by the
  limit ends with two short turns in a row (`swarm/.state/codex_<ID>.log`). Usage for the LANES row: the
  `turn.completed` line of `swarm/.state/codex_<ID>.jsonl`.

## A proof lane, step by step

1. Brief `swarm/<ID>/BRIEF.md` from `rules/templates/LEAN_BRIEF.md` (no brief writer): rules
   `rules/lean/PROOF_LANE.md`; the statements (Lean name, file, source from the register's `source` column); the
   reviews with hints; the frozen statements it may use (all, through `X.proof`); setup. No technical content of mine.
   Add a LANES row (about 20 words and a pointer); commit both on swarm before making the worktree.
2. Worktree, each step a separate command (a chain backgrounded with `&` misbehaves):
   `git worktree add -q -b <ID> ~/Code/mhd_wt/<ID> HEAD`;
   `ln -s ~/Code/mhd/.venv ~/Code/mhd_wt/<ID>/.venv`;
   `mkdir -p ~/Code/mhd_wt/<ID>/lean/.lake && cp -a --reflink=always ~/Code/mhd/lean/.lake/packages ~/Code/mhd_wt/<ID>/lean/.lake/`;
   `cp -a --reflink=always ~/Code/mhd/lean/.lake/build ~/Code/mhd_wt/<ID>/lean/.lake/` (without it a check rebuilds
   CertA1, about 4 GB);
   `echo <a-b> > swarm/.state/<ID>.cores`;
   `cd ~/Code/mhd_wt/<ID> && SW_TIMEOUT=600 swarm/sw lean <ID> lake exe cache get`.
3. Launch from the main checkout, as its own command:
   `CODEX_RULES=rules/lean/PROOF_LANE.md CODEX_WORKTREE=$HOME/Code/mhd_wt/<ID> CODEX_MEM_GB=<n> CODEX_HOURS=<h> setsid nohup swarm/ORCH/codex_lane.sh <ID> <a-b> 3 >/dev/null 2>&1 & disown`
   Cores: 4 per lane (0-3, 4-7, 8-11, 12-15). Memory: shares summing to about 9 GB, Codex included (2 GB per proof
   lane; 3-5 GB for certificate data: X99 needed 2.56 GB for 840 terms, M173 up to 3.3 GB).
4. Watch: wait on the PID (`kill -0`; PID in `swarm/.state/<ID>.pid`; check with `ps` that it is `codex_lane.sh`);
   the watcher does not see worktrees, so read `head -1` of the worktree's `swarm/<ID>/NOTES.md`. `MEMORY:` goes to
   the user at once; `URGENT` (a GAP touching a careful statement or a graph fact) too.
5. End: read `swarm/<ID>/result.md`; run `lean/check.sh` in the worktree. A proof referee (Opus,
   `rules/lean/PROOF_REFEREE.md`) only if a named `sorry` lemma or a GAP is left; otherwise skip it (ORCH.md).
   Proposed changes to frozen statements go to the user.
6. Merge, only when the check passes and no frozen file changed: check the diff's scope (only `lean/QS/Proofs/`,
   `lean/QS/Lib/`, `swarm/<ID>/`), no home paths, no file over 2 MB; `git merge --no-ff <ID>`; copy the worktree's
   `lean/.lake/build` into the main checkout; `lean/check.sh` on swarm; `git worktree remove`; delete
   `swarm/.state/<ID>.cores`; LANES row and this file; commit, push.

## Statement, data and research lanes (S1, D1, S2, M176-a)

- Statement and data lanes: `rules/lean/STATEMENT_LANE.md`, same recipe; review tier (light or careful) agreed with
  the user per lane. A statement and its proof come from different lanes.
- Referee: Opus agent, `rules/lean/STATEMENT_REFEREE_{LIGHT,CAREFUL}.md`, in the lane's worktree with its cores and
  `SW_MEM_GB=5`; writes only `swarm/<ID>/REVIEW.md` and `review/` (its writes elsewhere are refused). I apply its
  edits exactly, then it checks my diff in one short pass. Careful tier: the lane writes the English text first; the
  referee back-translates blind.
- Freeze on FAITHFUL: the sha256 of each new file into its row of `lean/STATEMENTS.md`, "frozen <date>,
  `swarm/<ID>/REVIEW.md`"; ask the user before each freeze; a frozen careful row is reopened only with the user's go.
- Track C data: lint with `swarm/M173/review/lint64.py`, chunk, time one real step first (M173 REVIEW).
- M176-a (research, Opus, not Lean): its row in R20's LANES, Next lanes; brief writer `rules/BRIEF_REPO.md`.

## Lean state

- Register `lean/STATEMENTS.md`: 189 rows, all frozen; states live there, never here. Proved: checker soundness kinds
  1-6 (M169, X94), `TStar4OfParts`, `CertA1`, `N_of_inputs_of_flowBox` (M171), all witnesses but five.
- `lean/check.sh`: hashes, forbidden constructs, build, axioms (the three standard ones only).
- Conventions in `lean/README.md`: `letI`/`let` allowed inside proofs in `QS/Proofs/`, `QS/Lib/` (the user, 9 Dec);
  `native_decide` forbidden unless the user allows it.
- Unknowns: the fan (kind 12) has no format; the size of N = 0's C5 (kind 9) is unknown. Cite M156's flow box by
  label `prop:box` (it is Proposition 8; S5's plan says 7).

## Running

- 11 Dec 09:30: the Codex account hit its usage limit ("try again at Dec 17th, 2026 2:01 PM"). X135, X136, X138,
  X139 stopped at once (rc 1, `usage_limit_exceeded` in `swarm/.state/codex_<ID>.jsonl`), without result.md; their
  worktrees kept their work. The user reset the limit (10:46): all four resumed on their threads
  (`CODEX_THREAD`, `CODEX_RESUME_MSG`), limits 13:16 (X135, X136, X138) and 14:16 (X139). Watch the Codex usage.
- Lanes (Astra xhigh, max 3 turns; launcher PID in `swarm/.state/<ID>.pid`; worktree `~/Code/mhd_wt/<ID>`), from 11 Dec
  07:55, 4 h, 3 GB each (12.8 GB available; importing a certificate family takes about 2.5 GB): X135 `CurveNoPoleI`
  (cores 0-3), X136 `CurveNoPoleII` (4-7), X137 `CurveNoPoleIII` (PROVED, MERGED 84340c8 at 08:55), X139 (cores 8-11, from 09:05: `no_threefold_over_position_surface`, then `lineFactor_*`), X138 `NineRowsGenericFibre` with E1b first
  (12-15). Worktrees from swarm 651af31 with swarm's whole build (the acceptance proofs included: never let lake
  rebuild them locally). Cluster worktrees for lanes: `lean_X135`, `lean_X135b`, `lean_X136`, `lean_X137` (hard-linked builds).
    Ended and merged: X134 with X118 and X106 (D1: 665 rows frozen 10 Dec with the user's go; all 250 acceptance proofs
    through the kernel; canonical cluster check 32623163 PASS; 9be95ed; the cluster build copied into swarm's, option (a)).
    Open from X118's re-review: the vertex wording "13 relations, 12 distinct" at the next regeneration; E1b (C1 derivative
    rows tied to the frozen field) in the lane that proves [fa81b4a3], before it uses them.
    Earlier: X125 (K3; `CollisionFirstLayer`, `fourfold_has_transcendental_boundary_slope` proved; 87b0980; `QS.N` on 5 named gaps: CurveNoPoleI-III, NineRowsGenericFibre, no_threefold_over_position_surface), X133 (K4b; `RegularWallMoving` proved; 04c01e7; `QS.N` on 6 named gaps: CurveNoPoleI-III, NineRowsGenericFibre, fourfold_has_transcendental_boundary_slope, no_threefold_over_position_surface), X132 (K4b; `RegularBoundedCentre` proved; d462f9e; X132's `cutoffIdeal` renamed `cutIdeal` after a clash with X130's, ed19bf9; `QS.N` on 8 named gaps), X131 (K2b part two; `CurvePoleCells` proved; 9e295bd; X130's `Expr.polynomial` renamed `ratPolynomial` after a clash, f85639f; `QS.N` on 14 named gaps), X130 (K4a; `algebraicCentre_positionPole` proved, so `NoSurfaceAlgCentre`; e856889; its `ValuationCutoff` renamed `ValuationCutoffQuotient` after a name collision with X129's; `QS.N` on 15 named gaps), X129 (K4a; `logPole_normalized_rows` proved, so `NoLogPoleTX`; 947ee9c; `QS.N` on 16 named gaps), X124 (K4b; `RegularSlope`, `RegularSubwall` proved; 8 of X117's lemmas left, unchanged; 2c82212, the three Frenet modules' cluster-built files copied; `QS.N` now on 17 named gaps), X126 (K2b part one; all four proved; 9e47ceb), X128 (research; `GermPoleCells` ACCEPTED; 30bc93c; at round close its REVIEW proposes an evidence entry for [58f63063]), X127 (K4a; `GermTypeIIFirst`, `NoTransversalTX` proved; `logPole_normalized_rows` ACCEPTED; 6b7e407), X123 (H2; `cubic_rows`, `quartic_rows` proved, so `Hierarchy`, `Bridge`, `QZero` proved; b50f42a, `Hierarchy`'s cluster-built files copied), X101 (compositions), X102 (`Level2`), X104 (kinds 7, 8), X108 (kinds 10, 11; fd4a2b2), X110 (`TCoreOfParts` proved, `TCore` from its parts; 37164cf), X109 (the place lemma, all 14; referee: clause E closed, Lean = b3997828 up to listed differences; ac3c848), X111 (K4a; `PlaceLeaf`, `PlaceShiftTX`, `NoSurfaceOfLeaves` proved, five named lemmas accepted; d98b6c4), X113 (K4b; 18 named lemmas accepted; 950060a), X114 (S2; kinds 9, 13; 4f3d8d6; frozen 10 Dec with the user's go, the three readings as recommended), X115 (CA; Theorem A all proved; b4cc534), X103 (H2; two named lemmas accepted; e22ea84, H04's compiled files from the cluster), X119 (H3; all three proved; 34f4af2), X117 (K4b; 12 named lemmas accepted; be65e94), X120 (kinds 9, 13 soundness proved; 3e34bea), X112 (K3; 2 proved, 7 named lemmas; 6b8fffc), X122 (`GermCellII` proved; 45b22b6), X121 (K4a; `OneSlopeSurface` proved, three of X111's lemmas left; ef9f94b), X116 (M176-a; `GermCellII` proof ACCEPTED by its referee; b411e6e), X105 (`TCoreOfParts`, statement;
  review FAITHFUL; frozen 10 Dec with the user's go, e33842f), X107 (`TopInputs`, so `NOfInputs`).
  The watcher wakes on a launcher's exit; it does not read worktree NOTES.md, so a background task
  (`notes_watch.sh` in the session's scratchpad, lane IDs in `notes_ids.txt` there) wakes on URGENT:/MEMORY:;
  otherwise read the status lines about hourly.
- Next (standing go, now that D1 is merged): K2b part two (`CurveNoPoleI`-`III`), N = 0 (`NineRowsGenericFibre`), X112's
  three D1 lemmas (`no_threefold_over_position_surface`, `lineFactor_coefficients`, `lineFactor_axis`). `QS.N` rests on
  nothing: QS.N PROVED (11 Dec 22:50, X138 merged 17e5eca, local check PASS, standard axioms only; sorry only in
  GenuineRows, Multipoles, QuadrupoleIsC2, off QS.N's tree).
  X138 ended 13:30 at its limit on one `sorry` `certified_collision_rows` (38 finite comparisons = cluster job 32648063)
  and 47 source-filter hits; result.md renamed result_1.md (the launcher stops a lane that has one); continued 13:34 on
  the same thread, 2 h. On 32648063's PASS: copy its six numerical modules into X138's build, INBOX; then X138 asks for
  a cluster `lean/check.sh`.
- Boozer form (the user, 11 Dec): no Lean statement in Boozer coordinates (their regularity at the axis); the user's
  write-up published with the Lean proof explains the translation Boozer form -> (B, u) pair. Points it must cover
  (orchestrator's sketch, unchecked): u = (N d_theta + M d_phi)/(MG); the regularity assumption at the axis; M = 0 and
  iota(0) = N/M fall outside (N).
- After X138's check passes: merge locally, copy X138's 122 modules' build files from `lean_X138` (none imports a module
  swarm changed since 651af31), `lake build --no-build`, then the local check. Then close R20 (`rules/close/`: graph
  merge and record side by side, the record's referee, corrections; Opus agents, fresh context). The user (11 Dec 21:10):
  all of this without asking, once X138's check passes. Opening R21 still needs the user's aim.
- At the round's close (graph merge): X116's REVIEW §4 proposes [29da3975](a) ACCEPTED (exact, wider scope) and
  [b400eeac] (Theorem B_N) ACCEPTED. Process: X116 (`rules/LANE.md`, Codex in a worktree) could not run `swarm/sw sync`
  (read-only Git index, its sandbox); the orchestrator committed its files. Research lanes in worktrees need a fix.
- Cluster: 32663958 (X138/check, `lean/check.sh` at 637b618 in `lean_X138`, 300 GB, 4 h). Caches left: `lean_X134f` (base),
  `lean_X138` (X103, X123, X124, X131, X133 deleted 19:25). The file-count quota filled again at 19:20 (a parallel copy
  `lean_X138c`, abandoned): about 20 emptied `lean_*` worktrees with whole checkouts (36,500 files each) take most of it;
  the user (11 Dec 19:30): yes; all 22 removed at 19:40 (cluster_rm.sh --worktree now takes lean_<ID>). Left: lean_X134f, lean_X138,
  mhd, mhd_m85a, mhd_m85c. Make lane cluster worktrees lean-only (sparse) and remove them at the lane's merge. Preemption: 32663958 restarted twice; `mit_normal` queue to 24 Dec. X138/collision 32648063: the 38 comparisons through the kernel at 36b66af, aggregate
  failed (line 20:55); its six numerical modules import modules X138 changed since, so the final cluster `lean/check.sh`
  rebuilds them (about 2 h; DividedG123 6303 s; job peak 164 GB: ask about 250 GB). X138/branch2 32658500 PASS, copied. Done: 32643526 (X138/branch PASS, 18 modules
  copied into X138's build), 32647930 (X139/cubic FAIL, the lane's own error; X139 merged; `lean_X139` cache deleted). X135 merged 5f16d91 with its cluster modules. Done: 32628646 (X137/rows PASS, copied), 32630462 (X136/rows PASS, copied), 32630946 (X135/r1 PASS, copied), 32631693 (X135/sources PASS, copied), 32633127 (X135/faces PASS, copied), 32632556 (X136/finite PASS, copied). When a lane asks: cluster_out.py, meaning, copy the
  `CurveNoPoleIIICheck*` modules' lib and ir files into X137's worktree, write X137's INBOX). Lane cluster worktrees:
  `git worktree add --no-checkout --detach ../lean_<ID> <commit>`, then in it `git sparse-checkout set --cone lean`
  and `git checkout -q --detach <commit>` (only `lean/`, about 5,200 files instead of 36,500: a whole checkout hit
  "Disk quota exceeded" on 11 Dec 12:15 although scratch is only 16% used, the user; the main `mhd` checkout stays
  not sparse), packages linked, `.lake/config` copied, the build a hard-linked
  copy `cp -al ../../lean_X134f/lean/.lake/build` (24 s, no new files for the file-count limit). Lake rewrites `.trace` and
  `.setup.json` IN PLACE (every other build file gets a new inode): right after `cp -al`, replace the shared ones by private
  copies (`find .lake/build -links +1 \( -name '*.trace' -o -name '*.setup.json' \)`, cp -p + mv; about 9,800 files),
  and let the job refuse to start if any is still shared. (X135b's check had rewritten `CurveNoPoleI`/`TCurve` traces of
  `lean_X134f` and all copies; deleted from `lean_X134f` 11 Dec 14:33.) The base guard (`lake build --no-build`) is then
  optional.
  Copying a lane's cluster-built modules back: only modules whose sources (and imports) have no uncommitted edits in
  the lane's worktree (`git status --short`); otherwise the copy replaces the lane's newer local build (X135, 09:28).
  Until 07:00 no orchestrator job ran. The 30-min check (cron b138d2f9) deleted. The scratch quota filled at
  03:55 (error -122) at only 192 GB used: most likely the file count (a Lean build cache has about 100,000 files). Keep few
  cluster worktrees with a build cache; delete merged lanes' caches (cluster_rm.sh <worktree>/lean/.lake/build). Caches
  kept: `lean_X134f` (the full build at b4dd6b8: the base for the next lanes' cluster checks), lean_X103, X123, X124,
  X131, X133 (their cluster-built modules are in swarm's build; a copy of some in the scratchpad: `hier_art`,
  `frenet_art`, `germpole_art`, `mwg_art`; swarm's build now also holds X134f's whole QS build). Emptied `lean_*` worktrees: removed 11 Dec 19:40 with the user's go (see below). Cluster repo `.git/gc.log` blocks auto-gc (`bad object
  worktrees/lean_X134b/HEAD`). `LEAN_NUM_THREADS` bounds how many modules lake builds side by side: never 1 for a
  build of many modules. check.py fixed (ea32b8d): the axioms file gets the module names as one string. check.py passed a register that
  still held merge-conflict markers (X136's merge): a check for them would help.
- Watcher, restarted after every exit (run_in_background):
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig' bash swarm/ORCH/watch_cluster_local.sh`
- Memory: shares by what is free (the user, 10 Dec); `swarm.slice` still caps all runs at 9 GB together (15 GB
  machine, `swarm/sw` resets it); Lean's `.olean` pages are shared, so real use is below the shares.

## Decisions of the user (standing)

- Codex lane prompts (`swarm/ORCH/codex_lane.sh`) say only what the lane's rules do not (the user, 10 Dec 20:40-21:05):
  read your rules and work as they say, the Codex turn mechanics, the time limit; Lean lanes also the stop conditions
  (their rules have none). No "context nearly used up" (lanes stopped a few minutes after Codex's first automatic
  compaction) and no "do not move on to new questions".
- At most 6 lanes at a time (the user, 10 Dec 19:24; was 4). Cores: blocks 0-3, 4-7, 8-11, 12-15; a fifth lane takes
  16-19 (shared with the orchestrator's short runs), a sixth shares a block. Lean briefs have no brief writer; research and tooling lanes get a brief writer.
- When slots are free, launch the lanes of `rounds/R20/proof_plan.md` without asking (the user, 10 Dec 14:40); new
  lanes outside the plan need the user's go.
- Memory shares follow what is actually free (`free -m`, available), not a fixed 9 GB (the user, 10 Dec).
- Today (10 Dec): every lane on Astra (Codex), research lanes and CA's pilot included (the plan's "Opus" marks are
  overridden); every review (statement referees, proof referees, research referees) on Opus (the user, 10 Dec).
- Proof lanes on Astra (Codex) again from the reset (the user, 9 Dec). Careful reviews by Opus, never Codex. Astra is
  `gpt-6.3-astra` from 11 Dec 23:00 (the user; codex_lane.sh, independent_lane.sh, HOWTO.md).
- Claude agents run as tracked background tasks (Agent tool), not setsid/nohup; only `codex_lane.sh` uses setsid.
- No new certificates through the Python checkers of M152, M155: only the Lean checkers (no M172-a).
- (T0) parked as M166-a. Weyl's lemma lane dropped. PDFs are never committed.
- `pre-squash-swarm` (local branch, large blobs): never push; delete once the user is content.
- Cluster-built artifacts now in swarm's build: `QS.Proofs.Hierarchy*` (from `lean_X123`, 2fc9d6b; a copy in the
  session scratchpad `hier_art/`), `QS.Proofs.Frenet{W30,W31,H04}Check` (from `lean_X124`, 817c279; `frenet_art/`),
  X103's `ChartRowH04Division`, X131's eight `QS.Proofs.GermPole{Early,Late}{za,zb,cb,db}` (79f51c0; `germpole_art/`),
  X133's `QS.Proofs.MovingWallGChecks` (d99bc49; `mwg_art/`). Copying a lane worktree's whole build into swarm overwrites them with stale versions
  (it happened at X124's merge, and at X129's for X124's light `ChartRowAlphabet`, a dependency of the Frenet checks):
  copy lane builds with `cp -a -u --reflink=auto` (only newer files), then copy these again, rebuild the heavy
  modules' imports with `lake build <imports>`, and confirm `lake build --no-build` of the heavy modules.
- Cluster Lean builds: `LEAN_NUM_THREADS` bounds how many modules `lake build` compiles side by side. Never pass
  `LEAN_NUM_THREADS=1` to a build of many modules (it made X106's and X118's full checks serial); set it to the number
  of modules the memory allows at once (memory / peak per module, at most the cores). Use 1 only for one module.
- Merging: lanes' checks cannot see clashes with other lanes. Before a merge, look for added files whose path swarm
  already has (X130's `ValuationCutoff`); after it, the axioms step of `check.sh` on swarm, which imports every module,
  finds clashing declaration names (X130/X131 `Expr.polynomial`). Rename in the lane whose modules are not
  cluster-built.
- Modules too large for the workstation (swarm.slice about 9.2 GB): copy the cluster-built compiled artifacts into
  the workstation's build cache (X103's ChartRowH04Division; X106's large replays) (the user, 10 Dec 17:42, option a).
- X106: a new Astra lane (new ID) continues X106's branch with the referee's four recommendations: C1 rows 0, 3, 6
  tied to the frozen X91 seeds (E1); the 13 real vertex relations now, layer extraction later (E2); M148 Prop 3
  static charts with a homogenized target and the frozen branch checker where it exists, else a soundness lemma;
  the Lean ties E3 (and E4, E5) now, E7 before [fa81b4a3] uses C3 (the user, 10 Dec).

## Cluster (when needed)

- Exclude list for every submission: node1305, node4802, node4803, node4100-c1, node5702-c1, node5800-c1, node2629,
  node2016. Delete there only with `swarm/ORCH/cluster_rm.sh` (`--dry-run` first). Lean v4.36.0 and Mathlib are
  installed there (HOWTO, Lean, Cluster).
- `cluster_out.py` copies the Slurm logs; copy task outputs by hand into `rounds/R20/cluster_out/<lane>_<REQ>/`.
- Scratch file-count limit (about 1M): remove pinned worktrees after their OUT rows (kept: mhd_m85a, mhd_m85c).
  Do not submit PLINE or PUNIV.

## Notes

- Edit `swarm/sw` and any script agents run atomically (write a new file, `mv` it over).
- Take every time from `date` or git. Record a thing before saying it is recorded.
- Open items, tooling backlog and rule suggestions for the user: `rounds/R20/LANES.md`, Open items carried over.
- Next free IDs: M178 (Claude), X110 (Codex), S6 (strategy agents), Q5 (checking agents).
