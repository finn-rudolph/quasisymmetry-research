module

public import QS.Proofs.NineRowsGenericFibreChart
import QS.Lib.HomogeneousVelocityFamily
import Mathlib.Tactic.FieldSimp

/-! Dehomogenizing a hypothetical prime off h gives an affine chart point
over the same generic position field. -/

public section
namespace QS.NineRowsGenericFibreProof

open TStar TStar.Grading MvPolynomial

noncomputable section

abbrev positionX (j : Fin 3) : PositionK :=
  algebraMap (MvPolynomial (Fin 3) ℂ) PositionK (X j)

private theorem positionX_ne (j : Fin 3) : positionX j ≠ 0 :=
  fun h => MvPolynomial.X_ne_zero j ((IsFractionRing.injective _ PositionK) (h.trans (map_zero _).symm))

@[expose] def affineCoord {F : Type*} [Field F] (κ : PositionK →+* F) (a u v e : F) : Coord → F
  | .t => κ (positionX 0)
  | .c => κ (positionX 1)
  | .d => κ (positionX 2)
  | .a => a
  | .u => u
  | .v => v
  | .eta => e

def affineChart {F : Type*} [Field F] (κ : PositionK →+* F) (a u v e : F) : ChartRing →+* F :=
  let c := κ.comp (algebraMap ℂ PositionK)
  let x := Sum.elim (affineCoord κ a u v e) (fun j => (κ (positionX j))⁻¹)
  Ideal.Quotient.lift relations (eval₂Hom c x) (by
    change relations ≤ RingHom.ker (eval₂Hom c x)
    apply Ideal.span_le.mpr
    rintro _ ⟨j,rfl⟩
    change eval₂Hom c x (relation j) = 0
    rw [relation,map_sub,map_mul,map_one]
    simp only [TStar.x,xi,eval₂Hom_X',x,Sum.elim_inl,Sum.elim_inr]
    change affineCoord κ a u v e (position j) * (κ (positionX j))⁻¹ - 1 = 0
    have he : affineCoord κ a u v e (position j) = κ (positionX j) := by fin_cases j <;> rfl
    rw [he,mul_inv_cancel₀ ((map_ne_zero κ).mpr (positionX_ne j)),sub_self])

theorem affineChart_coord {F : Type*} [Field F] (κ : PositionK →+* F) (a u v e : F) (j : Coord) :
    affineChart κ a u v e (coord j) = affineCoord κ a u v e j :=
  eval₂_X _ _ _

theorem affineChart_inv {F : Type*} [Field F] (κ : PositionK →+* F) (a u v e : F) (j : Fin 3) :
    affineChart κ a u v e (proj (xi j)) = (κ (positionX j))⁻¹ :=
  eval₂_X _ _ _

theorem affineChart_scalar {F : Type*} [Field F] (κ : PositionK →+* F) (a u v e : F) (b : ℂ) :
    affineChart κ a u v e (algebraMap ℂ ChartRing b) = κ (algebraMap ℂ PositionK b) :=
  eval₂_C _ _ _

theorem covered_dehomogenize {F : Type*} [Field F] (ψ : Covered →+* F) (k : Constants ℂ)
    (hh : ψ (X 4) ≠ 0) (i : Fin 9) :
    let H := ψ (X 4)
    let κ := ψ.comp C
    let φ := affineChart κ (ψ (X 0)/H) (ψ (X 1)/H) (ψ (X 2)/H) (2*(ψ (X 3)/H)^2)
    ψ (coveredRow k i) = H^nominalVelocity (nineIndex i) * φ (chargedRow k i) := by
  let H := ψ (X 4)
  let κ := ψ.comp C
  let a := ψ (X 0)/H
  let u := ψ (X 1)/H
  let v := ψ (X 2)/H
  let e := 2*(ψ (X 3)/H)^2
  let φ := affineChart κ a u v e
  let V := chartLetters (C.comp (algebraMap ℂ PositionK)) k (fun j => C (positionX j))
    (fun j => C (positionX j)⁻¹) (X 0) (X 1) (X 2) (2*X 3^2) (A := Covered)
  have ha : H*a = ψ (X 0) := by dsimp [a,u,v,H]; field_simp
  have hu : H*u = ψ (X 1) := by dsimp [a,u,v,H]; field_simp
  have hv : H*v = ψ (X 2) := by dsimp [a,u,v,H]; field_simp
  have he : H^2*e = 2*(ψ (X 3))^2 := by dsimp [e,H]; field_simp
  have hφ (j : Coord) : φ (coord j) = affineCoord κ a u v e j := affineChart_coord .. 
  have hi (j : Fin 3) : φ (proj (xi j)) = (κ (positionX j))⁻¹ := affineChart_inv ..
  have hs (b : ℂ) : φ (algebraMap ℂ ChartRing b) = κ (algebraMap ℂ PositionK b) := affineChart_scalar ..
  have hκ (q : PositionK) : ψ (C q) = κ q := rfl
  have hp (j : Fin 3) : ψ (C (positionX j)) = H^(0:ℕ)*φ (coord (position j)) := by
    rw [pow_zero,one_mul,hφ,hκ]
    fin_cases j <;> rfl
  have hn (j : Fin 3) : ψ (C (positionX j)⁻¹) = H^(0:ℕ)*φ (proj (xi j)) := by
    rw [pow_zero,one_mul,hi,hκ,map_inv₀]
  have hc (b : ℂ) : ψ (C (algebraMap ℂ PositionK b)) = H^(0:ℕ)*φ (algebraMap ℂ ChartRing b) := by
    rw [pow_zero,one_mul,hs,hκ]
  have ht : (fun j => ψ (V j)) = fun j => H^velocityWeight j * (φ (Cert.chartSymbols k j)) := by
    funext j; fin_cases j
    · exact hp 0
    · exact hp 1
    · exact hp 2
    · change ψ (X 0) = H^1*φ (coord .a)
      rw [pow_one,hφ]; exact ha.symm
    · change ψ (X 1) = H^1*φ (coord .u)
      rw [pow_one,hφ]; exact hu.symm
    · change ψ (X 2) = H^1*φ (coord .v)
      rw [pow_one,hφ]; exact hv.symm
    · change ψ (2*X 3^2) = H^2*φ (coord .eta)
      rw [map_mul,map_ofNat,map_pow,hφ]; exact he.symm
    · exact hn 0
    · exact hn 1
    · exact hn 2
    all_goals exact hc _
  change ψ (homogenizedAt _ _ V 1 (X 4)) = H^_ * φ (chargedRow k i)
  rw [map_homogenizedAt,map_one,ht,homogenizedAt_scale,← chartSpecialization_nineRow]
  rw [show φ (chartSpecialization k (universalRow (nineIndex i))) =
      eval₂ (φ.comp (algebraMap ℚ ChartRing)) (φ ∘ Cert.chartSymbols k) _ from hom_eval₂ ..]
  congr 2
  exact Subsingleton.elim _ _

/-- Field-valued emptiness in the four affine velocities implies the radical
claim in the five covered homogeneous coordinates. -/
theorem radical_of_affine_empty (k : Constants ℂ)
    (empty : ∀ (F : Type) [Field F] (κ : PositionK →+* F) (a u v e : F),
      (∀ i, affineChart κ a u v e (chargedRow k i) = 0) → False) :
    (X 4 : Covered) ∈ (Ideal.span (Set.range (coveredRow k))).radical := by
  classical
  rw [Ideal.radical_eq_sInf,Ideal.mem_sInf]
  rintro P ⟨hle,hprime⟩
  let _ : P.IsPrime := hprime
  let F := FractionRing (Covered ⧸ P)
  let ψ := algebraMap Covered F
  have hz (p : Covered) : ψ p = 0 ↔ p ∈ P := by
    rw [← Ideal.Quotient.eq_zero_iff_mem]
    exact map_eq_zero_iff _ (IsFractionRing.injective (Covered ⧸ P) F)
  by_contra hp
  have hh := mt (hz (X 4)).mp hp
  apply empty F (ψ.comp C) (ψ (X 0)/ψ (X 4)) (ψ (X 1)/ψ (X 4)) (ψ (X 2)/ψ (X 4))
    (2*(ψ (X 3)/ψ (X 4))^2)
  intro i
  have h := (hz _).2 (hle (Ideal.subset_span ⟨i,rfl⟩))
  rw [covered_dehomogenize ψ k hh i] at h
  exact (mul_eq_zero.mp h).resolve_left (pow_ne_zero _ hh)

end
end QS.NineRowsGenericFibreProof
