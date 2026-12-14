STATUS 11:52 | now: attacking trace_core (Laplacian/trace in the Frenet frame) | since last: frame_core, binormal/normal transport proved; check PASS with 6 named sorries | next: trace_core, then second-order transports or quartic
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
- `ZeroMomentFrame`: trace/curl in an orthonormal frame; d(Bλ)=d(BF)=0 on Γ from the cubic
  bounds; Hessian symmetry of F=|B|^2; `frame_core` (DB on the N,L block) proved.
- `ZeroMomentBracket`: commutator identity; V = kL on Γ; `binormal_transport` (B(Vλ)=0) proved.
- `ZeroMomentTransport`: Vλ = 0, E constant, γ, α, β constants; `normal_transport` proved.
- `ZeroMomentReturn`: `shear_closes` from `frame_core` and the identity return of 06.

Open named lemmas (Physics): trace_core, first_transport, second_transport, exists_quartic,
first_moment, second_moment.

Log:
- 11:47 commit 4bcdb82: frame_core proved; check PASS (09 depends on the 6 named sorries only).
