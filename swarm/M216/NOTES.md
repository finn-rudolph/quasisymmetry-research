STATUS 12:55 | now: final write-up | since last: open lemma now [T,V]=O₂ (bracket_second_order); check PASS (96d2834); found exact tube identity for [T,V] (needs only first-order facts + cubic bounds), recorded in result.md | next: final check, commit, sync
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

- `ZeroMomentJets`: binary quartic of a 4-linear form; tangent invariance of the diagonal 4-jet.
- `ZeroMomentJetTransport`: directional-derivative words; variational transport of the diagonal
  4-jet (proved).
- `ZeroMomentSecondOrder`: cubic bound ⇒ zero 2-jet; Tλ=O₃; [B,V]=[T,V]=0 on Γ; T(Vλ)=O₂ from
  [T,V]=O₂.
- `ZeroMomentCurrents`: [B,W]=-2B+(2y/w)V on Γ; first/second_transport.
- `ZeroMomentQuartic`: `exists_quartic` from the jet lemmas, `variational_frame`, conservation.

Open named lemmas (all in Physics): trace_core, bracket_second_order, first_moment,
second_moment.

Log:
- 11:47 commit 4bcdb82: frame_core proved; check PASS (09 depends on the 6 named sorries only).
- 12:00 commit cdfac77: exists_quartic proved from two jet lemmas.
- 12:11 commit b3b0724: tangent jet lemma proved without general symmetry.
- 12:20 commit 4ea2006: result.md drafted (6 sorries).
- 12:27 commit 92b991e: jet transport proved; exists_quartic sorry-free (5 sorries).
- 12:31 ZeroMomentCurrents: first/second_transport from transport_second_order (4 sorries).
- 12:40 commit eb591cb: check PASS, 4 sorries. Then ZeroMomentSecondOrder: open lemma now [T,V]=O₂.
- 12:50 commit 96d2834: check PASS; 4 sorries: trace_core, bracket_second_order, first_moment, second_moment.
- 12:55 [T,V] = T×∇ξ + ξ(T×∇f) + T×∇_Tρ − DT(T×ρ) exactly (ρ = κ − ∇f); not formalized (≈400 lines).
