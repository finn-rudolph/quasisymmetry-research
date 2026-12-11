module

public import QS.Lib.ThreefoldFibreChartField
import QS.Lib.AdjoinTrdeg
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! Algebra on a normalized projective chart. The product hD preserves
this algebra and its principal ideal (h). -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime]

abbrev scaledCoord (I : Ideal ChartRing) [I.IsPrime] (h : Closure I) (j : Coord) :=
  h^coordVelocityWeight j*chartCoord I j

@[expose] def chartAlgebra (I : Ideal ChartRing) [I.IsPrime] (h : Closure I) :=
  Algebra.adjoin (positionField I) (insert h (Set.range (scaledCoord I h)))

theorem chart_h_mem (h : Closure I) : h ∈ chartAlgebra I h :=
  Algebra.subset_adjoin (Set.mem_insert _ _)

theorem chart_scaled_mem (h : Closure I) (j : Coord) : scaledCoord I h j ∈ chartAlgebra I h :=
  Algebra.subset_adjoin (Set.mem_insert_of_mem _ ⟨j,rfl⟩)

theorem chart_velocity_mem (h : Closure I) (j : Fin 3) : h*velocity I j ∈ chartAlgebra I h := by
  fin_cases j
  · change h*chartCoord I .a ∈ _
    simpa only [scaledCoord,coordVelocityWeight,pow_one] using chart_scaled_mem (I := I) h .a
  · change h*chartCoord I .u ∈ _
    simpa only [scaledCoord,coordVelocityWeight,pow_one] using chart_scaled_mem (I := I) h .u
  · change h*chartCoord I .v ∈ _
    simpa only [scaledCoord,coordVelocityWeight,pow_one] using chart_scaled_mem (I := I) h .v

theorem coord_parts (k : Constants ℂ) (h : Closure I) (j : Coord) :
    h^(coordVelocityWeight j+1)*chartValue I (D k (coord j)) ∈ chartAlgebra I h ∧
    h^coordVelocityWeight j*(chartValue I (D k (coord j))-chartValue I (velocityField k j)) ∈ chartAlgebra I h :=
  field_parts_regular k (chartAlgebra I h) h (chart_h_mem h) (chart_velocity_mem h) (chart_scaled_mem h .eta) j

/-- A complex derivation whose position derivatives lie in S carries the
entire position field into S. S contains all inverses of base functions. -/
theorem position_deriv_mem (S : Subalgebra (positionField I) (Closure I)) (d : Derivation ℂ (Closure I) (Closure I))
    (hd : ∀ j, d (algebraMap (positionField I) (Closure I) (positionParam I j)) ∈ S) (z : positionField I) :
    d (algebraMap (positionField I) (Closure I) z) ∈ S := by
  let B := positionField I
  let f := algebraMap B (Closure I)
  have hgen : IntermediateField.adjoin ℂ (Set.range (positionParam I)) = ⊤ := QS.adjoin_generators_top (positionImage I)
  have hy : z ∈ IntermediateField.adjoin ℂ (Set.range (positionParam I)) :=
    hgen ▸ Set.mem_univ _
  induction hy using IntermediateField.adjoin_induction with
  | mem x hx => obtain ⟨j,rfl⟩ := hx; exact hd j
  | algebraMap c => rw [← IsScalarTower.algebraMap_apply,d.map_algebraMap]; exact S.zero_mem
  | add x y _ _ hx hy => rw [map_add,map_add]; exact S.add_mem hx hy
  | mul x y _ _ hx hy =>
    rw [map_mul,Derivation.leibniz,smul_eq_mul,smul_eq_mul]
    exact S.add_mem (S.mul_mem (S.algebraMap_mem x) hy) (S.mul_mem (S.algebraMap_mem y) hx)
  | inv x _ hx =>
    rw [map_inv₀,Derivation.leibniz_inv,smul_eq_mul,← map_inv₀]
    exact S.mul_mem (S.neg_mem (S.pow_mem (S.algebraMap_mem x⁻¹) _)) hx

