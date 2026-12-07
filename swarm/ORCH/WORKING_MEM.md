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

- **S2** (strategy agent, not a lane; Agent tool, Opus xhigh, cores 14-15, 1 GB; started 6 Dec 21:07): short LaTeX
  proof map of (N) in `rounds/R17/N_proof_map/` (statements, TikZ implication diagram, hand vs. computer, length
  estimate, simplification potential, literature suspicions without searching, ranked follow-ups). Prompt written by
  the orchestrator from the user's instructions; no brief writer. When it ends: show the user, commit its directory.
- **X89** (lane, Astra max via `codex_lane.sh`, CODEX_EFFORT=max, CODEX_HOURS=5; cores 0-13, 6 GB; started 6 Dec
  21:21): N = 0 uniformly (brief `swarm/X89/BRIEF.md`; the brief writer's first test: fibre empty in 16 cases mod p,
  the obstruction at q0). Expect fewer, profile-free certificates rather than a hand proof (told the user). Referee
  when it ends (`rules/REFEREE.md`, cores 0-13).
- **Q1, Q2** (checking agents, not lanes; Agent tool, Opus xhigh, cores 14-15 shared with S2, 1 GB each; started 6 Dec
  21:14): candidates 6 (Question A on flat tubes [d1f7594a]) and 7 ([9ff16166]); prompts and REVIEW.md in
  `rounds/R17/check_question_A/`, `rounds/R17/check_9ff16166/`. **They become lanes (the user, 6 Dec):** when each
  ends, before its referee: `git mv` its directory to `swarm/M143/` (Q1) or `swarm/M144/` (Q2), PROMPT.md to BRIEF.md,
  its REVIEW.md to result.md, its review/ to work/ (the referee writes REVIEW.md and review/); a row in the lanes
  table; then the usual lane referee (`rules/REFEREE.md`) on cores 14-15.
- **Not now (the user, 6 Dec):** candidate C (fresh independent geometric lane, the orchestrator's own idea) dropped;
  M141's follow-ups parked.
- **Watcher:** start it at session start, and restart it after every exit, without exception:
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig' bash swarm/ORCH/watch_cluster_local.sh`
  (run_in_background).
- **Cores now:** 0-13 X89, 14-15 S2, Q1, Q2 (reading), 16-19 the orchestrator's.
- No cluster jobs. Worktree mhd_m141b removed 6 Dec (NOTE row in `rounds/R17/JOBS.md`).

## Decisions of the user

- Agents run on the normal subscription again (6 Dec); no API credits.
- 9ff16166 stays open (candidate 7, later). df5cb0e8 (M141 referee's own lemma, ACCEPTED) stays as is. d1f7594a
  (Question A, flat tubes) stays open until refereed (candidate 6, later).
- Launch agents as tracked background tasks, never with setsid/nohup for agents outside `codex_lane.sh`: only tracked
  tasks notify on exit. Codex agents outside lanes: HOWTO "Agents that are not lanes" (IDs: one capital letter plus
  digits).

## Tooling, no lane (from the R16 merge and its referee)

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

- Next free IDs: M145 (Claude; M143, M144 reserved for Q1, Q2), X90 (Codex; X89 taken by "N = 0 uniformly"), S3 (strategy agents), Q3 (checking agents).
- Do not submit PLINE or PUNIV (M127's referee); cone_M60 skipped (the user).
- Astra lanes in the repository: `codex_lane.sh` (it won't resume while result.md exists: `git mv` result.md to
  result_<n>.md and REVIEW.md to REVIEW_<n>.md first); independent: `independent_lane.sh`.
- `statements/KNOWN_THEOREMS.md`: attach to bare-question independent briefs.
- Outside the repository: `~/Code/lanes/` (independent lanes; `.venv` with numpy, scipy, sympy, mpmath, python-flint;
  no SDP solver).
- Workstation memory: desktop applications took about 11 GB on 6 Dec 21:05 (3 GB free, 5 GB cache); check `free -g`
  before giving memory shares.
