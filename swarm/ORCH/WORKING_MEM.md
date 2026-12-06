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

## Now (5 Dec 15:1x)

- **X86 ENDED (session 2) and refereed** (API, 14:35, $7.38): K0 != 0 excluded at all four points, ACCEPTED; the
  intermediate pair at p = 1, h_F != 0 closed for every K0. For the merge: use REVIEW.md's "Relation to the graph"
  (replaces REVIEW_1's two K0 != 0 bullets and its Missing (1)); do NOT use X84 REVIEW_3's Relation 1 wording
  "F_0 != 0 (then ... K_0 = 0 ...)". Its pitfall is in COMMON.md (the user, 15:10).
- **X87 ENDED (session 3) and refereed** (API, 21:08, $11.18): bounded r = -1 poles excluded for real profiles,
  ACCEPTED; the bounded pole type is closed for physical data. For the merge: REVIEW.md's proposed text (X87's facts
  of sessions 1-3 are all still outside the graph).
- **X88 ENDED and refereed** (API, 16:50, $9.30): all ACCEPTED. For the merge: REVIEW.md's "Relation to the graph"
  ([29f45d4d](b) drops "Level CLAIM"; [145cd31a] top parts recomputed).
- **X84 V6/V7 checked** (REVIEW_3.md Addendum 2, 15:46, $5.49): both ACCEPTED. For the merge: use Addendum 2's
  corrected Relation wording (X86 REVIEW Relation 2 drops "X84 V6 and V7"; X86 REVIEW Next steps 3 overstates).
- **X84/X86 late check done** (API, 17:18, $17.90): X84 REVIEW_3 Addendum 3 and X86 REVIEW_1 addendum; verdict 5
  (a, b, c, e) and X86 verdicts 11, 12 ACCEPTED; ratios still in outline. For the merge: the corrected Relation texts in
  both addenda (Addendum 2's list of what the tree rests on overstated). Not committed: regenerable .pkl files.
- **X78 late check done** (API, 17:20, $10.97): verdicts 1 and 4 ACCEPTED. For the merge: X78 REVIEW.md's three
  addenda together with X88 and X84/X86 (proposed [29f45d4d] text in the 2026-12-05 addendum).
- **(T) at h_F != 0: every item ACCEPTED on the reviews' grades** (last checks 18:12, $14.28: X84 REVIEW_3 Addendum 4,
  X75 and X73 REVIEW addenda). For the merge: one unit with X84 (REVIEW..REVIEW_3, addenda 1-4), X86 (REVIEW_1 + addendum,
  REVIEW), X78 addenda, X88, X75 and X73 addenda; replacement texts in the addenda. Caveat in X75's addendum: the formal
  version [29f45d4d](d) assumes D not identically 0 on the curve (unused by (T)). Not committed: regenerable .pkl files.
- **M142, Theorem 1 chain: the composition ACCEPTED** (audit 18:39, Opus $5.95; referee Astra xhigh 19:16-19:28, 6.3M input tokens;
  `swarm/M142/` result.md, REVIEW.md; moved there as lane M142 by the user): guarded (T) at h_F != 0 => (N), hence (N_sigma) and M24's
  Theorem 1's conclusion without (AX), on the 5 Dec review grades. For the merge: REVIEW.md's proposed text; record
  the restricted, guarded (T) (eight rows, D nonzero) with the implication; keep complex (R5), h_F = 0 and (AX)
  separately scoped. sw run needs IDs of a letter plus digits (T1R failed; the referee ran no script).
- **R16 CLOSE RUNNING:** graph merge done (21:37, $27.24; uncommitted; facts check passes; (N), (N_sigma) proved) and
  record done (RESULTS.md, $3.70; uncommitted). Record's referee RUNNING (API, session in R16recref.agent, cores 0-7,
  log api_R16recref.jsonl): checks the merge, writes RESULTS_REVIEW.md and STATUS.md. Then resume the record's
  drafter (session e9c35d89-e562-429e-8d72-58107403e7cf, --resume) to apply it; commit graph, KNOWN_THEOREMS, R16
  files; push; open_round.sh 17; restart the watcher. For the user: d1f7594a and 9ff16166 statuses (merge left them
  open); COMMON.md still lists (N) as open (rules: the user).
- **New goal after R16 (the user, 5 Dec 22:0x):** make the proof of (N) understandable, simpler and ready to formalize;
  geometric routes and insight first; pressure is not the main goal now (the user will adjust the guidelines' wording).
  R17's working list: `rounds/R17/lane_candidates.md` (temporary, 6 candidates); R16's Next lanes stay untouched
  (pressure candidates there). At opening, open_round.sh carries R16's Next lanes into R17's LANES.md: ask the user
  how to reconcile with lane_candidates.md.
- **X81 ENDED and refereed** (13:0x; one review for sessions 1-4). For the merge: graph texts in REVIEW (close
  [5362666b]; drop the straight-isotropic exception from [0f918f54], [8e514852](b)); cite diagonal_exact.py at
  a5303ca (broken at HEAD by fdfe005; tooling fix, no lane); never resubmit the all-Hessian strict shear input.
- **M141 cluster: both censuses complete.** C19 (p = 19): none outside X31 and the helical family. C17b (p = 17,
  256 slices): 944 outside (likely char-p). Late referee RUNNING (API, see M141.agent, from 21:2x, cores 12-15, 3 GB,
  cap $40; log api_M141_late.jsonl; p-curvature test first; addendum to M141 REVIEW.md); its result goes to R17's merge
  (the R16 merge was told not to use C17b/C19). After it: remove worktree mhd_m141b (copy its untracked files first).
- **All Claude agents except the orchestrator run on API credits** (the user, 5 Dec 15:10): HOWTO "Agents on API
  credits", Opus, xhigh; caps: referees $40, brief writers $20; write api:<uuid> into the lane's .agent file; usage
  from the last result line of swarm/.state/api_<ID>.jsonl.
- **Cores now:** 0-7 record's referee; 8-11 free; 12-15 M141's late referee (3 GB); 16-19 mine.
- **For the graph merge** (the reviews carry the texts): M139, M140, X80, X82, M141, X83, X84 (REVIEW, REVIEW_2,
  REVIEW_3 + addenda 1, 2), X85, X86 (REVIEW_1, REVIEW), X87 (REVIEW_1, REVIEW_2), X81; addenda of X76, X78, M132 (addendum 4), M138 (Verdict 12), M136
  (ST2/S1R3). Notes: X80 referee's W != 0 on every (N) axis needs a check; char-p saturation pitfall (mod-p jet
  censuses need p well above the number of coordinates); P3 rescoped to h_F != 0 (X83 REVIEW Relation 2).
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

`rounds/R16/LANES.md`, Next lanes (kept clean). Tooling, no lane: M132 referee's assert in census_merge.py that all
slices carry one twist flag.

## Notes

- Do not submit PLINE or PUNIV (M127's referee); cone_M60 skipped (the user).
- Next free IDs: M142, X87. Astra lanes in the repository: `codex_lane.sh` (it won't resume while result.md exists:
  move it to result_N.md first); independent: `independent_lane.sh`.
- `statements/KNOWN_THEOREMS.md`: attach to bare-question independent briefs.
- Outside the repository: `~/Code/lanes/` (independent lanes; `.venv` with numpy, scipy, sympy, mpmath, python-flint;
  no SDP solver).
