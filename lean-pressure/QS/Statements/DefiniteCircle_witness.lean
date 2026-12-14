module

public import QS.Defs.CoreAction
public import QS.Defs.DefiniteExample
public import QS.Defs.NormalJets
public import QS.Defs.Rotation

@[expose] public section

namespace QS

open DefiniteExample

/-- X165/rough, unperturbed control, and statements/DefiniteCircle.md.
Both signs occur at constant pressure with axial strength four and radius two. -/
def DefiniteCircle_witness : Prop :=
  ∀ p₀ ε : ℝ, ε = 1 ∨ ε = -1 →
    let p := fun _ : E3 => p₀
    let K := cross FillingExample.north
    IsAngularFilling U Γ (field ε) p s FillingExample.I ∧
    HasCoreData U Γ (field ε) p s FillingExample.I (rotatePoint 0 FillingExample.north)
      K (ε • s) pairing (fun _ => ε) 16 8 0 ∧
    HasPrimitiveSignature Γ K (ε • s) 2 ε

end QS
