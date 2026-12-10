module

public import QS.Statements.OneSlopeSurface
import QS.Proofs.AlgebraicCentreReduction
import QS.Proofs.SurfaceParameters
import QS.Proofs.PlaceInduced

namespace QS

open TStar
open scoped IntermediateField

/-- The stationary-slope resultant in the nonconstant-curvature chart. The two rows used
for this elimination are the differentiated third-level equation and the zeroth fourth-level row. -/
theorem stationarySlope_speed_relation (k : Constants ℂ) (hdl : k.dl ≠ 0)
    (I : Ideal ChartRing) [I.IsPrime] (hJ : J k ≤ I) (hD : IsDStable k I)
    (ht : ¬ ConstMod I (coord .t))
    (h : ConstMod I (coord .a) ∨ ConstMod I (coord .a + algebraMap ℂ ChartRing k.dl * coord .t)) :
    ∃ P : MvPolynomial (Fin 2) ℂ, P ≠ 0 ∧ MvPolynomial.aeval ![coord .t, D k (coord .t)] P ∈ I := sorry

public theorem OneSlopeSurface.proof : OneSlopeSurface := by
  intro k hdl I hI hJ hD h
  let F := FunctionField I
  let B := ℂ⟮toFF I (coord .t)⟯
  have constval (f : ChartRing) (hf : ConstMod I f) : ∃ b : ℂ, toFF I f = algebraMap ℂ F b := by
    obtain ⟨b, hb⟩ := hf
    have hv := (toExt_eq_zero_iff I F _).mpr hb
    rw [map_sub, toExt_const, sub_eq_zero] at hv
    exact ⟨b, hv⟩
  have hmem (f : ChartRing) (hf : ConstMod I f) : toFF I f ∈ B := by
    obtain ⟨b, hb⟩ := constval f hf
    exact hb.symm ▸ B.algebraMap_mem b
  have ha : toFF I (coord .a) ∈ B := by
    rcases h with h | h
    · exact hmem _ h
    have hb := hmem _ h
    rw [map_add, map_mul] at hb
    have hl : toFF I (algebraMap ℂ ChartRing k.dl) ∈ B := B.algebraMap_mem _
    have ht := IntermediateField.mem_adjoin_simple_self ℂ (toFF I (coord .t))
    simpa using B.sub_mem hb (B.mul_mem hl ht)
  apply trdeg_le_one_of_algebraic_t_speed k hdl I hD (isAlgebraic_algebraMap (⟨_, ha⟩ : B))
  by_cases ht : ConstMod I (coord .t)
  · obtain ⟨b, hb⟩ := constval _ ht
    obtain ⟨δ, he, _⟩ := PlaceInduced.proof k I hI hD F
    have hv : δ (toFF I (coord .t)) = toFF I (D k (coord .t)) := he _
    rw [hb, Derivation.map_algebraMap] at hv
    rw [← hv]
    exact isAlgebraic_zero
  exact algebraic_of_relation_mod I _ _ ht (stationarySlope_speed_relation k hdl I hJ hD ht h)

end QS
