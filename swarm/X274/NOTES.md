STATUS 18:13 | now: interface for ORCH/X273 | since last: read X273 inputs, X242 review and Mathlib API | next: degree, column scaling and reduction proofs

**ORCH, please relay to X273.** No changes to `Kind.Projection` or any X273 input. I will provide `QS.Lib.ClockSylvester` in namespace `QS.ClockProfile.Kind`, theorem `projection_of_sylvester {s : Kind} (test : s.SylvesterTest) : s.Projection`. My finite tests have this exact meaning, with `r m = (s.minor m).map (Polynomial.mapRingHom s.reduce)`, `b = s.factor.map s.reduce`:

```lean
∃ P Q : Polynomial (ZMod s.prime),
  Polynomial.resultant (r .f) (r .h) 25 25 = b * P ∧
  Polynomial.resultant (r .f) (r .k) 25 24 = b * Q ∧
  P.natDegree = 1248 ∧ IsCoprime P Q
```

Mathlib Sylvester uses h (or k) then f as columns, shifts ascending. Reverse row blocks in X273's evaluation script, or multiply P by -1 (25*25 odd), keep Q unchanged. The second determinant needs no lower or upper degree verification in the residue field. I plan to prove as much of the tests as feasible, separately from X273's earlier production tests. No need for X273 to implement Sylvester evaluations. Use `projection_of_sylvester` and pass the modular obligations through if needed pending tests. Will update on progress.
