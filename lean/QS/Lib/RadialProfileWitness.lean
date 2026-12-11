module

public import QS.Lib.SpecializedRowWeights
import QS.Lib.PolynomialLeadingComponent
import QS.Lib.TermTableComponent
import QS.Data.RadialSampleChunks
import Mathlib.Tactic.FinCases

/-! A profile is visible in a layer when two evaluations that differ only at its
letter give different values. The witness uses three order-zero seeds. -/

public section
namespace QS.TStar.Grading

open MvPolynomial Finsupp

theorem exists_letter_of_component_eval_ne {σ : Type*} (w : σ → ℤ) (n : ℤ)
    (j : σ) (v v' : σ → ℚ) (hj : ∀ i, i ≠ j → v i = v' i)
    (f : MvPolynomial σ ℚ)
    (h : aeval v (weightedHomogeneousComponent w n f) ≠
      aeval v' (weightedHomogeneousComponent w n f)) :
    ∃ m ∈ f.support, weight w m = n ∧ m j ≠ 0 := by
  classical
  by_contra! hn
  apply h
  rw [f.as_sum]
  simp only [map_sum]
  apply Finset.sum_congr rfl
  intro m hm
  rw [component_monomial_weight]
  split_ifs with e
  · simp only [aeval_monomial]
    congr 1
    apply Finset.prod_congr rfl
    intro i hi
    change v i ^ m i = v' i ^ m i
    rw [hj i (fun h => by subst i; exact Finsupp.mem_support_iff.mp hi (hn m hm e.symm))]
  · simp

private abbrev w := rowLetterWeight 1

private noncomputable abbrev sampleQ (p : Fin 13) (on : Bool) (j : Fin 24) : ℚ :=
  (profileSample p on j : ℚ)

private theorem eval_depth_seed (b : Fin 4) (p : Fin 13) (on : Bool) (n : ℤ) :
    aeval (sampleQ p on) (weightedHomogeneousComponent w n (depthRow false (seedRow b))) =
    aeval (sampleQ p on) (weightedHomogeneousComponent w n ((rowTable b).eval letter)) := by
  let v : Fin 24 → Universal := fun j => if j = 10 then 1 else letter j
  have hv (j : Fin 24) : (v j).IsWeightedHomogeneous w (w j) := by
    dsimp [v]
    split_ifs with h
    · subst j; exact isWeightedHomogeneous_one ℚ w
    · exact isWeightedHomogeneous_X ℚ w j
  have invs (j : Fin 3) : sampleQ p on ((j.castAdd 4).castAdd 17) *
      sampleQ p on (Fin.natAdd 7 (j.castAdd 14)) = 1 := by fin_cases j <;> change (1 : ℚ) * 1 = 1 <;> exact one_mul _
  have ev : (aeval (sampleQ p on)).comp (aeval v) = aeval (sampleQ p on) := by
    ext j
    change aeval (sampleQ p on) (aeval v (X j)) = _
    rw [aeval_X]
    dsimp [v]
    split_ifs with h
    · subst j; rw [map_one, eval_X]; rfl
    · simp
  change aeval _ (weightedHomogeneousComponent w n (aeval v (universalRow (seedRow b)))) = _
  rw [component_aeval_homogeneous w w v hv, ← AlgHom.comp_apply, ev]
  have hr : universalRow (seedRow b) = laurentNormal ((rowTable b).eval letter) := by
    fin_cases b <;> rfl
  rw [hr, aeval_component_normal _ invs]

private theorem eval_difference (T : TermTable) (p : Fin 13) :
    (aeval (sampleQ p true) (weightedHomogeneousComponent w (witnessLevel p) (T.eval letter)) -
     aeval (sampleQ p false) (weightedHomogeneousComponent w (witnessLevel p) (T.eval letter))) =
      T.scale * ((T.chunks.map (sampleChunk p)).sum : ℤ) := by
  classical
  rw [TermTable.component_eval T w w letter (fun j => isWeightedHomogeneous_X ℚ w j)]
  simp only [map_mul, AlgHom.commutes, ← mul_sub, map_list_sum, List.map_map, Function.comp_def,
    map_intCast, map_list_prod, aeval_X, letter, Algebra.algebraMap_self_apply]
  congr 1
  let F (on : Bool) (t : ℤ × ℕ) : ℚ := t.1 * ((factors t.2).map (sampleQ p on)).prod
  let keep (t : ℤ × ℕ) := ((factors t.2).map w).sum == witnessLevel p
  have aux (l : List (ℤ × ℕ)) :
      ((l.filter keep).map (F true)).sum - ((l.filter keep).map (F false)).sum =
        (sampleChunk p l : ℚ) := by
    induction l with
    | nil => simp [sampleChunk]
    | cons t l ih =>
      by_cases h : ((factors t.2).map w).sum = witnessLevel p
      · have hk : keep t = true := beq_iff_eq.mpr h
        simp only [List.filter_cons_of_pos hk, List.map_cons, List.sum_cons, add_sub_add_comm, ih]
        simp [sampleChunk, h, F, sampleQ, Int.cast_list_prod, List.map_map, mul_sub, Function.comp_def]
      · have hk : ¬ keep t = true := by simpa [keep] using h
        simp only [List.filter_cons_of_neg hk, ih]
        simp [sampleChunk, h]
  have hf : sampleChunk p T.chunks.flatten = (T.chunks.map (sampleChunk p)).sum := by
    simp [sampleChunk, List.map_flatten, List.sum_flatten, List.map_map, Function.comp_def]
    rfl
  rw [← hf]
  exact aux _

theorem sharp_profile_occurs (p : Fin 13) :
    ∃ (i : Fin 24) (m : Mon), m ∈ (depthRow false i).support ∧
      m (profileLetter p) ≠ 0 ∧ radialDepth i m = profileDepth p := by
  let b := witnessSeed p
  let i := seedRow b
  have hscale : (rowTable b).scale ≠ 0 := by
    have h (x : Fin 4) : (rowTable x).scale ≠ 0 := by fin_cases x <;> decide +kernel
    exact h b
  have diff := eval_difference (rowTable b) p
  have hn : aeval (sampleQ p true) (weightedHomogeneousComponent w (witnessLevel p) (depthRow false i)) ≠
      aeval (sampleQ p false) (weightedHomogeneousComponent w (witnessLevel p) (depthRow false i)) := by
    rw [eval_depth_seed b, eval_depth_seed b, ← sub_ne_zero, diff]
    exact mul_ne_zero hscale (Int.cast_ne_zero.mpr (sample_ne p))
  have hs (j : Fin 24) (hj : j ≠ profileLetter p) : sampleQ p true j = sampleQ p false j := by
    simp [sampleQ, profileSample, hj]
  obtain ⟨m, hm, hw, hp⟩ := exists_letter_of_component_eval_ne w _ _ _ _ hs _ hn
  refine ⟨i, m, hm, hp, ?_⟩
  have e (b : Fin 4) : seedBound 1 (b.castLE (by decide)) =
      (nominalVelocity (seedRow b) : ℤ) + unitExponent (seedRow b) + 2 := by fin_cases b <;> rfl
  change weight (rowLetterWeight 1) m = seedBound 1 (b.castLE _) - _ at hw
  rw [weight_state, e] at hw
  change (nominalVelocity (seedRow b) : ℤ) + unitExponent (seedRow b) + 2 - stateDegree m = _
  omega

end QS.TStar.Grading
