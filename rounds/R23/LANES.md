Last updated 2026-12-13 18:05 by the orchestrator

# Round 23: lanes

Last merge commit: `39eeb1fce46a4a28573df6be0e6993086069c5bf` (2026-12-13 09:11, "[ORCH] Close R22 with angular rigidity for smooth filled equilibria at arbitrary pressure").

Status: opened 13 Dec 10:07 after round 22's close. The [aim](aim.md) is to simplify and conceptualize X161’s proof and put it in a broader context.

## Open items carried over

- The separate [QS.N comparator](JOBS.md) job 32790516 is still running. Exit 0 requires acceptance by all six kernels and the axiom check.

## Next lanes

Lane candidates: proposals from referees, lanes or other agents, each removed when launched or dropped; kept clean
(`rules/ORCH.md`, A lane's life). Source in brackets.

### Follow-ups from R23

- **Rotation through a zero of the pairing.** Start with a simple zero of
  $A=B\cdot K$ in an angular interval. Can the corrected trace in [X168](../../swarm/X168/result.md)
  lower the derivative count to C⁶? See [M184’s referee](../../swarm/M184/REVIEW.md#open-questions).
  A general proof also needs higher-order and flat zeros.

- **Local rotation at a rank-one core.** Seek C⁶ for the remaining transverse
  Hessian rank, starting with [X165’s singular analysis](../../swarm/X165/singular.md).
  Check both circularity and local rotation. Proposed by ORCH.

- **Accumulating isodynamic tori.** First test whether a common primitive
  line suffices on a band with an arbitrary closed set of isodynamic levels.
  [M186’s referee](../../swarm/M186/REVIEW.md#next-steps) suggests a short proof.
  Track loss of uniformity if the line varies between angular intervals.

- **Two isolated tori.** Check the [M183 referee’s stronger proof](../../swarm/M183/review/fibres.md)
  before searching for transcendental examples in the single-chart vacuum class.
  An isolated pair outside that class, including two genuinely different helicities,
  remains open. See [the review](../../swarm/M183/REVIEW.md#next-steps).

- **Definite C⁵ core with circular axis.** Can the trace estimate give actual
  rotation with one fewer derivative? See [M184’s referee](../../swarm/M184/REVIEW.md#next-steps)
  for the quadratic traces and two proposed extensions.
- **What happens for C¹ fields?** [X165’s referee](../../swarm/X165/REVIEW.md#next-steps)
  suggests testing fractional powers in one transported mode on a rational
  interval.

- **Can P4 exclude transport when curvature and the clock are independent?**
  [X165’s referee](../../swarm/X165/REVIEW_1.md#open-questions-and-next-steps)
  suggests checking [the preliminary calculation](../../swarm/X165/review/p4.md)
  before testing the remaining resonances. The unrestricted P4 existence and
  closed-axis questions in X164’s second proposal are resolved.

- **Pressure continuation at nonzero shear.** Can a sign change of local shear
  spoil propagation at an irrational join? [X167’s referee](../../swarm/X167/REVIEW.md#next-steps)
  suggests a finite Fourier correction. The normal estimate remains open.

- **Can a drift score improve designs after re-solving the equilibrium?**
  [M182’s referee](../../swarm/M182/REVIEW.md#open-questions-and-next-steps)
  recommends testing broader pitch bands and radial edges on unseen geometry.
  [X166’s referee](../../swarm/X166/REVIEW.md#next-steps) recommends comparing
  capped phase at several operating points. Check split wells and drop the hard threshold.

- **Can two vacuum tori give a uniform fourth-order bound?** Check whether
  the vacuum equations permit the [two-ellipse residual](../../swarm/X166/REVIEW.md#next-steps).
  This quantitative question differs from M183.

## Lanes

Next free IDs: M187 (Claude), X169 (Astra). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
| X165 | Simplify X161 and assess C¹ regularity | repository, Astra xhigh, 0-3, 2 GB, cluster | 2026-12-13 10:08, 4 h total. Resumed 2026-12-13 11:19, 190 min left | ENDED. [Simplification and P4 examples](../../swarm/X165/REVIEW_1.md) and [finite regularity](../../swarm/X165/REVIEW.md) ACCEPTED. C¹ fields open. Lane 38,647,453 tokens across both sessions, referees 11,886,407 and 7,747,061. |
| X166 | What follows for stellarator design? | repository, Astra persistent, 4-7, 3 GB, cluster | 2026-12-13 10:08, 5 h (+16 min sleep, until 15:24) | ENDED. [Order bounds accepted, design evidence numerical](../../swarm/X166/REVIEW.md). Corrected HSX domain. Lane 140,433,813 tokens, referee 13,850,586. |
| M180 | Question 2.a on an interior QS shell with current | repository, Fable 5.2 xhigh, 8-11, 2 GB, cluster | 2026-12-13 10:56, 4 h | ENDED. [Analytic shell theorem and finiteness accepted](../../swarm/M180/REVIEW.md). Both global cylinder examples rejected. Lane 88 turns, 5,966,793 ms, $34.85 reported. Referee 5,805,662 tokens. |
| M181 | Continuation of a rotation through one isodynamic torus | repository, Fable 5.2 xhigh, 12-15, 2 GB, cluster | 2026-12-13 11:09, 4 h | ENDED. [Finite-order continuation accepted](../../swarm/M181/REVIEW.md), including zero pairing. Referee’s infinite-order proofs pending independent check. Lane 119 turns, 6,320,371 ms, $42.35 reported. Referee 11,838,606 tokens. |
| M182 | Independent validation and optimization with the X166 drift metric | repository, Opus xhigh, 0-3, 2 GB, cluster | 2026-12-13 12:54, 4 h (+16 min sleep, until 17:10) | ENDED. [Numerical review](../../swarm/M182/REVIEW.md) confirms 16 of 38 fresh surfaces qualify, no held-out improvement established. Lane 149 turns, 6,790,705 ms, $10.91 reported. Referee 10,864,125 tokens. |
| X167 | Smooth symmetry breaking across a rotational shell | repository, Astra persistent, 8-11, 2 GB, cluster | 2026-12-13 12:54, 5 h (+16 min sleep, until 18:10) | ENDED. [QA interval with shear and fixed-boundary families accepted](../../swarm/X167/REVIEW.md). Lane 27,269,553 tokens, referee 5,457,560. |
| M183 | Two distinct angular QS tori in one non-axisymmetric filling | repository, Fable 5.2 max, 12-15, 2 GB, cluster | 2026-12-13 13:59, 4 h | ENDED. [Special vacuum pair exclusions and selection criterion accepted](../../swarm/M183/REVIEW.md). Isolated pair open. Lane 117 turns, 11,284,769 ms, $62.34 reported. Referee 7,278,281 tokens. |
| M184 | Check the definite C⁵ and C⁶ estimates | repository, Opus xhigh, 0-3, 2 GB, cluster | 2026-12-13 15:19, 3 h | ENDED. [Definite case accepted](../../swarm/M184/REVIEW.md). P5 at C⁵, local rotation at C⁶. Lane 38 turns, 1,363,607 ms, $6.12 reported. Referee 6,821,556 tokens. |
| M186 | Continuation at a single infinite-order isodynamic torus | repository, Fable 5.2 xhigh, 0-3, 2 GB, cluster | 2026-12-13 15:54, 4 h | ENDED. [Continuation through an isolated isodynamic torus accepted](../../swarm/M186/REVIEW.md), including infinite order. Lane 69 turns, 4,014,161 ms, $21.61 reported. Referee 10,503,088 tokens. |
| X168 | Simplify local rotation at a zero-Hessian core | repository, Astra persistent, 8-11, 2 GB, cluster | 2026-12-13 16:07, 5 h | REVIEWING. [Local rotation at C⁶](../../swarm/X168/result.md) claimed with zero transverse Hessian. Lane 29,526,198 tokens. Astra xhigh from 17:58. |
| M185 | Spatial closure at P5 with nonzero pressure slope | repository, Opus xhigh brief only, 4-7, 2 GB | 2026-12-13 15:30 brief, 17:22 short referee | DROPPED. [Short review](../../swarm/M185/REVIEW.md) excludes the regular helix route. P5 closure remains open. Brief 66 turns, 6,667,612 ms, $6.01 reported. Referee 2,585,852 tokens. |
