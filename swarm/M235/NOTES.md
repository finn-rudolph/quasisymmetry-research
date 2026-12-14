STATUS 15:50 | now: done | since last: 35 proved from 33 and 34 (only sorry: the frozen 33, 34); 41 tube lemma in PropagateCore; check.sh PASS on 0463d04 | next: none, see result.md

# M235 notes

Plan (lean-pressure/):
- `QS/Proofs/PropagateInterval.lean`: real induction on an interval from one-sided steps (up/down).
- `QS/Proofs/PropagateFlat.lean`: from agreement on the leaves of one side (c, t₀) or (t₀, d), all ambient
  derivatives of K - R vanish on leaf t₀ (local min/max of s contradicts ∇s ≠ 0; continuity of iteratedFDeriv).
- `QS/Proofs/PropagateFlow.lean`: K = R on V gives Φ v = T_v on V (ODE uniqueness), hence IsRotationSymmetry.
- `QS/Proofs/PropagateRotation.lean`: `propagateRotation_of_joins (33) (34) : PropagateRotation`, then
  `PropagateRotation.proof` from `NonzeroPairingJoin.proof` and `ZeroPairingJoin.proof`.

- `QS/Proofs/PropagateCore.lean`: for 41, a tube of agreement around Γ gives K = R on U and IsRotationSymmetry U Γ.
- `QS/Tests/PropagateInterfaces.lean`: interface examples. Final check PASS (exit 0).
