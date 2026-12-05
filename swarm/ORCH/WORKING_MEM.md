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

- **M140 ENDED and refereed** (REVIEW.md 11:0x): all decisive claims ACCEPTED; target (E'_4) replaces (E_5); (SI) not
  attempted. Graph facts A, B, C proposed for the merge (cite `swarm/M140/review/`). Cores 8-11 and 3 GB free.
  Follow-up: dropped by the user (4 Dec 13:0x: not the most valuable now).
- **X81 RUNNING** since 4 Dec 08:39 (Astra xhigh, cores 12-15, 2 GB, 4 h). Turn 1 ended at 09:34 (result_1.md:
  straight-isotropic subfamily regular; k^2 = 1/11 gives one spherical current family, no elliptic axis; URGENT: the
  brief's k^2 = 1 rigidity is mode-dependent). Resumed 09:35 for the remaining 3 h on part 1 (unrestricted class T).
- **M139 ENDED and refereed (B ACCEPTED, A open); X80 ENDED 13:52 and refereed (B ACCEPTED, local;
  A reduced to the axis; (N) for algebraic axes)**; both since 4 Dec 08:43 (independent, 4 h; one statement `statements/area_condition_vacuum.md`,
  holonomy allowed, so A is the analytic all-level form of (R5)'s conclusion; in R^3 it is (N) with W != 0).
- **Suspension 11:38-12:39 (4 Dec):** every running lane gets 1 more hour, but not a lane that had finished on its own
  (the user). M139 had finished (12:42): its resume was stopped 12:54, collected, referee running (cores 0-3, 3 GB).
  X80 resumed 12:54 until 13:54 after its final turn. X81 paused 12:46 for HSH1/HSH2; resumed 14:29 for 1 h after
  HSH1's no-answer (344 GB cap); the outage took most of that hour; final turn 15:44. HSH2 no answer too.
  HXL1 (31660135, 1400G, 24 h) submitted 15:49: when it answers, resume X81 for 1 h (outage), then its referee.
- **M141 cluster:** C17b 31661490 will likely time out at 12 h (a slice takes 3.3 h; 256 slices about 27 h);
  continuation C17b2 31689876 queued afternotok (24 h). C19 (p = 19, the user, 4 Dec 19:4x): six jobs
  31689878-83, one per k0 group, out/M141/C19/k*/; about 12 h each. A late referee reads C17b and C19 together
  (pcurv.py first). Then remove worktree mhd_m141b (copy its untracked files).
- **M141 ENDED ~18:2x and refereed** (helical family ACCEPTED; census CLAIM per prime; decisive primes p >= 19). C17b (31661490, p = 17) still running: when it ends,
  OUT row, return slurm.out + merged_other.json, then a late referee (successor steps in result.md, Unfinished runs:
  jac.py 17 40, level5.py 17 12 on leftovers; first the referee's p-curvature test: review/pcurv.py 17
  merged_other.json, a candidate only if X^[17] is not parallel to X). Remove worktree mhd_m141b after copying its untracked files. For the
  merge: char-p saturation pitfall (mod-p jet censuses need p well above the number of coordinates; M132 unaffected).
- **X82 ENDED 16:31 and refereed: (a), (b), (c) ACCEPTED**; started 4 Dec 16:00 (Astra xhigh, cores 0-3, 2 GB, 4 h): pressure by X80's local method; no brief writer
  (the user), BRIEF.md points to X80's and M139's reviews. For the merge: X80 referee's note W != 0 on every (N)
  axis (W = -Hess psi(grad F x B, grad F x B), kappa > 0 by [d062b43e]) needs a check.
- When a lane ends: independent ones `independent_lane.sh --collect <ID>` first; then a referee (Opus, the lane's
  cores); then usage into LANES.md, commit, push, tell the user. Agent IDs: `swarm/.state/<ID>.agent` (M140).
- **Memory shares** (9 GB in all): M139 2, X80 2, M140 3, X81 2. Repository `.venv` has cvxpy + Clarabel, SCS (4 Dec).
- **Addenda done (for the graph merge):** X78 C7/C8 read (bd42b64: C7, C8 ACCEPTED), X78 verdict-5 read (5(a), 5(b)
  ACCEPTED; [29f45d4d] clause (c) to ACCEPTED), X76 a(p) check (e9c16f4: verdict 12 ACCEPTED; texts for [190c9e49],
  [cd3e43ce], [6628b8e7]); graph texts in the addenda.
- **X83 ENDED 22:49 and refereed (23:3x):** the varying-centre wall at h_F != 0 ACCEPTED (every polar prime over t = 0
  irregular at h_F != 0); parabolic fan ACCEPTED at its special profile only; unbounded non-generic refinements
  ACCEPTED (bound 23 generic only; no proof needs all primes). The stop was overstated: it fired at h_F = 0, which (N)
  does not need. Route A taken (the user): P3 rescoped to h_F != 0 (a graph note at the merge, REVIEW Relation 2).
  Graph texts: REVIEW "Relation to the graph".
- **X84 ENDED (4 h used) and refereed three times** (REVIEW, REVIEW_2, REVIEW_3): surfaces at h_F != 0 excluded; every
  threefold node at h_F != 0 closed except the intermediate affine pair at p = 1 (two ratios at 1 < p < 2 CLAIM).
  Successor lanes in Next lanes; ask the user. Graph texts: the three reviews' "Relation to the graph".
- **X86 RUNNING** (lane 1 of X84's REVIEW_3: the mechanical loci of the intermediate pair at p = 1): Astra max, cores
  0-7, 3 GB, 4 h from 5 Dec 08:27; pointer brief, no brief writer. **X84 ratio check RUNNING** (Opus, cores 8-11,
  3 GB, 1-2 h; REVIEW_3 Next steps 2: F/(VL) = 1, -1/3 at 1 < p < 2), a dated addendum to REVIEW_3.md.
- **X85 ENDED and refereed (01:2x):** (CC_p) ACCEPTED (exact, all constants, no symmetry, complex and real); level-5
  structure with pressure ACCEPTED; pressure (R5) false at level 5 ([1c5c866f]), so chains with pressure run at level
  6 (candidate in Next lanes, ask the user). Graph texts in REVIEW. Rules note for the user: REFEREE.md (referees do
  not change the graph) vs knowledge/graph/README.md (referees write facts).
- **Late referees pending:** M132 C61t (r96b DONE 5 Dec 00:53: slices 96-127 in 5 h; partial merge over 102 of 128
  slices: no non-Killing survivor of all orders <= 30; r32b 31680988 (slices 32-63, 26 missing; preempted once,
  restarted 4 Dec 23:32 on node2106, 2 d); worktree mhd_m132c61) with C53t: rerun `swarm/M132/review/addendum3/survivors_indep.py`, M136's W filter;
  M136 S1R3 (31469747 at 65537 running; 65521 OOM): an addendum; M138 HPROBESEQ (D_H >= 34): a short addendum to
  `swarm/M138/REVIEW.md` (start when agent memory is free).
- **Watcher:** background task of this session; restart it after every exit:
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig' bash swarm/ORCH/watch_cluster_local.sh`

## Cluster housekeeping

- Exclude list for every submission: node1305, node4802, node4803, node4100-c1, node5702-c1, node5800-c1, node2629,
  node2016 (all in `rules/CLUSTER.md` and the drivers since 4 Dec).
- Scratch has a file-count limit (about 1M files) besides the 1 TB; each pinned worktree is about 26k files: once a
  job's OUT row is written, copy untracked job files to out/<lane>/<job>/worktree_scratch and remove the worktree
  (`cluster_rm.sh --worktree`, `--dry-run` first). Kept: mhd_m85a, mhd_m85c (cached core files).
- `cluster_out.py ... --append` writes the OUT row (without `--append` it only prints).

## Open for the user

- Rule suggestions (theirs to apply): the scratch file-count limit in
  CLUSTER.md; RECORD.md's grade source for paused lanes and late cluster results; KNOWN_THEOREMS update in rules/close/.

## Lane candidates

`rounds/R16/LANES.md`, Next lanes (at most 10). Tooling, no lane: M132 referee's assert in census_merge.py that all
slices carry one twist flag.

## Notes

- Do not submit PLINE or PUNIV (M127's referee); cone_M60 skipped (the user).
- Next free IDs: M142, X87. Astra lanes in the repository: `codex_lane.sh` (it won't resume while result.md exists:
  move it to result_N.md first); independent: `independent_lane.sh`.
- `statements/KNOWN_THEOREMS.md`: attach to bare-question independent briefs.
- Outside the repository: `~/Code/lanes/` (independent lanes; `.venv` with numpy, scipy, sympy, mpmath, python-flint;
  no SDP solver).
