module

public import QS.Statements.RadialDepths
import QS.Lib.RadialTopWitness
import QS.Lib.RadialProfileWitness

namespace QS

open TStar.Grading

public theorem RadialDepths.proof : RadialDepths := by
  refine ⟨fun i => ⟨depth_zero_attained i, ?_⟩, sharp_profile_occurs,
    fun i m hm => totalProfileDepth_le_radialDepth i true m hm⟩
  intro m hm
  obtain ⟨hle,hgap⟩ := radial_depth_bound_and_gap i false m hm
  exact ⟨depthRow_velocity_le i false m hm, hle, hgap, profileDepth_le_radialDepth i false m hm⟩

end QS
