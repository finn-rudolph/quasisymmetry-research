# Orchestrator working memory

Only the current state, rewritten at every change (`rules/ORCH.md`). Round R17 (`rounds/R17/LANES.md`), opened 5 Dec
22:03 on merge c468a64. Written 7 Dec 09:22.

## Aim of round 17 (the user)

(N) [2f15dd88] is proved. Make its proof understandable, simpler and ready to formalize; geometric routes and insight
first. S2's proof map (`rounds/R17/N_proof_map/`) lists the follow-ups; `FOLLOWUPS.md` there maps them to lanes.

## Now

- **Running:** brief writers since 08:20 (the user's go, 7 Dec; agent IDs in `swarm/.state/<ID>-brief.agent`).
  Launch each lane when its brief writer recommends; before launch, check reviews that landed meanwhile.
  - M154 = M146-a: one argument for curves and surfaces at t = 0, with the h_F = 0 option (X89-b). Planned: in the
    repository, Fable xhigh, cores 0-5, 4 GB, 4 h.
  - M155 = M152-a: LANE RUNNING since 09:20 until 13:20 (Opus xhigh, cores 6-11, 3 GB); `swarm/.state/M155.agent`.
    The remaining certificates, in a copy of the checker. Then its referee.
  - M156 = M153-a: LANE RUNNING since 08:48 until 10:48 (Opus xhigh, cores 12-13, 1 GB); `swarm/.state/M156.agent`.
    The C^k composition text. Then its referee.
- **Ended this round:** S2, M143, M144, M145, M146, M147, M148, M149, M151, M152, M153, X89 (refereed);
  M150 (stopped, replaced by M151). Merge items are in the REVIEW.md files and in `rounds/R17/LANES.md`.
- **Cores:** 0-5 M154, 6-11 M155, 12-13 M156, 14-15 free, 16-19 the orchestrator's. No cluster jobs.
- **Watcher:** start it at session start and restart it after every exit, without exception:
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig' bash swarm/ORCH/watch_cluster_local.sh`
  (run_in_background).

## Decisions of the user

- New lanes: every new lane needs the user's go before its brief writer starts; a lane whose brief writer recommends
  launching is launched without asking. Dropped by the user: M148-b (7 Dec). No Lean this round (7 Dec).
- Models: Fable only for genuinely new, hard research questions; everything else Opus.
- Literature lanes run in the repository. An independent lane that needs Python gets its tools as an environment in
  its own directory (HOWTO). PDFs are build products, never committed.
- Agents run on the subscription (no API credits), as tracked background tasks (not setsid/nohup, except
  `codex_lane.sh`).
- Parked: M141's follow-ups; pressure candidates (`rounds/R16/LANES.md`).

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
  - `rules/INDEPENDENT_LANE.md`: save cited outputs as `.txt`, since `.gitignore` ignores `*.out`, `*.log`, `*.pkl`
    (M148's and M149's cited outputs are not in git; their referees).
  - ORCH.md Models wording (Fable only for new, hard research); the scratch file-count limit in CLUSTER.md;
    RECORD.md's grade source for paused lanes and late cluster results; KNOWN_THEOREMS update in rules/close/.
- Other lane candidates (`rounds/R17/LANES.md`): X89-a, X89-b, M145-a, M145-b, M148-a, M149-a, M151-a, M151-b, T-a
  (Singular runner, tooling); M153-b parked (no Lean this round).

## Notes

- My own practice: before launching a lane, check the reviews that landed since its brief writer started and add what
  bears on it (M149 missed M145's reduction, accepted 3 minutes before M149's launch).
- Next free IDs: M157 (Claude), X90 (Codex), S3 (strategy agents), Q3 (checking agents).
- Desktop applications take about 11 GB of the workstation's memory: check `free -g` before giving memory shares.
