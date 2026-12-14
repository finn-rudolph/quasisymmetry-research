STATUS 11:40 | now: done | since last: check.sh PASS at 14314e5; 11 = zeroHessianCircle_of(08,09,10), open only through 09 sorry and 10 four lemmas; witness proved | next: none

# M217 notes

Targets: `QS.ZeroHessianCircle.proof`, `QS.ZeroHessianCircle_witness.proof` (lean-pressure).

Plan (as X176/result §11):
1. Scaling library (`QS/Proofs/ZeroCircle*.lean`): for c > 0, B ↦ c•B, p ↦ c²p, Ψ ↦ cΨ + C,
   A, a ↦ cA, ca, (F₀, A₀, Ψ₀) ↦ (c²F₀, cA₀, cΨ₀ + C). Filling, core data, signature are preserved.
2. Main: c = F₀^{-1/2}; axis curve γ(c l), period L/c; 09 (open) gives HasPhysicalMoments;
   10 gives x = y = 0; constant k, τ = λ/2; 08 gives τ = 0 and the circle.
3. Witness: scale M206's `hasCoreData_resonant`, `isAngularFilling_resonant` by b, shift Ψ by c.

Run Lean with `SW_CORES=14-15 SW_MEM_GB=4 swarm/sw lean-pressure M217 ...` (no .cores state file).
