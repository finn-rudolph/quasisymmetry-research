module

import QS.Proofs.Endgame_of_inputs
import QS.Statements.NOfInputsOfTopInputs

/-! Referee check (X96, light review): `QS.TopInputs` is the hypothesis `hTop` of M171's proved
`QS.N_of_inputs_of_flowBox`, term for term, and `QS.NOfInputsOfTopInputs` is that theorem's statement. -/

/-- After unfolding `QS.TopInputs` only, the two types are equal up to reducible unfolding: the body of
`TopInputs` is the binder `hTop`, term for term. -/
example : (type_of% @QS.N_of_inputs_of_flowBox) = (QS.TopInputs → QS.NOfInputs) := by
  delta QS.TopInputs
  with_reducible rfl

/-- The composition is M171's theorem. -/
theorem X96review_compose : QS.NOfInputsOfTopInputs := fun h => QS.N_of_inputs_of_flowBox h

#print axioms X96review_compose
