# Orchestrator working memory

Only the current state, rewritten at every change (`rules/ORCH.md`). Round R17 (`rounds/R17/LANES.md`), opened 5 Dec
22:03 on merge c468a64. Written 7 Dec 01:58.

## Aim of round 17 (the user)

(N) [2f15dd88] is proved. Make its proof understandable, simpler and ready to formalize; geometric routes and insight
first. S2's proof map (`rounds/R17/N_proof_map/`) lists the follow-ups; `FOLLOWUPS.md` there maps them to lanes.

## Now

- **Running** (two lanes and one short continuation):
  - M146 (independent, Fable, cores 14-15; until about 02:00 plus final turn): S2-1, invariant curves and surfaces.
  - M149 (independent, Fable, cores 14-15; until about 02:45 plus final turn): S2-9, periodic orbits at level 5.
  - M151 resumed 01:55 (cores 0-1, at most 30 min) for its referee's five small fixes; no new referee needed.
  - When an independent lane ends: `independent_lane.sh --collect <ID>`, commit, then its referee on its cores.
- **Next, without asking:** S2-5 (valuation lemma, certificate format) once M146's referee has reported (M148's
  has); S2-6 (formalization scoping) after S2-5. Everything else needs the user's go first (below).
- **Ended this round:** S2, M143, M144, M145, M147, M148, M151, X89 (refereed), M150 (stopped, replaced by M151). Their
  merge items are in their REVIEW.md files and in `rounds/R17/LANES.md`.
- **Cores:** 0-1 M151's fixes, 2-13 free, 14-15 M146 and M149, 16-19 the orchestrator's. No cluster jobs.
- **Watcher:** start it at session start and restart it after every exit, without exception:
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig' bash swarm/ORCH/watch_cluster_local.sh`
  (run_in_background).

## Decisions of the user

- New lanes: the standing go covers only S2's follow-ups. Any other new lane (X89-a, X89-b, M145-a, M145-b, a
  referee's or lane's suggestion) needs the user's go before its brief writer starts. A lane whose brief writer
  recommends launching is launched without asking.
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

- Rule suggestions: `rules/INDEPENDENT_LANE.md` should tell lanes to save cited outputs as `.txt`, since
  `.gitignore` ignores `*.out` (M148's outputs are not in git; M148 referee); ORCH.md Models wording (Fable only for
  new, hard research); the scratch file-count limit in CLUSTER.md; RECORD.md's grade source for paused lanes and late
  cluster results; KNOWN_THEOREMS update in rules/close/.
- New lane candidates awaiting the user's go: X89-a, X89-b, M145-a, M145-b, M148-a, M148-b,
  M151-a, M151-b (`rounds/R17/LANES.md`); suggestion of which to start and drop given 7 Dec 02:00.

## Notes

- Next free IDs: M152 (Claude), X90 (Codex), S3 (strategy agents), Q3 (checking agents).
- Desktop applications take about 11 GB of the workstation's memory: check `free -g` before giving memory shares.
