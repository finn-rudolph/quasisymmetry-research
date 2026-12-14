STATUS 03:41 | now: witness of 01 (joint smoothness of the resonant family) | since last: parts 2 and 3 of 01 proved sorry-free (leaf_change, family_change, fixedPhaseLine); part 1 = named sorry JointBoozer.local_family (needs smooth flows, not in Mathlib); check.sh PASS | next: witness, reusable chart-composition lemma, result.md
# M196 notes

Plan (see result.md at the end):
- leaf_change: tangent vectors of a joint chart are W(P v) with W(β,γ) = (βB + γ ∇s×B)/|B|²; two charts with the
  same base point and same row matrix agree by ODE uniqueness along rays (Lipschitz on the compact leaf);
  A = P_X⁻¹ P_Y integral by the period lattice.
- phase line: per-chart dichotomy (two primitive phases on one chart are ± each other, Bezout) + local constancy
  by uniform continuity in a family (no Fourier) + connectedness of D.
- family_change: rows continuous in t ⇒ L constant; d(t) by the inverse function theorem for (t,u) ↦ X_t(u).
- local_family: needs smooth flows (not in Mathlib); named sorry `QS.JointBoozer.local_family` in QS/Proofs/JointBoozerAtlas.lean.

Files: QS/Proofs/JointBoozerFrame (frame field, decomposition, smoothness), JointBoozerChange (FrameHyp,
eq_of_frame ODE uniqueness, chart_fderiv, chart_change, leaf_change), JointBoozerPhase (phase_unique,
phase_change, phase_local, fixedPhaseLine), JointBoozerFamily (rows, eq_of_int_valued, exists_smooth_preimage
by IFT, family_change), JointBoozerAtlas (assembly).
