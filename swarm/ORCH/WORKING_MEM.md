# Orchestrator working memory

Only the current state (`rules/ORCH.md`). Current round: R17 (`rounds/R17/LANES.md`), opened 5 Dec 22:03; last merge
c468a64 (R16's close, 5 Dec 21:59). Written 6 Dec 21:1x.

## Aim of round 17 (the user, 5 Dec)

(N) [2f15dd88] and (N_sigma) [7f470209] are proved (R16 merge: (T) at h_F != 0 [a282cf5c] via the X78/X83/X84/X86/X88
case tree, plus M142's composition [aaa52484]). The main goal now: make the proof of (N) understandable, simpler and
ready to formalize. Geometric routes, simplifications and insight first; pressure is not the main goal now (its
candidates stay in `rounds/R16/LANES.md`, Next lanes). The user removed COMMON.md's "Current big open questions"
(finite-stage statements, obsolete), 6 Dec.

## Now (6 Dec 21:1x)

- **S2 ENDED** (6 Dec 21:24): proof map `rounds/R17/N_proof_map/proof_map.pdf` (8 pages). No gap; soft spots: the
  level-5 rows ([c0286807], grade none, checked at 7 points), sample-only second engines, cofactors not stored.
  About 140 pages as written; X89 would cut to 75-110. Its 9 follow-ups are the Next lanes (S2-1 ... S2-9). To the
  user for a decision on which to start.
- **X89 ENDED** (referee 23:33): N = 0 ACCEPTED (exact) at every complex profile. For the merge: [866bc8b6] proved,
  [30ee138c] missing shrinks to surfaces, a second proof of [a282cf5c]'s threefold half, [bd5c8b3e] (IV)/(V)
  superseded for dominant S, [29f45d4d](b) moot (`swarm/X89/REVIEW.md`). Told M151 at launch.
- **M148** (independent lane, Fable xhigh, cores 10-13, 1.5 GB; started 6 Dec 22:36, until 01:36 plus the final
  turn): S2-3, geometric dominance; rows copied into `~/Code/lanes/M148/rows`. When it ends: `--collect M148`, then
  its referee.
- **M143 ENDED** (referee 21:37): Question A answered yes, ACCEPTED. For the merge: [d1f7594a] proved, the new
  local-form fact, and [79ea58dd]'s citation (M126 Theorem 3, not 4; also `swarm/X80/REVIEW.md` l. 74, 149). Its
  pressure proposal is parked in LANES.md.
- **M144 ENDED** (referee 21:37): for the merge, supersede [9ff16166] by the split (F) proved, (L) open, (D) open, with
  the referee's amendments; the new Killing-circle result (closed axis, W h_F != 0, no ellipticity) ACCEPTED; (T) at
  h_F = 0 => (D) in outline. Asked the user: a tracked open fact for closed axes with W = 0? M146's brief writer told
  to assess h_F = 0 as a secondary aim (the user decides).
- **M145 ENDED** (referee 22:42): `hierarchy.md` ACCEPTED (exact), second engine by the referee; for the merge:
  [c0286807] ACCEPTED (exact), new evidence on [64f35a61], a genuine-rows fact, notes on [7f4c1a9f], [a282cf5c]
  (`swarm/M145/REVIEW.md`). The soft spot of S2's map is gone.
- **M146** (independent lane, `independent_lane.sh`, Fable xhigh, cores 14-15, 2 GB; started 6 Dec 21:57, until 01:57
  plus the final turn): S2-1, invariant curves and surfaces; rows copied into `~/Code/lanes/M146/rows` (hashes as in
  BRIEF_NOTES). When it ends: `--collect M146`, then its referee.
- **M147 ENDED** (referee 22:26): composition ACCEPTED, stronger form ACCEPTED, (T) at h_F = 0 => (D) ACCEPTED as
  an implication (upgrades M144 v5). Merge items A-F in `swarm/M147/REVIEW.md`; also "twelve constants" wording in
  [4033d044], [c398917b]; and [d5aef20e]'s consistency remark needs R0 = 0 on the chart (M150's brief writer).
- **M149** (independent, Fable, cores 14-15, 1.5 GB; started 12-06 22:45, 4 h): S2-9, periodic orbits at level 5.
  M146, M148, M149: `--collect`, then the referee, when they end.
- **M150 STOPPED** (the user, 22:52), collected into `swarm/M150/lane/` (rows, source_rows, refs not committed: copies
  of tracked files); no referee (replaced). **M151** (lane, Agent tool, Opus xhigh, cores 0-1, 1 GB, web; started 12-06 23:39, 3 h): S2-8 in the repository;
  the user added: list open points where no source was accessible.
- **Not now (the user, 6 Dec):** candidate C (fresh independent geometric lane, the orchestrator's own idea) dropped;
  M141's follow-ups parked.
- **Watcher:** start it at session start, and restart it after every exit, without exception:
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig' bash swarm/ORCH/watch_cluster_local.sh`
  (run_in_background).
- **Cores now:** 0-1 M151, 2-9 free, 10-13 M148, 14-15 M146, M149 (shared), 16-19 the orchestrator's.
- No cluster jobs. Worktree mhd_m141b removed 6 Dec (NOTE row in `rounds/R17/JOBS.md`).

## Decisions of the user

- 6 Dec 23:43 (the user, before sleeping): the standing go covers only S2's proof-map follow-ups (left: S2-5 once
  S2-1 and S2-3 have their referees' verdicts; S2-6 after S2-5). Any other new lane (X89-a, X89-b, M145-a, M145-b,
  a referee's or lane's suggestion) needs the user's go **before its brief writer starts**. Launching a lane whose
  brief writer recommends it stays allowed without asking.
- 6 Dec: Fable only for genuinely new, hard research questions; everything else Opus (M147, M151 moved to Opus).
- 6 Dec, later: PDFs are build products, never committed. No opt-in sandbox setting for the venv: an independent lane
  that needs Python gets its tools as an environment in its own directory (HOWTO). Literature lanes run in the
  repository, not independent (M150 stopped, M151 instead).
- 6 Dec: launch a lane without showing the brief to the user when its brief writer recommends launching. When a lane
  slot frees, pick an open follow-up of S2's proof map and start a lane on it; keep
  `rounds/R17/N_proof_map/FOLLOWUPS.md` (follow-up -> lane ID) current. The merge adds a tracked open fact for closed
  axes with W = 0. M146: h_F = 0 as a secondary aim if its brief writer finds it cheap (the user: fine).
- Agents run on the normal subscription again (6 Dec); no API credits.
- 9ff16166 stays open (candidate 7, later). df5cb0e8 (M141 referee's own lemma, ACCEPTED) stays as is. d1f7594a
  (Question A, flat tubes) stays open until refereed (candidate 6, later).
- Launch agents as tracked background tasks, never with setsid/nohup for agents outside `codex_lane.sh`: only tracked
  tasks notify on exit. Codex agents outside lanes: HOWTO "Agents that are not lanes" (IDs: one capital letter plus
  digits).

## Tooling, no lane (from the R16 merge and its referee)

- M142's interface check had never run (`swarm/sw run` rejected its ID); M147's brief writer ran it, it passes.

- X81's `diagonal_exact.py` is broken at HEAD (by fdfe005); the graph cites it at a5303ca.
- `swarm/X79/scratch/shear_universal_q.in` is untracked although cited.
- M139's `run_checks.sh` silently skips checks when `angleD_sym_2.pkl` is missing.
- X80's `.sing` scripts have no `quit;`.
- X87's result.md says the exceptional jobs gave no answer; they timed out.
- Fork B's pressure facts lack `depends_on` 5b666e97; the P2 mode at k^2 = 1 may be pinned to the wrong X17 seed
  (906451f7 instead of 05e4f39e): for a referee.
- M132 referee's assert in census_merge.py that all slices carry one twist flag.
- M141 addendum: census briefs need the lift test with controls; census.sh should log the jets pickle's sha256.

## Cluster housekeeping

- Exclude list for every submission: node1305, node4802, node4803, node4100-c1, node5702-c1, node5800-c1, node2629,
  node2016 (in `rules/CLUSTER.md` and the drivers).
- Scratch has a file-count limit (about 1M files) besides the 1 TB; each pinned worktree is about 26k files: once a
  job's OUT row is written, copy untracked job files to out/<lane>/<job>/worktree_scratch and remove the worktree
  (`cluster_rm.sh --worktree`, `--dry-run` first). Kept: mhd_m85a, mhd_m85c (cached core files).
- `cluster_out.py <lane>/<REQ> <jobs>` drafts the OUT row; rerun with `--meaning "..." --append` to write it.
- Char-p pitfall for mod-p jet censuses: p well above the number of coordinates.

## Open for the user

- Rule suggestions (theirs to apply): the scratch file-count limit in CLUSTER.md; RECORD.md's grade source for paused
  lanes and late cluster results; KNOWN_THEOREMS update in rules/close/.

## Notes

- Next free IDs: M152 (Claude), X90 (Codex; X89 taken by "N = 0 uniformly"), S3 (strategy agents), Q3 (checking agents).
- Do not submit PLINE or PUNIV (M127's referee); cone_M60 skipped (the user).
- Astra lanes in the repository: `codex_lane.sh` (it won't resume while result.md exists: `git mv` result.md to
  result_<n>.md and REVIEW.md to REVIEW_<n>.md first); independent: `independent_lane.sh`.
- `statements/KNOWN_THEOREMS.md`: attach to bare-question independent briefs.
- Outside the repository: `~/Code/lanes/` (independent lanes; `.venv` with numpy, scipy, sympy, mpmath, python-flint;
  no SDP solver).
- Workstation memory: desktop applications took about 11 GB on 6 Dec 21:05 (3 GB free, 5 GB cache); check `free -g`
  before giving memory shares.
