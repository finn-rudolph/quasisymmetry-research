module

public import QS.Proofs.GermPoleJetSound
public import QS.Proofs.GermPoleTwistCheck
import QS.Proofs.GermPoleJetCheckF
import QS.Proofs.GermPoleJetCheckW
import QS.Proofs.GermPoleJetCheckR1
import QS.Proofs.GermPoleJetCheckR2
import QS.Proofs.PlaceTwisted
import QS.Proofs.Places
import QS.Lib.LaurentPrimitive
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.FieldSimp

/-! The checked source identities and differential recurrences at a common germ. -/
@[expose] public section
namespace QS.GermPole
open TStar ChartCalc GermCell ChartRows HahnSeries LaurentBoundary
noncomputable section

variable {K : Type*} [Field K] [Algebra ℂ K] [CharZero K] [CharZero (LaurentSeries K)]
  (k : Constants ℂ) (ψ : ChartRing →ₐ[ℂ] LaurentSeries K) {V : LaurentSeries K}
  (hg : IsGerm k ψ V)

include hg in
private theorem chart_flow (f : ChartRing) : (ofChart k ψ).δ (ψ f) = ψ (TStar.D k f) := by
  have ht := chart_t_ne ψ
  have ho := (order_eq_orderTop_of_ne_zero ht).symm
  have hn := WithTop.coe_lt_coe.mp (ho ▸ hg.2.2.2 :
    (0 : WithTop ℤ) < ((ψ (coord .t)).order : ℤ))
  have hd : LaurentSeries.derivative K (ψ (coord .t)) ≠ 0 := by
    have hh := derivative_orderTop_of_ne_zero_exponent _ ho hn.ne'
    intro he
    rw [he,orderTop_zero] at hh
    exact WithTop.top_ne_coe hh
  have hi : ψ curv = (ψ (coord .t))⁻¹ :=
    eq_inv_of_mul_eq_one_right (by rw [← map_mul, coord_t_mul_curv, map_one])
  change (-ψ (ell k) / 2) * (2 * ψ (coord .t) / _ * _) = _
  rw [ell,map_neg,map_mul,hi,hg.2.1,hg.2.1]
  field_simp [ht,hd] <;> rfl

private theorem ringJet_eq (b : Bool) (j : ℕ) :
    ringJet k b j = if b then jetS k j else jetR k j := by
  cases b <;> induction j with
  | zero => rfl
  | succ j ih =>
    cases j
    · first | exact (jetS_one k).symm | exact (jetR_one k).symm
    · simp only [Bool.false_eq_true, ite_false, ite_true] at ih ⊢
      first | change TStar.D k _ + _ * _ = TStar.D k _ + _ * _; rw [ih] <;> rfl

include hg in
theorem twist_value (ch : Chart) (b : Bool) (j : ℕ) (hj : j ≤ 5) :
    (twist ch b j).value ((ofChart k ψ).jets ch) =
      ψ (if b then twistD k j else twistC k j) := by
  let s := ofChart k ψ
  have hs := ofChart_solves k ψ hg.2.1 hg.2.2.2
  induction j with
  | zero =>
    cases b
    · exact (s.base_values hs ch).1
    · exact (s.base_values hs ch).2.1
  | succ j ih =>
    have he := nextTwist_value s hs ch b ⟨j,by omega⟩
    change (twist ch b (j+1)).value _ = _ at he
    rw [he, ih (by omega), chart_flow k ψ hg]
    have hsigma : ψ (TStar.sigma k) = s.sig := by
      simp only [TStar.sigma,map_add,map_mul,map_ofNat,map_sub,constant_value]
      rfl
    cases b <;> simp [twistC,twistD,map_add,map_sub,map_mul,hsigma,sub_eq_add_neg]

include hg in
theorem piece_value (ch : Chart) (i : ℕ) :
    (piece ch i).value ((ofChart k ψ).jets ch) = sourceArg k ψ i := by
  let s := ofChart k ψ
  have hs := ofChart_solves k ψ hg.2.1 hg.2.2.2
  unfold piece sourceArg
  split <;> rename_i hi
  · obtain ⟨hc,hd,ha,_⟩ := s.base_values hs ch
    interval_cases i
    · rfl
    · exact hc
    · exact hd
    · exact ha
    all_goals exact (constant_value ψ _).symm
  split <;> rename_i hj
  · rw [twist_value k ψ hg ch _ _ (by unfold jetLevel; omega), ringJet_eq]
    obtain ⟨hr,hd⟩ := (PlaceTwisted.proof k).1 (jetLevel i)
    cases jetSide i <;> simp only [ite_true, Bool.false_eq_true, ite_false, ← hr, ← hd, map_mul]
  have hz (a : Fin 4) : ψ (TStar.row k a) = 0 := hg.1 _ (Ideal.subset_span ⟨(0,a), rfl⟩)
  simp [Expr.value, hz]

theorem source_poly (a : Source) : a.expr.polynomial = true := by
  cases a <;> decide +kernel

include hg in
theorem source_zero (a : Source) : a.expr.value (sourceArg k ψ) = 0 := by
  have hc : a.check = true := by
    cases a
    · exact sourceCheckF
    · exact sourceCheckW
    · exact sourceCheckR1
    · exact sourceCheckR2
  have he := source_error_zero k ψ a hc
  have hz (j : Fin 4) : ψ (TStar.row k j) = 0 := hg.1 _ (Ideal.subset_span ⟨(0,j),rfl⟩)
  cases a with
  | F | W => exact he
  | R1 =>
    change Source.R1.expr.value _ + -(_ * ψ (TStar.row k 1)) = 0 at he
    simpa only [hz, mul_zero, neg_zero, add_zero] using he
  | R2 =>
    change Source.R2.expr.value _ + -(_ * ψ (TStar.row k 2)) = 0 at he
    simpa only [hz, mul_zero, neg_zero, add_zero] using he

end
end QS.GermPole
