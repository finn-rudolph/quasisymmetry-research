Last updated 2026-12-13 09:10 by the orchestrator

# Round 22: lanes

Last merge commit: `8e95003173e555ac499205dc2ec18cb3103c8931` (2026-12-12 20:27, "[ORCH] Close R21 with exact one-surface QS examples, vacuum shell rigidity and the shear results").

Opened 12 Dec 2026 at 20:42 after round 21's close. The user's [aim](aim.md) was to
"Answer Question 1 from OPEN_QUESTIONS.md in the case with pressure".

Closed 13 Dec 2026 with all fifteen lanes and reviews complete. [Record](RESULTS.md) ·
[Closing review](RESULTS_REVIEW.md) · [Graph snapshot](STATUS.md)

## Agents that are not lanes

**[S6](strategy/PROMPT.md) finished on 12 Dec, 20:52:38–22:10:15 EST.** Astra max with web search,
cores 0–3, 4 GB, four hours available. Usage was 45,727,325 tokens including cached input.
The [strategy](strategy/strategy.tex) and [notes](strategy/notes.md) include seven internal checks.
The local PDF has 45 pages. Question 1 was open at this stage.

S6 [reassessed the R16/R17 proposals](strategy/strategy.tex#L143) as [requested](strategy/INBOX.md).
It recommends [four independent checks](strategy/strategy.tex#L345) before or alongside two longer
investigations. Test [real periodic solutions with spatial closure](strategy/strategy.tex#L354) and
[angular QS on closed lines at small denominators](strategy/strategy.tex#L380), starting with 1 and 2.

**[Q5](strategy/REVIEW_PROMPT.md) finished on 12 Dec, 22:38:33–23:20:52 EST.** Astra max with web
search, cores 0–3, 4 GB, 25,622,828 tokens including cached input. The [independent referee](strategy/REVIEW.md)
accepted the main deductions of A–F at `358b8de` within their hypotheses and reproduced all seven checks.
For smooth angular fields the order-six contact result yields formal symmetry. At that point Question 1 was open.
See the [corrections](strategy/REVIEW.md#errors-and-overstatements) and [graph proposals](strategy/REVIEW.md#relation-to-the-graph)
including the X34 upgrade, all eight singular lifts at 17 and the stationary-slope exclusion.
On 13 Dec X156's brief writer corrected [the quartic trace](strategy/review/moments.md#third-jets).
Use the corrected coefficient $-24/A_0$ in S6 (q4) and Q5 §3c and graph proposal 6.

## Open items carried over

- [Job 32790516](JOBS.md) is running the separate paranoid comparator check of QS.N.
  It had reached lean4lean at the close. Carry the pending check forward.

## Outcome

[Question 1](../../OPEN_QUESTIONS.md#L25) is settled under the stated smooth angular
filling hypotheses. [X162's proof](../../swarm/X162/proof.md) and [referee](../../swarm/X162/REVIEW.md)
give one rotation group preserving the field and every given torus. On 13 Dec the user
asked whether pressure variation is necessary. [X164's referee](../../swarm/X164/REVIEW.md)
also confirms the force-free case, independence from (N) and both deductions of (N).

[X154](../../swarm/X154/REVIEW.md) and [X155](../../swarm/X155/REVIEW.md) reduce the
problem to proving circularity. [X156](../../swarm/X156/REVIEW.md) and
[X157](../../swarm/X157/REVIEW.md) handle both singular ranks. On a definite disk,
[X151](../../swarm/X151/REVIEW.md), [X153](../../swarm/X153/REVIEW.md),
[X152](../../swarm/X152/REVIEW.md) and [X159](../../swarm/X159/REVIEW.md)
leave an initial plateau of nonzero integer relative speed with a first transported pair.
[X160](../../swarm/X160/REVIEW.md) and [X161](../../swarm/X161/REVIEW.md) exclude
that possibility. [X158](../../swarm/X158/REVIEW.md) supplies additional exclusions.
The [X163 pilot](../../swarm/X163/BRIEF_NOTES.md) was archived without a research launch.
The proof of the last step bypasses the tilt split. Use the corrected multiplier
regularity at [S6 line 945](strategy/strategy.tex#L945).

## Next lanes

Proposals for later rounds, subject to the next aim. None is required to close R22.

- **An interior QS shell with current.** [Question 2.a](../../OPEN_QUESTIONS.md#L37).
  [X164](../../swarm/X164/REVIEW.md#open-questions-and-next-steps) suggests starting
  with nonvacuum force-free shells. Can one force a rotational subinterval on a
  transverse rational band without QS at the core? Check the precise continuation
  hypotheses of [X155](../../swarm/X155/REVIEW.md).
- **An isodynamic torus.** [X162](../../swarm/X162/REVIEW.md#open-questions)
  asks whether a rotation can continue through one constant-strength torus separating
  two angular regions. Compare finite and infinite orders of Fourier vanishing.
- **Closure at level five.** For the real moving families at nonzero pressure slope,
  can a spatially closed axis survive? See [X164](../../swarm/X164/REVIEW.md#open-questions-and-next-steps).
  Require both the frame and the position to return. Verify numerical errors
  independently as [M178's referee](../../swarm/M178/REVIEW.md#next-steps) recommends.
- **Level four with transport.** [X164](../../swarm/X164/REVIEW.md#open-questions-and-next-steps)
  asks about a real germ with degree-one transport and a spatially closed
  quadratic example at zero pressure. These are questions about finite tests.

## Lanes

Next free IDs: M180 (Claude) and X165 (Astra). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
| M178 | Spatial closure for periodic curvature and torsion | repository, Opus xhigh, 4-7, 1 GB, cluster | 2026-12-12 22:51, 2 h | ENDED 23:21, 136 turns, 1,833,490 ms, USD 7.19. ACCEPTED controls and ranks 2 and 6 at all X31 roots. Automatic flags can fail. [Astra xhigh referee](../../swarm/M178/REVIEW.md) 6,330,215 tokens. |
| M179 | Resonances and degree-seven table at fast curvature poles | repository, Opus xhigh, 8-11, 2 GB, cluster | 2026-12-12 22:51, 3 h | ENDED 13 Dec 01:18, 198 turns, 8,830,572 ms, USD 13.27. ACCEPTED through eight with two normalization corrections and real profile restrictions. [Astra xhigh referee](../../swarm/M179/REVIEW.md) 7,567,105 tokens. |
| X151 | S6 §7.2. Must a real closed axis satisfying the ten pressure rows be circular? | repository, Astra persistent, 12-15, 2 GB, cluster | 2026-12-12 22:52, 5 h | ENDED 13 Dec 03:46, 192,152,627 tokens. ACCEPTED real level-six rigidity with degrees one to three particular, level-five classification and real level-four counterexample. [Astra xhigh referee](../../swarm/X151/REVIEW.md) 13,134,871 tokens. |
| X152 | S6 §7.3. Angular QS with a current defect on closed field lines | repository, Astra persistent, 0-3, 3 GB, cluster | 2026-12-12 23:34, 5 h | ENDED 13 Dec 04:32, 189,741,391 tokens. ACCEPTED cubic and algebraic exclusions. Only linear and quadratic activation remain on the definite nonzero-speed branch. [Astra xhigh referee](../../swarm/X152/REVIEW.md) 11,199,535 tokens. |
| X153 | S6 §7.5. Dimension of moving orbits at fixed compatible profiles | repository, Astra persistent, 4-7, 2 GB, cluster | 2026-12-13 00:27, 5 h | ENDED 02:34, 81,253,076 tokens. ACCEPTED algebraicity of real analytic germs from four particular rows through level five. [Astra xhigh referee](../../swarm/X153/REVIEW.md) 11,104,301 tokens. |
| X154 | S6 §7.6. Does formal rotation force actual symmetry near the core? | repository, Astra persistent, 8-11, 2 GB, cluster | 2026-12-13 01:36, 5 h | ENDED 03:35, 50,354,296 tokens. ACCEPTED a circle forces actual local symmetry in every Hessian rank, including flat primitives. [Astra xhigh referee](../../swarm/X154/REVIEW.md) 7,185,773 tokens. |
| X155 | S6 §7.6. Continue a rotation across a regular purely poloidal torus | repository, Astra persistent, 4-7, 2 GB, cluster | 2026-12-13 03:01, 5 h | ENDED 03:51, 14,663,268 tokens. ACCEPTED propagation through any regular pairing zero and one-leaf criterion under angular QS throughout. [Astra xhigh referee](../../swarm/X155/REVIEW.md) 4,717,129 tokens. |
| X156 | S6 §7.6. Circularity at zero Hessian with a nonzero quartic primitive | repository, Astra persistent, 8-11, 2 GB, cluster | 2026-12-13 03:57, 5 h | ENDED 04:21, 5,400,376 tokens. ACCEPTED global symmetry for the entire zero-Hessian case. The quartic is round in physical normal coordinates. [Astra xhigh referee](../../swarm/X156/REVIEW.md) 3,791,756 tokens. |
| X157 | S6 §7.6. Does a rank-one action primitive force a circular axis? | repository, Astra persistent, 12-15, 2 GB, cluster | 2026-12-13 04:13, 5 h | ENDED 06:27, 87,663,467 tokens. ACCEPTED rank one forces circularity in both orientations, including flat residual minima. [Astra xhigh referee](../../swarm/X157/REVIEW.md) 12,867,139 tokens. |
| X158 | S6 §7.3. Noncircular axis with cubic transport at denominator three | repository, Astra persistent, 4-7, 2 GB, cluster | 2026-12-13 04:15, 5 h | ENDED 07:08, 98,239,942 tokens. ACCEPTED P5 cubic obstruction at q=3, unique nonclosing q=1 cubic case and first-pair bounded tilt exclusion including Z. [Astra xhigh referee](../../swarm/X158/REVIEW.md) 10,586,526 tokens. |
| X159 | S6 §7.3. Can quadratic transport support a noncircular pressure axis? | repository, Astra persistent, 8-11, 2 GB, cluster | 2026-12-13 04:40, 5 h | ENDED 06:30, 61,168,536 tokens. ACCEPTED quadratic-first transport impossible on real level-six germs, both denominators. [Astra xhigh referee](../../swarm/X159/REVIEW.md) 13,497,241 tokens. |
| X160 | S6 §7.3. First-degree transport in transcendence degree three | repository, Astra persistent, 0-3, 3 GB, cluster | 2026-12-13 04:58, 5 h | ENDED 06:16, 36,774,437 tokens. ACCEPTED dimension three excluded at level five. First-degree transport forces dimension two at level six. [Astra xhigh referee](../../swarm/X160/REVIEW.md) 10,928,891 tokens. |
| X161 | First-degree transport in dimension two with unbounded tilt | repository, Astra persistent, 0-3, 3 GB, cluster | 2026-12-13 06:39, 5 h | ENDED 07:47, 36,014,765 tokens. ACCEPTED four-row theorem with field hypotheses. No real first-pair germ at level six. [Astra xhigh referee](../../swarm/X161/REVIEW.md) 6,735,006 tokens. |
| X162 | Review lane. Does the case split prove the full angular implication in Question 1? | repository, Astra persistent, 12-15, 2 GB, cluster | 2026-12-13 06:48, 5 h | ENDED 08:16, 44,115,490 tokens. ACCEPTED global rotation of field and given tori, including constant pressure and force-free current. [Astra xhigh referee](../../swarm/X162/REVIEW.md) 8,912,243 tokens. |
| X164 | Review lane. Is any pressure variation needed in the angular argument? | repository, Astra xhigh, 8-11, 2 GB, cluster | 2026-12-13 07:59, 2 h | ENDED 08:28, 17,195,539 tokens. ACCEPTED arbitrary pressure, two independent deductions of (N), and sharper real P5 classification. [Astra xhigh referee](../../swarm/X164/REVIEW.md) 9,493,559 tokens. |
