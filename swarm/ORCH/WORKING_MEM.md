# Orchestrator working memory

Only the current state (`rules/ORCH.md`). Current round: R17 (`rounds/R17/LANES.md`), opened 5 Dec 22:03; last merge
c468a64 (R16's close, 5 Dec 21:59). Written 5 Dec 22:1x for the next orchestrator.

## Aim of round 17 (the user, 5 Dec)

(N) [2f15dd88] and (N_sigma) [7f470209] are proved (R16 merge: (T) at h_F != 0 [a282cf5c] via the X78/X83/X84/X86/X88
case tree, plus M142's composition [aaa52484]; real (R5) at h_F != 0 [38754102]). The main goal is now to make the
proof of (N) understandable, simpler and ready to formalize. Geometric routes, simplifications and insight come first;
pressure is not the main goal now (its candidates stay in `rounds/R16/LANES.md`, Next lanes; the user knows).
The user will adjust the wording of the general guidelines (rules) to this goal.

## Now (5 Dec 22:1x)

- **No lanes running. No cluster jobs running.**
- **Proposed to the user, not yet agreed** (the user went to sleep before answering): start candidates 1 (N = 0
  uniformly, Codex astra max) and 2 (proof map of (N), Opus on API credits) with brief writers; candidates 6 and 7 as
  two small referee-sized tasks on API credits; 3-5 after the proof map. Briefs are shown to the user before launch.
  Also proposed earlier: an R17 strategy agent (API credits) once the user has rewritten the guidelines.
- **M141's late referee RUNNING** (API, Opus xhigh, session 5be06515-ffa0-40d7-bc0f-d529eb6f7337 in M141.agent, started
  5 Dec 21:2x, cores 12-15, 3 GB, cap $40; log `swarm/.state/api_M141_late.jsonl`). Task: C17b (p = 17: 944 survivors
  outside X31 and the helical family, `rounds/R16/cluster_out/M141_C17b/C17b2_merged_other.json`) and C19 (p = 19:
  none outside); p-curvature test first; dated addendum to `swarm/M141/REVIEW.md`. It was started as a background task
  of the old orchestrator session: if that session was closed, the process may have died. Check: a `"type":"result"`
  line in the log, `pgrep -fa 5be06515`. If dead without a result: resume it with `claude -p "<continue>" --resume
  5be06515-...` (same env as HOWTO "Agents on API credits"). Its working files (untracked): `swarm/M141/review/late/`,
  `ctl_points.py`, `pcurv_p17*.txt`: commit them with its addendum (check paths, no home paths, sizes < 2 MB).
  Likely cause of the 944: char-p effect (p = 17 close to the 14 coordinates); not evidence until refereed. Its result
  goes to R17's merge; until then C17b stays out of the graph and KNOWN_THEOREMS (the user).
- **After it:** remove cluster worktree mhd_m141b: `git status --short --ignored` there, copy untracked files to
  `out/M141/<REQ>/worktree_scratch/`, `cluster_rm.sh --dry-run --worktree mhd_m141b`, the real run, a NOTE row in
  `rounds/R17/JOBS.md`.
- **Watcher:** start it at session start, and restart it after every exit, without exception (missing one exit cost
  X87 two hours on 5 Dec):
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig' bash swarm/ORCH/watch_cluster_local.sh`
  (run_in_background).
- **Cores now:** 12-15 M141's late referee; 0-11 free; 16-19 the orchestrator's.

## Decisions of the user (5 Dec, after R16's close)

- 9ff16166 stays open; verify later (candidate 7). df5cb0e8 (M141 referee's own lemma, ACCEPTED) stays as is.
- d1f7594a (Question A, flat tubes) stays open until refereed (candidate 6).
- `rules/close/RECORD_REFEREE.md` reads only COMMON.md now (REFEREE.md forbade graph changes). COMMON.md: (AX) line
  removed; the differentiation pitfall added. (N) was never in the rules' big open questions.
- All Claude agents except the orchestrator run on API credits (`swarm/ORCH/HOWTO.md`, "Agents on API credits"; Opus
  5.5, xhigh; caps: referees $40, brief writers $20, graph merge $80; write api:<uuid> into `swarm/.state/<ID>.agent`;
  cost from the last result line of `swarm/.state/api_<ID>.jsonl`; check `apiKeySource: ANTHROPIC_API_KEY` in the
  init line). Launch them as tracked background tasks (run_in_background), never with setsid/nohup: only tracked tasks
  notify on exit. Codex agents outside lanes: HOWTO "Agents that are not lanes" (IDs: one capital letter plus digits,
  `swarm/sw run` refuses others).
- R16 close costs (API): graph merge $27.24, record $3.70 + $6.06, record's referee $22.34.

## Tooling, no lane (from the R16 merge and its referee)

- X81's `diagonal_exact.py` is broken at HEAD (by fdfe005); the graph cites it at a5303ca.
- `swarm/X79/scratch/shear_universal_q.in` is untracked although cited.
- M139's `run_checks.sh` silently skips checks when `angleD_sym_2.pkl` is missing.
- X80's `.sing` scripts have no `quit;`.
- X87's result.md says the exceptional jobs gave no answer; they timed out.
- Fork B's pressure facts lack `depends_on` 5b666e97; the P2 mode at k^2 = 1 may be pinned to the wrong X17 seed
  (906451f7 instead of 05e4f39e): for a referee.
- M132 referee's assert in census_merge.py that all slices carry one twist flag.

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
- The guidelines' wording for the new goal (the user's).

## Notes

- Next free IDs: M143 (Claude), X89 (Codex).
- Do not submit PLINE or PUNIV (M127's referee); cone_M60 skipped (the user).
- Astra lanes in the repository: `codex_lane.sh` (it won't resume while result.md exists: `git mv` result.md to
  result_<n>.md and REVIEW.md to REVIEW_<n>.md first); independent: `independent_lane.sh`.
- `statements/KNOWN_THEOREMS.md`: attach to bare-question independent briefs.
- Outside the repository: `~/Code/lanes/` (independent lanes; `.venv` with numpy, scipy, sympy, mpmath, python-flint;
  no SDP solver).
