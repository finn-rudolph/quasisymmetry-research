# Orchestrator working memory

Only the current state (`rules/ORCH.md`). Current round: R16 (`rounds/R16/LANES.md`), opened 3 Dec 21:22 after R15's close (39d6525). Aim: not set yet (after the strategy agent's STRATEGY.md). The user's critic test (`rounds/R14/critic.md`) is now in `rules/BRIEF_REPO.md`.

## Now (3 Dec 08:10; session from 07:45)

- **[7be14893] proved** (M120 cluster-result referee, 3 Dec, ACCEPTED exact; REVIEW addendum 2026-12-03): with it
  [97361f4f] proved, [30948700] unconditional, [4fdfb117] implied; (N_sigma)'s only non-exact input of Theorem 1 is
  (AX)(i) on pi(E_T(R)) cap D_ell. ILINE6 ACCEPTED (note on [84837dc3]); UNIVPURE7 D = 18 second engine (CLAIM).
  Graph text in the addendum, for the merge. PROOF_B.md status updated (orchestrator, referee's wording). LU directory
  deleted (195 GB); the certificate file kept. Durable copy in the pool (~/orcd/pool/orch/certs/M120/, sha256 checked, CERTCOPY).
  Calibration: refcheck peaks at about 4.6x the file: ask 5x. Referee's idea for (i): price a universal identity in
  M112's presentation (luprobe.py univ --sizes, D = 21-24, a few GB): passed to M138's INBOX.
- **M132 ENDED** and refereed (REVIEW.md verdicts 12-15, 3 Dec 08:48): all confirmed, CLAIM. C53t/C61t: a late
  referee when they are in (expected survivors in REVIEW.md addendum; rerun `review/addendum3/survivors_indep.py`).
- **X79 ENDED and refereed** (REVIEW committed): main question open; brief's premise refuted (off-round axis drop);
  [fc7022a9] out of date (Solov'ev: finite-jet neighbourhood theorem, exact): the graph merge updates it.
- **M137 ENDED and refereed** (REVIEW committed): all ACCEPTED; at the merge [58f63063] to ACCEPTED, X75's algebraic
  (R5) fact entered ACCEPTED, item (b) of [4033d044] settled. Cores 0-3 free.
- **X78 ENDED and refereed** (addendum committed 3 Dec 20:2x): level-6 rows exact; C1, C2 (level-5 evidence), C3, C7,
  C8 CLAIM; merge the trust-base fact "Level-6 near-axis rows" and C2 as level-5 evidence under [4033d044].
- **M138 PAUSED** 14:52 (2 h 50 left): resume when HPROBESEQ (31502107, 1000G) answers: D_H <= 33 with a monomial
  target is a go for an exact certificate on h0 = 0 (CERTH, README). Missing for an exact proof then: an independent
  checker for core-based certificates, a referee's look at the exact core's derivation.
- **Memory shares:** three brief writers, 3 GB each = 9 GB.
- **X75 ENDED and refereed** (REVIEW committed 3 Dec): algebraic (R5), nonconstant curvature, all constants: accepted
  in outline; to ACCEPTED: X73's table [58f63063] and the h_F = 0 classification in r (referee's Next steps 1). (R5)
  now reduces to transcendental orbits in E_6 with closure of dimension 2-3 (bounds CLAIM). Cores 0-3 free.
- **M136 ENDED and refereed** (REVIEW committed): S3, S4 [1] (CLAIM); S2 a finite set (not 'isolated points of V5':
  for the merge, use the review's wording); S1 open above rung 2. Addendum when ST2 and S1R3 end (both primes); ST2 at 65521 OOM at 398 GB (no answer, 18:36).
  M132's C53t (done) and C61t: a late referee with M136's W filter. Cores 8-11 free.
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

## Cluster housekeeping

- Scratch has a file-count limit besides the 1 TB (3 Dec 15:20: checkouts failed at about 1M files). Each pinned
  worktree is about 26k files: remove a job's worktree (cluster_rm.sh --worktree) once its OUT row is written.
  Remaining: mhd_m85a, mhd_m85c (a 21 MB cached core file each) and the worktrees of running jobs.

## Open decisions for the user

- D5 (held; decide after M138's go/no-go).

## Round 16, first wave (agreed 4 Dec 07:5x)

Brief writers running (Opus): M139 + X80 (one writer, cores 0-7), M140 (8-11), X81 (12-15). Then the lanes, after I
read the briefs and show them to the user:
- M139: P1 a, the area condition, independent, Fable xhigh; KNOWN_THEOREMS + X77's result and table; angle: the
  strategy's first step (Gauss and Ricci on whole tori); cores 0-3, 2 GB, 4 h.
- X80: P1 b, the same, independent, Astra max (ultra); KNOWN_THEOREMS only; no angle; cores 4-7, 2 GB, 4 h.
- M140: P2, signed identities on the axis, repository, Opus xhigh; cores 8-11, 3 GB, 4 h.
- X81: P4, Q6's direction-field system, repository, Astra xhigh; cores 12-15, 2 GB, 4 h.
Late referees pending: M136 S1R3 (65537 still running; 65521 OOM), M132 C61t (r0 done; r32, r96 running), M138's
HPROBESEQ (D_H >= 34; addendum).

## Strategy for round 16 (done 3 Dec 22:2x)

`rounds/R16/STRATEGY.md` (Fable, not refereed; its own ideas are labelled heuristic). Proposals P1-P6 and verdicts on
the 10 candidates; stop list (dense (AX)(i) certificates incl. CERTH, capped top eliminations, census primes, (AX_p)
slices). Open for the user: the round's aim and lanes; CERTH against the go-rule (M138).

## Round 16 (opened 3 Dec 21:22)

Round 15 closed at 39d6525 (graph merge of 9 reviews, KNOWN_THEOREMS rewritten, record and its review; 454 facts).
R16's aim is not set yet: the strategy agent's STRATEGY.md first, then plan with the user. Carried over: M138 (paused),
late referees for M136 (ST2 at 65537, S1R3) and M132 (C61t with C53t); `rounds/R16/LANES.md`, Open items.

## Lane candidates

In `rounds/R16/LANES.md`, Next lanes (at most 10; `rules/ORCH.md`). X75 referee's (2) zero-sum boundary family is done
(X78, ACCEPTED); its (3) irregular divisors over the (c, d) plane: X78 treated the generic pole (REVIEW verdict 4, p >= 1, outline); what is left goes to the graph merge as open facts, no separate entry.
Tooling, no lane: M132 referee's assert in census_merge.py that all slices carry one twist flag.

## Notes

- Do not submit PLINE or PUNIV (M127's referee); cone_M60 skipped (the user).
- Next free IDs: M139, X80. Astra lanes in the repository: `swarm/ORCH/codex_lane.sh`; independent: `independent_lane.sh`.
- Outside the repository: `~/Code/lanes/` (independent lanes; `.venv` with numpy, scipy, sympy, mpmath, python-flint).
