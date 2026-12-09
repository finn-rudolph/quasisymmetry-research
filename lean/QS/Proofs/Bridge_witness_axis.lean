module

public import QS.Statements.Bridge_witness_axis
import QS.Proofs.Bridge_witness_lemmas
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum

/-! The witness `QS.Bridge_witness_axis`: the unit circle and the field `B₁ = ∇(φ + z log R)` with `u = K`
(`lean/statements/Bridge.md`, Witnesses). -/

namespace QS

open NWitness AxisWitness TStar

open scoped ComplexConjugate

private theorem quadrupole_B1 (s : ℝ) : quadrupole (Bnu 1) circle inward (fun _ => ez) s = -Complex.I / 2 := by
  rw [quadrupole_Bnu]
  apply Complex.ext <;> simp

public theorem Bridge_witness_axis.proof : Bridge_witness_axis := by
  refine ⟨circle, 2 * Real.pi, offAxis, Bnu 1, K, circle, inward, fun _ => ez, circle_isClosedCurve,
    isPair_Bnu 1, isAxisArc_circle (Bnu_circle 1), isBishopFrameOn_circle, fun s => ?_⟩
  have hP := frameQuotient_of_const (B := Bnu 1) complexCurvature_circle quadrupole_B1 s
  have ht : frameQuotient (Bnu 1) circle inward (fun _ => ez) s Coord.t = 1 := by simp [hP, chartPoint]
  have hc : frameQuotient (Bnu 1) circle inward (fun _ => ez) s Coord.c = -Complex.I / 2 := by
    simp [hP, chartPoint]
  have hd : frameQuotient (Bnu 1) circle inward (fun _ => ez) s Coord.d = Complex.I / 2 := by
    simp [hP, chartPoint, Complex.conj_ofNat]
  refine ⟨complexCurvature_circle s, quadrupole_B1 s, ht, hc, hd, ?_, ?_, ?_, ?_, ?_⟩
  · simp [hP, chartPoint]
    ring
  · simp [hP, chartPoint]
  · simp [hP, chartPoint]
  · simp [hP, chartPoint]
  · apply isChartPoint_exists
    intro j
    fin_cases j
    · simp [position, ht]
    · simp [position, hc]
    · simp [position, hd]

end QS
