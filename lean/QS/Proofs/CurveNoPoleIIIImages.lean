module

public import QS.Proofs.CurveNoPoleIIIChartPolynomial
public import QS.Lib.CertTwistedLetters
import QS.Proofs.Places
import Mathlib.Tactic

public section
namespace QS.CurveNoPoleIIIProof
open HahnSeries TStar Cert Cert.Place Cert.Data M155Alt3FiniteSeries
noncomputable section

private def chartImage (j : ℕ) : Expr :=
  if hj : j < 10 then
    ![chart_t,chart_c,chart_d,chart_a,.coeff .zero,.coeff .zero,.coeff .zero,
      .coeff .zero,.coeff .zero,.coeff .zero] ⟨j,hj⟩
  else if j < 24 then .coeff (slot (j+11))
  else if j = 24 then .deriv chart_t
  else if j = 25 then .deriv chart_a
  else
    let i := j-26
    let side := i%2 == 0
    .twist side (i/2+1) chart_sigma (if side then chart_c else chart_d)

private theorem chartImages : images = (List.range 38).map chartImage := by rfl

private theorem i_const (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] L) (a : ℕ → L)
    (j : ℕ) (h₁ : 10 ≤ j) (h₂ : j < 24) :
    C (point k a (j+11)) = φ (clearingLetters k true j) := by
  interval_cases j <;> rw [show clearingLetters k true _ = algebraMap ℂ ChartRing _ from rfl,
    φ.commutes,constValue] <;> rfl

