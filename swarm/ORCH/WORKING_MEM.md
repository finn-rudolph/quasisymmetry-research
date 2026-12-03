# Orchestrator working memory

Only the current state (`rules/ORCH.md`). Current round: R15 (`rounds/R15/LANES.md`), opened 2 Dec 21:33 after R14's
close (79a77b6). Aim (the user, 3 Dec): close (R5), non-constant curvature at level 5. The user's critic test (`rounds/R14/critic.md`) is now in `rules/BRIEF_REPO.md`.

## Now (3 Dec 08:10; session from 07:45)

- **CERT21F** (31411073, job M120-cert21f, submitted 2 Dec 20:50): CERT21D continued with M135's code from the pinned
  worktree ../mhd_m135_cert21f (b3679a3), in ../out/M120/LUPROBE21B (cert21.log); node4901, about 1.8 s/step; at
  07:45 22,000 steps, no reconstruction yet (expect 20,000-35,000). M135 REVIEW.md top: a requeue after CERTIFICATE
  VERIFIED restarts from 0: cancel, run certcheck alone. Preempted or timed out: resubmit the same command from the
  same worktree (R14 JOBS.md SUB row 12-02 20:50); never M122's code again. On CERTIFICATE OK: tell the user first;
  then refcheck.py (about 3x the file in memory), a referee batched with the ILINE6 and UNIVPURE7 addenda, PROOF_B.md;
  then remove the LU file (195 GB) with cluster_rm.sh.
- **M132 ENDED** and refereed (REVIEW.md verdicts 12-15, 3 Dec 08:48): all confirmed, CLAIM. C53t/C61t: a late
  referee when they are in (expected survivors in REVIEW.md addendum; rerun `review/addendum3/survivors_indep.py`).
- **X75 ENDED** 09:47 by itself (66 min of 4 h): claims the algebraic case of (R5) at all constants (unrefereed).
  Referee (Opus, cores 0-3, 3 GB) running. Its idea left for another lane: the zero-sum boundary surface (result.md).
- **M136 RUNNING** from 08:45 (Opus xhigh Agent, cores 8-11, 3 GB, 4 h): (R5_sigma) by M132's ladder with the level-5 W
  conditions (the brief writer changed it from the census, answered at M132's primes; I agreed; the user told). Expect
  a rung-2 cluster request at once.
- **X76 ENDED** and refereed (REVIEW.md, 09:20): no errors; three small new results for the graph merge; no new lane on
  the quotient (the referee). Its optional next question (bundle form: which curvature components force the fibre loop
  constant; X65 open question 4) is a proposal for the user.
- **X77 brief writer** (Opus, from 09:40, cores 4-7, 3 GB): X76's referee's question (bundle form: which components of
  Riem(g) = 0 force the fibre loop constant; X65 open question 4); the lane Astra ultra, 4 h (the user, 3 Dec).
  Widened by the user (09:55): flatness question as the main angle, but anything the quotient picture gives for (N) or
  (AX_p), with the graph. Message sent to the brief writer.
- **Known-theorems list** (the user, 09:55): an Opus agent writes `statements/KNOWN_THEOREMS.md` (one page, for the briefs
  of bare-question exploration lanes; X72's and X76's referees), cores 16-19, 1 GB. Read it critically, commit.
- **Memory shares:** X75 3, M136 3, X77 (brief writer, then lane) 3 = 9 GB.
- **C53t, C61t reruns** (24 h each): 31463542 (C53t, 13 slices left), 31463544 (C61t 0-31); 31467305, 31467306 (C61t
  32-63, 96-127; resubmitted 08:58 after an instant failure on node2629, now excluded by hand). Expected C53t exactly
  2 helical, C61t 0. Answers: OUT rows; a late referee (M132 REVIEW addendum, survivors_indep.py).
- **M136's jobs:** L2 done at both primes (non-unit: an artefact of the W_n pivot rows, the lane's lane/degenerate.py);
  LT, LTQ, L3 cancelled. Stratified (pinned worktree ../mhd_m136_strat at 11102bc): ST1 31468434/35, ST2 31468436/37,
  ST3 31468469/70 (380G, 48 h), S1R2 31468471/72 (128G, 12 h); ST3 and S1R2 [1] at 65537. Ladder of the hard strata
  (pinned ../mhd_m136_strat2 at c5760ec): S2R2 31469742/43, S2R3 31469745/46, S1R3 31469747/48. Answers into
  swarm/M136/INBOX.md and OUT rows.
- **Watcher:** a background task of this session; restart it after every exit:
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig' bash swarm/ORCH/watch_cluster_local.sh`

## Open decisions for the user

- Next lanes after X75, M136, X77: the exceptional tokamaks Q6 (X74 brief writer); D5 (held; decide after CERT21F).

## Lane recommendations from referees

Raise the sensible ones with the user when planning (the user, 3 Dec). Remove a line when launched or dropped.

- X76 referee: a cheap check of a(p) in Theorem A_p against identity (5) (`swarm/X76/REVIEW.md`, Next steps). Small;
  could go to a referee-style check rather than a lane.
- M136 brief writer: the census at new primes only with the level-5 conditions moved into the enumeration (below
  p^7 per chart) (`swarm/M136/BRIEF_NOTES.md`). Only if M136's top rung stays out of reach.
- X72 referee: Section 12 write-up to ACCEPTED; aspect-ratio uniformity (`swarm/X72/REVIEW.md`).
- M134 referee: the symmetric pressure census at level 4 with a level-5 filter (`swarm/M134/REVIEW.md`; M133's
  alternative route). With M136's level-5 tooling this may now be cheap.
- X69 referee: the generic-plane probe at D = 36-37 after CERT21F (`swarm/X69/REVIEW.md`).
- M135 referee: a small tooling lane for the certificate pipeline's hazards, after CERT21F (`swarm/M135/REVIEW.md`).
- M132 referee (tooling, no lane): an assert in census_merge.py that all slices carry the same twist flag.

## Notes

- Do not submit PLINE or PUNIV (M127's referee); cone_M60 skipped (the user).
- Next free IDs: M137, X78. Astra lanes in the repository: `swarm/ORCH/codex_lane.sh`; independent: `independent_lane.sh`.
- Outside the repository: `~/Code/lanes/` (independent lanes; `.venv` with numpy, scipy, sympy, mpmath, python-flint).
