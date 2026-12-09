module

public import QS.Statements.Bridge_witness
import QS.Proofs.Bridge_witness_profile

/-! The witness `QS.Bridge_witness`: the unit circle, the field `B₁ = ∇(φ + z log R)` with `u = K`, the frame
(inward normal, vertical vector), and the profile of `B₁` near the circle that the inverse function theorem gives
(`lean/statements/Bridge.md`, Witnesses). -/

namespace QS

open NWitness AxisWitness TStar

public theorem Bridge_witness.proof : Bridge_witness := by
  obtain ⟨U, h, w, hprof, hU⟩ := exists_profile_B1
  refine ⟨circle, 2 * Real.pi, offAxis, Bnu 1, K, circle, 0, 1, inward, fun _ => ez, U, h, w,
    circle_isClosedCurve, isPair_Bnu 1, zero_lt_one, (isAxisArc_circle (Bnu_circle 1)).mono (Set.subset_univ _),
    isBishopFrameOn_circle.mono (Set.subset_univ _), hprof, ?_, fun s _ => ⟨?_, isChartPoint_B1 s⟩⟩
  · rintro _ ⟨s, -, rfl⟩
    exact hU ⟨s, rfl⟩
  · rw [quadrupole_B1]
    simp

end QS