private theorem dictionary (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] L) (V : L)
    (ht : φ (coord .t) = p^2) :
    let val := curveValue (point k (inputsAt k φ)) (inputsAt k φ) V
    val chart_t = φ (coord .t) ∧ val chart_c = φ (coord .c) ∧
      val chart_d = φ (coord .d) ∧ val chart_a = φ (coord .a) ∧ val chart_sigma = φ (sigma k) := by
  let : CharZero L := charZero_of_injective_ringHom (C : ℂ →+* L).injective
  let a := inputsAt k φ
  let val := curveValue (point k a) a V
  have ht' : val chart_t = φ (coord .t) := ht.symm
  have half : val (.coeff ⟨[(1,0)],2⟩) = (1/2 : L) := by
    simp [val,curveValue,Expr.value,Place.Poly.value,mono_zero]
  have two : val (.coeff ⟨[(2,0)],1⟩) = 2 := by
    simp [val,curveValue,Expr.value,Place.Poly.value,mono_zero]
  have dl : val (.coeff (slot 21)) = φ (algebraMap ℂ ChartRing k.dl) := by
    change (slot 21).value _ = _
    rw [slot_value,φ.commutes,constValue]
    rfl
  have divP (j : ℕ) :
      val (.mul (.input j) (.inv .parameter (.single (-1) .one))) = a j * p⁻¹ := rfl
  have hx : val chart_x = φ (xMean k) := by rw [chart_x,divP]; change p*_ * p⁻¹ = _; field_simp [p_ne_zero]
  have hl : val chart_l = φ (ell k) := by rw [chart_l,divP]; change p*_ * p⁻¹ = _; field_simp [p_ne_zero]
  have hw : val chart_w = φ (coord .c - coord .d) := by rw [chart_w,divP]; change p*_ * p⁻¹ = _; field_simp [p_ne_zero]
  have hs : φ (xMean k) - φ (ell k)/2 = φ (coord .c)+φ (coord .d) := by
    rw [xMean,ell_eq,map_add,map_add,map_mul,map_mul,map_mul,map_ofNat,map_sub,map_sub,
      φ.commutes,φ.commutes,constValue,constValue,map_div₀,map_ofNat]
    ring
  have hc : val chart_c = φ (coord .c) := by
    change (val chart_x + -(val chart_l * val (.coeff ⟨[(1,0)],2⟩)) + val chart_w) * val (.coeff ⟨[(1,0)],2⟩) = _
    rw [hx,hl,hw,half,map_sub]
    linear_combination hs/2
  have hd : val chart_d = φ (coord .d) := by
    change (val chart_x + -(val chart_l * val (.coeff ⟨[(1,0)],2⟩)) + -val chart_w) * val (.coeff ⟨[(1,0)],2⟩) = _
    rw [hx,hl,hw,half,map_sub]
    linear_combination hs/2
  change val chart_t = _ ∧ val chart_c = _ ∧ val chart_d = _ ∧ val chart_a = _ ∧ val chart_sigma = _
  refine ⟨ht',hc,hd,?_,?_⟩
  · rw [show chart_a = .add chart_x (.neg (.mul (.mul (.coeff (slot 21)) chart_t) (.coeff ⟨[(1,0)],2⟩))) from rfl]
    change val chart_x + -(val (.coeff (slot 21))*val chart_t*val (.coeff ⟨[(1,0)],2⟩)) = _
    rw [hx,dl,half,ht',xMean,map_add,map_mul,φ.commutes,φ.commutes,constValue,constValue,map_div₀,map_ofNat]
    ring
  · rw [show chart_sigma = .add (.mul (.coeff (slot 21)) chart_t) (.mul (.coeff ⟨[(2,0)],1⟩) (.add chart_c (.neg chart_d))) from rfl]
    change val (.coeff (slot 21))*val chart_t + val (.coeff ⟨[(2,0)],1⟩)*(val chart_c + -val chart_d) = _
    rw [dl,two,ht',hc,hd,sigma,map_add,map_mul,map_mul,map_ofNat,map_sub]
    ring

theorem image_value (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] L) (V : L) (hg : IsGerm k φ V)
    (ht : φ (coord .t) = p^2) (j : ℕ) (e : Expr) (hj : images[j]? = some e)
    (hslot : j < 4 ∨ 10 ≤ j) :
    curveValue (point k (inputsAt k φ)) (inputsAt k φ) V e = φ (clearingLetters k true j) := by
  let a := inputsAt k φ
  let val := curveValue (point k a) a V
  rw [chartImages] at hj
  have h38 : j < 38 := by simpa using (List.getElem?_eq_some_iff.mp hj).choose
  obtain rfl : chartImage j = e := by simpa [List.getElem?_eq_getElem (by simpa : j < ((List.range 38).map chartImage).length)] using hj
  obtain ⟨t,c,d,b,s⟩ := dictionary k φ V ht
  change val chart_t = _ at t
  change val chart_c = _ at c
  change val chart_d = _ at d
  change val chart_a = _ at b
  change val chart_sigma = _ at s
  change val (chartImage j) = _
  rcases hslot with h | h
  · interval_cases j <;> assumption
  by_cases h₂ : j < 24
  · rw [chartImage,dite_eq_right (by omega),ite_eq_left h₂]
    change (slot _).value _ = _
    rw [slot_value]
    exact i_const k φ a j h h₂
  have act (f : ChartRing) := (hg.2.1 f).symm
  by_cases h₃ : j = 24
  · subst j
    change V * LaurentSeries.derivative ℂ (val chart_t) = _
    rw [t,act]; rfl
  by_cases h₄ : j = 25
  · subst j
    rw [show chartImage 25 = .deriv chart_a from rfl]
    change V * LaurentSeries.derivative ℂ (val chart_a) = _
    rw [b,act]; rfl
  have hC (i : ℕ) : val (.twist true i chart_sigma chart_c) = φ (twistC k i) := by
    induction i with
    | zero => exact c
    | succ i ih =>
      change ((fun f : L => V * LaurentSeries.derivative ℂ f + (-val chart_sigma)*f)^[i+1]) (val chart_c) = _
      rw [Function.iterate_succ_apply']
      change V * LaurentSeries.derivative ℂ (val (.twist true i chart_sigma chart_c)) + (-val chart_sigma) * val (.twist true i chart_sigma chart_c) = _
      rw [ih,s,act,twistC,map_sub,map_mul]
      ring
  have hD (i : ℕ) : val (.twist false i chart_sigma chart_d) = φ (twistD k i) := by
    induction i with
    | zero => exact d
    | succ i ih =>
      change ((fun f : L => V * LaurentSeries.derivative ℂ f + val chart_sigma*f)^[i+1]) (val chart_d) = _
      rw [Function.iterate_succ_apply']
      change V * LaurentSeries.derivative ℂ (val (.twist false i chart_sigma chart_d)) + val chart_sigma * val (.twist false i chart_sigma chart_d) = _
      rw [ih,s,act,twistD,map_add,map_mul]
  change val (chartImage j) = _
  simp only [chartImage,clearingLetters,dite_eq_right (show ¬ j < 10 by omega),dite_eq_right h₂,ite_eq_right h₂,
    ite_eq_right h₃,ite_eq_right h₄]
  by_cases he : (j-26)%2=0
  · simp [he,hC]
  · simp [he,beq_eq_false_iff_ne.mpr he,hD]

end
end QS.CurveNoPoleIIIProof
