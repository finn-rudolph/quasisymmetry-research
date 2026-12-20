STATUS 14:46 | now: proving exists_meridian | since last: exists_productChart proved from the named lemma exists_meridian (chart, flow, fibers, dχ bijective all proved) | next: meridian (unimodular completion, azimuth lift, arclength)

Files (lean-pressure/):
* QS/Lib/SmoothFlowCompact.lean: exists_isFlow_of_compact, exists_tube, injective_fderiv_of_isFlow,
  fderiv_flow_field (general ODE, sorry-free).
* QS/Proofs/FlatFrontierProductChart.lean: IsMeridian, IsChart, ChartHyp, ChartFlow,
  isChart_of_meridian (sorry-free).
* QS/Proofs/FlatFrontierMeridian.lean: flow_eq_rotatePoint_of_mem (proved), exists_meridian (sorry).
* QS/Proofs/FlatFrontierCollar.lean: exists_productChart := proof from the above.

Plan for exists_meridian: Y torus chart, T_v Y(u) = Y(u + v k), k = (N, M) coprime.
Bezout j with det(j,k)=1; c₀(σ) = Y(σ j); azimuth lift θ by ODE θ' = -<R,c₀'>/|R|²;
c(σ) = T_θ(σ) c₀(σ) in the half-plane; arclength reparametrization.
