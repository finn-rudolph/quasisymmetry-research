module

public import QS.Lib.RadialSeedSample0
public import QS.Lib.RadialSeedSample1
public import QS.Lib.RadialSeedSample2
public import QS.Lib.RadialSeedSample3
import Mathlib.Tactic.FinCases

namespace QS.TStar.Grading

private instance {A : Type*} [DecidableEq A] : DecidableEq (DualNumber A) :=
  inferInstanceAs (DecidableEq (A × A))

private theorem lower0 (j : Fin 4) : lowerSeedValue radialPoint0 j = lowerValues0 j := by
  fin_cases j
  · exact lowerSample0_0
  · exact lowerSample1_0
  · exact lowerSample2_0
  · exact lowerSample3_0

private theorem lower1 (j : Fin 4) : lowerSeedValue radialPoint1 j = lowerValues1 j := by
  fin_cases j
  · exact lowerSample0_1
  · exact lowerSample1_1
  · exact lowerSample2_1
  · exact lowerSample3_1

private theorem lower2 (j : Fin 4) : lowerSeedValue radialPoint2 j = lowerValues2 j := by
  fin_cases j
  · exact lowerSample0_2
  · exact lowerSample1_2
  · exact lowerSample2_2
  · exact lowerSample3_2

private theorem lower3 (j : Fin 4) : lowerSeedValue radialPoint3 j = lowerValues3 j := by
  fin_cases j
  · exact lowerSample0_3
  · exact lowerSample1_3
  · exact lowerSample2_3
  · exact lowerSample3_3

public theorem sampled_seeds_nonzero (b : Fin 8) :
    seedValue radialPoint0 b ≠ 0 ∧ seedValueOne radialPoint0 b ≠ 0 ∧ seedValueTwo radialPoint0 b ≠ 0 := by
  simp only [seedValueTwo, seedValueOne, seedValue, upperBasisValue, radialJet1, radialJet2, radialJet3, lower0, lower1, lower2, lower3]
  fin_cases b <;> as_aux_lemma => decide +kernel

end QS.TStar.Grading
