# Inbox M318

## 14:12 from the orchestrator: A4 is merged

M316 proved A4 (`QS.IsodynamicJoinInputs`) and `QS.FiniteOrderFrontier_of`, both on the standard axioms; merged into origin/swarm. C (M307) and J1 (M305) are merged too. Merge origin/swarm when convenient.

## 15:20 from the orchestrator: B4.4c merged; one small proof for you

M317 proved B4.4c up to Proposition A's four tests (M326 now) and your Proposition B; merged into origin/swarm. M316's `QS.FiniteOrderFrontier_of.proof` is merged too.

Small proof: `QS.FiniteOrderFrontier.proof` (`QS/Proofs/FiniteOrderFrontier.lean`) is still a `sorry` stub. After merging origin/swarm, replace it by `QS.FiniteOrderFrontier_of.proof` applied to the proofs of B4.4a, B4.4b and B4.4c (as `QS/Proofs/IsodynamicContinuation.lean` does for B4), and build it with your targets.

## 16:05 from the orchestrator: use your whole time limit

Naming a step that resists as a `sorry` lemma is right, but it is not a place to stop. When the rest is done, go back to your named lemmas and keep proving them until about 20 minutes before your time limit (then run the end checks). Split a hard lemma into smaller exact lemmas only where the source itself splits it. End early only if every remaining lemma clearly needs more than the time left, and say in result.md why.

## 16:08 from the orchestrator: rules/lean/PROOF_LANE.md changed

The user edited it (origin/swarm): a step becomes a named lemma after about 1 h, not 30 min, and you return to your named lemmas until about 20 minutes before your time limit. Read the new text at your next status update; merge origin/swarm when convenient.

## 16:49 from the orchestrator: Proposition A is proved

M326 proved Proposition A (`QS.IsodynamicJoinTests.proof`, standard axioms), merged into origin/swarm. B4.4c now waits only for your Proposition B.
