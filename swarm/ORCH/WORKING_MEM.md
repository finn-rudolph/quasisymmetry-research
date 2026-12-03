# Orchestrator working memory

Only the current state (`rules/ORCH.md`). Current round: R15 (`rounds/R15/LANES.md`), opened 2 Dec 21:33 after R14's
close (79a77b6). Aim (the user, 3 Dec): close (R5), non-constant curvature at level 5. The user's critic test (`rounds/R14/critic.md`) is now in `rules/BRIEF_REPO.md`.

## Now (3 Dec 08:10; session from 07:45)

- **[7be14893] proved** (M120 cluster-result referee, 3 Dec, ACCEPTED exact; REVIEW addendum 2026-12-03): with it
  [97361f4f] proved, [30948700] unconditional, [4fdfb117] implied; (N_sigma)'s only non-exact input of Theorem 1 is
  (AX)(i) on pi(E_T(R)) cap D_ell. ILINE6 ACCEPTED (note on [84837dc3]); UNIVPURE7 D = 18 second engine (CLAIM).
  Graph text in the addendum, for the merge. PROOF_B.md status updated (orchestrator, referee's wording). LU directory
  deleted (195 GB); the certificate file kept. Durable copy: the user chose the pool; CERTCOPY (31494901) copies it to ~/orcd/pool/orch/certs/M120/ and checks the sha256.
  Calibration: refcheck peaks at about 4.6x the file: ask 5x. Referee's idea for (i): price a universal identity in
  M112's presentation (luprobe.py univ --sizes, D = 21-24, a few GB): passed to M138's INBOX.
- **M132 ENDED** and refereed (REVIEW.md verdicts 12-15, 3 Dec 08:48): all confirmed, CLAIM. C53t/C61t: a late
  referee when they are in (expected survivors in REVIEW.md addendum; rerun `review/addendum3/survivors_indep.py`).
- **X79's brief writer** running (the user, 3 Dec: the exceptional tokamaks Q6 [f67de93b]; Astra max, cores 0-3, 3 GB,
  4 h). Read the brief critically, then launch per ORCH step 3.
- **M137 ENDED and refereed** (REVIEW committed): all ACCEPTED; at the merge [58f63063] to ACCEPTED, X75's algebraic
  (R5) fact entered ACCEPTED, item (b) of [4033d044] settled. Cores 0-3 free.
- **X78 STOPPED** 12:56 after 56 min (partial; 3 h 04 of its 4 h left): threefolds dominate (t, c, d) with degree <= 17;
  zero-sum family excluded; (T) open at levels 5-6, a c' = d' = 1/8 residue configuration survives the leading
  equations (unrefereed). Referee running (Opus, cores 12-15, asked what a continuation can build on); then decide on
  a continuation (no brief writer; same ID, after the referee: HOWTO Agents).
- **M138 PAUSED** 13:18 for the cluster (3 h 23 left; Opus Agent, ID in swarm/.state/M138.agent, cores 4-7, 2 GB).
  Resume when PLANE36 (31490094) or the h0 = 0 lines (HLINE57/23, HLPROBE) answer. Ten jobs (JOBS.md). If PLANE36
  finds forms, cancel PLANE37 (31490098). Note: even at D = 36 the universal even block is 1.58 TB > a 1.5 TB node.
- **Memory shares:** X79 3, X78 (referee, then lane) 3, M138 2, M136 1 = 9 GB; tell M136 its 1 GB at the resume.
- **X75 ENDED and refereed** (REVIEW committed 3 Dec): algebraic (R5), nonconstant curvature, all constants: accepted
  in outline; to ACCEPTED: X73's table [58f63063] and the h_F = 0 classification in r (referee's Next steps 1). (R5)
  now reduces to transcendental orbits in E_6 with closure of dimension 2-3 (bounds CLAIM). Cores 0-3 free.
