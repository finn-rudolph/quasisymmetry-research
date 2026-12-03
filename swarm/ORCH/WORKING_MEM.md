# Orchestrator working memory

Only the current state (`rules/ORCH.md`). Current round: R14 (`rounds/R14/LANES.md`), opened 2 Dec 00:48 after R13's
close (ed99654). Aim (the user, 2 Dec): lanes from the strategy panel (`rounds/R14/strategy/`, the user's `critic.md`:
every lane answers "if it succeeds, where could a counterexample still live?").

## Now (2 Dec 20:10; new session from 19:15)

- **R14 CLOSING** (the user, 2 Dec ~20:20): graph merge (Opus xhigh, cores 8-11, agent ae8024e74fff0d30a) and record
  (Opus xhigh, cores 12-15, agent a913c4790c3d4d53b) side by side, last merge ed99654; extra inputs named: M128
  REVIEW_JOBS, review_R14_composed_claim, M123 CONES addendum (88a1b9d). Next: the record's referee (rules/close/
  RECORD_REFEREE.md), then the drafter (SendMessage to the record agent) applies corrections; review diffs, facts
  check, commit, push; `swarm/ORCH/open_round.sh 15`; restart the watcher. M132 (paused) and M135 carry into R15.
  Record written (20:30, `rounds/R14/RESULTS.md`, uncommitted). The user (20:40): one batched referee of the six
  first tests that stopped lanes (X68-X71, M133, X74; Opus xhigh, cores 12-15, agent a70b7be8c045faa63; REVIEW.md
  in each). When it ends: the graph merge agent adds those six reviews, the record agent updates its citations,
  then the record's referee. Proposed to the user (not yet in rules/): ORCH.md step 2 and a REFEREE.md section
  'A first test that stops a lane'; HOWTO's referee line then needs a variant for it.
- **M135 ENDED** 20:45 (lifting fix, unrefereed); referee running (Opus xhigh, cores 0-3, agent a2d03138eefa6a95d).
  Its later review goes to the graph merge of R15 (not this close).
- **CERT21F** (31411073, job M120-cert21f, submitted 20:50): CERT21D continued with M135's code from the pinned
  worktree ../mhd_m135_cert21f (b3679a3), in ../out/M120/LUPROBE21B (cert21.log); expected 16-32 h. Preempted or
  timed out: resubmit the same command from the same worktree (JOBS.md SUB row 12-02 20:50); never M122's code again.
  On CERTIFICATE OK: tell the user first; then refcheck.py (about 3x the file in memory), a referee batched with the
  ILINE6 and UNIVPURE7 addenda, PROOF_B.md; then remove the LU file (195 GB) with cluster_rm.sh.
- **M132 not running.** M132 is PAUSED (1 h 53 of 4 h used, 2 h 07 left; cores 4-7). Its notes have
  "RESUME HERE"; its INBOX has every cluster answer so far. Plan (proposed to the user): resume it when its census
  jobs are in, as an Opus xhigh Agent with the standard lane prompt ("You are lane M132 ... Read rules/LANE.md.
  Cores 4-7. Time limit 2 h 07 from <now>"), telling it to resume from NOTES.md and INBOX.md. Its first and second
  referees are done (`swarm/M132/REVIEW.md` with addendum); when it ends, a referee addendum for the cluster results.
- **M132's cluster jobs** (answers into `swarm/M132/INBOX.md` plus an OUT row via `swarm/ORCH/cluster_out.py`):
  - done: C29, C29t, C37, C37t (0 survivors each), C41 (exactly 4 helical), C53 (exactly 2 helical), R1 ([1] both
    primes), R2 at 65521 ([1], 5.2 h, 268 GB);
  - running at 20:05: C41t (31361197, 31361199; expect 0), C53t (31364221; expect 2 helical), C61 (31364222,
    31364223) and C61t (31364224, 31364226; expect 0), R2 at 65537 (31363490; preempted twice, last start 19:59,
    needs about 5 h; expect [1]);
  - held: R3, R4. The orchestrator's view: do not submit (R3 would not fit 380G; level 4 is overtaken by (R5)).
    Any new census survivor: test it at level 5 first (`swarm/M132/review/` engines, minutes).
- **CERT21D TIMED OUT** (31130767, 12-02 19:57; OUT row in JOBS.md): no certificate; checkpoint at 1000 lifting steps
  of the estimated 20000-35000; 255 s per step in the last start (26 s in the first job; estimate 1.5-3 s); about one
  of 32 cores busy. Not resubmittable as is. The user (20:08): M135 diagnoses the lifting and tries the beta = 1 route. Its files
  on the cluster (LU 195 GB, checkpoint) stay until decided.
- **Watcher:** a background task of this session (started 20:08); restart it after every exit:
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig' bash swarm/ORCH/watch_cluster_local.sh`

## Results of 2 Dec (all refereed; for the next graph merge)

- X64 (R4 feasibility), X65 (planar closure-moment test), M127 (gradings), M128 (Job S packaging) and REVIEW_JOBS (Job S:
  ALL KILLING at one constant point, a detector result), M123's CONES addendum (88a1b9d).
- `swarm/ORCH/review_R14_composed_claim.md`: (N_sigma) holds at CLAIM for all parameters via Theorem 1; R13's results
  table and `reports/guide.tex`'s Theorem 1 status paragraph are out of date.
- X67: closed embedded elliptic axes through level 3 and the W-equations of level 4; (N) at level 4 is (R4) on periodic
  orbits.
- M134 (review lane): Theorem A_p [190c9e49] ACCEPTED; Q4 an ACCEPTED reduction to (AX_p); CART8 checked.
- X72 (functional analysis): vacuum neighbourhood rigidity near tori of revolution (in outline); axis theorem and
  J.B = 0 nonexistence (ACCEPTED); published families excluded exactly.
- M132: (R4) false as posed (P*, real elliptic, helical axis, cannot close); the helical classification at all
  constants; P* dies at level 5, and every helical-axis germ satisfying the level-5 W-equation is Killing (two
  referees).
- X73: constant curvature => Killing at level 5 (ACCEPTED); (R5) iff curvature constant along every level-5 solution;
  corollary: no (N) pair with W != 0 has constant curvature on an arc.
- Not launched on their brief writers' first tests (notes kept): X68-X71, M133, X74.
- The graph texts are in each REVIEW.md. M132's facts before X73's (X73 cites them).

## Open decisions for the user (asked at the end of the 2 Dec session)

- Next lanes, none agreed (LANES.md "Next lanes"): curvature poles and zeros at level 5 (X73 referee); the exceptional
  tokamaks Q6 (X74 brief writer); D5, theory of the cokernel at infinity (held; decide after CERT21D); smaller items:
  X72 Section 12 write-up to ACCEPTED, X72's aspect-ratio uniformity, the symmetric pressure census (M134 referee).
- Closing R14 (graph merge of the results above) once M132 has ended.
- A one-page list of known theorems for bare-question
  exploration lanes (X72 referee).

## Notes

- Do not submit PLINE or PUNIV (M127's referee); cone_M60 skipped (the user).
- Next free IDs: M136, X75. Astra lanes in the repository: `swarm/ORCH/codex_lane.sh`; independent: `independent_lane.sh`.
- Outside the repository: `~/Code/lanes/` (independent lanes; `.venv` with numpy, scipy, sympy, mpmath, python-flint).
