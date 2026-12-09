module

public import QS.Statements.Bridge_witness_axis
import QS.Proofs.Bridge_witness_lemmas

/-! The witness `QS.Bridge_witness_axis`: the unit circle and the field `B₁ = ∇(φ + z log R)` with `u = K`
(`lean/statements/Bridge.md`, Witnesses). -/

namespace QS

open NWitness AxisWitness TStar

public theorem Bridge_witness_axis.proof : Bridge_witness_axis := by
  refine ⟨circle, 2 * Real.pi, offAxis, Bnu 1, K, circle, inward, fun _ => ez, circle_isClosedCurve,
    isPair_Bnu 1, isAxisArc_circle (Bnu_circle 1), isBishopFrameOn_circle, fun s => ?_⟩
  obtain ⟨ht, hc, hd, ha, hu, hv, he⟩ := frameQuotient_B1 s
  exact ⟨complexCurvature_circle s, quadrupole_B1 s, ht, hc, hd, ha, hu, hv, he, isChartPoint_B1 s⟩

end QS
