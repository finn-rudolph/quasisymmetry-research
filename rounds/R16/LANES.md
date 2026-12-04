Last updated 2026-12-03 21:22 by the orchestrator (swarm/ORCH/open_round.sh)

# Round 16: lanes

Last merge commit: `39d65259d17c1dfd6bf0e2d2eaaeb958926a07e9` (2026-12-03 21:22, "[ORCH] round 15 closed: graph merge of 9 reviews (M120, M132, M136, M137, X75, X76, X77, X78, X79); KNOWN_THEOREMS rewri...").

Status: opened 3 Dec 21:22 after round 15's close. Agreed with the user (4 Dec): the first wave of `rounds/R16/STRATEGY.md` (Sec. 6): the area condition by two independent lanes (M139 Fable xhigh, X80 Astra max; different inputs and angles), signed identities on the axis (M140, Opus xhigh), Q6's direction-field system (X81, Astra xhigh). Brief writers from 07:5x.

## Open items carried over

- M138: ended by the user's decision (3 Dec 22:3x) with a short final turn (no CERTH, as the R16 strategy recommends);
  then its referee. HPROBESEQ (31528139, 1000G, 48 h) stays on the cluster and gets a late referee.
- Late cluster results, each refereed before a merge uses it: M136's ST2 (no answer at both primes, OOM at 398 GB; nothing to
  referee) and S1R3 at both primes (31469747, 31469748): an addendum to `swarm/M136/REVIEW.md`; M132's C61t reruns
  (31463544, 31467305, 31467306) with C53t (done, 2 survivors as expected): one late referee, rerunning
  `swarm/M132/review/addendum3/survivors_indep.py` and applying M136's W filter.
- The R16 strategy agent (not a lane; Fable xhigh, cores 8-11) is writing `rounds/R16/STRATEGY.md`.

## Next lanes

Lane candidates: proposals from referees, lanes or other agents, at most 10, each removed when launched or dropped
(`rules/ORCH.md`, A lane's life). Source in brackets.

- (R5_sigma) stratum 1 at the top rung, with level-6 rows as extra equations (level 5 made rung 2 far cheaper than
  level 4); repository, Opus, cluster [`swarm/M136/REVIEW.md`, Next steps 2]
- M136's follow-ups: (a) exact certificates over Q for strata 3 and 4 of (R5_sigma) (a Q(i) generator, or a hand
  proof for S4); (b) the same stratification for non-symmetric (R5); repository, Opus [`swarm/M136/REVIEW.md`, 3, 5]
- Pressure by X80's local method: (a) transfer the proof of B to full-profile pressure tubes (the referee: word for word; closes [2f603818] on filled tubes); (b) the axis-to-tube step with the current term; (c) if its obstruction is nonzero, the area condition with pressure [5c4e1065] becomes two functions on the axis (subsumes X77's follow-up (1)); 2-4 h, 2 GB, no cluster [`swarm/X80/REVIEW.md`, candidate 1; `swarm/M139/REVIEW.md`]
- Upgrade X80's CLAIM results for (N) (curvature with P(kappa, kappa') = 0; constant or algebraic torsion) by a second engine from the exported E, J, K (about 3 h); and X80's exact-fibre method to make X78's dominance sampling for (T) deterministic [`swarm/X80/REVIEW.md`, candidates 2-3]
- (R5): locate the exceptional constants, e.g. a symbolic line of profiles on the cluster; with an r = 2 dominance
  bound at a 31-bit prime and a quantified test at omega_G = l_FG = 0 [`swarm/X78/REVIEW.md`, Addendum 2026-12-03]
- X72's Section 12 write-up to ACCEPTED; aspect-ratio uniformity [`swarm/X72/REVIEW.md`]
- Small tooling lane: the certificate pipeline's hazards, now that CERT21F is done; Opus [`swarm/M135/REVIEW.md`,
  Next steps 2, items 1-3]
