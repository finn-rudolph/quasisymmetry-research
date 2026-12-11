module

public import QS.Lib.CollisionLineFactorsAxis
import QS.Lib.CollisionPivotBaseChange
import QS.Lib.CollisionAffineInput
import QS.Proofs.VelocityBoundary
import QS.Lib.CertElimUniversal
import Mathlib.RingTheory.Ideal.Quotient.Defs
import Mathlib.Tactic.Ring

/-! The degree-three imaginary jet of the second row. Higher radial
degrees vanish in the quotient by X⁴. Only the existing frozen affine
row and its pivot candidate are used for the coefficient check. -/

public section
namespace QS.TStar.Grading.LineFactorProof
open Cert Cert.Place JetExpr
noncomputable section

private def atLeast (e : JetExpr) (n : ℕ) : Bool :=
  match e.poly with
  | none => false
  | some p => p.num.all fun t => t.2 < 256^12 && n ≤ digit t.2 0

private theorem atLeast_sound {R : Type} [CommRing R] [Algebra ℚ R] (x : ℕ → R)
    (hx : ∀ ab ∈ collisionPairs, x ab.1*x ab.2 = 1) (e : JetExpr) (n : ℕ)
    (hc : atLeast e n = true) (hn : x 0^n = 0) : e.value x = 0 := by
  obtain ⟨p,hp⟩ : ∃ p, e.poly = some p := by
    cases h : e.poly with
    | none => simp [atLeast,h] at hc
    | some p => exact ⟨_,rfl⟩
  rw [atLeast,hp,List.all_eq_true] at hc
  rw [← (poly_sound x hx e _ hp).2,Poly.qeval]
  apply mul_eq_zero_of_right
  unfold Cert.eval
  apply List.sum_eq_zero
  intro a ha
  obtain ⟨t,ht,rfl⟩ := List.mem_map.mp ha
  have H := hc t ht
  simp only [Bool.and_eq_true,decide_eq_true_eq] at H
  rw [mono_fin x H.1,Fin.prod_univ_succ]
  have he : x 0^digit t.2 0 = 0 := by
    rw [← Nat.add_sub_of_le H.2,pow_add,hn,zero_mul]
  simp [he]

private def imagLeading : JetExpr :=
  (((var 0).pow 3).mul ((rat 9).sub ((rat (147/10)).mul (var 7)))).mul
    ((var 4).mul ((var 5).sub (var 6)))

-- Multiplication of the six fixed affine coefficients by the frozen
-- candidate and cancellation of the three inverse-position pairs.
set_option maxHeartbeats 2400000 in
private theorem imagLeading_checked : atLeast ((candidateLayer 1 true).sub imagLeading) 4 = true := by
  decide +kernel

private abbrev Q4 := Series ⧸ (Ideal.span {radial^4} : Ideal Series)
private abbrev π : Series →+* Q4 := Ideal.Quotient.mk _
private theorem fourth_power : π radial ^ 4 = 0 := by
  rw [← map_pow,Ideal.Quotient.eq_zero_iff_mem]
  exact Ideal.subset_span (Set.mem_singleton _)

private theorem fourth_coeff {v w : Series} (h : π v = π w) (n : ℕ) (hn : n < 4) :
    PowerSeries.coeff n v = PowerSeries.coeff n w := by
  have he : π (v-w) = 0 := by rw [map_sub,h,sub_self]
  rw [Ideal.Quotient.eq_zero_iff_mem,Ideal.mem_span_singleton,PowerSeries.X_pow_dvd_iff] at he
  exact sub_eq_zero.mp (by simpa only [map_sub] using he n hn)

private theorem fourth_candidate (k : Constants ℂ) (hk : k.dl = 1) (hh : k.hF ≠ 0)
    (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0) (p : FirstCorrection Series)
    (hp : IsPivotCorrection includeC k q radial p) :
    mapCorrection π p = jetCandidate (π.comp includeC) k q (π radial) := by
  let c := π.comp includeC
  let z := π radial
  have hd : k.dl*k.hF ≠ 0 := by rwa [hk,one_mul]
  have hJ := (formalPivotMatrix_unit QS.VelocityBoundary.proof k hd q hq).map π.mapMatrix
  rw [pivotMatrix_map] at hJ
  obtain ⟨p0,_,hu⟩ := existsUnique_of_pivot_unit c k q z QS.VelocityBoundary.proof hd hq hJ
  have hpc := (isPivot_iff_firstLayer _ QS.VelocityBoundary.proof k hd q hq _ p).mp hp
  have h0 : IsPivotCorrection c k q z (mapCorrection π p) := by
    apply (isPivot_iff_firstLayer _ QS.VelocityBoundary.proof k hd q hq _ _).mpr
    intro j im
    rw [← layerPart_map,hpc j im,map_zero]
  have h10 : z^10*c (profileG k) = 0 := by rw [show (10:ℕ) = 4+6 by decide,pow_add,fourth_power,zero_mul,zero_mul]
  exact (hu _ h0).trans (hu _ (candidate_pivot c QS.VelocityBoundary.proof k hd q hq z
    (frozen_affine_at c k hk q hq z) h10)).symm

theorem imag_coeff (k : Constants ℂ) (hk : k.dl = 1) (hh : k.hF ≠ 0)
    (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0) (p : FirstCorrection Series)
    (hp : IsPivotCorrection includeC k q radial p) (n : ℕ) (hn : n < 4) :
    PowerSeries.coeff n (layerPart includeC k q radial p 1 true) =
      if n = 3 then (9-(147/10)*profileG k)*(q 0)⁻¹*((q 1)⁻¹-(q 2)⁻¹) else 0 := by
  let c := π.comp includeC
  let z := π radial
  let x := jetLetters c k q z
  have he := atLeast_sound x (jetLetters_units c k q hq z) _ _ imagLeading_checked fourth_power
  rw [value_sub,sub_eq_zero] at he
  let a := (9-(147/10)*profileG k)*(q 0)⁻¹*((q 1)⁻¹-(q 2)⁻¹)
  suffices H : π (layerPart includeC k q radial p 1 true) = π (includeC a*radial^3) by
    rw [fourth_coeff H n hn,PowerSeries.coeff_C_mul_X_pow]
  rw [layerPart_map,fourth_candidate k hk hh q hq p hp,layer_of_candidate _ k q _ (frozen_affine_at _ k hk q hq _)]
  rw [show (candidateLayer 1 true).value _ = _ from he]
  have hr : algebraMap ℚ Q4 = c.comp (algebraMap ℚ ℂ) := Subsingleton.elim _ _
  simp only [imagLeading,value_pow,JetExpr.value,value_sub,hr,RingHom.comp_apply,jetLetters,x,eq_ratCast,
    a,map_mul,map_sub,map_pow]
  change z^3*(c (9:ℚ)-c ((147/10:ℚ):ℂ)*c (profileG k))*(c (q 0)⁻¹*(c (q 1)⁻¹-c (q 2)⁻¹)) =
    (c (9:ℂ)-c (147/10:ℂ)*c (profileG k))*c (q 0)⁻¹*(c (q 1)⁻¹-c (q 2)⁻¹)*z^3
  norm_num only [Rat.cast_ofNat,Rat.cast_div,Rat.cast_natCast,Rat.cast_intCast]
  ring

end
end QS.TStar.Grading.LineFactorProof
