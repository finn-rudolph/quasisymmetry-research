module

public import QS.Statements.QZero_witness_axis
import QS.Proofs.Bridge_witness_lemmas

/-! The witness `QS.QZero_witness_axis`: the unit circle and the toroidal field `B₀ = K/s` with `u = K`
(`lean/statements/QZero.md`, Witnesses). -/

namespace QS

open NWitness AxisWitness

public theorem QZero_witness_axis.proof : QZero_witness_axis :=
  ⟨circle, 2 * Real.pi, offAxis, Bnu 0, K, circle, inward, fun _ => ez, circle_isClosedCurve, isPair_Bnu 0,
    isAxisArc_circle (Bnu_circle 0), isBishopFrameOn_circle, fun s => by
      refine ⟨?_, complexCurvature_circle s⟩
      rw [quadrupole_Bnu]
      apply Complex.ext <;> simp⟩

end QS
