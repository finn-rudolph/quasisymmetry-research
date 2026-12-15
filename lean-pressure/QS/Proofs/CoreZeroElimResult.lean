module

public import QS.Proofs.CoreZeroElimFinish
public import QS.Proofs.CoreZeroElimBaseStress
public import QS.Proofs.CoreZeroElimTransport
public import QS.Proofs.CoreZeroElimBlock

/-! Eliminate pressure assuming only the unprolonged transverse equations. No high-order or quantitative hypotheses are left. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {W : Set E3}

theorem result (hw : b.Ready W) (hs : b.SmallFit W) (g : System b)
    (s : Sixth b) (t : Seventh b) :
    ∃ V, V ⊆ W ∧ IsOpen V ∧ b.Γ ⊆ V ∧ ∃ w, b.Elimination V w := by
  have m := Geometry.full hw hs
  have p : Laws b := ⟨g,s,t,vanBlock hw hs,g.stress15 t,m.zero⟩
  exact p.finish hw hs (p.gain15 m.shearSm).transport

end
end QS.CoreZero.Elim
