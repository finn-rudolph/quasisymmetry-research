module

public import QS.Proofs.CurveNoPoleIJetPoint
public import QS.Proofs.CurveNoPoleISources
import QS.Proofs.CertTwistClearSound
import QS.Lib.CertTwistedSubstitution
import QS.Lib.CertPlaceArithmetic
import QS.Lib.CertChart
import Mathlib.Tactic

/-! The formal twisted letters and the frozen cleared equations at a lifted germ. -/

@[expose] public section
namespace QS.CurveNoPoleIProof
open Cert Cert.Place TStar HahnSeries LaurentSeries
noncomputable section

local instance : CharZero Series := charZero_of_injective_ringHom (C : ℂ →+* Series).injective

def actual (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] Series) (i : ℕ) : Series :=
  if i < 38 ∧ (i < 4 ∨ 10 ≤ i) then φ (clearingLetters k true i) else 0

theorem tick_eq_degree (ch : FiniteChart) (m : ℕ) :
    tick ch m * Formal.degree (isWall ch) = m*ch.degree := by
  cases ch <;> simp [tick,isWall,Formal.degree,FiniteChart.degree,FiniteChart.exceptional] <;> omega

theorem tick_eq_spin (ch : FiniteChart) (m : ℕ) :
    (if isWall ch then tick ch m else 0) = m*ch.spinPower := by
  cases ch <;> simp [tick,isWall,FiniteChart.spinPower,FiniteChart.exceptional,Nat.mul_comm]

theorem actual_flow {ch m k φ B} (h : Lifted ch m k φ B) (f : Series) :
    Formal.fieldFlow (isWall ch) (theta (tick ch m)) (jetPoint ch m k φ) f =
    B*derivative ℂ f := by
  have hg : 0 < ch.degree := by cases ch <;> decide
  have he : 0 < Formal.degree (isWall ch) := by cases ch <;> decide
  have ht := tick_pos ch h.positive
  have hr := time_parameter k φ B h.germ (Nat.mul_pos h.positive hg) h.t_eq
  rw [Formal.fieldFlow,theta_apply,hr,← tick_eq_degree]
  change -(φ (ell k)) / _ * (_ * _ / _) = _
  push_cast
  ring

private theorem actual_dt {ch m k φ B} (h : Lifted ch m k φ B) :
    (Formal.tExpr (isWall ch)).value (jetPoint ch m k φ) = φ (coord .t) := by
  change (parameter^(tick ch m))^_ = _
  rw [← pow_mul,tick_eq_degree,h.t_eq]

private theorem actual_spin {ch m k φ B} (_h : Lifted ch m k φ B) :
    (Formal.spin (isWall ch)).value (jetPoint ch m k φ) = φ (coord .c - coord .d) := by
  unfold Formal.spin
  have e := tick_eq_spin ch m
  split
  next hw =>
    rw [if_pos hw] at e
    change (parameter^(m*ch.spinPower)*φ _)*(parameter^(tick ch m))⁻¹ = _
    rw [← e,mul_right_comm,mul_inv_cancel₀ (pow_ne_zero _ parameter_ne),one_mul]
  next hw =>
    rw [if_neg hw] at e
    change parameter^(m*ch.spinPower)*φ _ = _
    rw [← e,pow_zero,one_mul]

private theorem actual_sigma {ch m k φ B} (h : Lifted ch m k φ B) :
    (Formal.sigmaExpr (isWall ch)).value (jetPoint ch m k φ) = φ (sigma k) := by
  let x := jetPoint ch m k φ
  have hc : x 29 = φ (algebraMap ℂ ChartRing k.dl) := (GermCell.constant_value φ _).symm
  change x 29*_+(↑(2:ℚ):Series)*_ = _
  rw [hc,actual_dt h,actual_spin h]
  simp [sigma,map_ofNat]

private theorem twist_minus (φ : ChartRing →ₐ[ℂ] Series) (a b c : ChartRing) :
    φ a + -(φ b)*φ c = φ (a-b*c) := by
  rw [map_sub,map_mul]
  exact (show ∀ x y z : Series, x + (-y)*z = x-y*z by intro x y z; ring) (φ a) (φ b) (φ c)

private theorem twist_plus (φ : ChartRing →ₐ[ℂ] Series) (a b c : ChartRing) :
    φ a + φ b*φ c = φ (a+b*c) := by rw [map_add,map_mul]

