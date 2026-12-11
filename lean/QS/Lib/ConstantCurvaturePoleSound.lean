module

public import QS.Lib.ConstantCurvaturePoleTests
import Mathlib.Tactic.NormNum

/-! Soundness of a boundary check over the two nonzero letters x and t. -/
public section
namespace QS.TStar.FixedCurvature.Pole
open ChartCalc Cert LaurentBoundary
noncomputable section

theorem Test.zero_of_boundary (s : Test) (left : Bool) (checked : s.check left = true)
    {K : Type*} [Field K] [CharZero K] [CharZero (LaurentSeries K)]
    {κ : K} (hκ : κ ≠ 0) {n m : ℤ} (hc : s.cone.Contains n m)
    (v : ℕ → LaurentSeries K) (args : ℕ → K)
    (hx : v 0 ≠ 0) (ht : v 1 ≠ 0) (hτ : args 1 ≠ 0)
    (hz : (s.expr left).value v = 0)
    (hv : ∀ i, At κ (v i) ((s.weight left i).atIndex n m) ((s.leading left i).value args)) :
    (s.expected left).value args = 0 := by
  cases hp : (s.expr left).compile 257 with
  | none => simp [Test.check,hp] at checked
  | some p =>
    simp only [Test.check,hp,Id.run,pure] at checked
    obtain ⟨hbound, heq⟩ := Bool.and_eq_true_iff.mp checked
    have hb : mono v 257 ≠ 0 := by
      rw [mono_eq_prod_of_lt v (N := 2) (by decide +kernel)]
      norm_num [Finset.prod_range_succ,digit,hx,ht]
    have ht' : mono args 256 ≠ 0 := by
      change mono args (256^1) ≠ 0
      rw [mono_unit]; exact hτ
    have he := (Expr.compile_spec v hb _ hp).2
    rw [hz, zero_mul,zero_mul] at he
    have fa := polynomial_face hκ hv hc 36 p.num hbound
    rw [he] at fa
    have htop := fa.unique (At.zero κ _) hκ
    have hbound' : (s.top left p).all (fun t => t.2 < 256^36) = true := by
      apply List.all_eq_true.mpr
      intro t ht
      exact (Bool.and_eq_true_iff.mp (List.all_eq_true.mp hbound t (List.mem_filter.mp ht).1)).1
    have hE := Expr.value_zero_of_check args ht' _ heq
    change (Expr.raw _ _ _ _).value args + -((s.expected left).value args * (args 1)^p.depth) = 0 at hE
    rw [Expr.raw_value _ _ _ _ _ hbound'] at hE
    change eval _ (s.top left p) = 0 at htop
    rw [htop,zero_div,zero_add,neg_eq_zero] at hE
    exact (mul_eq_zero.mp hE).resolve_right (pow_ne_zero _ hτ)

end
end QS.TStar.FixedCurvature.Pole
