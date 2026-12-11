module

public import QS.Proofs.CurveNoPoleIDescent
import Mathlib.Tactic

/-! A common fivefold parameter cover for the two fifth-root charts. -/

@[expose] public section
namespace QS.CurveNoPoleIProof
open Cert TStar HahnSeries LaurentSeries LaurentSubstitution
noncomputable section

theorem ram_regular {m : ℕ} (hm : 0 < m) {f : Series} {a : ℂ}
    (hf : RegularLead f a) : RegularLead (ram hm f) a := by
  obtain ⟨P,rfl,ha⟩ := hf
  refine ⟨_,(ramify_integral hm.ne' P).symm,?_⟩
  rw [← PowerSeries.coeff_zero_eq_constantCoeff_apply,PowerSeries.coeff_subst_X_pow hm.ne']
  simpa [PowerSeries.coeff_zero_eq_constantCoeff_apply] using ha

theorem Ramified.cover {s k φ B n} (h : Ramified s k φ B n) (m : ℕ) (hm : 0 < m) :
    ∃ ψ V, Ramified s k ψ V (m*n) := by
  let := charZero_of_injective_ringHom (C : ℂ →+* Series).injective
  let T := ram hm
  let ψ := T.comp φ
  let V := T B / derivative ℂ (parameter^m)
  have hD : derivative ℂ (parameter^m) ≠ 0 := by
    rw [deriv_parameter_pow]
    exact mul_ne_zero (by exact_mod_cast hm.ne') (pow_ne_zero _ parameter_ne)
  have ht : ψ (coord .t) = parameter^(s.tOrder (m*n)) := by
    change T (φ _) = _
    rw [h.t_eq,map_pow,show T parameter = _ from ram_parameter hm,← pow_mul]
    congr 1
    cases s <;> simp [PoleShape.tOrder,PoleShape.wall] <;> ring
  have hz : spinSeries s (m*n) ψ = T (spinSeries s n φ) := by
    unfold spinSeries
    rw [map_mul,map_pow,show T parameter = _ from ram_parameter hm,← pow_mul]
    rw [show s.wOrder (m*n) = m*s.wOrder n by cases s <;> simp [PoleShape.wOrder,PoleShape.wall]]
    rfl
  have hw := ram_regular hm (regularLead_of_order _ h.w)
  rw [← show T (spinSeries s n φ) = ram hm (spinSeries s n φ) from rfl,← hz] at hw
  refine ⟨ψ,V,⟨⟨?_,?_,div_ne_zero ((map_ne_zero T).mpr h.germ.2.2.1) hD,?_⟩,
    Nat.mul_pos hm h.positive,h.delta,ht,ram_regular hm h.x,ram_regular hm h.l,
    RegularLead_nonneg hw,fun hs => hw.coeff_eq ▸ h.w_unit hs⟩⟩
  · intro f hf
    change T (φ f) = 0
    rw [h.germ.1 f hf,map_zero]
  · intro f
    change T (φ (D k f)) = _ * derivative ℂ (T (φ f))
    rw [h.germ.2.1,map_mul,show derivative ℂ (T (φ f)) = _ from ramify_derivative hm.ne' (φ f)]
    dsimp only [V]; field_simp; rfl
  · rw [ht,parameter_power_order]
    apply WithTop.coe_pos.mpr
    have pos := Nat.mul_pos hm h.positive
    cases s <;> simp [PoleShape.tOrder,PoleShape.wall] <;> omega

/-- The chart data before descending x, ℓ and the scaled spin to the final parameter. -/
structure Lifted (ch : FiniteChart) (m : ℕ) (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] Series)
    (B : Series) : Prop where
  positive : 0 < m
  germ : IsGerm k φ B
  delta : k.dl ≠ 0
  t_eq : φ (coord .t) = parameter^(m*ch.degree)
  bounded : ∀ j, 0 ≤ (expanded ch m k φ j).orderTop
  x : (expanded ch m k φ 0).coeff 0 = 1
  l : (expanded ch m k φ 1).coeff 0 = (ch.ratio : ℂ)
  signed : ch.exceptional → (expanded ch m k φ 2).coeff 0 = if ch = .wallPlus then 1 else -1
  spin : let W := (expanded ch m k φ 2).coeff 0
         match ch with
         | .wallFourThirds => W ≠ 0
         | .wallTwo => W ≠ 0 ∧ W ^ 2 ≠ 1
         | _ => True

theorem Ramified.liftChart {s k φ B n} (h : Ramified s k φ B n) :
    ∃ ch m ψ V, Lifted ch m k ψ V := by
  obtain ⟨ψ,V,h'⟩ := h.cover 5 (by decide)
  let W := (spinSeries s (5*n) ψ).coeff 0
  have build (ch : FiniteChart) (m : ℕ) (hm : 0 < m)
      (ht : s.tOrder (5*n) = m*ch.degree) (hw : s.wOrder (5*n) = m*ch.spinPower)
      (hr : s.ratio = (ch.ratio : ℂ))
      (hs : ch.exceptional → W = if ch = .wallPlus then 1 else -1)
      (hW : match ch with | .wallFourThirds => W ≠ 0 | .wallTwo => W ≠ 0 ∧ W^2 ≠ 1 | _ => True) :
      Lifted ch m k ψ V := by
    have he : expanded ch m k ψ 2 = spinSeries s (5*n) ψ := by
      change parameter^(m*ch.spinPower)*_ = parameter^(s.wOrder _)*_
      rw [hw]
    refine ⟨hm,h'.germ,h'.delta,ht ▸ h'.t_eq,?_,h'.x.coeff_eq,h'.l.coeff_eq.trans hr,
      by simpa only [he] using hs,by cases ch <;> simpa only [he] using hW⟩
    intro j
    fin_cases j
    · exact RegularLead_nonneg h'.x
    · exact RegularLead_nonneg h'.l
    · exact he ▸ h'.w
  have hn := h.positive
  have h5 := h'.positive
  cases s with
  | boundedOne => exact ⟨.boundedOne,_,ψ,V,build .boundedOne (5*n) h5 (by simp [PoleShape.tOrder,PoleShape.wall,FiniteChart.degree]) (by simp [PoleShape.wOrder,PoleShape.wall,FiniteChart.spinPower]) (by norm_num [PoleShape.ratio,FiniteChart.ratio]) (by simp [FiniteChart.exceptional]) trivial⟩
  | boundedTwo => exact ⟨.boundedTwo,_,ψ,V,build .boundedTwo (5*n) h5 (by simp [PoleShape.tOrder,PoleShape.wall,FiniteChart.degree]) (by simp [PoleShape.wOrder,PoleShape.wall,FiniteChart.spinPower]) (by norm_num [PoleShape.ratio,FiniteChart.ratio]) (by simp [FiniteChart.exceptional]) trivial⟩
  | wallFourThirds => exact ⟨.wallFourThirds,_,ψ,V,build .wallFourThirds (5*n) h5 (by simp [PoleShape.tOrder,PoleShape.wall,FiniteChart.degree,Nat.mul_comm]) (by simp [PoleShape.wOrder,PoleShape.wall,FiniteChart.spinPower]) (by norm_num [PoleShape.ratio,FiniteChart.ratio]) (by simp [FiniteChart.exceptional]) (h'.w_unit rfl)⟩
  | wallTwo =>
    by_cases hp : W = 1
    · exact ⟨.wallPlus,_,ψ,V,build .wallPlus n hn (by simp [PoleShape.tOrder,PoleShape.wall,FiniteChart.degree]; omega) (by simp [PoleShape.wOrder,PoleShape.wall,FiniteChart.spinPower,Nat.mul_comm]) (by norm_num [PoleShape.ratio,FiniteChart.ratio]) (by simpa using fun _ => hp) trivial⟩
    by_cases hm : W = -1
    · exact ⟨.wallMinus,_,ψ,V,build .wallMinus n hn (by simp [PoleShape.tOrder,PoleShape.wall,FiniteChart.degree]; omega) (by simp [PoleShape.wOrder,PoleShape.wall,FiniteChart.spinPower,Nat.mul_comm]) (by norm_num [PoleShape.ratio,FiniteChart.ratio]) (by simpa using fun _ => hm) trivial⟩
    exact ⟨.wallTwo,_,ψ,V,build .wallTwo (5*n) h5 (by simp [PoleShape.tOrder,PoleShape.wall,FiniteChart.degree,Nat.mul_comm]) (by simp [PoleShape.wOrder,PoleShape.wall,FiniteChart.spinPower]) (by norm_num [PoleShape.ratio,FiniteChart.ratio]) (by simp [FiniteChart.exceptional]) ⟨h'.w_unit rfl,fun he => (sq_eq_one_iff.mp he).elim hp hm⟩⟩

end
end QS.CurveNoPoleIProof
