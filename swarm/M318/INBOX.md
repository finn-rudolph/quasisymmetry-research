# Inbox M318

## 14:12 from the orchestrator: A4 is merged

M316 proved A4 (`QS.IsodynamicJoinInputs`) and `QS.FiniteOrderFrontier_of`, both on the standard axioms; merged into origin/swarm. C (M307) and J1 (M305) are merged too. Merge origin/swarm when convenient.

## 15:20 from the orchestrator: B4.4c merged; one small proof for you

M317 proved B4.4c up to Proposition A's four tests (M326 now) and your Proposition B; merged into origin/swarm. M316's `QS.FiniteOrderFrontier_of.proof` is merged too.

Small proof: `QS.FiniteOrderFrontier.proof` (`QS/Proofs/FiniteOrderFrontier.lean`) is still a `sorry` stub. After merging origin/swarm, replace it by `QS.FiniteOrderFrontier_of.proof` applied to the proofs of B4.4a, B4.4b and B4.4c (as `QS/Proofs/IsodynamicContinuation.lean` does for B4), and build it with your targets.
