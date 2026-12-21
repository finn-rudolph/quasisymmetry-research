module

public import QS.Lib.CauchyKovalevskayaDefs
import QS.Lib.CauchyKovalevskayaGlue

/-! The second-order analytic Cauchy problem on a cylinder. We work on the periodic
cover with time first. The functions need only satisfy the equation on an open strip.
The definitions are in `QS/Lib/CauchyKovalevskayaDefs.lean`; the proof assembles the periodic
theorem in `QS/Lib/CauchyKovalevskayaGlue.lean` from the two local theorems of
`QS/Lib/CauchyKovalevskayaLocal.lean`. -/

@[expose] public section

namespace QS

open Filter Topology

/-- Periodic scalar Cauchy–Kovalevskaya in two real variables. The equation is
uₜₜ = F(t,s,u,uₜ,uₛ,uₜₛ,uₛₛ), with analytic data for u and uₜ. The analytic solution
exists on one full strip. Uniqueness holds as germs at each initial point and throughout
common strips, even among nonperiodic solutions.

Source for the local form: B. Dubrovin with M. Bertola, Istituzioni di Fisica Matematica,
Modulo A (2019), §7, Example 7.2, (7.1.5–6) and Theorem 7.3 applied to (u,uₛ,uₜ)
with data (g,g',h). For the periodic corollary take finitely many solution rectangles
centred on {0} × [0,L] covering that segment and all their period translates.
Each nonempty overlap is connected and meets t = 0, so analytic germ uniqueness
and the identity theorem give agreement. Take the least time half-width. -/
theorem CauchyKovalevskaya {L : ℝ} {F : CK.Args → ℝ} {g h : ℝ → ℝ}
    (data : CK.Data L F g h) :
    ∃ (δ : ℝ) (u : ℝ × ℝ → ℝ), CK.Solution F g h δ u ∧ CK.PeriodicOnStrip L δ u ∧
      (∀ s v, CK.SolutionAt F g h s v → u =ᶠ[𝓝 (0, s)] v) ∧
      ∀ (ε : ℝ) (v : ℝ × ℝ → ℝ), CK.Solution F g h ε v →
        Set.EqOn u v (CK.strip δ ∩ CK.strip ε) :=
  CK.periodicCauchyKovalevskaya data

end QS
