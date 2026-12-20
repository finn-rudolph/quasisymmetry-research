STATUS 15:27 | now: done | since last: exists_meridian proved; exists_productChart sorry-free (standard axioms); builds, axioms, forbidden, imports checked; result.md written | next: none (lane finished, no GAP)

Files (lean-pressure/), all sorry-free:
* QS/Lib/SmoothFlowCompact.lean: exists_isFlow_of_compact, exists_tube, injective_fderiv_of_isFlow,
  fderiv_flow_field (general ODE).
* QS/Proofs/FlatFrontierProductChart.lean: IsMeridian, IsChart, ChartHyp, ChartFlow,
  isChart_of_meridian.
* QS/Proofs/FlatFrontierMeridian.lean: flow_eq_rotatePoint_of_mem, exists_meridian (unimodular
  completion, azimuth lift, half-plane periodicity, arclength).
* QS/Proofs/FlatFrontierCollar.lean: exists_productChart := proof from the above.

Route of exists_meridian: Y torus chart, T_v Y(u) = Y(u + v k), k = (N, M) coprime.
Bezout j with det(j,k)=1; c₀(σ) = Y(σ j); azimuth lift θ = -∫<R,c₀'>/|R|²;
c(σ) = T_θ(σ) c₀(σ) in the half-plane; arclength reparametrization γ = c ∘ s⁻¹.

See result.md for checks and remarks.