theorem rescaled_h_field {F : Type*} [Field F] [Algebra ℂ F] (D : Derivation ℂ F F)
    {h v : F} (h1 : h*v = 1) : (h • D) h = h * (-(h^2*D v)) := by
  have hinv : h = v⁻¹ := eq_inv_of_mul_eq_one_left h1
  change h*D h = _
  rw [hinv,Derivation.leibniz_inv,smul_eq_mul]
  ring

theorem rescaled_coord_field {F : Type*} [Field F] [Algebra ℂ F] (D : Derivation ℂ F F)
    (h l y : F) (hm : (h • D) h = h*l) (n : ℕ) :
    (h • D) (h^n*y) = h^(n+1)*D y + n*(h^n*y)*l := by
  let d := h • D
  have H (m : ℕ) : d (h^m) = m*h^m*l := by
    induction m with
    | zero => simp [d.map_one_eq_zero]
    | succ m ih =>
      rw [pow_succ,Derivation.leibniz,smul_eq_mul,smul_eq_mul,show d h = _ from hm,ih,Nat.cast_succ]
      ring
  change d (h^n*y) = _
  rw [Derivation.leibniz,smul_eq_mul,smul_eq_mul,H]
  change h^n*(h*D y)+_ = _
  rw [pow_succ]
  ring

theorem chart_stable (k : Constants ℂ) (D' : Derivation ℂ (Closure I) (Closure I))
    (hD : ∀ j, D' (chartCoord I j) = chartValue I (D k (coord j)))
    (h : Closure I) (j : Fin 3) (hj : h*velocity I j = 1) :
    (∃ l ∈ chartAlgebra I h, (h • D') h = h*l) ∧
    ∀ y ∈ chartAlgebra I h, (h • D') y ∈ chartAlgebra I h := by
  let S := chartAlgebra I h
  let d := h • D'
  have hv (i : Fin 3) : h^2*D' (velocity I i) ∈ S := by
    fin_cases i
    · change h^2*D' (chartCoord I .a) ∈ S
      rw [hD]; exact (coord_parts k h .a).1
    · change h^2*D' (chartCoord I .u) ∈ S
      rw [hD]; exact (coord_parts k h .u).1
    · change h^2*D' (chartCoord I .v) ∈ S
      rw [hD]; exact (coord_parts k h .v).1
  let l := -(h^2*D' (velocity I j))
  have hl : l ∈ S := S.neg_mem (hv j)
  have hh : d h = h*l := rescaled_h_field D' hj
  have hcoords (a : Coord) : d (scaledCoord I h a) ∈ S := by
    rw [scaledCoord,rescaled_coord_field D' h l _ hh,hD]
    exact S.add_mem (coord_parts k h a).1 (S.mul_mem (S.mul_mem (S.natCast_mem _) (chart_scaled_mem h a)) hl)
  have hbase (i : Fin 3) : d (algebraMap (positionField I) (Closure I) (positionParam I i)) ∈ S := by
    fin_cases i
    · change d (chartCoord I .t) ∈ S
      simpa only [scaledCoord,coordVelocityWeight,pow_zero,one_mul] using hcoords .t
    · change d (chartCoord I .c) ∈ S
      simpa only [scaledCoord,coordVelocityWeight,pow_zero,one_mul] using hcoords .c
    · change d (chartCoord I .d) ∈ S
      simpa only [scaledCoord,coordVelocityWeight,pow_zero,one_mul] using hcoords .d
  refine ⟨⟨l,hl,hh⟩,?_⟩
  intro y hy
  induction hy using Algebra.adjoin_induction with
  | mem y hy =>
    rcases hy with eq | ⟨a,rfl⟩
    · rw [eq,hh]; exact S.mul_mem (chart_h_mem h) hl
    · exact hcoords a
  | algebraMap b => exact position_deriv_mem S d hbase b
  | add x y _ _ hx hy => rw [map_add]; exact S.add_mem hx hy
  | mul x y hx hy hx' hy' =>
    rw [Derivation.leibniz,smul_eq_mul,smul_eq_mul]
    exact S.add_mem (S.mul_mem hx hy') (S.mul_mem hy hx')

end
end QS.ThreefoldFibreProof
