module

public import QS.Lib.LaurentRowWeights
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum

/-! Translate the three universal bounds to the frozen depth convention, including
the substitution at delta = 1 and the triangular change of profile variables. -/

public section
namespace QS.TStar.Grading

open MvPolynomial Finsupp

private theorem depthRow_weightBound (i : Fin 24) (mode : Fin 3) (changed : Bool) :
    HasWeightBound (rowLetterWeight mode) (allowedDepths mode)
      (seedBound mode (seedIndex i) + (i.val % 3 : ℕ)) (depthRow changed i) := by
  let w := rowLetterWeight mode
  let S := allowedDepths mode
  have x (j : Fin 24) : HasWeightBound w S (w j) (letter j) := HasWeightBound.X w S j
  have c (a : ℚ) : HasWeightBound w S 0 (C a : Universal) := HasWeightBound.C w S a
  have c4 : HasWeightBound w S 0 (4 : Universal) := by simpa only [map_ofNat] using c 4
  have h15 : w 15 - 0 ∈ S := by
    change 0 ≤ _ ∧ (mode = 1 → _ ≠ 1)
    fin_cases mode <;> decide
  have hg := (c4.mono h15).add (x 15)
  have hk : w 15 + w 16 = w 18 := by fin_cases mode <;> rfl
  have hb : w 15 + w 19 = w 22 := by fin_cases mode <;> rfl
  unfold depthRow
  apply (universalRow_weightBound i mode).aeval
  intro j
  split_ifs with h h' h'' h'''
  · subst j
    have e : w 10 = 0 := by fin_cases mode <;> rfl
    rw [show rowLetterWeight mode 10 = 0 from e]
    simpa using c 1
  · have hj : j = 15 := beq_iff_eq.mp (Bool.and_eq_true_iff.mp h').2
    subst j
    exact hg
  · have hj : j = 18 := beq_iff_eq.mp (Bool.and_eq_true_iff.mp h'').2
    subst j
    have ht := hg.mul (x 16)
    rw [hk] at ht
    simpa [sub_eq_add_neg] using (c (1/2)).mul ((x 18).add ht.neg)
  · have hj : j = 22 := beq_iff_eq.mp (Bool.and_eq_true_iff.mp h''').2
    subst j
    have ht := hg.mul (x 19)
    rw [hb] at ht
    simpa [sub_eq_add_neg] using (x 22).add ht.neg
  · exact x j

private theorem weight_velocity (m : Mon) :
    m.weight (rowLetterWeight 0) = (velocityDegree m : ℤ) := by
  rw [velocityDegree, weight_eq_sum, weight_eq_sum, Nat.cast_sum]
  apply Finset.sum_congr rfl
  intro i _
  change m i • (velocityWeight i : ℤ) = ((m i • velocityWeight i : ℕ) : ℤ)
  simp only [nsmul_eq_mul, Nat.cast_mul, smul_eq_mul]

theorem weight_state (m : Mon) : m.weight (rowLetterWeight 1) = stateDegree m := by
  simp [stateDegree, velocityDegree, weight_eq_sum, rowLetterWeight, velocityWeight,
    Fin.sum_univ_succ]
  ring

private theorem weight_profile (m : Mon) :
    m.weight (rowLetterWeight 2) = stateDegree m + (totalProfileDepth m : ℤ) := by
  simp [stateDegree, velocityDegree, totalProfileDepth, profileLetter, profileDepth,
    weight_eq_sum, rowLetterWeight, velocityWeight, Fin.sum_univ_succ]
  ring

private theorem seedBound_velocity (i : Fin 24) :
    seedBound 0 (seedIndex i) + (i.val % 3 : ℕ) = (nominalVelocity i : ℤ) := by
  fin_cases i <;> rfl

private theorem seedBound_state (i : Fin 24) (mode : Fin 3) (h : mode ≠ 0) :
    seedBound mode (seedIndex i) + (i.val % 3 : ℕ) =
      (nominalVelocity i : ℤ) + unitExponent i + 2 := by
  fin_cases mode <;> first | exact (h rfl).elim | fin_cases i <;> rfl

theorem universalRow_velocity_le (i : Fin 24) :
    weightedTotalDegree velocityWeight (universalRow i) ≤ nominalVelocity i := by
  classical
  apply Finset.sup_le
  intro m hm
  have h := universalRow_weightBound i 0 m hm
  change 0 ≤ _ ∧ _ at h
  rw [weight_velocity, seedBound_velocity] at h
  exact_mod_cast (sub_nonneg.mp h.1)

theorem depthRow_velocity_le (i : Fin 24) (changed : Bool) (m : Mon) (hm : m ∈ (depthRow changed i).support) :
    velocityDegree m ≤ nominalVelocity i := by
  have h := depthRow_weightBound i 0 changed m hm
  change 0 ≤ _ ∧ _ at h
  rw [weight_velocity, seedBound_velocity] at h
  exact_mod_cast (sub_nonneg.mp h.1)

theorem radial_depth_bound_and_gap (i : Fin 24) (changed : Bool) (m : Mon) (hm : m ∈ (depthRow changed i).support) :
    0 ≤ radialDepth i m ∧ radialDepth i m ≠ 1 := by
  have h := depthRow_weightBound i 1 changed m hm
  change 0 ≤ _ ∧ (1 = (1 : Fin 3) → _ ≠ 1) at h
  rw [weight_state, seedBound_state i 1 (by decide)] at h
  exact ⟨h.1, h.2 rfl⟩

theorem totalProfileDepth_le_radialDepth (i : Fin 24) (changed : Bool) (m : Mon) (hm : m ∈ (depthRow changed i).support) :
    (totalProfileDepth m : ℤ) ≤ radialDepth i m := by
  have h := depthRow_weightBound i 2 changed m hm
  change 0 ≤ _ ∧ _ at h
  rw [weight_profile, seedBound_state i 2 (by decide)] at h
  unfold radialDepth
  omega

theorem profileDepth_le_radialDepth (i : Fin 24) (changed : Bool) (m : Mon) (hm : m ∈ (depthRow changed i).support)
    (p : Fin 13) (hp : m (profileLetter p) ≠ 0) : (profileDepth p : ℤ) ≤ radialDepth i m := by
  apply le_trans _ (totalProfileDepth_le_radialDepth i changed m hm)
  exact_mod_cast (calc profileDepth p ≤ profileDepth p * m (profileLetter p) :=
      Nat.le_mul_of_pos_right _ (Nat.pos_of_ne_zero hp)
    _ ≤ totalProfileDepth m := Finset.single_le_sum (f := fun q : Fin 13 => profileDepth q * m (profileLetter q))
        (fun _ _ => Nat.zero_le _) (Finset.mem_univ _))

end QS.TStar.Grading