- **M136 PAUSED** 11:30 (1 h 15 left; cores 8-11; Opus Agent, its ID in swarm/.state/M136.agent): resume (SendMessage or a
  new Agent with the standard prompt, "continue from NOTES.md RESUME HERE and INBOX.md", time left) when ST1 or ST2 (or
  S2R3/S2C, decisive for stratum 2) is in. ST1 at 65521 set to nice=50 (lane's advice).
- **X76 ENDED** and refereed (REVIEW.md, 09:20): no errors; three small new results for the graph merge; no new lane on
  the quotient (the referee). Its optional next question (bundle form: which curvature components force the fibre loop
  constant; X65 open question 4) is a proposal for the user.
- **X77 ENDED and refereed** (REVIEW committed 3 Dec): torus-area criterion ACCEPTED (Killing iff the circle action
  preserves torus area, on flat pressure shells with F != 0 and |B| nonconstant); (N), (AX_p) unchanged. For the
  graph merge: under Q4 [4b61b244] with a pointer from A_p [190c9e49]; it depends on X76's bundle form. Cores 4-7 free.
- **Known-theorems list** written and committed (`statements/KNOWN_THEOREMS.md`, 3 Dec 10:05; 176 lines, 86 graph ids
  checked). Attach it to the briefs of bare-question exploration lanes. Update it after each graph merge (proposed to
  the user for rules/close/). Its X76 entry needs a graph id after the merge.
- **C53t, C61t reruns** (24 h each): 31463542 (C53t, 13 slices left), 31463544 (C61t 0-31); 31467305, 31467306 (C61t
  32-63, 96-127; resubmitted 08:58 after an instant failure on node2629, now excluded by hand). Expected C53t exactly
  2 helical, C61t 0. Answers: OUT rows; a late referee (M132 REVIEW addendum, survivors_indep.py).
- **M136's jobs:** L2 done at both primes (non-unit: an artefact of the W_n pivot rows, the lane's lane/degenerate.py);
  LT, LTQ, L3 cancelled. Stratified (pinned worktree ../mhd_m136_strat at 11102bc): ST1 31468434/35, ST2 31468436/37,
  ST3 31468469/70 (380G, 48 h), S1R2 31468471/72 (128G, 12 h); ST3 and S1R2 [1] at 65537. Ladder of the hard strata
  (pinned ../mhd_m136_strat2 at c5760ec): S2R2 31469742/43 ([1] at both), S2R3 31469745/46, S1R3 31469747/48. EQX 31470883/84 and S2C 31470904/05
  (pinned ../mhd_m136_eqx at 81d854e). Answers into
  swarm/M136/INBOX.md and OUT rows.
- **Watcher:** a background task of this session; restart it after every exit:
  `WATCH_IGNORE=' K1-| M41_(iia|i|iib)_| M41-cen3| M41-CEN3| X38-| M67-cenq-[0-9]| m75leaf_| S1-|probe-| M97-z0cen-| M93-lintorig' bash swarm/ORCH/watch_cluster_local.sh`

## Open decisions for the user

- D5 (held; decide after M138's go/no-go).

## Lane recommendations from referees

Raise the sensible ones with the user when planning (the user, 3 Dec). Remove a line when launched or dropped.

- X76 referee: a cheap check of a(p) in Theorem A_p against identity (5) (`swarm/X76/REVIEW.md`, Next steps). Small;
  could go to a referee-style check rather than a lane.
- M136 brief writer: the census at new primes only with the level-5 conditions moved into the enumeration (below
  p^7 per chart) (`swarm/M136/BRIEF_NOTES.md`). Only if M136's top rung stays out of reach.
- X72 referee: Section 12 write-up to ACCEPTED; aspect-ratio uniformity (`swarm/X72/REVIEW.md`).
- M134 referee: the symmetric pressure census at level 4 with a level-5 filter (`swarm/M134/REVIEW.md`; M133's
  alternative route). With M136's level-5 tooling this may now be cheap.
- M135 referee: a small tooling lane for the certificate pipeline's hazards, after CERT21F (`swarm/M135/REVIEW.md`).
- X75 referee (inside X78's brief; do not launch separately while X78 runs, its brief writer): (2) the zero-sum boundary family (half a day); (3) irregular divisors over the (c, d) plane with the
  degree bound 23 (a day) (`swarm/X75/REVIEW.md`, Next steps; (1) is M137, (4)-(5) are X78).
- X77 referee: (1) the area condition with pressure (open question 1), in the flux-torus frame of verdict 1; 1-2
  analyst-days, no cluster; the best follow-up, moderate value. (2) A short lane: does the off-diagonal strain alone
  force Killing; does the one-component argument work order by order (a cheap diagnostic on (AX_p) stage solutions)
  (`swarm/X77/REVIEW.md`). No more curved-model constructions.
- M137 referee: rerun M137's certificates with real-root tests instead of rational-root ones (about 1 h, 4 cores,
  3 GB): lists the pole balances a transcendental orbit could still approach, the input of X78; and M137's
  two-exponent runner `slice2d.py` for X78-type classifications (`swarm/M137/REVIEW.md`). For X78's continuation.
- M132 referee (tooling, no lane): an assert in census_merge.py that all slices carry the same twist flag.

## Notes

- Do not submit PLINE or PUNIV (M127's referee); cone_M60 skipped (the user).
- Next free IDs: M139, X79. Astra lanes in the repository: `swarm/ORCH/codex_lane.sh`; independent: `independent_lane.sh`.
- Outside the repository: `~/Code/lanes/` (independent lanes; `.venv` with numpy, scipy, sympy, mpmath, python-flint).
