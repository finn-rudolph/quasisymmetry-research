Last updated 2026-12-02 00:48 by the orchestrator (swarm/ORCH/open_round.sh)

# Round 14: lanes

Last merge commit: `ed996540441be944d647aabfa5cb38c766cdc27e` (2026-12-01 22:33, "[ORCH] round 13 closed (rounds 12 and 13): graph merge of 20 reviews and M117's list (248 -> 392 facts; (N) 2f15dd88, (N...").

Status: opened 2 Dec 00:48 after round 13's close. Aim (the user, 2 Dec, after the strategy panel `strategy/`): the four panel lanes as astra lanes X67-X70 (briefs by one brief writer; the first three at max effort); Job S as a detector (one point).

## Open items carried over

- CERT21D (JOBS.md NOTE row): on CERTIFICATE OK tell the user first; then the two-checker run and one referee with the
  ILINE6 and UNIVPURE7 addenda (`swarm/ORCH/WORKING_MEM.md`, cluster section).
- For the next graph merge (refereed after ed99654): `swarm/X64/REVIEW.md` (a new fact, notes for da2ce361),
  `swarm/X65/REVIEW.md`, `swarm/M127/REVIEW.md` (notes for dde531f1, 7be14893), M123's CONES addendum (88a1b9d).
- Cluster: Job S prepared by M128 (the user, 2 Dec; submission needs the user). Not submitted (the user, 2 Dec): cone_M60
  in the chart h = 41; PLINE, PUNIV (`swarm/M127/REVIEW.md`).
