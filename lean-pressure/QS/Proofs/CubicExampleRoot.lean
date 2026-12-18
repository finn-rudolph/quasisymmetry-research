module

public import QS.Data.CubicExample
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Tactic.NormNum

/-! A real root with all the signs needed in X158 S. Use the intermediate
value theorem in t = n, bounding the monomials independently on the same
short interval. Existence suffices, so no root count is needed. -/

namespace QS.CubicExample

open Input

noncomputable section

private def lower (a b : ℝ) (i : ℕ) : List ℤ → ℝ
  | [] => 0
  | c :: p => (c : ℝ) * (if 0 ≤ c then a else b) ^ i + lower a b (i+4) p

private theorem bound {a t b : ℝ} (ha : 0 ≤ a) (hl : a ≤ t) (hu : t ≤ b)
    (i : ℕ) (p : List ℤ) : lower a b i p ≤ t ^ i * horner (t ^ 4) p := by
  induction p generalizing i with
  | nil => simp [lower, horner]
  | cons c p ih =>
    rw [lower, horner, mul_add, ← mul_assoc, ← pow_add, mul_comm _ (c : ℝ)]
    refine add_le_add ?_ (ih _)
    split
    · rename_i h
      exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ ha hl _) (by exact_mod_cast h)
    · rename_i h
      exact mul_le_mul_of_nonpos_left (pow_le_pow_left₀ (ha.trans hl) hu _)
        (by exact_mod_cast le_of_not_ge h)

private def lo : ℝ := 4462 / 10000
private def hi : ℝ := 4463 / 10000

private theorem above {t : ℝ} (hl : lo ≤ t) (hu : t ≤ hi) (p : Profile)
    (hd : 0 < p.den) {v : ℝ} (h : v * p.den < lower lo hi p.shift p.num) :
    v < p.read t :=
  (lt_div_iff₀ (by exact_mod_cast hd : (0 : ℝ) < p.den)).mpr
    (h.trans_le (bound (by norm_num [lo]) hl hu _ _))

private theorem continuous_poly (p : List ℤ) : Continuous (fun t : ℝ => horner (t^4) p) := by
  induction p with
  | nil => exact continuous_const
  | cons c p ih => exact continuous_const.add ((continuous_id.pow 4).mul ih)

public theorem root : ∃ t : ℝ, 0 < t ∧ horner (t ^ 4) equation = 0 ∧
    1 < amp.read t ∧ 0 < pp.read t ∧ 0 < bC.read t := by
  have h₁ : 0 ≤ horner (lo ^ 4) equation := by norm_num [lo, equation, horner]
  have h₂ : horner (hi ^ 4) equation ≤ 0 := by norm_num [hi, equation, horner]
  obtain ⟨t, ⟨hl,hu⟩, he⟩ := intermediate_value_Icc' (show lo ≤ hi by norm_num [lo, hi])
    (continuous_poly equation).continuousOn ⟨h₂, h₁⟩
  refine ⟨t, lt_of_lt_of_le (by norm_num [lo]) hl, he, ?_, ?_, ?_⟩
  · exact above hl hu amp (by decide) (by norm_num [amp, lo, hi, lower])
  · exact above hl hu pp (by decide) (by norm_num [pp, lo, hi, lower])
  · exact above hl hu bC (by decide) (by norm_num [bC, lo, hi, lower])

end
end QS.CubicExample
