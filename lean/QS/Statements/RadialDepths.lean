module

public import QS.Defs.TStarGradings

@[expose] public section

namespace QS

open TStar.Grading

/-- Graph 0d40f6e8, M159 REVIEW 1 and M162 REVIEW A1. At δ=1 all 24 rows attain their
nominal state degree, miss depth one, and have a profile-free depth-zero layer. The thirteen
first appearances are sharp. After the triangular change, profile depths add as a lower bound. -/
def RadialDepths : Prop :=
  (∀ i : Fin 24,
    (∃ m ∈ (depthRow false i).support, radialDepth i m = 0) ∧
    (∀ m ∈ (depthRow false i).support,
      velocityDegree m ≤ nominalVelocity i ∧ 0 ≤ radialDepth i m ∧ radialDepth i m ≠ 1 ∧
      (∀ p, m (profileLetter p) ≠ 0 → (profileDepth p : ℤ) ≤ radialDepth i m))) ∧
  (∀ p : Fin 13, ∃ (i : Fin 24) (m : Mon), m ∈ (depthRow false i).support ∧
    m (profileLetter p) ≠ 0 ∧ radialDepth i m = profileDepth p) ∧
  (∀ (i : Fin 24) (m : Mon), m ∈ (depthRow true i).support →
    (totalProfileDepth m : ℤ) ≤ radialDepth i m)

end QS
