Last updated 2026-12-13 22:13 by the orchestrator

# Round 24: lanes

Last merge commit: `7ed063716a086199ede30c38b91ce3ef0ce6f49f` (2026-12-13 19:34, "[ORCH] Close R23 with shorter angular rigidity proofs and smooth QA shells").

Status: opened 13 Dec 20:30 after round 23's close. The [aim](aim.md) is to determine the restrictions imposed by exact quasisymmetry on finitely many flux surfaces of a real-analytic MHD equilibrium.

## Open items carried over

- The separate [QS.N Lean comparator](JOBS.md) job 32790516 was running at the opening.

## Next lanes

Lane candidates: proposals from referees, lanes or other agents, each removed when launched or dropped; kept clean
(`rules/ORCH.md`, A lane's life). Source in brackets.

### Proposals for analytic fields

- **Finiteness of QS tori.** Check [M180’s referee extension](../../swarm/M180/REVIEW.md#open-questions-and-next-steps)
  on degenerate accumulation. The case of all lines closed, constant pressure and an axis with only flat
  defining labels is [open](../../knowledge/graph/d26e56f8.md).
- **A shorter analytic proof of Question 1.** Combine the circle argument and
  [X154’s formal rotation](../../swarm/X154/circle.md) with analytic continuation. Keep the field conclusion
  distinct from invariance of the given tori. Proposed by ORCH.
- **Two-surface vacuum bound.** Can two tori give a uniform fourth-order estimate?
  See [X166’s referee](../../swarm/X166/REVIEW.md#next-steps) on the two-ellipse residual.

[Other R23 proposals](../R23/LANES.md#follow-ups-from-r23) remain in the closed round.

## Lanes

Next free IDs: M189 (Claude), X171 (Astra). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
| M187 | Spatial analyticity through the axis in X144 and X148 | repository, Opus xhigh, 8-11, 1 GB, cluster | 2026-12-13 20:52, 4 h | REVIEWING. [Analyticity through the axis claimed](../../swarm/M187/result.md) for X144 and X148. Lane 105 turns, 4,355,715 ms, $16.33 reported. Astra xhigh from 22:04. |
| M188 | A transverse non-resonant QS torus in a non-axisymmetric vacuum filling | repository, Fable 5.2 xhigh, 12-15, 1 GB, cluster | 2026-12-13 20:55, 4 h | RUNNING. [Brief](../../swarm/M188/BRIEF.md) · [First test](../../swarm/M188/BRIEF_NOTES.md). Fresh Astra xhigh referee queued. |
| X170 | Does an isolated angular QS torus force zero shear in an analytic filling? | repository, Astra persistent, 4-7, 1 GB, cluster | 2026-12-13 20:56, 5 h | RUNNING. [Brief](../../swarm/X170/BRIEF.md) · [First test](../../swarm/X170/BRIEF_NOTES.md). Fresh Astra xhigh referee queued. |
| X169 | Two isolated angular QS tori in one real-analytic filling | repository, Astra persistent, 0-3, 1 GB, cluster | 2026-12-13 21:14, 5 h | RUNNING. [Brief](../../swarm/X169/BRIEF.md) · [First test](../../swarm/X169/BRIEF_NOTES.md). Fresh Astra xhigh referee queued. |
