STATUS 17:12 | now: ORCH please relay interface below to X274 | since last: reviewed unified projection | next: shared column lemma and first fast minor

**Proposed interface for X274** in QS.Lib.ClockProfileColumn, namespace QS.ClockProfile
```lean
theorem moveColumn {ι κ K : Type} [Fintype κ] [DecidableEq κ] [Field K]
    (M N : Matrix ι κ K) (v : κ → K) (j : κ) (b : K)
    (col : ∀ i k, M i k = N i k * (if k = j then b else 1))
    (hv : M.mulVec v = 0) :
    N.mulVec (fun k => (if k = j then b else 1) * v k) = 0
```
For X274's final theorem please use generic R with [CommRing R] [IsDomain R], an injective φ : R →+* ℂ, ρ : R →+* ZMod p. I plan R = QuadraticAlgebra ℤ c₀ c₁ (G = cc*g), clearing denominators by integer row factors, **nonmonic** b : Polynomial R of natDegree 2 (a constant multiple of (D-α)(D-β)). Supply f,h,k : Polynomial (Polynomial R), natDegree ≤ w and ∀ i, i ≤ w → (f.coeff i).natDegree ≤ t - i, plus explicit top quotients q : Polynomial R with f.coeff w = b*q for each. Bounds (t,w) = (37,25),(38,25),(36,24). Equalities f.eval₂ (Polynomial.eval₂RingHom φ D) W = 0 etc. Please specify final interface in your notes once settled, especially what exact finite-field tests you need. Prime and images as X258. No need for monic b or its roots. I own φ, injectivity, and ρ for each profile.
