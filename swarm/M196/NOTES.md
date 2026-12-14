STATUS 03:40 | now: writing JointBoozer chart-change lemmas (frame decomposition, ODE uniqueness along rays) | since last: start, read brief/sources/Mathlib API | next: leaf_change, phase line, family_change
# M196 notes

Plan (see result.md at the end):
- leaf_change: tangent vectors of a joint chart are W(P v) with W(β,γ) = (βB + γ ∇s×B)/|B|²; two charts with the
  same base point and same row matrix agree by ODE uniqueness along rays (Lipschitz on the compact leaf);
  A = P_X⁻¹ P_Y integral by the period lattice.
- phase line: per-chart dichotomy (two primitive phases on one chart are ± each other, Bezout) + local constancy
  by uniform continuity in a family (no Fourier) + connectedness of D.
- family_change: rows continuous in t ⇒ L constant; d(t) by the inverse function theorem for (t,u) ↦ X_t(u).
- local_family: needs smooth flows (not in Mathlib); planned as a named sorry.
