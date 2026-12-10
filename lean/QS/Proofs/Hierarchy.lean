module

public import QS.Statements.Hierarchy
import QS.Proofs.HierarchyCoefficients
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.IntervalCases

public section

namespace QS

open scoped ComplexConjugate

private theorem swapped_zero {f : E3 → ℝ} {σ e₁ e₂ : ℝ → E3} {s : ℝ} {i j : ℕ}
    (h : fibreCoeff f σ e₁ e₂ s i j = 0) : fibreCoeff f σ e₁ e₂ s j i = 0 := by
  rw [← conj_fibreCoeff, h, map_zero]

theorem Hierarchy.proof : Hierarchy := by
  intro N B σ a b hv e₁ e₂ hf h w hp hK
  constructor
  · intro l
    rw [isLevel_next_iff (n := 1) l]
    constructor
    · intro rows s hs
      have pureW r hr := (rows r hr).2 0 1 rfl
      have e := (Hierarchy.quadratic_residual hv hf hp hK l pureW s hs).1
      rw [(rows s hs).1 1 1 rfl, mul_zero] at e
      exact ⟨pureW s hs, e.symm⟩
    · intro rows s hs
      obtain ⟨e₁',e₂'⟩ := Hierarchy.quadratic_residual hv hf hp hK l (fun r hr => (rows r hr).1) s hs
      rw [(rows s hs).2] at e₁' e₂'
      have hk := hK s hs
      have hb : conj (complexCurvature σ e₁ e₂ s) ≠ 0 := (map_ne_zero _).mpr hk
      have h11 := (mul_eq_zero.mp e₁').resolve_left (mul_ne_zero hk hb)
      have h02 := (mul_eq_zero.mp e₂').resolve_left (mul_ne_zero (by norm_num) (pow_ne_zero _ hb))
      constructor <;> intro i j hij
      · have hi : i ≤ 2 := by omega
        interval_cases i
        · obtain rfl : j = 2 := by omega
          exact h02
        · obtain rfl : j = 1 := by omega
          exact h11
        · obtain rfl : j = 0 := by omega
          exact swapped_zero h02
      · have hi : i ≤ 1 := by omega
        interval_cases i
        · obtain rfl : j = 1 := by omega
          exact (rows s hs).1
        · obtain rfl : j = 0 := by omega
          exact swapped_zero (rows s hs).1
  constructor
  · intro l
    rw [isLevel_next_iff (n := 2) l]
    constructor
    · intro rows s hs
      have pureW r hr := (rows r hr).2 0 2 rfl
      obtain ⟨eW,eH⟩ := Hierarchy.cubic_residual hv hf hp hK l pureW s hs
      have H (i : Fin 4) := (eH i).symm.trans ((rows s hs).1 _ _ (by have := i.isLt; omega))
      exact ⟨pureW s hs, eW.symm.trans ((rows s hs).2 1 1 rfl), H 0, H 1, H 2, H 3⟩
    · intro rows s hs
      obtain ⟨eW,eH⟩ := Hierarchy.cubic_residual hv hf hp hK l (fun r hr => (rows r hr).1) s hs
      obtain ⟨w02,w11,h03,h12,h21,h30⟩ := rows s hs
      constructor <;> intro i j hij
      · have H (k : Fin 4) : fibreCoeff (residualH B h) σ e₁ e₂ s k (3 - k.val) = 0 := by
          apply (eH k).trans
          fin_cases k
          · exact h03
          · exact h12
          · exact h21
          · exact h30
        have eq : j = 3 - i := by omega
        exact eq ▸ H ⟨i, by omega⟩
      · have hi : i ≤ 2 := by omega
        interval_cases i
        · obtain rfl : j = 2 := by omega
          exact w02
        · obtain rfl : j = 1 := by omega
          exact eW.trans w11
        · obtain rfl : j = 0 := by omega
          exact swapped_zero w02
  · intro l
    rw [isLevel_next_iff (n := 3) l]
    constructor
    · intro rows s hs
      have pureW r hr := (rows r hr).2 0 3 rfl
      obtain ⟨eW,eW',eH⟩ := Hierarchy.quartic_residual hv hf hp hK l pureW s hs
      have H (i : Fin 5) := (eH i).symm.trans ((rows s hs).1 _ _ (by have := i.isLt; omega))
      exact ⟨pureW s hs, eW.symm.trans ((rows s hs).2 1 2 rfl), eW'.symm.trans ((rows s hs).2 2 1 rfl),
        H 0, H 1, H 2, H 3, H 4⟩
    · intro rows s hs
      obtain ⟨eW,eW',eH⟩ := Hierarchy.quartic_residual hv hf hp hK l (fun r hr => (rows r hr).1) s hs
      obtain ⟨w03,w12,w21,h04,h13,h22,h31,h40⟩ := rows s hs
      constructor <;> intro i j hij
      · have H (k : Fin 5) : fibreCoeff (residualH B h) σ e₁ e₂ s k (4 - k.val) = 0 := by
          apply (eH k).trans
          fin_cases k
          · exact h04
          · exact h13
          · exact h22
          · exact h31
          · exact h40
        have eq : j = 4 - i := by omega
        exact eq ▸ H ⟨i, by omega⟩
      · have hi : i ≤ 3 := by omega
        interval_cases i
        · obtain rfl : j = 3 := by omega
          exact w03
        · obtain rfl : j = 2 := by omega
          exact eW.trans w12
        · obtain rfl : j = 1 := by omega
          exact eW'.trans w21
        · obtain rfl : j = 0 := by omega
          exact swapped_zero w03

end QS
