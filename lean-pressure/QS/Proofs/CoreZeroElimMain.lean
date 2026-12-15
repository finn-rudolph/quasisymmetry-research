module

public import QS.Proofs.CoreZeroElimResult
public import QS.Proofs.CoreZeroElimSeventh
public import QS.Proofs.CoreZeroElimLaplace

/-! Assemble the magnetic equations and the two pressure rows on a neighborhood of the core. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {W : Set E3}

theorem systemData (s : VanBlock b) : System b :=
  ⟨(magU b).up (by decide), (magZ b).up (by decide),
    (magV b).up (by decide), (magW b).up (by decide),
    (divU b).up (by decide), (divV b).up (by decide),
    (lapZU b).up (by decide), lapD s,
    _,_, (natOff₁ b).up (by decide), (natOff₂ b).up (by decide), Dphi b⟩

theorem eliminate (hw : b.Ready W) (hs : b.SmallFit W) :
    ∃ V, V ⊆ W ∧ IsOpen V ∧ b.Γ ⊆ V ∧ ∃ w, b.Elimination V w :=
  result hw hs (systemData (vanBlock hw hs)) (sixth hw hs) (seventh hw hs)

end
end QS.CoreZero.Elim
