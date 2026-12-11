module

public import QS.Lib.RescaledVelocityRows
public import QS.Lib.VelocityBoundaryRoots
public import Mathlib.FieldTheory.IsAlgClosed.AlgebraicClosure
public import Mathlib.RingTheory.Valuation.ValuationSubring
import Mathlib.RingTheory.AlgebraicIndependent.TranscendenceBasis
import Mathlib.FieldTheory.AlgebraicClosure
import Mathlib.RingTheory.AlgebraicIndependent.Transcendental
import QS.Lib.ChartVelocityField
import QS.Lib.ValuationAtPolynomialOrigin
import QS.Proofs.VelocityBoundary
import Mathlib.RingTheory.LocalRing.ResidueField.Basic
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic.FinCases

/-! M148 §§1–2. Use a valuation ring over the position field and maximize the
valuation of the three velocities. The square root of eta is used only to
exclude the vertex of the weighted projective space. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading IntermediateField

noncomputable section

variable (I : Ideal ChartRing) [I.IsPrime]

abbrev Closure := AlgebraicClosure (FunctionField I)
abbrev incl := algebraMap (FunctionField I) (Closure I)
abbrev velocity (j : Fin 3) := incl I (planeVelocity I j)

/-- Valuation rings over the positions in which some affine velocity has a pole. -/
structure InfinityPlace where
  ring : ValuationSubring (Closure I)
  base : ∀ b : positionField I, incl I b ∈ ring
  pole : ∃ j, velocity I j ∉ ring

/-- A transcendental function has a pole over its coefficient field, also
after embedding the ambient function field into an extension. -/
theorem exists_pole {B E F : Type*} [Field B] [Field E] [Field F] [Algebra B E]
    (π : E →+* F) (y : E) (hy : Transcendental B y) :
    ∃ V : ValuationSubring F, (∀ b : B, π (algebraMap B E b) ∈ V) ∧ π y ∉ V := by
  have h : Transcendental B y⁻¹ := fun h => hy (inv_inv y ▸ h.inv)
  obtain ⟨V, hV, hN⟩ := exists_valuation_at_polynomial_origin y⁻¹ h π
  refine ⟨V, fun b => hV _ ((Algebra.adjoin B {y⁻¹}).algebraMap_mem b), ?_⟩
  rw [map_inv₀, V.inv_mem_nonunits_iff] at hN
  exact hN.resolve_left ((map_ne_zero π).mpr hy.ne_zero)

theorem relative_trdeg_one (hb : Algebra.trdeg ℂ (positionField I) = 2)
    (h3 : trdegMod I = 3) : Algebra.trdeg (positionField I) (FunctionField I) = 1 := by
  have h := trdeg_add_eq ℂ (positionField I) (A := FunctionField I)
  change Algebra.trdeg ℂ (FunctionField I) = 3 at h3
  rw [hb, h3] at h
  apply le_antisymm
  · by_contra! hlt
    have h2 : (2 : Cardinal) ≤ Algebra.trdeg (positionField I) (FunctionField I) :=
      by simpa only [Nat.cast_one, one_add_one_eq_two] using (Cardinal.natCast_add_one_le_iff (n := 1)).mpr hlt
    exact (by norm_num : ¬ ((2 : Cardinal) + 2 ≤ 3)) (h ▸ add_le_add_right h2 2)
  · by_contra! hlt
    rw [Cardinal.lt_one_iff.mp hlt, add_zero] at h
    norm_num at h

