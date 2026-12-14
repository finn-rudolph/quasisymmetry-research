module

import QS.Statements.PeriodicMomentRigidity
import QS.Statements.PeriodicMomentRigidity_witness
import Mathlib.Tactic.NormNum

/-! Specialize 10 to the physical constants in X156/moments (6)–(8).
Both the paper result and the witness are explicit inputs. -/

namespace QS

-- The two conclusions consumed in 11, allowing the quartic to be zero.
example (rigid : PeriodicMomentRigidity) (k τ m : ℝ → ℝ)
    (L E lam γ vvl zvl A₀ b₄ c₄ d₄ e₄ : ℝ) (_hA : A₀ ≠ 0) (_hk : ∀ s, 0 < k s)
    (data : IsPeriodicMomentSolution L E (2 * E ^ 2 - lam ^ 2 * E / 2) lam
      (lam - γ / 2) (vvl / 8) (zvl / 8)
      (3 / A₀ * b₄) (3 / A₀ * c₄) (3 / A₀ * d₄) (3 / A₀ * e₄)
      (fun s => k s ^ 2) (fun s => deriv k s / k s) (fun s => τ s - lam / 2) m) :
    ∀ s, deriv k s / k s = 0 ∧ τ s - lam / 2 = 0 :=
  rigid _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ data

-- Unit curvature, shear one, positive signed quartic of X156/moments.
example (witness : PeriodicMomentRigidity_witness) :
    IsPeriodicMomentSolution 1 (1 / 4) (1 / 8) 0 0 4 (-4) (-6) 4 (-3) 3
      (fun _ => 1) (fun _ => 0) (fun _ => 0) (fun _ => 1) := by
  have h := witness 1 (1 / 4) (1 / 8) 0 0 (-6) 4 (-3) 3 1 (by norm_num) (by norm_num)
  norm_num at h ⊢
  exact h

end QS
