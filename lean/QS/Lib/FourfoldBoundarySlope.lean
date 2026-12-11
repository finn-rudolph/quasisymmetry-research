module

public import QS.Lib.RescaledVelocityRows
public import QS.Lib.VelocityBoundaryRoots
import QS.Lib.ValuationAtPolynomialOrigin
import Mathlib.RingTheory.LocalRing.ResidueField.Basic
import Mathlib.FieldTheory.IsAlgClosed.AlgebraicClosure
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic.FinCases

namespace QS
open TStar

/-- The generic point of the tangent plane's line at infinity lifts to the covered
closure. Nonconstant t lets one use the chart a=1 at that point (X88 §5). -/
public theorem fourfold_has_transcendental_boundary_slope
    (hface : VelocityBoundary) (hcheck : ∀ i, Grading.torusCompare i = true)
    (k : Constants ℂ) (I : Ideal ChartRing) [I.IsPrime]
    (hs : IsDStable k I) (ht : ¬ ConstMod I (coord .t)) (hr : nineRowIdeal k ≤ I)
    (hb : Algebra.trdeg ℂ (positionField I) = 2) (h4 : trdegMod I = 4) :
    ∃ (L : Type) (_ : Field L) (_ : CharZero L) (_ : Algebra (positionField I) L)
      (u v e : L) (G : positionField I),
      (∀ i : Fin 9, MvPolynomial.aeval ![1,u,v,e,algebraMap (positionField I) L G] (Grading.boundaryForm i) = 0) ∧
      (Transcendental (positionField I) u ∨ Transcendental (positionField I) v) := by
  classical
  let E := FunctionField I
  let B := positionField I
  let Ω := AlgebraicClosure E
  let π := algebraMap E Ω
  let x := planeVelocity I
  let h := (x 0)⁻¹
  obtain ⟨j,hj,hslope,hh,hx⟩ := exists_tangent_slope k I hs ht hr hb h4
  let s := h*x j
  let K := IntermediateField.adjoin B {s}
  let A := Algebra.adjoin K {h}
  let S : K := ⟨s, IntermediateField.mem_adjoin_simple_self B s⟩
  obtain ⟨V,hV,hN⟩ := exists_valuation_at_polynomial_origin h hh π
  let g := (π.comp (algebraMap K E)).codRestrict V.toSubring
    (fun c => hV _ (A.algebraMap_mem c))
  let b := g.comp (algebraMap B K)
  let H : V := ⟨π h,V.nonunits_subset hN⟩
  let X (i : Fin 3) : V := ⟨π (h*x i),hV _ (hx i)⟩
  let ρ := IsLocalRing.residue V
  let L := IsLocalRing.ResidueField V
  letI : Algebra B L := (ρ.comp b).toAlgebra
  letI : CharZero B := Algebra.charZero_of_charZero ℂ _
  letI : CharZero L := Algebra.charZero_of_charZero B _
  have hH : ρ H = 0 := (IsLocalRing.residue_eq_zero_iff _).mpr (V.coe_mem_nonunits_iff.mp hN)
  have hv (i) : (X i : Ω) = (H : Ω)*π (x i) := map_mul π h (x i)
  have h0 : h ≠ 0 := hh.ne_zero
  have hX0 : X 0 = 1 := Subtype.ext (by change π ((x 0)⁻¹ * x 0) = 1; rw [inv_mul_cancel₀ (fun hz => h0 (by simp [h,hz])), map_one])
  let η := π (toFF I (coord .eta))
  obtain ⟨w,hw⟩ := IsAlgClosed.exists_pow_nat_eq η (show 0 < 2 by decide)
  have hb' (c : B) : V.subtype (b c) = π c := rfl
  let G := algebraMap ℂ B (Grading.profileG k) /
    (16*positionParam I 0*positionParam I 1*positionParam I 2)
  have rows (z : V) (hz : ρ z = 0) (v : Fin 3 → V) (e : V)
      (hv : ∀ l, (v l : Ω) = (z : Ω)*π (x l)) (he : (e : Ω) = (z : Ω)^2 * η)
      (i : Fin 9) :
      MvPolynomial.aeval ![ρ (v 0),ρ (v 1),ρ (v 2),ρ e,ρ (b G)] (Grading.boundaryForm i) = 0 :=
    Grading.boundary_of_rescaled_rows k I hr π V.subtype Subtype.val_injective ρ b hb' z hz v e hv he i (hcheck i)
  by_cases hwV : (H : Ω)*w ∈ V
  · let W : V := ⟨(H : Ω)*w,hwV⟩
    have he : ((W^2 : V) : Ω) = (H : Ω)^2 * η := by change ((H : Ω)*w)^2 = _; rw [mul_pow,hw]
    have ht' : Transcendental B (ρ (X j)) := by
      let f : K →ₐ[B] L := ⟨ρ.comp g,fun _ => rfl⟩
      change Transcendental B (f S)
      intro alg
      exact hslope ((isAlgebraic_algHom_iff K.val K.val.injective).mpr
        ((isAlgebraic_algHom_iff f f.injective).mp alg))
    refine ⟨L,inferInstance,inferInstance,inferInstance,ρ (X 1),ρ (X 2),ρ (W^2),G,?_,?_⟩
    · intro i
      change MvPolynomial.aeval ![1,ρ (X 1),ρ (X 2),ρ (W^2),ρ (b G)] _ = 0
      simpa only [hX0,map_one] using rows H hH X (W^2) hv he i
    · fin_cases j
      · exact (hj rfl).elim
      · exact Or.inl ht'
      · exact Or.inr ht'
  · have hN' := V.inv_mem_nonunits_iff.mpr (Or.inr hwV)
    let y : V := ⟨((H : Ω)*w)⁻¹, V.nonunits_subset hN'⟩
    have hy : ρ y = 0 := (IsLocalRing.residue_eq_zero_iff _).mpr (V.coe_mem_nonunits_iff.mp hN')
    have hne : (H : Ω)*w ≠ 0 := fun he => hwV (he ▸ V.zero_mem)
    have he : ((1 : V) : Ω) = ((y*H : V) : Ω)^2 * η := by
      change 1 = (((H : Ω)*w)⁻¹ * (H : Ω))^2 * η
      rw [← hw,← mul_pow, mul_assoc, inv_mul_cancel₀ hne,one_pow]
    have hyX (l) : ((y*X l : V) : Ω) = ((y*H : V) : Ω) * π (x l) := by
      change (y : Ω)*(X l : Ω) = (y : Ω)*(H : Ω)*_
      rw [hv,mul_assoc]
    have H0 := rows (y*H) (by rw [map_mul,hy,zero_mul]) (fun l => y*X l) 1 hyX he 0
    simp only [map_mul, hy, zero_mul,map_one] at H0
    rcases Grading.velocity_zero_face_roots hface 0 0 1 (ρ (b G)) H0 with hbad | hbad
    all_goals simp at hbad

end QS
