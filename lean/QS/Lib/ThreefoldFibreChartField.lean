module

public import QS.Lib.ThreefoldFibreScaling
public import QS.Lib.ThreefoldFibreFlow
import QS.Lib.VelocityFieldComputation
import QS.Lib.CertChart
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! The weighted chart for hD. Scaled derivatives of the seven coordinates
are in its coordinate algebra, with the frozen velocity field as their
residues. This uses the degree bound on the full field, including Dη. -/

public section
namespace QS.ThreefoldFibreProof
open TStar TStar.Grading MvPolynomial
noncomputable section
variable {I : Ideal ChartRing} [I.IsPrime]

abbrev chartValue (I : Ideal ChartRing) [I.IsPrime] := (incl I).comp (toFF I)
abbrev chartCoord (I : Ideal ChartRing) [I.IsPrime] (j : Coord) := chartValue I (coord j)
abbrev coordWeight : Coord ⊕ Fin 3 → ℕ := Sum.elim coordVelocityWeight (fun _ => 0)
abbrev plainLetter (I : Ideal ChartRing) [I.IsPrime] (j : Coord ⊕ Fin 3) :=
  chartValue I (proj (MvPolynomial.X j))

private theorem field_eval (p : TStar.Poly) :
    eval₂ (algebraMap ℂ (Closure I)) (plainLetter I) p = chartValue I (proj p) := by
  let f := (chartValue I).comp proj.toRingHom
  have H : MvPolynomial.eval₂Hom (algebraMap ℂ (Closure I)) (plainLetter I) = f := by
    apply MvPolynomial.ringHom_ext
    · intro c
      simp only [MvPolynomial.eval₂Hom_C]
      change algebraMap ℂ (Closure I) c = incl I (toFF I (proj (C c)))
      rw [show proj (C c) = algebraMap ℂ ChartRing c from proj.commutes c,toFF_complex]
      exact IsScalarTower.algebraMap_apply ℂ (FunctionField I) (Closure I) c
    · intro i
      exact MvPolynomial.eval₂Hom_X' _ _ _
  exact congrArg (fun g : TStar.Poly →+* Closure I => g p) H

private theorem coord_scale_mem (S : Subalgebra (positionField I) (Closure I)) (h : Closure I)
    (hx : ∀ j, h*velocity I j ∈ S) (he : h^2*chartCoord I .eta ∈ S) :
    ∀ j, h^coordWeight j * plainLetter I j ∈ S := by
  rintro (j | j)
  · cases j with
    | t =>
      rw [show coordWeight (.inl .t) = 0 from rfl,pow_zero,one_mul]
      exact S.algebraMap_mem (positionParam I 0)
    | c =>
      rw [show coordWeight (.inl .c) = 0 from rfl,pow_zero,one_mul]
      exact S.algebraMap_mem (positionParam I 1)
    | d =>
      rw [show coordWeight (.inl .d) = 0 from rfl,pow_zero,one_mul]
      exact S.algebraMap_mem (positionParam I 2)
    | a =>
      rw [show coordWeight (.inl .a) = 1 from rfl,pow_one]
      exact hx 0
    | u =>
      rw [show coordWeight (.inl .u) = 1 from rfl,pow_one]
      exact hx 1
    | v =>
      rw [show coordWeight (.inl .v) = 1 from rfl,pow_one]
      exact hx 2
    | eta => exact he
  · change h^0*incl I (toFF I (proj (xi j))) ∈ S
    rw [pow_zero,one_mul,toFF_xi,map_inv₀]
    have H := S.algebraMap_mem ((positionParam I j)⁻¹)
    rw [map_inv₀] at H
    exact H

/-- The lower part of the frozen field component, scaled only by the
weight of the coordinate, is a regular chart function. -/
theorem field_parts_regular (k : Constants ℂ) (S : Subalgebra (positionField I) (Closure I))
    (h : Closure I) (hh : h ∈ S) (hx : ∀ j, h*velocity I j ∈ S)
    (he : h^2*chartCoord I .eta ∈ S) (j : Coord) :
    h^(coordVelocityWeight j+1)*chartValue I (D k (coord j)) ∈ S ∧
    h^coordVelocityWeight j*(chartValue I (D k (coord j))-chartValue I (velocityField k j)) ∈ S := by
  let w := coordWeight
  let p := field k j
  let n := coordVelocityWeight j
  have hf (a : ℂ) : algebraMap ℂ (Closure I) a ∈ S := by
    rw [IsScalarTower.algebraMap_apply ℂ (positionField I) (Closure I)]
    apply S.algebraMap_mem
  have H (q : TStar.Poly) (m : ℕ) (hm : weightedTotalDegree w q ≤ m) :
      h^m * chartValue I (proj q) ∈ S := by
    rw [← field_eval]
    exact scaled_eval_mem S _ hf h hh w _ (coord_scale_mem S h hx he) q m hm
  have hd : weightedTotalDegree w p ≤ n+1 := velocityField_degree_le k j
  rw [show D k (coord j) = proj p from chartDerivation_coord _ j]
  refine ⟨H p _ hd,?_⟩
  have H' := H (p-weightedHomogeneousComponent w (n+1) p) n (lower_component_bound p w n hd)
  simp only [map_sub] at H'
  exact H'

end
end QS.ThreefoldFibreProof
