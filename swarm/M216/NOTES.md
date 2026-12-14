STATUS 11:35 | now: reducing transport lemmas to frame_core | since last: 09 assembled; plumbing proved; shear_closes proved from frame_core + 06 return; check PASS (first snapshot) | next: binormal/normal transport from frame + d(Bλ)=0
# M216 notes

Target: `QS.ZeroHessianMoments.proof` in `lean-pressure/QS/Proofs/ZeroHessianMoments.lean` (assembly).

Modules (all `lean-pressure/QS/Proofs/`):
- `ZeroMomentPeriodic`: periodic primitive with given initial value; mean of a derivative (general).
- `ZeroMomentCurve`: one-turn magnetic parametrization `IsAxisParam`; smooth, unit speed, η'' = DT·T,
  Frenet data smooth/periodic, translation of parameter (ODE uniqueness). Defs `wf xf yf normalField`.
- `ZeroMomentFrenet`: Frenet equations for variable k, τ (`Frenet3.*`).
- `ZeroMomentCore`: `Setting` = hypotheses of 09; rank-zero data from frozen 06; λ constant on Γ.
- `ZeroMomentFields`: smoothness of T, D_T T, V, Vλ, W; constancy on Γ from zero B-derivative.
- `ZeroMomentMeans`: the two means of any `IsPeriodicMomentSolution` (reusable for 10).
- `ZeroMomentPhysics`: the named open lemmas (X156 physics), all `:= sorry`.
- `ZeroMomentTransport`: Vλ = 0, E constant, γ, α, β constants from the transport lemmas.
- `ZeroMomentReturn`: `shear_closes` from `frame_core` and the identity return of 06.

Open named lemmas (Physics): trace_core, binormal_transport, normal_transport, first_transport,
second_transport, frame_core, exists_quartic, first_moment, second_moment.
