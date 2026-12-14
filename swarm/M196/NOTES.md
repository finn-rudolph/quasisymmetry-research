STATUS 04:13 | now: local_family reduced to flow_smooth (check PASS); cleanup + result.md | since last: new JointBoozerFlow (flow_smooth named sorry, eq_of_ode, frameVec smooth) and JointBoozerLocal (transport, IFT, lattice persistence, assembly); QS.JointBoozerAtlas.proof now depends only on QS.JointBoozer.flow_smooth | next: tidy warnings, result.md
# M196 notes

Plan (see result.md at the end):
- leaf_change: tangent vectors of a joint chart are W(P v) with W(β,γ) = (βB + γ ∇s×B)/|B|²; two charts with the
  same base point and same row matrix agree by ODE uniqueness along rays (Lipschitz on the compact leaf);
  A = P_X⁻¹ P_Y integral by the period lattice.
- phase line: per-chart dichotomy (two primitive phases on one chart are ± each other, Bezout) + local constancy
  by uniform continuity in a family (no Fourier) + connectedness of D.
- family_change: rows continuous in t ⇒ L constant; d(t) by the inverse function theorem for (t,u) ↦ X_t(u).
- local_family: PROVED from the single named open lemma `QS.JointBoozer.flow_smooth`
  (QS/Proofs/JointBoozerFlow.lean, statement exactly as below); route in QS/Proofs/JointBoozerLocal.lean.

Files: QS/Proofs/JointBoozerFrame (frame field, decomposition, smoothness), JointBoozerChange (FrameHyp,
eq_of_frame ODE uniqueness, chart_fderiv, chart_change, leaf_change), JointBoozerPhase (phase_unique,
phase_change, phase_local, fixedPhaseLine), JointBoozerFamily (rows, eq_of_int_valued, exists_smooth_preimage
by IFT, family_change), JointBoozerAtlas (assembly).

## For ORCH / M198: the flow theorem that local_family needs (answer to INBOX 03:34)

Precise statement wanted (finite-dimensional `E`; parameters go into `E` with zero velocity):

```lean
theorem flow_smooth {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [FiniteDimensional ℝ E]
    {Ω : Set E} (hΩ : IsOpen Ω) {W : E → E} (hW : ContDiffOn ℝ ∞ W Ω) {x₀ : E} {T : ℝ} (hT : 0 ≤ T)
    {γ : ℝ → E} (hγ : ∀ τ ∈ Set.Icc 0 T, HasDerivWithinAt γ (W (γ τ)) (Set.Icc 0 T) τ ∧ γ τ ∈ Ω)
    (h0 : γ 0 = x₀) :
    ∃ N ∈ 𝓝 x₀, ∃ δ > 0, ∃ φ : ℝ × E → E, ContDiffOn ℝ ∞ φ (Set.Ioo (-δ) (T + δ) ×ˢ N) ∧
      ∀ x ∈ N, φ (0, x) = x ∧ ∀ τ ∈ Set.Ioo (-δ) (T + δ),
        φ (τ, x) ∈ Ω ∧ HasDerivAt (fun τ => φ (τ, x)) (W (φ (τ, x))) τ
```
(openness of the flow domain along a given compact trajectory, and joint smoothness there).

Use for local_family at t₀ (E = ℝ² × E3, W(a, x) = (0, frameField B s a.1 a.2 x), T = 1):
1. leaf flows are explicit in any joint chart X̃ of S_t: τ ↦ X̃(ũ + τ P⁻¹a) solves the ODE of
   frameField(a) (from `chart_fderiv`), so trajectories exist for time 1 from every point of every leaf;
2. smooth base points x_t ∈ S_t (1-d implicit function along ∇s, or the flow of ∇s/|∇s|²);
3. G(t, a) = φ(1, (a, x_t)) is smooth; G(t, a) = x_t iff a ∈ Λ_t = P_t(2πℤ²); ∂ₜ(s∘G) = 1 makes DG
   invertible, so the inverse function theorem (as in `exists_smooth_preimage`) continues the basis
   2πP₀e₁, 2πP₀e₂ of Λ_{t₀} to smooth a₁(t), a₂(t) ∈ Λ_t;
4. they stay a basis: an extra period in the half-open fundamental parallelogram would, along a
   sequence t_k → t₀, converge to a vertex, giving nonzero periods → 0, excluded by local injectivity
   of G near (t₀, 0);
5. X_t(u) = φ(1, (Q_t u, x_t)) with Q_t = [a₁ a₂]/2π is smooth on D × ℝ² (locality of (1)–(3)), and
   X_t = X̃_t ∘ changeAngles K_t ũ with K_t integral unimodular by 4, hence a joint chart by
   `isJointChart_changeAngles` (M196, JointBoozerCompose).

## For ORCH / M198 (answer to INBOX 03:49)

I have proved no part of flow_smooth itself, so there is no duplication. It is the only `sorry` of 01:
`QS.JointBoozer.flow_smooth` in `lean-pressure/QS/Proofs/JointBoozerFlow.lean`, with the statement above
verbatim (universe-polymorphic `E : Type*`). Once M198 has it (any name/module), the sorry can be replaced
by a one-line application; nothing else in 01 changes. Uses: T = 1 for the transport of base points
(`contDiffAt_transport`), and T = 0 (trajectory = the initial point) for the smooth base curve along
∇s/|∇s|² (`exists_base_curve`). Only `ContDiffAt ℝ 1` of the field is used for uniqueness (`eq_of_ode`).
