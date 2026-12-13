Last updated 2026-12-13 07:59 by the orchestrator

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

[X154](../../swarm/X154/REVIEW.md) and [X155](../../swarm/X155/REVIEW.md) reduce the question to
circularity of the axis. [X156](../../swarm/X156/REVIEW.md) and [X157](../../swarm/X157/REVIEW.md)
cover both singular ranks of the Hessian of the action primitive. [X151](../../swarm/X151/REVIEW.md#10-application--accepted-within-the-stated-coverage),
[X153](../../swarm/X153/REVIEW.md), [X152](../../swarm/X152/REVIEW.md) and [X159](../../swarm/X159/REVIEW.md)
reduce the definite case to a constant nonzero integer relative phase speed near the axis with a
nonzero degree-one transported pair. [X160](../../swarm/X160/REVIEW.md) forces the differential field
of the axial Taylor series to have transcendence degree two at every point. [X158](../../swarm/X158/REVIEW.md)
then forces unbounded tilt at every clock endpoint over generic curvature. The actual
coverage from the original angular hypotheses is being audited by [X162](../../swarm/X162/BRIEF.md).

[X161](../../swarm/X161/theorem.md) reports a candidate exclusion of the whole remaining
first-pair case using curvature poles over a generic clock. This needs independent
review and [X162's audit](../../swarm/X162/proof.md) of the entire implication.
Keep the alternative direct projection in reserve during review.

The user also asked on 13 Dec whether pressure nonconstancy is necessary. [X164](../../swarm/X164/BRIEF.md)
checks the extension to constant pressure with nonzero curl, including rational plateaus.

### Alternatives if a gap remains

- **X163 in reserve, never launched.** The [brief](../../swarm/X163/BRIEF.md)
  tests a tilt pole over generic curvature at clock infinity. The [pilot](../../swarm/X163/brief/pilot.md)
  regularizes the forced equations. Combine with [X158's bounded case](../../swarm/X158/bounded.md)
  if X161's curvature projection leaves a gap. X158's repair was accepted at 07:31.
- **Area preservation.** Can Euclidean flatness and periodicity force $K(|K|^2)=0$ for the normalized
  symmetry generator on a regular tube with the full current profile? Try integrating the remaining
  curvature equations along the circle action. [X77](../../knowledge/graph/6628b8e7.md) then gives a
  Killing field where $B\cdot K\ne0$. Check any identity against the
  [curved counterexamples](../../swarm/X77/REVIEW.md#L315).

### Conditional pressure work

- **Spatial search.** Before [S6 §8.1](strategy/strategy.tex#L441) uses M178 in bulk,
  [correct the closure flags and input bounds](../../swarm/M178/REVIEW.md#next-steps).
  Compare intrinsic and spatial solutions with independent resolution checks. Treat identity
  rotation separately and require both returns on the full circuit.
- **Finite tests.** [S6 §7.7](strategy/strategy.tex#L429) keeps the crossing test only if a new
  reduction saves a parameter or a degree, e.g. via [X82's axial strain test](../../knowledge/graph/f169f79b.md).
  [Theorem $A_p$](../../knowledge/graph/190c9e49.md) assumes stellarator symmetry
  and the open $(AX_p)$. Spend cluster time on a test that distinguishes proposed families, with known
  controls. [M141's late review](../../swarm/M141/REVIEW.md#L349) shows why one prime can miss
  entire components. A mod-19 census alone cannot establish real rigidity.
  The [varying-$T_q$ slice at 29](../../swarm/M141/REVIEW.md#L467) would test the search on
  a non-real family.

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
| X161 | First-degree transport in dimension two with unbounded tilt | repository, Astra persistent, 0-3, 3 GB, cluster | 2026-12-13 06:39, 5 h | ENDED 07:47, 36,014,765 tokens. [CLAIM](../../swarm/X161/result.md) curvature projection excludes every dimension-two first-pair germ. Astra xhigh referee running. |
| X162 | Review lane. Does the case split prove the full angular implication in Question 1? | repository, Astra persistent, 12-15, 2 GB, cluster | 2026-12-13 06:48, 5 h | RUNNING. [Brief](../../swarm/X162/BRIEF.md) Audit every link from the original hypotheses to global symmetry and isolate outstanding inputs. |
| X164 | Review lane. Is any pressure variation needed in the angular argument? | repository, Astra xhigh, 8-11, 2 GB, cluster | 2026-12-13 07:59, 2 h | RUNNING. [Brief](../../swarm/X164/BRIEF.md) Check all force-free fields with variable proportionality and closed lines. |
