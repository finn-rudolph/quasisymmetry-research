module

public import QS.Data.RadialTopSamples
public import QS.Lib.SpecializedRowWeights
import Mathlib.Tactic.FinCases

public section
namespace QS.TStar.Grading
open MvPolynomial Finsupp

private theorem radialPoint_unit (j : Fin 3) :
    radialPoint0 ((j.castAdd 4).castAdd 17) * radialPoint0 (Fin.natAdd 7 (j.castAdd 14)) = 1 := by
  fin_cases j <;> decide +kernel

private theorem depthRowLayer_at_point (i : Fin 24) (n : ℤ) :
    rowLayerValue radialPoint0 n (depthRow false i) = rowLayerValue radialPoint0 n
      ((charged (seedCharge (seedIndex i)))^[i.val % 3] (universalSeed (seedIndex i))) := by
  let v : Fin 24 → Universal := fun j => if j = 10 then 1 else letter j
  have hv (j : Fin 24) : (v j).IsWeightedHomogeneous rowWeight (rowWeight j) := by
    dsimp [v]
    split_ifs with h
    · subst j; exact isWeightedHomogeneous_one ℚ rowWeight
    · exact isWeightedHomogeneous_X ℚ rowWeight j
  have ev : (aeval radialPoint0).comp (aeval v) = aeval radialPoint0 := by
    ext j
    change aeval radialPoint0 (aeval v (X j)) = _
    rw [aeval_X]
    dsimp [v]
    split_ifs with h
    · subst j; rw [map_one, eval_X]; rfl
    · simp
  change aeval _ (weightedHomogeneousComponent rowWeight n (aeval v (universalRow i))) = _
  rw [component_aeval_homogeneous rowWeight rowWeight v hv, ← AlgHom.comp_apply, ev]
  exact aeval_component_normal radialPoint0 radialPoint_unit 1 n _

theorem depth_zero_attained (i : Fin 24) : ∃ m ∈ (depthRow false i).support, radialDepth i m = 0 := by
  let d := (nominalVelocity i : ℤ) + unitExponent i + 2
  let b := seedIndex i
  have hd : d = seedBound 1 b + (i.val % 3 : ℕ) := by fin_cases i <;> rfl
  have h : rowLayerValue radialPoint0 d (depthRow false i) ≠ 0 := by
    rw [depthRowLayer_at_point, hd]
    obtain ⟨h0,h1,h2⟩ := sampled_seeds_nonzero b
    have e : i.val % 3 = 0 ∨ i.val % 3 = 1 ∨ i.val % 3 = 2 := by omega
    rcases e with h | h | h
    · rw [h]; simpa [b, rowLayerValue_seed] using h0
    · rw [h]
      change rowLayerValue radialPoint0 (seedBound 1 b+1) (charged (seedCharge b) (universalSeed b)) ≠ 0
      rw [rowLayerValue_one]
      exact h1
    · rw [h]
      change rowLayerValue radialPoint0 (seedBound 1 b + 2) (charged _ (charged _ (universalSeed b))) ≠ 0
      rw [show seedBound 1 b + 2 = (seedBound 1 b+1)+1 by omega, rowLayerValue_two]
      exact h2
  by_contra! hn
  apply h
  unfold rowLayerValue
  rw [weightedHomogeneousComponent_eq_zero', map_zero]
  intro m hm e
  apply hn m hm
  change d - stateDegree m = 0
  exact sub_eq_zero.mpr (e.symm.trans (weight_state m))

end QS.TStar.Grading