/-- Row zero is enough for the existence of a velocity pole. -/
theorem infinityPlace_nonempty (k : Constants ℂ) (hrow : row k 0 ∈ I)
    (hr : Algebra.trdeg (positionField I) (FunctionField I) ≠ 0) : Nonempty (InfinityPlace I) := by
  classical
  let B := positionField I
  let E := FunctionField I
  have ht : ∃ j, Transcendental B (planeVelocity I j) := by
    by_contra! h
    let M := algebraicClosure B E
    let N := M.restrictScalars ℂ
    have hv (j) : planeVelocity I j ∈ N := mem_algebraicClosure_iff.mpr (not_not.mp (h j))
    have hp (j) : positionImage I j ∈ N := M.algebraMap_mem (positionParam I j)
    have hc (j : Coord) (hj : j ≠ .eta) : toFF I (coord j) ∈ N := by
      cases j with
      | t => exact hp 0
      | c => exact hp 1
      | d => exact hp 2
      | a => exact hv 0
      | u => exact hv 1
      | v => exact hv 2
      | eta => exact (hj rfl).elim
    have he := isAlgebraic_eta_of_row_zero k I N hc hrow
    let L := algebraicClosure N E
    have htop : L.restrictScalars ℂ = ⊤ := by
      apply field_eq_top_of_coords_mem
      intro j
      by_cases hj : j = .eta
      · exact hj ▸ mem_algebraicClosure_iff.mpr he
      · exact L.algebraMap_mem (⟨_,hc j hj⟩ : N)
    let : Algebra.IsAlgebraic M E := (algebraicClosure.eq_top_iff N E).mp
      ((IntermediateField.restrictScalars_eq_top_iff (K := ℂ)).mp htop)
    exact hr (trdeg_eq_zero_iff.mpr (Algebra.IsAlgebraic.trans B M E))
  obtain ⟨j,hj⟩ := ht
  obtain ⟨V,hV,hp⟩ := exists_pole (incl I) _ hj
  exact ⟨⟨V,hV,j,hp⟩⟩

namespace InfinityPlace
variable {I} (P : InfinityPlace I)

abbrev residue := IsLocalRing.residue P.ring
abbrev baseMap : positionField I →+* P.ring :=
  ((incl I).comp (positionField I).val.toRingHom).codRestrict _ P.base

/-- Choose a largest pole. The reciprocal is in the maximal ideal and all
three scaled velocities are integral with at least one equal to one. -/
theorem exists_chart : ∃ (h : P.ring) (x : Fin 3 → P.ring),
    P.residue h = 0 ∧ (∀ j, (x j : Closure I) = (h : Closure I) * velocity I j) ∧
    ∃ j, x j = 1 := by
  classical
  let V := P.ring
  obtain ⟨j,_,hj⟩ := Finset.exists_max_image Finset.univ (fun i => V.valuation (velocity I i))
    (Finset.univ_nonempty : (Finset.univ : Finset (Fin 3)).Nonempty)
  obtain ⟨l,hl⟩ := P.pole
  have hgt : 1 < V.valuation (velocity I j) := lt_of_lt_of_le
    (lt_of_not_ge (fun h => hl (V.mem_of_valuation_le_one _ h))) (hj l (Finset.mem_univ _))
  have hn : velocity I j ≠ 0 := by
    intro e
    simp [e] at hgt
  have hi := V.inv_mem_nonunits_iff.mpr (Or.inr (fun h => hgt.not_ge ((V.valuation_le_one_iff _).mpr h)))
  let H : V := ⟨(velocity I j)⁻¹,V.nonunits_subset hi⟩
  have hh : P.residue H = 0 := (IsLocalRing.residue_eq_zero_iff _).mpr (V.coe_mem_nonunits_iff.mp hi)
  have hm (i) : (H : Closure I) * velocity I i ∈ V := by
    obtain ⟨c,hc⟩ := (V.valuation_le_iff _ _).mp (hj i (Finset.mem_univ _))
    change (velocity I j)⁻¹ * velocity I i ∈ V
    rw [← hc, mul_left_comm, inv_mul_cancel₀ hn, mul_one]
    exact c.property
  refine ⟨H,fun i => ⟨_,hm i⟩,hh,fun _ => rfl,j,Subtype.ext ?_⟩
  exact inv_mul_cancel₀ hn

