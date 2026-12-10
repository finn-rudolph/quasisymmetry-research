module

public import QS.Defs.TStarGradings
public import QS.Lib.TermTableWeights
import Mathlib.Tactic.FinCases

/-! Three filtrations of the universal rows. We test the stored seed, field and
multiplier words before differentiating, so the expanded charged rows are never built. -/

public section
namespace QS.TStar.Grading

open MvPolynomial Finsupp

/-- Mode 0 counts velocity, mode 1 counts state, and mode 2 adds profile depth to state. -/
@[expose] def rowLetterWeight (mode : Fin 3) (j : Fin 24) : ℤ :=
  let v : ℤ := velocityWeight j
  if mode = 0 then v else
    v + (if j.val < 3 then 1 else 0) - (if 7 ≤ j.val ∧ j.val < 10 then 1 else 0) +
      (if h : mode = 2 ∧ 11 ≤ j.val then (profileDepth ⟨j.val-11, by omega⟩ : ℤ) else 0)

/-- The state filtration has no depth-one layer. -/
@[expose] def allowedDepths (mode : Fin 3) : AddSubmonoid ℤ where
  carrier := {d | 0 ≤ d ∧ (mode = 1 → d ≠ 1)}
  zero_mem' := by simp
  add_mem' := by rintro a b ⟨ha, ha'⟩ ⟨hb, hb'⟩; exact ⟨by omega, fun h => by specialize ha' h; specialize hb' h; omega⟩

@[expose] def seedBound (mode : Fin 3) (b : Fin 8) : ℤ :=
  if mode = 0 then ![4,5,5,6,6,6,6,6] b else ![8,8,7,11,10,9,8,7] b

@[expose] def basisBound (mode : Fin 3) (j : Fin 6) : ℤ :=
  ![seedBound mode 0, seedBound mode 1, seedBound mode 2, seedBound mode 3,
    seedBound mode 1 + 1, seedBound mode 2 + 1] j

private def checkChunk (mode : Fin 3) (n : ℤ) (l : List (ℤ × ℕ)) : Bool :=
  l.all fun t =>
    let d := n - ((factors t.2).map (rowLetterWeight mode)).sum
    decide (0 ≤ d ∧ (mode = 1 → d ≠ 1))

private def checkWords (T : TermTable) (mode : Fin 3) (n : ℤ) : Bool :=
  T.chunks.all (checkChunk mode n)

private theorem word_check_spec (T : TermTable) (mode : Fin 3) (n : ℤ)
    (h : checkWords T mode n = true) :
    ∀ l ∈ T.chunks, ∀ t ∈ l, n - ((factors t.2).map (rowLetterWeight mode)).sum ∈ allowedDepths mode := by
  intro l hl t ht
  change 0 ≤ _ ∧ (mode = 1 → _ ≠ 1)
  exact of_decide_eq_true (List.all_eq_true.mp (List.all_eq_true.mp h l hl) t ht)

@[expose] def fieldCoord (j : Fin 7) : Coord := ![.t, .c, .d, .a, .u, .v, .eta] j

private theorem field_words (j : Fin 7) (mode : Fin 3) :
    checkWords (fieldTable (fieldCoord j)) mode (rowLetterWeight mode (j.castLE (by decide)) + 1) := by
  revert mode j
  decide +kernel

private theorem seed0_words (mode : Fin 3) : checkWords (rowTable 0) mode (seedBound mode 0) := by
  change checkWords Data.R0_Xi mode _ = true
  simp only [checkWords, Data.R0_Xi, List.all_cons, List.all_nil, Bool.and_eq_true, and_true]
  repeat' apply And.intro
  all_goals revert mode; as_aux_lemma => decide +kernel

private theorem seed1_words (mode : Fin 3) : checkWords (rowTable 1) mode (seedBound mode 1) := by
  change checkWords Data.R1_W12 mode _ = true
  simp only [checkWords, Data.R1_W12, List.all_cons, List.all_nil, Bool.and_eq_true, and_true]
  repeat' apply And.intro
  all_goals revert mode; as_aux_lemma => decide +kernel

private theorem seed2_words (mode : Fin 3) : checkWords (rowTable 2) mode (seedBound mode 2) := by
  change checkWords Data.R2_W21 mode _ = true
  simp only [checkWords, Data.R2_W21, List.all_cons, List.all_nil, Bool.and_eq_true, and_true]
  repeat' apply And.intro
  all_goals revert mode; as_aux_lemma => decide +kernel

-- The H04 seed has 99 chunks; each of the three word weights is checked in the kernel.
set_option maxHeartbeats 1200000 in
private theorem seed3_words (mode : Fin 3) : checkWords (rowTable 3) mode (seedBound mode 3) := by
  change checkWords Data.R3_H04 mode _ = true
  simp only [checkWords, Data.R3_H04, List.all_cons, List.all_nil, Bool.and_eq_true, and_true]
  repeat' apply And.intro
  all_goals revert mode; as_aux_lemma => decide +kernel

private theorem upper_words (b : Fin 4) (j : Fin 6) (mode : Fin 3) :
    checkWords (UpperSeed.coefficients b j) mode (seedBound mode (Fin.natAdd 4 b) - basisBound mode j) := by
  revert mode j b
  decide +kernel

private theorem checked_table (T : TermTable) (mode : Fin 3) (n : ℤ) (h : checkWords T mode n) :
    HasWeightBound (rowLetterWeight mode) (allowedDepths mode) n (T.eval letter) :=
  T.hasWeightBound_eval _ _ _ _ _ (HasWeightBound.X _ _) (word_check_spec _ _ _ h)

theorem universalField_weightBound (j : Fin 7) (mode : Fin 3) :
    HasWeightBound (rowLetterWeight mode) (allowedDepths mode)
      (rowLetterWeight mode (j.castLE (by decide)) + 1) (universalField (fieldCoord j)) :=
  checked_table _ _ _ (field_words j mode)

theorem lowerSeed_weightBound (j : Fin 4) (mode : Fin 3) :
    HasWeightBound (rowLetterWeight mode) (allowedDepths mode) (seedBound mode (j.castLE (by decide)))
      ((rowTable j).eval letter) := by
  apply checked_table
  fin_cases j
  · exact seed0_words mode
  · exact seed1_words mode
  · exact seed2_words mode
  · exact seed3_words mode

theorem upperMultiplier_weightBound (b : Fin 4) (j : Fin 6) (mode : Fin 3) :
    HasWeightBound (rowLetterWeight mode) (allowedDepths mode)
      (seedBound mode (Fin.natAdd 4 b) - basisBound mode j)
      ((UpperSeed.coefficients b j).eval letter) :=
  checked_table _ _ _ (upper_words b j mode)

end QS.TStar.Grading
