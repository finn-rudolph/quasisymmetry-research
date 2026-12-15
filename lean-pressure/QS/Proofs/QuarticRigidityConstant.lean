module

public import QS.Proofs.QuarticRigidityLine

/-! Constant curvature at P5. The zero-T and constant-norm exclusions
use the undivided rows checked in Line and Circle. -/

public section

namespace QS.Quartic.FixedK

variable {d : PressureData} {J : Set ℝ} {k : ℝ}

/-- X85 algebraicity, pole balances (including bounded T over infinity)
and regular-function step on a regular moving subarc. -/
theorem constant_norm (h : FixedK d J k) (hx : ∀ l ∈ J, deriv d.x l ≠ 0)
    (hT : ∀ l ∈ J, d.Yc l ≠ 0) :
    ∃ H : ℝ, ∀ l ∈ J, d.x l ^ 2 + d.Yc l ^ 2 = H := sorry

theorem rigidity (h : FixedK d J k) : d.ConstantOn J := by
  by_contra hm
  obtain ⟨U, hu, hx, ht | ht⟩ := h.subarc hm
  · exact hu.exclude_zero_T hx ht
  · obtain ⟨_, he⟩ := hu.constant_norm hx ht
    exact hu.exclude_norm hx he

end QS.Quartic.FixedK