/-- The scaled eta is integral in every affine velocity chart, and its
residue satisfies all nine normalized face equations. -/
theorem boundary_rows (hb : VelocityBoundary) (k : Constants ℂ) (hr : nineRowIdeal k ≤ I)
    (h : P.ring) (hh : P.residue h = 0) (x : Fin 3 → P.ring)
    (hx : ∀ j, (x j : Closure I) = (h : Closure I) * velocity I j) :
    let G := algebraMap ℂ (positionField I) (profileG k) /
      (16 * positionParam I 0 * positionParam I 1 * positionParam I 2)
    ∃ e : P.ring, (e : Closure I) = (h : Closure I)^2 * incl I (toFF I (coord .eta)) ∧
      ∀ i : Fin 9, MvPolynomial.eval₂ ((P.residue.comp P.baseMap).comp
        (algebraMap ℚ (positionField I))) ![P.residue (x 0),P.residue (x 1),P.residue (x 2),
          P.residue e,P.residue (P.baseMap G)] (boundaryForm i) = 0 := by
  let V := P.ring
  let B := positionField I
  let L := IsLocalRing.ResidueField V
  let ρ := P.residue
  let b := P.baseMap
  let η := incl I (toFF I (coord .eta))
  letI : Algebra B L := (ρ.comp b).toAlgebra
  letI : CharZero B := Algebra.charZero_of_charZero ℂ _
  letI : CharZero L := Algebra.charZero_of_charZero B _
  let G : B := algebraMap ℂ B (profileG k) /
    (16 * positionParam I 0 * positionParam I 1 * positionParam I 2)
  have rows (z : V) (hz : ρ z = 0) (v : Fin 3 → V) (e : V)
      (hv : ∀ j, (v j : Closure I) = (z : Closure I) * velocity I j)
      (he : (e : Closure I) = (z : Closure I)^2 * η) (i : Fin 9) :
      MvPolynomial.aeval ![ρ (v 0),ρ (v 1),ρ (v 2),ρ e,ρ (b G)] (boundaryForm i) = 0 :=
    boundary_of_rescaled_rows k I hr (incl I) V.subtype Subtype.val_injective ρ b (fun _ => rfl)
      z hz v e hv he i (torusCompare_matches i)
  obtain ⟨w,hw⟩ := IsAlgClosed.exists_pow_nat_eq η (show 0 < 2 by decide)
  by_cases hW : (h : Closure I) * w ∈ V
  · let W : V := ⟨_,hW⟩
    have he : ((W^2 : V) : Closure I) = (h : Closure I)^2 * η := by
      change ((h : Closure I)*w)^2 = _
      rw [mul_pow,hw]
    refine ⟨W^2,he,fun i => ?_⟩
    let w := ![ρ (x 0),ρ (x 1),ρ (x 2),ρ (W^2),ρ (b G)]
    change MvPolynomial.eval₂ _ w _ = 0
    exact (congrArg (fun f : ℚ →+* L => MvPolynomial.eval₂ f w (boundaryForm i))
      (Subsingleton.elim _ (algebraMap ℚ L))).trans (rows h hh x (W^2) hx he i)
  · have hn := V.inv_mem_nonunits_iff.mpr (Or.inr hW)
    let y : V := ⟨_,V.nonunits_subset hn⟩
    have hy : ρ y = 0 := (IsLocalRing.residue_eq_zero_iff _).mpr (V.coe_mem_nonunits_iff.mp hn)
    have hne : (h : Closure I)*w ≠ 0 := fun e => hW (e ▸ V.zero_mem)
    have he : ((1 : V) : Closure I) = ((y*h : V) : Closure I)^2 * η := by
      change 1 = (((h : Closure I)*w)⁻¹ * (h : Closure I))^2 * η
      rw [← hw,← mul_pow,mul_assoc,inv_mul_cancel₀ hne,one_pow]
    have hv (j) : ((y*x j : V) : Closure I) = ((y*h : V) : Closure I)*velocity I j := by
      change (y : Closure I)*(x j : Closure I) = (y : Closure I)*(h : Closure I)*_
      rw [hx,mul_assoc]
    have H := rows (y*h) (by rw [map_mul,hy,zero_mul]) (fun j => y*x j) 1 hv he 0
    simp only [map_mul,hy,zero_mul,map_one] at H
    rcases velocity_zero_face_roots hb 0 0 1 (ρ (b G)) H with hbad | hbad <;> simp at hbad

end InfinityPlace
end
end QS.ThreefoldFibreProof
