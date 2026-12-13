Last updated 2026-12-13 11:04 by the orchestrator

# Round 23: lanes

Last merge commit: `39eeb1fce46a4a28573df6be0e6993086069c5bf` (2026-12-13 09:11, "[ORCH] Close R22 with angular rigidity for smooth filled equilibria at arbitrary pressure").

Status: opened 13 Dec 10:07 after round 22's close. The [aim](aim.md) is to simplify and conceptualize X161’s proof and put it in a broader context.

## Open items carried over

- The separate [QS.N comparator](JOBS.md) job 32790516 is still running. Exit 0 requires acceptance by all six kernels and the axiom check.

## Next lanes

Lane candidates: proposals from referees, lanes or other agents, each removed when launched or dropped; kept clean
(`rules/ORCH.md`, A lane's life). Source in brackets.

### In preparation with Opus xhigh brief writers

- **M181 · An isodynamic torus.** [X162](../../swarm/X162/REVIEW.md#open-questions)
  asks whether a rotation can continue through one constant-strength torus separating
  two angular regions. Compare finite and infinite orders of Fourier vanishing.

### Follow-ups from R23

- **Can P4 exclude transport when curvature and the clock are independent?**
  [X165](../../swarm/X165/result.md#limitations-and-next-steps) suggests testing
  resonances on the remaining line $2g=4-9R$. Its P4 examples use dependent variables.

- **Can a smooth equilibrium lose rotational symmetry outside a rotational shell?**
  [M180’s brief writer](../../swarm/M180/BRIEF_NOTES.md#for-the-orchestrator-outside-this-lane)
  suggests testing a perturbation flat at a shearless rational torus with pressure,
  including the coupling of modes in toroidal geometry. Reassess after M180.

### From R22, held for consideration

- **Closure at level five.** For the real moving families at nonzero pressure slope,
  can a spatially closed axis survive? See [X164](../../swarm/X164/REVIEW.md#open-questions-and-next-steps).
  Require both the frame and the position to return. Verify numerical errors
  independently as [M178's referee](../../swarm/M178/REVIEW.md#next-steps) recommends.
- **Level four with transport.** [X164](../../swarm/X164/REVIEW.md#open-questions-and-next-steps)
  asks about a real germ with degree-one transport and a spatially closed
  quadratic example at zero pressure. These are questions about finite tests.
  [X165’s construction](../../swarm/X165/helix.md) awaits review before deciding on this proposal.

## Lanes

Next free IDs: M182 (Claude), X167 (Astra). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
| X165 | Simpler arguments and general principles for X161 | repository, Astra xhigh, 0-3, 2 GB, cluster | 2026-12-13 10:08, 4 h | REVIEWING. [Four-row simplification and closed P4 axes](../../swarm/X165/result.md) claimed. Referee started 10:58. [C¹ follow-up](../../swarm/X165/INBOX.md) requested after review. Lane 25,611,942 tokens. |
| X166 | What follows for stellarator design? | repository, Astra persistent, 4-7, 3 GB, cluster | 2026-12-13 10:08, 5 h | RUNNING. [Brief](../../swarm/X166/BRIEF.md) Assess practical implications and identify testable research directions if warranted. |
| M180 | Question 2.a on an interior QS shell with current | repository, Fable 5.2 xhigh, 8-11, 2 GB, cluster | 2026-12-13 10:56, 4 h | RUNNING. [Brief](../../swarm/M180/BRIEF.md) Start with analytic fields and distinguish shell rigidity from extension. |
