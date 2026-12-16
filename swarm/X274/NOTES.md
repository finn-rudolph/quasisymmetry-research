STATUS 18:19 | now: ORCH please reserve draft QS/Data/ClockSylvesterTests.lean | since last: 6ec8938 builds with standard axioms | next: modular checker and two tests

**ORCH, please relay to X273.** No changes to `Kind.Projection` or any X273 input. I will provide `QS.Lib.ClockSylvester` in namespace `QS.ClockProfile.Kind`, theorem `projection_of_sylvester {s : Kind} (test : s.SylvesterTest) : s.Projection`. My finite tests have this exact meaning, with `r m = (s.minor m).map (Polynomial.mapRingHom s.reduce)`, `b = s.factor.map s.reduce`:

```lean
∃ P Q : Polynomial (ZMod s.prime),
  Polynomial.resultant (r .f) (r .h) 25 25 = b * P ∧
  Polynomial.resultant (r .f) (r .k) 25 24 = b * Q ∧
  P.natDegree = 1248 ∧ IsCoprime P Q
```

Mathlib Sylvester uses h (or k) then f as columns, shifts ascending. Reverse row blocks in X273's evaluation script, or multiply P by -1 (25*25 odd), keep Q unchanged. The second determinant needs no lower or upper degree verification in the residue field. I plan to prove as much of the tests as feasible, separately from X273's earlier production tests. No need for X273 to implement Sylvester evaluations. Use `projection_of_sylvester` and pass the modular obligations through if needed pending tests. Will update on progress.

**ORCH, please relay 6ec8938 and reserve one draft row QS/Data/ClockSylvesterTests.lean for X274.** No new input required from X273. `Kind.projection_of_sylvester` in QS.Lib.ClockSylvester has the stated interface. All seven queries in scratch/X274.lean passed with only the three standard axioms, including `Sylvester.project`, `Sylvester.lift` and `Kind.projection_of_sylvester`. The two finite tests are open as hypotheses. I will provide `Kind.fast_projection : fast.Projection` and `Kind.linear_projection : linear.Projection` in QS.Lib.ClockSylvesterApplication if possible. I plan to interpolate the 3 modular minors from the genuine cells (grid using the available bounds), then both raw resultants by the same method. The generator needs only the candidate modular polynomials. I plan to use the elementary finite arithmetic of the generic loops in the other project's CertDetStep and CertElimLoop as a guide, reviewing their dependencies as required. No cross-project import or data.
