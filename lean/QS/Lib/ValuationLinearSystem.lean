module

public import QS.Lib.DiscretePlace
public import Mathlib.LinearAlgebra.Matrix.NonsingularInverse

/-! A matrix over the valuation ring with unit determinant preserves the least
order of the entries of a vector. The vector itself can have arbitrary poles. -/

public section
namespace QS.TStar

open Matrix

variable {F : Type} [Field F] {ν : AddValuation F (WithTop ℤ)}
    {ι : Type*} [Fintype ι] [DecidableEq ι]

theorem valuation_mulVec_gt_iff (A : Matrix ι ι (valRing ν)) (v : ι → F)
    (hdet : ν (A.det : F) = 0) {μ : WithTop ℤ} (hμ : μ ≠ ⊤) :
    (∀ i, μ < ν (((valRing ν).subtype.mapMatrix A *ᵥ v) i)) ↔ ∀ i, μ < ν (v i) := by
  let φ := (valRing ν).subtype.mapMatrix (m := ι)
  have forwards (B : Matrix ι ι (valRing ν)) (w : ι → F) (hw : ∀ i, μ < ν (w i)) :
      ∀ i, μ < ν ((φ B *ᵥ w) i) := by
    intro i
    apply ν.map_lt_sum hμ
    intro j _
    rw [ν.map_mul]
    exact (hw j).trans_le (le_add_of_nonneg_left ((mem_valRing _ _).mp (B i j).2))
  refine ⟨fun h => ?_, forwards A v⟩
  obtain ⟨u,hu⟩ := A.isUnit_iff_isUnit_det.mpr
    ((IsLocalRing.residue_ne_zero_iff_isUnit _).mp ((resMap_ne_zero_iff _).mpr hdet))
  have he := forwards (↑u⁻¹) _ h
  change ∀ i, μ < ν (((φ (↑u⁻¹)) *ᵥ ((φ A) *ᵥ v)) i) at he
  simpa only [mulVec_mulVec,← map_mul,←hu,Units.inv_mul,map_one,one_mulVec] using he

end QS.TStar
