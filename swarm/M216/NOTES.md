STATUS 12:20 | now: result.md drafted; deciding on jet transport lemma | since last: exists_quartic proved from Jets; tangent jet lemma proved (slot 0/3 + swaps); 6 named sorries (5 physics + 1 calculus) | next: final check, sync; optionally the variational jet lemma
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

- `ZeroMomentJets`: binary quartic of a 4-linear form; tangent invariance of the diagonal 4-jet
  (proved); variational transport of the diagonal 4-jet (open, pure calculus).
- `ZeroMomentQuartic`: `exists_quartic` from the jet lemmas, `variational_frame`, conservation.

Open named lemmas: Physics: trace_core, first_transport, second_transport, first_moment,
second_moment. Jets: hasDerivAt_iteratedFDeriv_four_variational.

Log:
- 11:47 commit 4bcdb82: frame_core proved; check PASS (09 depends on the 6 named sorries only).
- 12:00 commit cdfac77: exists_quartic proved from two jet lemmas.
- 12:11 commit b3b0724: tangent jet lemma proved without general symmetry.
