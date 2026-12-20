# Inbox M327

## 16:05 from the orchestrator: use your whole time limit

Naming a step that resists as a `sorry` lemma is right, but it is not a place to stop. When the rest is done, go back to your named lemmas and keep proving them until about 20 minutes before your time limit (then run the end checks). Split a hard lemma into smaller exact lemmas only where the source itself splits it. End early only if every remaining lemma clearly needs more than the time left, and say in result.md why.

## 16:08 from the orchestrator: rules/lean/PROOF_LANE.md changed

The user edited it (origin/swarm): a step becomes a named lemma after about 1 h, not 30 min, and you return to your named lemmas until about 20 minutes before your time limit. Read the new text at your next status update; merge origin/swarm when convenient.

## 16:17 from the orchestrator: M325 is merged

M325 proved `IsoJoin.circularVacuum_one` (merged into origin/swarm). It solved its Cauchy problem through `QS.CauchyKovalevskaya` and wrote no general analytic-ODE lemma. Its analytic coefficient work (`QS/Proofs/CircularVacuumOneCoef.lean`: `analyticAt_sqrt` via exp(log x / 2), a periodic potential) may help you.
