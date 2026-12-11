module

public import QS.Proofs.NineRowsGenericFibreResidualPoint
public import QS.Proofs.NineRowsGenericFibrePairExclusion
public import QS.Proofs.NineRowsGenericFibreCentres
import Mathlib.Tactic.FinCases

/-! M165 C5. The field point and the branch jet form two separate generic
summands. The seven-dimensional special chart cannot contain both. -/

public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.BranchRank TStar TStar.Grading
noncomputable section

variable {E : Type} [Field E]

def slopeIndex (b : SlopeCentre) : Fin 3 := match b with | .u => 0 | .v => 1

theorem slope_index_eq (b : SlopeCentre) : (centreOf (slopeIndex b)).index = slopeCoordinate b := by
  cases b <;> rfl

theorem exclude_slope_of_checks (k : Constants ℂ) (hd : k.dl=1) (d : Direction)
    (m : RadialModel E k d) (b : SlopeCentre) (hc : ∀ i, branchSourceCheck b i=true) (hb : m.y (slopeCoordinate b)=1) : False := by
  letI := m.localBase
  let V := m.V
  let σ := m.base.comp MvPowerSeries.C
  let ι : V →+* E := V.subtype
  letI : Algebra ℚ V := (σ.comp (algebraMap ℚ ℂ)).toAlgebra
  letI : CharZero E := charZero_of_injective_ringHom (ι.comp σ).injective
  let p := m.base ∘ movingPosition d
  let z := m.base (MvPowerSeries.X 0)
  let q := ι ∘ p
  have hp0 : p 0=1 := map_one m.base
  have hq0 : q 0=1 := by change ι (p 0)=1; rw [hp0,map_one]
  have hzV : z≠0 := by
    intro H
    have he := m.base_injective (H.trans (map_zero m.base).symm)
    exact radial_parameter_ne 0 (by change algebraMap RadialBase RadialK _ = 0; rw [he,map_zero])
  have hz : ι z≠0 := (map_ne_zero_iff ι Subtype.val_injective).mpr hzV
  have hq (j : Fin 3) : q j≠0 := (map_ne_zero_iff ι Subtype.val_injective).mpr (m.position_units j).ne_zero
  obtain ⟨s,hs⟩ := ((m.position_units 1).mul (m.position_units 2)).exists_left_inv
  change s*(p 1*p 2)=1 at hs
  have hsE : ι s*(q 1*q 2)=1 := by change ι s*(ι (p 1)*ι (p 2))=1; rw [← map_mul,← map_mul,hs,map_one]
  let P := branchParams (ι.comp σ) k q (ι z)
  let T := BranchResidual b P
  letI : Module.Finite E T := finiteBranchResidual b P
  let t := residualPoint b P (ι z)
  have ht0 : P 0≠0 := div_ne_zero (hq 0) hz
  have ht1 : P 1≠0 := div_ne_zero (hq 1) hz
  have ht2 : P 2≠0 := div_ne_zero (hq 2) hz
  have hR : ∀ j, equation σ k p s z (velocities m.y) j=0 :=
    equations_of_regular_h σ k p hp0 s z hs (velocities m.y) m.h_nonzero m.rows
  have hr := residual_equations (ι.comp σ) k hd q (ι z) (ι s) hz hq hq0 hsE b hc
  have hpos : ∀ j, Ideal.Quotient.mk (IsLocalRing.maximalIdeal V) (p j) =
      (dirNat d j : V ⧸ IsLocalRing.maximalIdeal V) := fun j => moving_residue V m.base d j
  have hv : velocities m.y (centreOf (slopeIndex b)).index=1 := by
    rw [slope_index_eq]; cases b <;> exact hb
  have ht : t (centreOf (slopeIndex b)).index=1 := by rw [slope_index_eq]; exact residual_centre b P _
  exact pair_excludes_comp (R := V) (E := E) (T := T) σ k d (slopeIndex b) p s z hs (radial_residue_X V m.base 0) hpos
    (velocities m.y) t hv ht ((map_ne_zero_iff ι Subtype.val_injective).mpr m.h_nonzero)
    (residual_nil b P _).1 (residual_nil b P _).2 (residual_generates b P _ ht0 ht1 ht2 hz)
    (branch_residual_lower b P ht0 ht1 ht2) hR hr

end
end QS.NineRowsGenericFibreProof
