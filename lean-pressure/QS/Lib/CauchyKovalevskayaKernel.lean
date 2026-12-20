module

public import Mathlib.Analysis.Analytic.Basic
public import Mathlib.Analysis.Calculus.FDeriv.Basic

/-! The kernel of `QS.CK.quasilinearLocal`: quasilinear first-order Cauchy–Kovalevskaya with zero
data at the origin, Vₜ = A(t,s,V) Vₛ + B(t,s,V), V(0,s) = 0, for V with values in a Banach space
E. `CK.quasilinearLocal` is reduced to it in `QS/Lib/CauchyKovalevskayaLocal.lean`. -/

public section

namespace QS

open Set

namespace CK

/-- Quasilinear first-order Cauchy–Kovalevskaya with zero data about the origin, in the form
Vₜ = A(t,s,V) Vₛ + B(t,s,V), V(0,·) = 0, with A (operator-valued) and B analytic at 0.
Source: Evans, PDE, §4.6.3, Theorem 2; Folland, Introduction to PDE, Theorem 1.25. The proof plan
(weighted ℓ¹ coefficient norms) is in `swarm/M324/NOTES.md`. -/
theorem quasilinearZero {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E]
    {A : (ℝ × ℝ) × E → E →L[ℝ] E} {B : (ℝ × ℝ) × E → E}
    (hA : AnalyticAt ℝ A 0) (hB : AnalyticAt ℝ B 0) :
    ∃ ε > 0, ∃ W : ℝ × ℝ → E,
      AnalyticOnNhd ℝ W (Ioo (-ε) ε ×ˢ Ioo (-ε) ε) ∧
      (∀ q ∈ Ioo (-ε) ε ×ˢ Ioo (-ε) ε,
        fderiv ℝ W q (1, 0) = A (q, W q) (fderiv ℝ W q (0, 1)) + B (q, W q)) ∧
      ∀ r ∈ Ioo (-ε) ε, W (0, r) = 0 := sorry

end CK

end QS
