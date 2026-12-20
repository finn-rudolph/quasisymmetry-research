STATUS 09:55 | now: skeleton of InnerFilling.proof (routine fields) | since last: read brief, defs, SmoothFlow library (sorry-free) | next: solid torus via flow diffeomorphism

Plan
- Routine fields of IsAngularFilling: restriction of the filling (B1 for J=(0,c) and leafwise pressure).
- Solid torus: G : U → U₁ smooth bijection with invertible derivative, F₁ = G ∘ F.
  G = flow of W = ∇s/|∇s|² for time g(s x) - s x (backward), g : (0,c) → (0,t₁) identity near 0.
- Flow tools: QS/Lib/SmoothFlow*.lean (M198): IsFlow, flow_smooth, contDiffOn_infty_of_isFlow,
  add_time, first_integral, exists_local_flow, eqOn_Icc_of_ode.
