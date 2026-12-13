Last updated 2026-12-13 03:57 by the orchestrator

# Round 22: lanes

Last merge commit: `8e95003173e555ac499205dc2ec18cb3103c8931` (2026-12-12 20:27, "[ORCH] Close R21 with exact one-surface QS examples, vacuum shell rigidity and the shear results").

Opened 12 Dec 2026 at 20:42 after round 21's close. The user's [aim](aim.md) is to
"Answer Question 1 from OPEN_QUESTIONS.md in the case with pressure".

## Agents that are not lanes

**[S6](strategy/PROMPT.md) finished on 12 Dec, 20:52:38–22:10:15 EST.** Astra max with web search,
cores 0–3, 4 GB, four hours available. Usage was 45,727,325 tokens including cached input.
The [strategy](strategy/strategy.tex) and [notes](strategy/notes.md) include seven internal checks.
The local PDF has 45 pages. Question 1 remains open.

S6 [reassessed the R16/R17 proposals](strategy/strategy.tex#L143) as [requested](strategy/INBOX.md).
It recommends [four independent checks](strategy/strategy.tex#L345) before or alongside two longer
investigations. Test [real periodic solutions with spatial closure](strategy/strategy.tex#L354) and
[angular QS on closed lines at small denominators](strategy/strategy.tex#L380), starting with 1 and 2.

**[Q5](strategy/REVIEW_PROMPT.md) finished on 12 Dec, 22:38:33–23:20:52 EST.** Astra max with web
search, cores 0–3, 4 GB, 25,622,828 tokens including cached input. The [independent referee](strategy/REVIEW.md)
accepted the main deductions of A–F at `358b8de` within their hypotheses and reproduced all seven checks.
For smooth angular fields the order-six contact result yields formal symmetry. Question 1 remains open.
Use the [corrections](strategy/REVIEW.md#errors-and-overstatements) and [graph proposals](strategy/REVIEW.md#relation-to-the-graph)
at the close, including the X34 upgrade, all eight singular lifts at 17 and the stationary-slope exclusion.
On 13 Dec X156's brief writer corrected [the quartic trace](strategy/review/moments.md#third-jets).
Use the corrected coefficient $-24/A_0$ in S6 (q4) and Q5 §3c and graph proposal 6.

## Open items carried over

- [Job 32790516](JOBS.md) is running the separate paranoid comparator check of QS.N. If it succeeds,
  record the result at the close in the round record and the note on [a221f893].

## Next lanes

The user authorized Astra on open items of [S6's research list](strategy/strategy.tex#L354)
and on especially important, interesting follow-ups from lanes or referees. Choose effort by
difficulty and expected length. Follow [Q5's priorities and qualifications](strategy/REVIEW.md#next-steps).
For [Question 1](../../OPEN_QUESTIONS.md#L25) require one fixed helicity on **every** regular torus. The pressure profile can have flat
intervals. A proof must recover one rotation axis for the field and the given tori throughout the solid.
The [R16](../R16/LANES.md#L37) and [R17](../R17/LANES.md#L29) pressure proposals were
[parked during the vacuum work](../R18/LANES.md#L32).

### First choices for Question 1

- **Area preservation.** Can Euclidean flatness and periodicity force $K(|K|^2)=0$ for the normalized
  symmetry generator on a regular tube with the full current profile? Try integrating the remaining
  curvature equations along the circle action. [X77](../../knowledge/graph/6628b8e7.md) then gives a
  Killing field where $B\cdot K\ne0$. Check any identity against the
  [curved counterexamples](../../swarm/X77/REVIEW.md#L315).
- **Rank one.** [S6 §7.6](strategy/strategy.tex#L421) proposes the disk recurrence for both kernel orientations.
  A circle now suffices for [local rotation](../../swarm/X154/REVIEW.md) in every rank.
  Test [Q5's proposed finite-order corollary](strategy/REVIEW.md#L277) on the rank-one branch.
  [X82](../../knowledge/graph/256043c4.md) assumes a definite transverse flux Hessian at the axis.
- **Contact at a curved axis.** Hold pending [X151](../../swarm/X151/level5.md) review.
  Together with [X153](../../swarm/X153/REVIEW.md) this would force constant data
  directly on the particular branch covered by [Q5](strategy/REVIEW.md#relation-to-the-graph).
  Distinguish the full-profile and angular conclusions of [Appendix E](strategy/REVIEW.md#L329).
  [X143](../../knowledge/graph/c34a9df4.md) is a useful check for one prescribed first jet.

- **Low harmonics on moving axes.** After X152's review, use [X151's proposal](../../swarm/X151/result.md)
  and [X153's polar test](../../swarm/X153/REVIEW.md#next-steps) on the remaining transported
  coefficients. Check row ranks with the oscillators present. Start at denominator three
  if it is still open.

### Conditional pressure work

- **Spatial search.** Before [S6 §8.1](strategy/strategy.tex#L441) uses M178 in bulk,
  [correct the closure flags and input bounds](../../swarm/M178/REVIEW.md#next-steps).
  Compare intrinsic and spatial solutions with independent resolution checks. Treat identity
  rotation separately and require both returns on the full circuit.
- **Fast poles on algebraic orbits.** Hold [S6 §7.4](strategy/strategy.tex#L391) pending review of
  [X151 Theorem L](../../swarm/X151/algebraic_rigidity.md), which would settle the real case. Use
  [M179's corrected order-eight system](../../swarm/M179/review/through8.json). If still needed
  after X151's global argument, test [degree nine and physical level six](../../swarm/M179/REVIEW.md#open-questions-and-next-steps)
  for the surviving real profile constraints and both sign choices.
- **Finite tests.** [S6 §7.7](strategy/strategy.tex#L429) keeps the crossing test only if a new
  reduction saves a parameter or a degree, e.g. via [X82's axial strain test](../../knowledge/graph/f169f79b.md).
  [Theorem $A_p$](../../knowledge/graph/190c9e49.md) assumes stellarator symmetry
  and the open $(AX_p)$. Spend cluster time on a test that distinguishes proposed families, with known
  controls. [M141's late review](../../swarm/M141/REVIEW.md#L349) shows why one prime can miss
  entire components. A mod-19 census alone cannot establish real rigidity.
  The [varying-$T_q$ slice at 29](../../swarm/M141/REVIEW.md#L467) would test the search on
  a non-real family.

## Lanes

Next free IDs: M180 (Claude) and X157 (Astra). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
| M178 | Spatial closure for periodic curvature and torsion | repository, Opus xhigh, 4-7, 1 GB, cluster | 2026-12-12 22:51, 2 h | ENDED 23:21, 136 turns, 1,833,490 ms, USD 7.19. ACCEPTED controls and ranks 2 and 6 at all X31 roots. Automatic flags can fail. [Astra xhigh referee](../../swarm/M178/REVIEW.md) 6,330,215 tokens. |
| M179 | Resonances and degree-seven table at fast curvature poles | repository, Opus xhigh, 8-11, 2 GB, cluster | 2026-12-12 22:51, 3 h | ENDED 13 Dec 01:18, 198 turns, 8,830,572 ms, USD 13.27. ACCEPTED through eight with two normalization corrections and real profile restrictions. [Astra xhigh referee](../../swarm/M179/REVIEW.md) 7,567,105 tokens. |
| X151 | S6 §7.2. Must a real closed axis satisfying the ten pressure rows be circular? | repository, Astra persistent, 12-15, 2 GB, cluster | 2026-12-12 22:52, 5 h | ENDED 13 Dec 03:46, 192,152,627 tokens. [CLAIM](../../swarm/X151/result.md) smooth local level-six rigidity on the particular branch, also with quartic modes. Astra xhigh referee running. |
| X152 | S6 §7.3. Angular QS with a current defect on closed field lines | repository, Astra persistent, 0-3, 3 GB, cluster | 2026-12-12 23:34, 5 h | RUNNING. [Brief](../../swarm/X152/BRIEF.md) Try a construction or obstruction at denominators one and two with zero shear. |
| X153 | S6 §7.5. Dimension of moving orbits at fixed compatible profiles | repository, Astra persistent, 4-7, 2 GB, cluster | 2026-12-13 00:27, 5 h | ENDED 02:34, 81,253,076 tokens. ACCEPTED algebraicity of real analytic germs from four particular rows through level five. [Astra xhigh referee](../../swarm/X153/REVIEW.md) 11,104,301 tokens. |
| X154 | S6 §7.6. Does formal rotation force actual symmetry near the core? | repository, Astra persistent, 8-11, 2 GB, cluster | 2026-12-13 01:36, 5 h | ENDED 03:35, 50,354,296 tokens. ACCEPTED a circle forces actual local symmetry in every Hessian rank, including flat primitives. [Astra xhigh referee](../../swarm/X154/REVIEW.md) 7,185,773 tokens. |
| X155 | S6 §7.6. Continue a rotation across a regular purely poloidal torus | repository, Astra persistent, 4-7, 2 GB, cluster | 2026-12-13 03:01, 5 h | ENDED 03:51, 14,663,268 tokens. [CLAIM](../../swarm/X155/result.md) rotation propagates across arbitrary regular zeros of the pairing. Astra xhigh referee running. |
| X156 | S6 §7.6. Circularity at zero Hessian with a nonzero quartic primitive | repository, Astra persistent, 8-11, 2 GB, cluster | 2026-12-13 03:57, 5 h | RUNNING. [Brief](../../swarm/X156/BRIEF.md) Test the moment equations and spatial closure, including semidefinite quartics. |
