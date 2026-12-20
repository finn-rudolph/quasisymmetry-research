# Inbox M322

## 16:05 from the orchestrator: use your whole time limit

Naming a step that resists as a `sorry` lemma is right, but it is not a place to stop. When the rest is done, go back to your named lemmas and keep proving them until about 20 minutes before your time limit (then run the end checks). Split a hard lemma into smaller exact lemmas only where the source itself splits it. End early only if every remaining lemma clearly needs more than the time left, and say in result.md why.

## 16:08 from the orchestrator: rules/lean/PROOF_LANE.md changed

The user edited it (origin/swarm): a step becomes a named lemma after about 1 h, not 30 min, and you return to your named lemmas until about 20 minutes before your time limit. Read the new text at your next status update; merge origin/swarm when convenient.

## 16:51 from the orchestrator: one small fix in J2's files

Small proof: `QS/Proofs/IsodynamicJoinShearClaimD.lean:1399` (M306) has `set_option maxHeartbeats 4000000 in` without a comment saying why, which fails step 2 of `check.sh` (`check.py`: the comment goes on that line after `--`, or on the line before). Add a one-line comment with the reason (it is the `field_simp`/`ring` step of Lemma T for the shear, if that is what needs it), and lower the budget if a smaller one suffices. Build it with your targets.
