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

- Lanes (Astra xhigh, max 3 turns; launcher PID in `swarm/.state/<ID>.pid`; worktree `~/Code/mhd_wt/<ID>`):
  - X103 (H2) ENDED 17:00: `ChartIdentities`, `BridgeOfHierarchy` proved; `Hierarchy` (so `Bridge`) rests on two named
    sorry lemmas `QS.Hierarchy.ResidualSeries.cubic_rows`, `quartic_rows`. Full check PASS on the cluster at d563e3d
    (job 32558584, OUT 42c75a8); no Lean change after d563e3d. Opus proof referee: both lemmas ACCEPTED as named gaps
    (REVIEW committed 1867d29 on branch X103); data and defs feed only proofs. Merge BLOCKED on memory: swarm.slice
    caps all runs at about 9.2 GB, ChartRowH04Division took 10.4 GB (default threads), so after the merge no local
    check (swarm's or a lane's) could build it. Measured (job 32562688, OUT c7c164f): 10.5 GB with 1 or 4 threads.
    Asked the user 17:30: (a) import the cluster-built artifacts of the chart modules into the workstation cache
    (recommended), (b) one local build with swarm.slice raised once, (c) merge checks on the cluster from now on. Branch X103 on origin at d563e3d; cluster worktree `lean_X103`.
  - X106 (D1, data) ENDED 16:17 (context limit; 245 acceptance statements, 410 data modules, 84 MB; 38 kernel-checked).
    Merge waits for: (1) cluster full check job 32556186 at 6f6098a (X106/full_check, 4 cores, 64 GB, 8 h; when it
    ends: `cluster_out.py X106/full_check 32556186`, meaning); (2) the light referee's edits: REVIEW (18fd25c on branch X106) has
    NOT FAITHFUL items (C1 rows 0/3/6, vertex sums, M164 steps 1, 4) and edits E1-E8; ambiguities 1-4 asked of the
    user 16:40; then an edit lane from branch X106 (D1 continued), a short re-review, the freeze (user's go). Merge check: not on the workstation
    (three modules need about 7 GB alone): take the cluster check at the merged commit's Lean, or rerun it there.
    Earlier cluster replays: 32550352, 32549735 (OUT 16ccc47). Cluster worktrees `lean_X106` (6f6098a), `lean_X106b`.
  - X115 (CA: `CertA2`-`CertA4`, `EightRowsAreFour`; pilot first) cores 0-3, 4 GB, from 17:24, 3 h (stop about 20:39).
  - X112 (K3: `ThreefoldDimension`, `ThreefoldDominance`, then four more) cores 12-15 (shared with X106's referee,
    which has ended), 3 GB, from 16:21, 4 h (stop about 20:36).
  - X114 (S2) ENDED 17:25: kinds 9, 13 as draft statements with kernel-checked witnesses; designs for kind 10
    (mixed mode) and 12. Opus light referee (Agent, since 17:29, cores 8-11) writes `swarm/X114/REVIEW.md`; then
    edits if any, the freeze (user's go), merge.
  Ended and merged: X101 (compositions), X102 (`Level2`), X104 (kinds 7, 8), X108 (kinds 10, 11; fd4a2b2), X110 (`TCoreOfParts` proved, `TCore` from its parts; 37164cf), X109 (the place lemma, all 14; referee: clause E closed, Lean = b3997828 up to listed differences; ac3c848), X111 (K4a; `PlaceLeaf`, `PlaceShiftTX`, `NoSurfaceOfLeaves` proved, five named lemmas accepted; d98b6c4), X113 (K4b; 18 named lemmas accepted; 950060a), X105 (`TCoreOfParts`, statement;
  review FAITHFUL; frozen 10 Dec with the user's go, e33842f), X107 (`TopInputs`, so `NOfInputs`).
  The watcher wakes on a launcher's exit; it does not read worktree NOTES.md, so a background task
  (`notes_watch.sh` in the session's scratchpad, lane IDs in `notes_ids.txt` there) wakes on URGENT:/MEMORY:;
  otherwise read the status lines about hourly.
- Next from the plan when a slot frees (standing go): H3 (after X103's `Hierarchy`), K2b (after D1; its brief: clause P of b3997828 has no Lean form, `CurveNoPoleI` and `CurveNoPoleIII` must supply it, X109 REVIEW);  M176-a as X116 (research on Astra; `GermCellII` is on `QS.N`'s tree since X111's merge): Opus brief writer running since 17:27 (cores 4-7, writes `swarm/X116/BRIEF.md`); then launch with `CODEX_RULES=rules/LANE.md`, cores 4-7, 3 h; a research referee (Opus, `rules/REFEREE.md`) at its end. Not in any lane table: `NineRowsGenericFibre` (N = 0, M165 n0.tex Theorem 1, C1-C8), now on `TCore`'s path; the plan's Order line says N = 0 waits for D1 (X106) and S2 (kind 9): add it as a lane after them. All on Astra today (the user).
- Cluster: no jobs (10 Dec 13:55: M173/p2_big 32445039 timed out, comparison only, OUT row 07dd79a). Reachable
  at 13:54 without asking for Duo.
- Watcher, restarted after every exit (run_in_background):
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig' bash swarm/ORCH/watch_cluster_local.sh`
- Memory: shares by what is free (the user, 10 Dec); `swarm.slice` still caps all runs at 9 GB together (15 GB
  machine, `swarm/sw` resets it); Lean's `.olean` pages are shared, so real use is below the shares.

## Decisions of the user (standing)

- At most 4 lanes at a time. Lean briefs have no brief writer; research and tooling lanes get a brief writer.
- When slots are free, launch the lanes of `rounds/R20/proof_plan.md` without asking (the user, 10 Dec 14:40); new
  lanes outside the plan need the user's go.
- Memory shares follow what is actually free (`free -m`, available), not a fixed 9 GB (the user, 10 Dec).
- Today (10 Dec): every lane on Astra (Codex), research lanes and CA's pilot included (the plan's "Opus" marks are
  overridden); every review (statement referees, proof referees, research referees) on Opus (the user, 10 Dec).
- Proof lanes on Astra (Codex) again from the reset (the user, 9 Dec). Careful reviews by Opus, never Codex.
- Claude agents run as tracked background tasks (Agent tool), not setsid/nohup; only `codex_lane.sh` uses setsid.
- No new certificates through the Python checkers of M152, M155: only the Lean checkers (no M172-a).
- (T0) parked as M166-a. Weyl's lemma lane dropped. PDFs are never committed.
- `pre-squash-swarm` (local branch, large blobs): never push; delete once the user is content.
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
