module

public import QS.Statements.ConicFifthSlots
import QS.Proofs.FifthApply
import QS.Data.FifthBridgeFull
import QS.Data.FifthBridgeHalf

/-! 19π. Apply the fifth response to the two fourth shapes computed
by gen/conic_shapes.py and compared by gen/fifth_bridge.py. -/

public section

namespace QS

theorem ConicFifthSlots.proof : ConicFifthSlots :=
  Fifth.from_shapes Conic.FullShape.check Conic.HalfShape.check
    Fifth.Arithmetic.Speed1.lower_shape Fifth.Arithmetic.Speed2.lower_shape

end QS
