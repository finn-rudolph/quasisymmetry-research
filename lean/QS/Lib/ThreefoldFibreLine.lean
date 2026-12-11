module

public import QS.Lib.ThreefoldFibreNormal
public import Mathlib.FieldTheory.AlgebraicClosure
import QS.Lib.VelocityBoundaryRoots
import QS.Proofs.VelocityBoundary
import Mathlib.RingTheory.LocalRing.ResidueField.Basic
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! On an affine velocity line over the relative algebraic closure, specialize
the free parameter at infinity. The residue is injective on the entire field
of coefficients, so the face equations determine the two slopes themselves. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading InfinityPlace
noncomputable section

abbrev FibreConstants (I : Ideal ChartRing) [I.IsPrime] := algebraicClosure (positionField I) (FunctionField I)

variable {I : Ideal ChartRing} [I.IsPrime]

-- The calculation transports the five face coordinates through two residue-field maps.
set_option maxHeartbeats 700000 in
theorem line_directions (k : Constants ℂ) (hr : nineRowIdeal k ≤ I)
    (ha : Transcendental (FibreConstants I) (planeVelocity I 0)) (U V u₀ v₀ : FibreConstants I)
    (hu : planeVelocity I 1 = (U : FunctionField I)*planeVelocity I 0 + u₀)
    (hv : planeVelocity I 2 = (V : FunctionField I)*planeVelocity I 0 + v₀) :
    (U = 0 ∧ V = algebraMap (positionField I) (FibreConstants I) (slope k I)) ∨
    (U = algebraMap (positionField I) (FibreConstants I) (slope k I) ∧ V = 0) := by
  let B := positionField I
  let L := FibreConstants I
  let π := incl I
  let a := planeVelocity I 0
  obtain ⟨W,hW,hN⟩ := exists_pole π a ha
  let b := (π.comp L.val.toRingHom).codRestrict W.toSubring hW
  let P : InfinityPlace I := ⟨W,fun z => hW (algebraMap B L z),0,hN⟩
  let ρ := P.residue
  let K := IsLocalRing.ResidueField W
  let f : L →+* K := ρ.comp b
  letI : Algebra L K := f.toAlgebra
  letI : CharZero L := Algebra.charZero_of_charZero ℂ L
  letI : CharZero K := Algebra.charZero_of_charZero L K
  have hn : π a ≠ 0 := (map_ne_zero π).mpr ha.ne_zero
  have hN' := W.inv_mem_nonunits_iff.mpr (Or.inr hN)
  let h : W := ⟨(π a)⁻¹,W.nonunits_subset hN'⟩
  have hh : ρ h = 0 := (IsLocalRing.residue_eq_zero_iff _).mpr (W.coe_mem_nonunits_iff.mp hN')
  let x : Fin 3 → W := ![1,b U + h*b u₀,b V + h*b v₀]
  have hx (i) : (x i : Closure I) = (h : Closure I)*velocity I i := by
    fin_cases i
    · exact (inv_mul_cancel₀ hn).symm
    · change π U + (π a)⁻¹ * π u₀ = (π a)⁻¹ * π (planeVelocity I 1)
      rw [hu,map_add,map_mul]
      change _ = (π a)⁻¹*(π U*π a+π u₀)
      rw [mul_add,mul_left_comm,inv_mul_cancel₀ hn,mul_one]
    · change π V + (π a)⁻¹ * π v₀ = (π a)⁻¹ * π (planeVelocity I 2)
      rw [hv,map_add,map_mul]
      change _ = (π a)⁻¹*(π V*π a+π v₀)
      rw [mul_add,mul_left_comm,inv_mul_cancel₀ hn,mul_one]
  obtain ⟨e,_,H⟩ := P.boundary_rows VelocityBoundary.proof k hr h hh x hx
  let G := algebraMap B L (faceG k I)
  have hrows (i : Fin 9) : MvPolynomial.aeval ![1,f U,f V,ρ e,f G] (boundaryForm i) = 0 := by
    let w := ![ρ (x 0),ρ (x 1),ρ (x 2),ρ e,f G]
    have hrow : MvPolynomial.eval₂ (algebraMap ℚ K) w (boundaryForm i) = 0 :=
      (congrArg (fun m : ℚ →+* K => MvPolynomial.eval₂ m w (boundaryForm i))
        (Subsingleton.elim _ ((P.residue.comp P.baseMap).comp (algebraMap ℚ B)))).trans (H i)
    have hw : w = ![1,f U,f V,ρ e,f G] := by
      funext j
      fin_cases j <;> simp [w,x,Matrix.cons_val,hh,f]
    rw [hw] at hrow
    exact hrow
  have hs : f (algebraMap B L (slope k I)) = 4*f G/3 := by
    simp only [slope,map_div₀,map_mul,map_ofNat,G]
  rcases velocity_face_roots VelocityBoundary.proof _ _ _ _ hrows with ⟨h1,h2⟩ | ⟨h1,h2⟩
  · exact Or.inl ⟨f.injective (h1.trans (map_zero f).symm), f.injective (h2.trans hs.symm)⟩
  · exact Or.inr ⟨f.injective (h1.trans hs.symm), f.injective (h2.trans (map_zero f).symm)⟩

end
end QS.ThreefoldFibreProof
