module

public import QS.Proofs.QuarticRigidityBoundClip

public section
namespace QS.Quartic.Tables
open QS.Cert PressureInput

set_option maxRecDepth 65536

theorem badInput : DO (jetIns 4).rs (jetIns 4).cs bz4.N = none := by
  decide +kernel

theorem afterClip : (DO (jetIns 4).rs (jetIns 4).cs (clip 3 bz4).N).isSome = true := by
  decide +kernel

#print axioms badInput
#print axioms afterClip

end QS.Quartic.Tables
