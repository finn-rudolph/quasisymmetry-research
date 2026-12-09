module

public import QS.Statements.NOfInputs
public import QS.Statements.TopInputs

@[expose] public section

namespace QS

/-- M171, `QS/Proofs/Endgame_of_inputs.lean`, `QS.N_of_inputs_of_flowBox`
(`swarm/M171/result.md` §7, composing M156 §§2–7).
Given the top layer, Level2, Bridge, QZero and TStar4 imply (N). -/
def NOfInputsOfTopInputs : Prop := TopInputs → NOfInputs

end QS
