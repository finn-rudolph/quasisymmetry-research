# Orchestrator working memory

Only the current state (`rules/ORCH.md`). Current round: R16 (`rounds/R16/LANES.md`), opened 3 Dec 21:22; last merge
39d6525 (R15's close).

## Aim of round 16

Certificate-free mechanisms instead of more dense certificates (`rounds/R16/STRATEGY.md`, Fable, not refereed; its own
ideas are labelled heuristic). The only non-exact input of Theorem 1 [c288533e] is (AX)(i) [f785685f], CLAIM mod two
primes; the dense jet route to an exact (AX)(i) is a NO-GO (M138, refereed). Stop list: dense (AX)(i) certificates
(incl. CERTH), memory-capped top eliminations, census primes, (AX_p) slices, exact polishing. The user hopes for
certificate-free proofs.

First wave (agreed 4 Dec 07:5x):
- **M139:** P1 a, the area condition, independent, Fable xhigh; KNOWN_THEOREMS + X77's result and table; angle: the
  strategy's first step (Gauss and Ricci on whole tori); cores 0-3, 2 GB, 4 h.
- **X80:** P1 b, the same question, independent, Astra max (`LANE_EFFORT=ultra`); KNOWN_THEOREMS only; no angle; cores
  4-7, 2 GB, 4 h.
- **M140:** P2, signed identities on the axis, repository, Opus xhigh; cores 8-11, 3 GB, 4 h.
- **X81:** P4, Q6's direction-field system, repository, Astra xhigh; cores 12-15, 2 GB, 4 h.

Second wave (later, with the user): P3 (T) after a referee-style reading of X78's C7/C8; P5 pressure; X72's tokamak
neighbourhood. Small tasks from STRATEGY.md Sec. 6: referee checks (candidate 9), candidate 6's line as a cluster
request, S4 by hand, X72's write-up, P6's map.

## Now (4 Dec)

- **M140 RUNNING** since 4 Dec 08:35 (Opus, cores 8-11, 3 GB, 4 h; brief: the strategy's LP test is vacuous, replaced by Z_J).
- **X81 RUNNING** since 4 Dec 08:40 (Astra xhigh, cores 12-15, 2 GB, 4 h; lead: X19's k^2 = 1/11 profile directions).
- **Brief writer** (Opus, background): M139 + X80 (one writer, cores 0-7) running. When they
  return: read the briefs critically, show the user, launch per ORCH step 3.
- Launch: M139 `LANE_EFFORT=xhigh swarm/ORCH/independent_lane.sh M139 claude 0-3 2048 4`; X80
  `LANE_EFFORT=ultra swarm/ORCH/independent_lane.sh X80 codex 4-7 2048 4`; M140 Agent tool (opus), prompt "You are lane
  M140 ... Read `rules/LANE.md`. Cores 8-11. Time limit 4 h from <start>." (+ memory share; worktree if it edits shared
  code); X81 `CODEX_HOURS=4 CODEX_EFFORT=xhigh setsid nohup swarm/ORCH/codex_lane.sh X81 12-15 >/dev/null 2>&1 & disown`.
  Record each agent ID in `swarm/.state/<ID>.agent`; core files are written. Removed from Next lanes when launched: X77
  follow-up (2) (with M139/X80).
- **Memory shares** (9 GB in all): while brief writers run, 3 GB each; with all lanes: M139 2, X80 2, M140 3, X81 2.
- **Late referees pending:** M132 C61t (r0 done: 1786 non-Killing survivors, all fail Hurwitz order 14 or 16; r32
  31467305, r96 31467306 running) with C53t: rerun `swarm/M132/review/addendum3/survivors_indep.py`, M136's W filter;
  M136 S1R3 (31469747 at 65537 running; 65521 OOM): an addendum; M138 HPROBESEQ (D_H >= 34): a short addendum to
  `swarm/M138/REVIEW.md` (start when agent memory is free).
- **Watcher:** background task of this session; restart it after every exit:
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig' bash swarm/ORCH/watch_cluster_local.sh`

## Cluster housekeeping

- Exclude list for every submission: node1305, node4802, node4803, node4100-c1, node5702-c1, node5800-c1, node2629
  (node2629 kills jobs at once; not yet in `rules/CLUSTER.md`).
- Scratch has a file-count limit (about 1M files) besides the 1 TB; each pinned worktree is about 26k files: once a
  job's OUT row is written, copy untracked job files to out/<lane>/<job>/worktree_scratch and remove the worktree
  (`cluster_rm.sh --worktree`, `--dry-run` first). Kept: mhd_m85a, mhd_m85c (cached core files).
- `cluster_out.py ... --append` writes the OUT row (without `--append` it only prints).

## Open for the user

- Rule suggestions (theirs to apply): node2629 in CLUSTER.md's exclude list; the scratch file-count limit in
  CLUSTER.md; RECORD.md's grade source for paused lanes and late cluster results; KNOWN_THEOREMS update in rules/close/.

## Lane candidates

`rounds/R16/LANES.md`, Next lanes (at most 10). Tooling, no lane: M132 referee's assert in census_merge.py that all
slices carry one twist flag.

## Notes

- Do not submit PLINE or PUNIV (M127's referee); cone_M60 skipped (the user).
- Next free IDs: M141, X82. Astra lanes in the repository: `codex_lane.sh` (it won't resume while result.md exists:
  move it to result_N.md first); independent: `independent_lane.sh`.
- `statements/KNOWN_THEOREMS.md`: attach to bare-question independent briefs.
- Outside the repository: `~/Code/lanes/` (independent lanes; `.venv` with numpy, scipy, sympy, mpmath, python-flint;
  no SDP solver).
