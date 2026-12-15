module

public import QS.Proofs.RankTransverseSpec
public import QS.Proofs.TransverseInvConstant
public import QS.Proofs.TransverseInvMoving

/-! Companion 13. Two local steps of transverse rigidity. X204 uses
Taylor series at every center and the exact V recurrence, including the
solved z column and the two raw degree-four rows. See TransverseInvCorrect
for the four differential combinations, TransverseInvConstant for the
fixed-curvature pole argument, and TransverseInvPath and TransverseInvTests
for the outstanding moving-curve lemmas. -/

public section

namespace QS.RankTransverse

/-- The moving alternatives, conditional on the algebraic orbit and place tests. -/
theorem movingInvariants : MovingInvariants :=
  V.moving_of_formal V.formalMoving

/-- Fixed curvature. Use a pole of T over the constants of the derivation. -/
theorem constantInvariants : ConstantInvariants :=
  V.constant_of_formal V.formalConstant

end QS.RankTransverse
