# Orchestrator working memory

Only the current state, rewritten at every change (`rules/ORCH.md`). Round R18 (`rounds/R18/LANES.md`), opened 7 Dec
15:38 on merge 032ceac (R17's close). Written 7 Dec 19:23.

## Aim of round 18

`rounds/R18/aim.md` (the user's words; agents in the repository read it through `rules/COMMON.md`, independent lanes
never get it).

## Now

- **Running (the user's go 16:17):** M155-a ended 16:30 (4534478); its referee's addendum (16:40): the checker is ACCEPTED.
  **M158** = S3-1 (cone table) ENDED 17:48; REFEREE 19:15: the curve case split at h_F != 0
  ACCEPTED, independently re-derived; nothing wrong (`swarm/M158/REVIEW.md`); new candidates M158-a, M158-b. **M160** = S3-3 (fewest rows) ENDED 17:44; REFEREE 18:21: all eight verdicts ACCEPTED or as
  graded, nothing in the graph wrong (`swarm/M160/REVIEW.md`); new candidates M160-a, M160-b. Then X89-a (the user: after M160) and the M148-a decision. M159 = S3-2: its referee (16:55) rejects the brief writer's
  negative reading (the profile acts by a coordinate change, CLAIM); ended without a lane: fold the readings into X89-a (referee's
  addendum 17:10 agrees); X89-a and M148-a back on the candidate list: X89-a waits
  for M160 (the user); M148-a to decide after M160. **M162** = S3-7 (meaning of g and k; the user's go 17:38): lane RUNNING since 18:09, Opus xhigh, cores 4-7, 2 GB, 3 h
  (`swarm/.state/M162.agent`); the brief writer recommended launch. **M163** (conceptual (T), independent; the user's go 17:56): lane RUNNING since 19:23, Fable xhigh, cores
  12-15, 3 GB, 6 h (the user's choice, over ORCH.md's 5 h); ends about 01:38 with grace; then `--collect`, referee. M161 = S3-4 ended without a brief; its referee (17:00): no level-4 identity of
  S3's form at any degree (exact); M149-b open only in variants and at level 5; closed by the user (17:08).
- **S3** ended 16:09 (`rounds/R18/strategy/strategy.tex`). Dropped by the user: M149-a; parked: M151-a; absorbed:
  M155-c, M145-a. Closed by the user: M149-b. Waiting: S3-6.
- **Cores:** 0-3 free, 4-7 M162, 8-11 free, 12-15 M163, 16-19 the orchestrator's. No cluster jobs; ssh to the cluster needs a Duo session.
- **Watcher:** start it at session start and restart it after every exit, without exception:
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig' bash swarm/ORCH/watch_cluster_local.sh`
  (run_in_background).

## Decisions of the user

- New lanes: every new lane needs the user's go before its brief writer starts; a lane whose brief writer recommends
  launching is launched without asking. Dropped by the user: M148-b, M154-a, M151-b, M145-b, M149-a (7 Dec); M149-b closed for R18
  (7 Dec 17:08, after M161's referee). No Lean in R17 or R18 (the user, 7 Dec 17:56).
- Models: Fable only for genuinely new, hard research questions; everything else Opus.
- Literature lanes run in the repository. An independent lane that needs Python gets its tools as an environment in
  its own directory (HOWTO). PDFs are build products, never committed.
- Agents run on the subscription (no API credits), as tracked background tasks (not setsid/nohup, except
  `codex_lane.sh`).
- Parked: M141's follow-ups; pressure candidates (`rounds/R16/LANES.md`).
- T-a (Singular runner, tooling) is not for the strategy agent.

## Tooling backlog, no lane

- X81's `diagonal_exact.py` broken at HEAD (by fdfe005); the graph cites it at a5303ca.
- `swarm/X79/scratch/shear_universal_q.in` untracked although cited.
- M139's `run_checks.sh` silently skips checks when `angleD_sym_2.pkl` is missing.
- X80's `.sing` scripts lack `quit;`. X87's result.md says the exceptional jobs gave no answer; they timed out.
- Fork B's pressure facts lack `depends_on` 5b666e97; the P2 mode at k^2 = 1 may be pinned to the wrong X17 seed
  (906451f7 instead of 05e4f39e): for a referee.
- qslib: a helper for M146's "finishing modulo p" lemma (unit ideal mod p plus an exact zero-dimensional Gröbner
  basis gives a proof over Q; M146 referee).
- qslib: a shared exact printer (M151's `xl`) with a float guard (M151 referee).
- `swarm/.gitignore`: `*/scratch/` ignores only `swarm/<ID>/scratch`, not deeper ones such as `swarm/<ID>/brief/scratch`
  (M160's brief writer).
- `qslib.singular.run`: its `max_rss_gb` watchdog polls and can be overshot (M160's 2.96 GB peak under a 2 GB share);
  only `sw run`'s SW_MEM_GB cgroup cap is hard (M160 referee).
- `swarm/sw`: SW_MEM_GB accepts only whole numbers (M155 referee); `sw changed <ID>` refuses without BRIEF.md, so a
  no-brief outcome leaves the ID half-registered (M157's brief writer).
- census_merge.py: assert that all slices carry one twist flag (M132 referee). census.sh: log the jets pickle's sha256;
  census briefs need the lift test with controls (M141 addendum).

## Cluster

- Exclude list for every submission: node1305, node4802, node4803, node4100-c1, node5702-c1, node5800-c1, node2629,
  node2016.
- Scratch has a file-count limit (about 1M files); a pinned worktree is about 26k files: after a job's OUT row, copy
  untracked job files to out/<lane>/<job>/worktree_scratch and remove the worktree (`cluster_rm.sh --worktree`,
  `--dry-run` first). Kept: mhd_m85a, mhd_m85c.
- `cluster_out.py <lane>/<REQ> <jobs>` drafts the OUT row; `--meaning "..." --append` writes it.
- Char-p pitfall for mod-p jet censuses: p well above the number of coordinates. Do not submit PLINE or PUNIV.

## Open for the user

- Rule suggestions:
  - COMMON.md: agents cannot wait in the foreground beyond about 180 s (the harness moves the command to the
    background; M155 referee); wait on a PID, never with a `pgrep -f` loop (it matches itself; M155's lane hung so).
  - `rules/INDEPENDENT_LANE.md`: save cited outputs as `.txt`, since `.gitignore` ignores `*.out`, `*.log`, `*.pkl`
    (M148's and M149's cited outputs are not in git; their referees).
  - ORCH.md Models wording (Fable only for new, hard research); the scratch file-count limit in CLUSTER.md;
    RECORD.md's grade source for paused lanes and late cluster results.
  - BRIEF_INDEPENDENT.md: allow an "origin" section in a statement when the problem asks for a reformulation in
    natural terms (M163's brief writer added Part B against the rule).
  - REFEREE.md: number every verdict (the graph merge cites verdicts by number; M151's lettered ones and heading
    verdicts are awkward to cite).
- Lane candidates: `rounds/R18/LANES.md`, Next lanes.

## Notes

- My own practice: take every time from `date` or git, never estimate (I wrote times up to 30 min off on 7 Dec).
- My own practice: before launching a lane, check the reviews that landed since its brief writer started and add what
  bears on it (M149 missed M145's reduction, accepted 3 minutes before M149's launch).
- Next free IDs: M164 (Claude), X90 (Codex), S4 (strategy agents), Q3 (checking agents).
- Desktop applications take about 11 GB of the workstation's memory: check `free -g` before giving memory shares.