- Referee-style checks, no lane: a(p) in Theorem A_p against identity (5) [`swarm/X76/REVIEW.md`]; a line-by-line
  read of the valuation arguments behind X78's C7, C8 (about 1 h) [`swarm/X78/REVIEW.md`, Addendum 2026-12-03]
- Held: theory of the cokernel at infinity (assessment D5)

## Lanes

Next free IDs: M142 (Claude), X82 (Codex). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
| M138 | The go/no-go of the dense jet route to an exact (AX)(i) at stage 11, by measurement mod p: (P) the pure degree of the three-parameter core on the generic plane (X69's probe; D_P >= 37 closes the route) and, widened by the brief writer, (H) the pure degree of the h0 = 0 core, which the three-parameter core cannot reach (`swarm/M138/BRIEF.md`) | In the repository; Opus xhigh (Agent); cores 4-7, 2 GB; cluster; brief writer (Opus; first test: an elimination engine (msolve -e) reproduces X69's line ideal at D = 36; on the generic plane every pure form is divisible by h0 and s0; the decisive runs exceed 2 GB, to the cluster; dense plane probe 51-76 GB per parity, unrefereed) | 3 Dec 12:41, 4 h | ENDED 3 Dec 22:4x by the user's decision (final turn 4 min, 61k tokens; about 1 h 15 used of 4 h): the dense jet route to an exact (AX)(i) is a NO-GO (one prime, CLAIM): plane degree D_P = 41 (PLANESEQ) against the 36 the route needed, universal block about 8 TB at D = 40; no measured weighting fits (WSCAN); (H) line degree 30 on two lines, D_H unknown (HPROBESEQ still running, late referee); CERTH not built. Report `swarm/M138/result.md`. Referee (Opus; `swarm/M138/REVIEW.md`): NO-GO ACCEPTED (K_36 = 0 on the generic plane, so every universal certificate has degree >= 37: exact mod 65521, two engines; also at 65519); D_P = 41 CLAIM; a fixed part h0^5 g0^4 s0^8 in every certificate (CLAIM, two primes); size errors in the write-up, none changes the verdict; 0ff527cf's size note to be replaced at the merge |
| M140 | P2 of `rounds/R16/STRATEGY.md`: a signed identity (or its weak form at critical points of k) on closed elliptic axes from the level-5 first integrals; early test inside the level-5 set (Z_J, J <= 3) (`swarm/M140/BRIEF.md`) | In the repository; Opus xhigh (Agent); cores 8-11, 3 GB; cluster; brief writer (Opus; first test: the strategy's LP on X67's axes cannot fail, a degree-1 multiplier on the Xi_4 row works; replaced by the Z_J test) | 4 Dec 08:35, 4 h | ENDED 4 Dec 10:49 (2 h 12 of 4 h; 149k tokens, 195 tool uses): the weak form (SI_w) gives nothing below order 5 (D^2 k of both signs on real Z_3, interval-certified, and on the symmetric Z_4); the lever is dimension uniform in the constants: (D_J) dim Z_J <= 0 gives (N) on the chart, (D'_J) gives (T), (E_J) Z'_J empty gives (R5); expected (D_4), (D'_4), (E_5); the brief missed the symmetric stratum (dims 7, 4, 3, 0, empty); no identity shapes searched. Report `swarm/M140/result.md`. Referee (Opus, 18 min, 266k tokens, 57 tool uses; `swarm/M140/REVIEW.md`): real Z_3 points with both signs ACCEPTED (exact; independent row check); symmetric Z_4 points ACCEPTED (two certified); (SI_w) fails through order 4 ACCEPTED; (D_J), (D'_J), (E_J) ACCEPTED; target (E_5) replaced by (E'_4) (every point of Z'_4 has Dk = 0; the exact finite form of complex (R5)); (SI) itself not attempted, no negative to record; no accepted fact affected |
| X81 | P4 of `rounds/R16/STRATEGY.md`: Q6 for tokamaks [cb872ec6], the exceptional-direction-field system for (s, U, V) by angular sector; X79 referee's Next steps 1-3 (`swarm/X81/BRIEF.md`) | In the repository; Astra xhigh (codex_lane.sh); cores 12-15, 2 GB; cluster; brief writer (Opus; first test mod p: the linearized lambda = 0 system closes by order 12; X20, X19 k^2 = 1 rigid; X19 k^2 = 1/11 has 4 profile directions) | 4 Dec 08:40, 4 h | RUNNING |
| M139 | P1 a of `rounds/R16/STRATEGY.md`: the area condition (A: must u preserve torus area on a flat QS vacuum tube with W != 0, holonomy allowed?) and the off-diagonal strain (B) (`statements/area_condition_vacuum.md`, `swarm/M139/BRIEF.md`) | Independent; Fable xhigh; inputs KNOWN_THEOREMS + X77's result and tables; angle: flatness on chi-modes on whole tori (Gauss, Ricci); cores 0-3, 2 GB; no cluster; brief writer (Opus; first test exact: charts checked, Killing helical tubes satisfy the hypotheses) | 4 Dec 08:43, 4 h | ENDED 4 Dec 12:42 (on its own; 239 min of wall time incl. the 61 min suspension; 244 turns, 10710 s, 71.9 USD): B proved for every flat QS vacuum tube (any holonomy), with Theorems B', C, D extending it; A open: equivalent to grad psi/|grad psi|^2 commuting with u; whole-torus identities lose the sign. A resume of 12:44 (suspension) was stopped at 12:54 at the user's request, no final turn. Collected to `swarm/M139/lane/` (`result.md`). Referee (Opus, 30 min, 303k tokens, 70 tool uses; `swarm/M139/REVIEW.md`): Theorem B ACCEPTED (independent sympy re-derivation; new content is the flat case with holonomy: in R^3 it already follows from Prop. 7 + [9a2c8571]); B', Prop. 7, C, D, D'(a) ACCEPTED; Addendum, D'(b-d), Prop. E in outline; pole orders CLAIM; A open (reduced to [u, grad psi/|grad psi|^2] = 0); the 12:51 pole claim unchecked, not to be quoted; no fact contradicted |
| X80 | P1 b: the same statement as M139, bare question (`swarm/X80/BRIEF.md`) | Independent; Astra max (ultra); inputs KNOWN_THEOREMS only; no angle; cores 4-7, 2 GB; no cluster; brief writer as M139 | 4 Dec 08:43, 4 h | ENDED 4 Dec 13:52 (turn 1 killed rc 137 at 11:33 and resumed; stopped 12:43 after the suspension, final turn, resumed 1 h at 12:54; completed turns: 146M input tokens (145.6M cached), 0.82M output): B proved (local argument at the axis, any holonomy); A open: holds iff the 5-jet of u(|u|^2) vanishes at one axis point; sufficient conditions on the axis; a non-Killing orbit has Zariski closure of dimension 2-4. Collected to `swarm/X80/lane/` (`result.md`). Referee (Opus, 27 min, 354k tokens, 62 tool uses; `swarm/X80/REVIEW.md`): B ACCEPTED (local, needs neither closed fibres nor W != 0); A reduces to the axis (Killing iff L_u g = 0 on the axis) ACCEPTED; single-point test (axial strain vanishing to order >= 4 at one point) ACCEPTED; E, J, K ACCEPTED as tools; no (N)-pair has an axis with a real algebraic arc ACCEPTED (new part of (N)); fixed strain directions in outline; about 13 further partial results on A CLAIM; no error found |
| M141 | Small-prime evidence with pressure: F_p-census of the stellarator-symmetric pressure class near the axis at all constants (levels <= 4 as a flow on 7 numbers, 11 census coordinates), level-5/6 filter; controls X31's H = 0 family, helices, P* on the vacuum slice (`swarm/M141/BRIEF.md`) | In the repository; Opus xhigh (Agent); cores 8-11, 3 GB; cluster; brief writer (Opus; first test exact: M133's gate passed, all controls pass; primes 7, 11, 13, since a pressure prime costs p^3 more than vacuum) | 4 Dec 13:28, 4 h | RUNNING |