- Strategy panel (the user, 2 Dec 07:4x): astra, fable and opus at max effort write independent proposals for where the
  project goes next into `rounds/R14/strategy/{astra,fable,opus}.md` (brief: `rounds/R14/strategy/BRIEF.md`; they read
  the user's `rounds/R14/critic.md`). Not lanes: no IDs, no referee.
- R13 close follow-ups: INDEX.md entry for M123's large certificates; `statements/AX.dictionary.md` (M119); old facts
  citing the deleted knowledge base.

## Next lanes

At most three lines, each removed when its lane is launched or dropped (`rules/ORCH.md`, A lane's life).

- M132: symmetric (R4) at all constants and W (Opus); brief ready (`swarm/M132/BRIEF.md`), awaiting the user's go. The
  brief writer's census found an unrefereed non-Killing candidate mod 13 (`swarm/M132/BRIEF_NOTES.md`)
- Held: theory of the cokernel at infinity (assessment D5)

## Lanes

Next free IDs: M134 (Claude), X72 (Codex). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
| X71 | Pressure near-axis hierarchy to its first overdetermined level (panel: fable P3) | Planned: astra xhigh, cores 8-11, 2 GB, 4 h; brief writer (Opus) | not launched | DROPPED before launch 2 Dec: answered by the first test (`swarm/X71/BRIEF_NOTES.md`): first overdetermined level 4 as in vacuum, one profile constant per level, separants as in vacuum; but with pressure level 4 does not force Killing (M23 Thm 6, X31: non-Killing families die at level 6), so the lane would exclude nothing |
| M133 | Stellarator-symmetric pressure class (panel: opus P2) | Planned: Fable xhigh, cores 12-15, 2 GB, 4 h; brief writer (Opus) | not launched | DROPPED before launch 2 Dec (`swarm/M133/BRIEF_NOTES.md`): obstruction counts done (M100, X46); a full-domain (AX_p) run infeasible by the records; the footing of Theorem A_p is referee-sized (2-3 h) |
| X67 | Closure of the axis in R^3 at finite W (panel: astra P2 + opus P3): an identity along a closed axis from levels <= 4 and closure in R^3 forcing h_F >= 0 at every constant and W, or exactly why not; helix-on-cylinder filter | In the repository; astra (gpt-6.2-astra) max via codex_lane.sh; cores 0-3, 2 GB; brief writer (Opus) | 2 Dec 10:57, 4 h | RUNNING |
| X68 | Rigidity at level 4 by an argument at infinity (panel: fable P1) | Planned: astra max, cores 4-7, 2 GB, 4 h; brief writer (Opus) | not launched | DROPPED before launch 2 Dec: the brief writer's first test (`swarm/X68/BRIEF_NOTES.md`): the invariance step adds no condition on 240 directions; X62's step needs algebraic orbits; ends at complex zeros of Q survive; draft kept in `brief/` |
| X69 | Universal degree of (AX)(i) at stage 11, a measurement (panel: opus P1) | Planned: astra max, cores 8-11, 3 GB, 4 h; brief writer (Opus) | not launched | DROPPED before launch 2 Dec: answered by the brief writer's first test (`swarm/X69/BRIEF_NOTES.md`): line degree 36 mod 65521, universal expected near 39, M120's dense method about 1.9-5 TB; exact (i) needs new tooling or M93's lift |
| X70 | Field and pressure on a foliation of tori (panel: astra P1) | Planned: astra xhigh, cores 12-15, 1 GB, 4 h; brief writer (Opus) | not launched | DROPPED before launch 2 Dec: fails the critic's test (`swarm/X70/BRIEF_NOTES.md`): the all-ratios branch is C6 Lemma 2's (excluded); the ordinary branch is a Grad-Shafranov-type reformulation; Solov'ev control reproduced |
| M129 | Closure of the axis in R^3 at finite W (panel: astra P2 + opus P3): does level 4 force a constant P with P.T = A (A sign-definite), which would give (N) at every W != 0; else a rank count of the six closure functionals against the seven constants; else a closed non-Killing level-4 axis with h_F < 0 | In the repository; Opus max (Agent); cores 4-7, 2 GB; brief by the orchestrator (the user chose it from the panel, 2 Dec) | 2 Dec 09:20, 4 h | DROPPED 2 Dec 09:22 after about 2 min: the user moved the panel lanes to astra (astra max) with briefs by one brief writer instead of the orchestrator's; replaced by X67-X70. Nothing to keep (brief only) |
| M130 | Rigidity at level 4 by an argument at infinity (panel: fable P1): X62's dimension method for (R4) at all constants and all W; classify the dominant balances of M126's flow and show Xi_4 cannot stay constant in any; gate at 1 h (more than about twelve balances: stop) | In the repository; Fable xhigh (Agent); cores 8-11, 2 GB; brief by the orchestrator (the user, 2 Dec) | 2 Dec 09:20, 4 h (gate 1 h) | DROPPED 2 Dec 09:22 after about 2 min: the user moved the panel lanes to astra (astra max) with briefs by one brief writer instead of the orchestrator's; replaced by X67-X70. Nothing to keep (brief only) |
| M131 | Universal degree of (AX)(i) at stage 11 (panel: opus P1), a measurement: smallest D with a guard monomial times 1, on h0 = 0, a line, then the gap; cost of an exact Dixon certificate; job spec written, not registered | In the repository; Opus xhigh (Agent); cores 12-19, 3 GB; brief by the orchestrator (the user, 2 Dec) | 2 Dec 09:20, 4 h | DROPPED 2 Dec 09:22 after about 2 min: the user moved the panel lanes to astra (astra max) with briefs by one brief writer instead of the orchestrator's; replaced by X67-X70. Nothing to keep (brief only) |
| X66 | Field and pressure on a foliation of tori (panel: astra P1): the dichotomy (at most six period ratios on a torus, or a circle action preserving the metric and m), its proposed proof checked as the gate; then force balance across surfaces fixes a(t), p(t) | In the repository; astra (gpt-6.2-astra) xhigh via codex_lane.sh, CODEX_HOURS=4; cores 0-3, 1 GB; brief by the orchestrator (the user, 2 Dec) | 2 Dec 09:20, 4 h | DROPPED 2 Dec 09:22 after about 2 min: the user moved the panel lanes to astra (astra xhigh) with briefs by one brief writer instead of the orchestrator's; replaced by X67-X70. Nothing to keep (brief only) |
| M128 | Job S of X64's referee: package the stellarator-symmetric (R4) at one symmetric constant point, W free, (4 unknowns on the fixed set Fix) as a cluster request: msolve inputs at 2 primes x 2 points, read-out (Killing points only?), workstation smoke test with the positive control; register with sw ask, do not submit | In the repository, workstation only; Opus xhigh (Agent); cores 0-7, 6 GB; brief by the orchestrator (the user chose it, 2 Dec, no brief writer) | 2 Dec 07:26, about 1 h (stop by 1.5 h) | ENDED 2 Dec 08:20 after 53 min of work (07:26-08:20; the session was suspended overnight): Job S written as request M128/JOBS (REQ 08:19, not submitted): stage 1 (inputs, sha256, exact controls; 4 cores, 8 GB, 1 h), stage 2 six rab runs -g 1 -l 44 (4 in a new sign-group quotient chart X = k^2, B = bet^2, Z = k gam bet, rho: 2 points x 2 primes; 2 cross-checks in the referee's chart; 32 cores, 256 GB, 48 h, checkpointing driver), stage 3 exact only where rab != [1]. Controls OK at all 8 configurations (vdim 80 = 20 x 4; quotient 20 = 5 x 4); read-out tested on known answers; no smoke run finished within 5 GB (resources a guess). `swarm/M128/result.md`. 243k tokens. Referee (Opus xhigh, 23 min, 260k tokens; `swarm/M128/REVIEW.md`): sign-group reduction ACCEPTED (exact: parity for every order from the field's symmetries; the quotient map is a torus homomorphism with kernel G, free, onto; checked on the actual files), Fix and odd prolongations ACCEPTED (independent series derivation), read-out ACCEPTED ([1] means all points symmetric Killing; false ALL KILLING <= n/10^6 + (n/p)^2). New, CLAIM: V_sigma(12) is zero-dimensional at all 8 inputs (hyperplane cut gives [1] in seconds). Recommendation: submit with changes: drop the chart-(1) runs, seed 7 at both primes first (0.5 TB), seed 13 after with --mem from seed 7's peak, CKPT_ONE=1 from a pinned worktree. Critic's test: a rigid non-Killing solution at special constants is invisible to Job S by design; [1] is the expected answer, a non-[1] the informative one Job S (the user: one point): ALL KILLING at seed 7, both primes (rab [1], 4-6 min, 12-13 GB; JOBS.md 09:30); referee of the result running |
