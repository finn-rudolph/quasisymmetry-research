# Orchestrator working memory

Only the current state (`rules/ORCH.md`). Current round: R14 (`rounds/R14/LANES.md`), opened 2 Dec 00:48 after R13's
close (ed99654). Aim (the user, 2 Dec): lanes from the strategy panel (`rounds/R14/strategy/`, the user's `critic.md`:
every lane answers "if it succeeds, where could a counterexample still live?").

## Now (2 Dec 18:50; the session that wrote this ended here)

- **Workstation: no lane running.** M132 is PAUSED (1 h 53 of 4 h used, 2 h 07 left; cores 4-7). Its notes have
  "RESUME HERE"; its INBOX has every cluster answer so far. The Agent of the old session cannot be messaged from a
  new session: relaunch it as an Opus xhigh Agent with the standard lane prompt ("You are lane M132 ... Read
  rules/LANE.md. Cores 4-7. Time limit 2 h 07 from <now>"), telling it to resume from NOTES.md and INBOX.md.
  Its first referee (finished parts) and a second referee are done (`swarm/M132/REVIEW.md` with addendum); when it
  ends, a referee addendum for the cluster results and whatever it adds.
- **M132's cluster jobs** (all from M132/cluster/README.md; answers go into `swarm/M132/INBOX.md` plus an OUT row via
  `swarm/ORCH/cluster_out.py`):
  - done: C29, C29t, C37, C37t (0 survivors each), C41 (exactly the 4 predicted helical survivors), R1 ([1] both
    primes);
  - running (2 Dec 18:46): C41t (31361197, 31361199; expect 0), C53 (31364211) and C53t (31364221; expect 2 helical
    each), C61 (31364222, 31364223) and C61t (31364224, 31364226; expect 0), R2 (31363490 requeued once, 31363497
    about 5 h; expect [1]);
  - held: R3 (after R2), R4 (760G, after R3). Since R2 runs over 6 h and level 4 is overtaken by (R5) (P* dies at
    level 5; X73), the orchestrator's view: do not submit R4; R3 only if the user wants it. Any new census survivor:
    test it at level 5 first (`swarm/M132/review/` engines, minutes).
- **CERT21D** (31130767; exact certificate for M120's LUPROBE21B, (AX)(ii-a) first target; 46 h 50 of 48 h at 18:46,
  limit at about 19:55): it ends tonight, finished or timed out. On CERTIFICATE OK **tell the user first**; then the
  two-checker run (`swarm/M120/review/refcheck.py`, about 3x the certificate's size in memory), a referee batched with
  the ILINE6 and UNIVPURE7 addenda, and PROOF_B.md. On TIMEOUT: tell the user; M127's referee's beta = 1 grading
  (`swarm/M127/REVIEW.md`, next steps 2) is the fallback only if the user wants (ii-a)(b) exact.
- **Watcher:** a background task of the old session; start it again in a new session and restart it after every exit:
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
- Rules (only the user edits `rules/`): `rules/CLUSTER.md` l. 50 "-l 44 at primes in (2^15, 2^16)" excludes 65537
  (harmless; "a prime above 2^15"); guard-weight calibration has no rule for parameter-free systems (M128 referee);
  `rules/REFEREE.md`: referees run with `SW_CORES=<their cores>`; a one-page list of known theorems for bare-question
  exploration lanes (X72 referee).
- From 30 Nov, probably overtaken: FAMILIES chart_h1, five LINES, PLANE2 (failed, not resubmitted); deleting the
  superseded local checkpoint `swarm/M123/scratch/lane/cert/1m2s_D46.cert.work/` (1.4 GB).

## Notes

- Do not submit PLINE or PUNIV (M127's referee); cone_M60 skipped (the user).
- Next free IDs: M135, X75. Astra lanes in the repository: `swarm/ORCH/codex_lane.sh`; independent: `independent_lane.sh`.
- Outside the repository: `~/Code/lanes/` (independent lanes; `.venv` with numpy, scipy, sympy, mpmath, python-flint).
