module

public import QS.Statements.CollisionFirstLayer
import QS.Lib.CollisionFirstCoefficients

namespace QS

open TStar TStar.Grading

public theorem CollisionFirstLayer.proof : CollisionFirstLayer := by
  refine ⟨collisionC, collisionKappa, rfl, rfl, rfl, collisionC_zero_iff,
    collision_axis_equations, ?_⟩
  obtain ⟨d6, d66, d7, d8ω, d8, d9, d99, h7, he⟩ := collision_centered_coefficients
  refine ⟨d6, d66, d7, d8ω, d8, d9, d99, h7, ?_⟩
  intro q hq k hk hh hg
  exact ⟨collisionFormalPivot k hk hh q hq, he q hq k hk hh hg⟩

end QS