theorem actual_letters {ch m k φ B} (h : Lifted ch m k φ B) :
    Formal.Letters (isWall ch) (theta (tick ch m)) (jetPoint ch m k φ) (actual k φ) := by
  let wall := isWall ch
  let x := jetPoint ch m k φ
  have hv (z : ChartRing) : Formal.fieldFlow wall (theta (tick ch m)) x (φ z) = φ (D k z) :=
    (actual_flow h _).trans (h.germ.2.1 z).symm
  have sum := (GermCell.ofChart_solves k φ h.germ.2.1 h.germ.2.2.2).sum_cd
  change φ (coord .c)+φ (coord .d) = φ (xMean k)-φ (ell k)/2 at sum
  have hmid : Formal.mid.value x = φ (xMean k)-φ (ell k)/2 := by
    change φ (xMean k) + -(φ (ell k)*((1/2:ℚ):Series)) = _
    push_cast; ring
  have half : Formal.half.value x = 1/2 := by change ((1/2:ℚ):Series) = _; norm_num
  have hc : x 29 = φ (algebraMap ℂ ChartRing k.dl) := (GermCell.constant_value φ _).symm
  have hx : x 1 = φ (xMean k) := rfl
  refine ⟨?_,hv _,hv _,?_,?_⟩
  · intro i hi
    by_cases hs : i < 4
    · interval_cases i
      · exact actual_dt h
      · change (Formal.mid.value x + (Formal.spin wall).value x)*Formal.half.value x = φ (coord .c)
        rw [hmid,actual_spin h,half,map_sub]; linear_combination -sum/2
      · change (Formal.mid.value x + - (Formal.spin wall).value x)*Formal.half.value x = φ (coord .d)
        rw [hmid,actual_spin h,half,map_sub]; linear_combination -sum/2
      · change x 1 + -(x 29 * (Formal.tExpr wall).value x * Formal.half.value x) = φ (coord .a)
        rw [hx,hc,actual_dt h,half,xMean,map_add,map_mul]
        simp only [GermCell.constant_value,map_div₀,map_ofNat]; ring
    · by_cases h10 : 10 ≤ i
      · have v : (Formal.coordExpr wall i).value x = x (29+(i-10)) := by
          simp [Formal.coordExpr,show i≠0 by omega,show i≠1 by omega,show i≠2 by omega,show i≠3 by omega,h10,hi,ChartCalc.Expr.value]
        rw [v]
        interval_cases i <;> exact (GermCell.constant_value φ _).symm
      · simp [actual, Formal.coordExpr,hs, hi, h10,show i≠0 by omega,show i≠1 by omega,
          show i≠2 by omega,show i≠3 by omega,ChartCalc.Expr.value]
  · intro j hj
    have S := actual_sigma h
    change (Formal.sigmaExpr wall).value x = _ at S
    rw [S]
    have he : actual k φ (26+j) = if j%2=0 then
        φ (D k (clearingLetters k true (Formal.prev j)) - sigma k*clearingLetters k true (Formal.prev j))
        else φ (D k (clearingLetters k true (Formal.prev j)) + sigma k*clearingLetters k true (Formal.prev j)) := by
      interval_cases j <;> rfl
    have hp : actual k φ (Formal.prev j) = φ (clearingLetters k true (Formal.prev j)) := by
      unfold Formal.prev; split <;> apply if_pos <;> omega
    rw [hp,he,hv]
    by_cases e : j%2=0
    · rw [if_pos e,if_pos e]; exact twist_minus φ _ _ _
    · rw [if_neg e,if_neg e]; exact twist_plus φ _ _ _
  · intro j hj; simp [actual,show ¬ j<38 by omega]

/-- All cleared outputs vanish after projection to the occupied twisted slots. -/
theorem actual_zero {k φ B} (h : IsGerm k φ B) {c : Clearing} (hc : c ∈ clearings) :
    eval (actual k φ) c.result.num = 0 := by
  have hs := source_zero h c hc
  obtain ⟨ha,arity⟩ := clearings_spec c hc
  have hh := CertTwistClearSound.proof c ha k
  change c.result.qeval (clearingLetters k true) = _ * c.source.qeval (clearingLetters k false) at hh
  let y := φ.toRingHom ∘ clearingLetters k true
  have hz : c.result.qeval y = 0 := by
    change c.result.qeval (φ.toRingHom ∘ clearingLetters k true) = 0
    rw [← map_qeval]
    change φ (c.result.qeval (clearingLetters k true)) = _
    rw [hh,map_mul,hs,mul_zero]
  have hb := ha
  simp only [checkClearing,Id.run] at hb
  split at hb
  · contradiction
  rename_i good
  simp only [Bool.not_eq_true',Bool.not_eq_false,Bool.and_eq_true,decide_eq_true_eq] at good
  have vr := good.1.1.2
  have pos : 0 < c.result.den := (Bool.and_eq_true_iff.mp vr).1 |> of_decide_eq_true
  rw [qeval_eq_value,Place.Poly.value] at hz
  have he := (div_eq_zero_iff.mp hz).resolve_right (Nat.cast_ne_zero.mpr pos.ne')
  have hh' := clearingBounds ha
  apply Eq.trans _ he
  unfold eval
  congr 1
  apply List.map_congr_left
  intro u hu
  congr 1
  have code := hh'.1 u hu
  rw [arity] at code
  rw [mono_eq_prod_of_lt _ code,mono_eq_prod_of_lt _ code]
  apply Finset.prod_congr rfl
  intro i hi
  have hil := Finset.mem_range.mp hi
  by_cases ok : i < 4 ∨ 10 ≤ i
  · rw [actual,if_pos ⟨hil,ok⟩]; rfl
  · rw [hh'.2 u hu i (by omega) (by omega)]; simp

end
end QS.CurveNoPoleIProof
