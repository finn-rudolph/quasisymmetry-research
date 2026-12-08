# Orchestrator working memory

Only the current state, rewritten at every change (`rules/ORCH.md`). Round R19 (`rounds/R19/LANES.md`), opened 8 Dec
10:26 on 272597c (after R18's close and S4). Written 8 Dec 14:03.

## Aim of round 19

`rounds/R19/aim.md` (the user, 8 Dec): "Translate the main definitions and statements in the proof of (N) to Lean. No
proofs yet." Agents in the repository read it through `rules/COMMON.md`; independent lanes never get it.

## Now

- **R19 opened** 8 Dec 10:26. The Lean lanes start 9 Dec (the user). Before that, with the user: Lean rules (statements
  first, refereed; big statements written by a lane other than the prover; my proposals: frozen statement files with a
  type check and `#print axioms`, definitions refereed with examples and non-examples, pairing with `statements/`,
  amendments through the statement writer): the user, 8 Dec: rules wait for tomorrow. Lean toolchain installed
  (the user's go): HOWTO, Lean.
- **M166** (the (T0) probe) ENDED 13:54 (`swarm/M166/result.md`): no jumped fibre at any tested stratum point (CLAIM),
  E_0 reduced to jet strata (ARGUMENT). Referee running since 13:55 (Opus xhigh, cores 0-7, 4 GB). Cluster: w1 done (28 tasks unit,
  two primes), w2 NO ANSWER (60 GB cap, both; the user 14:03: no larger rerun), both sent to the referee 13:58; w3 running.
- **R18** closed 7 Dec 22:59; M163 ended and reviewed (`rounds/R19/LANES.md`); S4 ended 09:57
  (`rounds/R19/strategy/strategy.tex`; candidates S4-1 to S4-6). Leftovers and merge items: `rounds/R19/LANES.md`,
  Open items carried over.
- **Cores:** 0-7 M166's referee, 8-15 free, 16-19 the orchestrator's. Cluster: Duo session renewed 10:29. Duo renewed again 13:56. Jobs (`rounds/R19/JOBS.md`): M166/w3 32250328, 32250332 running (12 h
  limits; to the referee when they end); w1, w2 ended.
- **Watcher:** start it at session start and restart it after every exit, without exception:
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig' bash swarm/ORCH/watch_cluster_local.sh`
  (run_in_background).

## Decisions of the user

- New lanes: every new lane needs the user's go before its brief writer starts; a lane whose brief writer recommends
  launching is launched without asking. Dropped by the user: M148-b, M154-a, M151-b, M145-b, M149-a (7 Dec); M148-a, M158-a, M158-b (7 Dec 19:45); M160-b (20:55; revive from M160's REVIEW for a formalization); M149-b closed for R18
  (7 Dec 17:08, after M161's referee). No Lean in R17 or R18 (the user, 7 Dec 17:56).
- Models: Fable only for genuinely new, hard research questions; everything else Opus.
- Literature lanes run in the repository. An independent lane that needs Python gets its tools as an environment in
  its own directory (HOWTO). PDFs are build products, never committed.
- Agents run on the subscription (no API credits), as tracked background tasks (not setsid/nohup, except
  `codex_lane.sh`).
- (T0) (the user, 8 Dec 14:03): no larger rerun of M166/w2; formalize the existing proof of (T); (T0) parked as
  candidate M166-a (revive only with an idea for a uniform argument).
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
  - COMMON.md or LANE.md: lanes take clock times from `date` or git, never estimate (M158, M162, M162-a, M164 recorded times
    that never happened; R18's record writer and referees).
  - REFEREE.md, for conceptual or independent lanes: assess whether and how the results can make (N)'s proof
    simpler and more conceptual, with concrete proposals which parts to build on them, not mainly novelty against
    the repository (the user on M163's referee, 8 Dec).
  - REFEREE.md: number every verdict (the graph merge cites verdicts by number; M151's lettered ones and heading
    verdicts are awkward to cite).
- Lane candidates: `rounds/R18/LANES.md`, Next lanes.

## Notes

- My own practice: take every time from `date` or git, never estimate (I wrote times up to 30 min off on 7 Dec).
- My own practice: before launching a lane, check the reviews that landed since its brief writer started and add what
  bears on it (M149 missed M145's reduction, accepted 3 minutes before M149's launch).
- Next free IDs: M167 (Claude), X90 (Codex), S5 (strategy agents), Q4 (checking agents).
- Desktop applications take about 11 GB of the workstation's memory: check `free -g` before giving memory shares.
