module

public import QS.Statements.N_witness_pair
import QS.Proofs.N_witness_lemmas
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! The witness `QS.N_witness_pair`: the unit circle, the complement of the `z`-axis, `B = K/s`, `u = K`
(`lean/statements/N.md`, Witnesses). -/

namespace QS

open NWitness

private theorem bracket_K_Bvac {x : E3} (hx : x ∈ offAxis) : VectorField.lieBracket ℝ K Bvac x = 0 := by
  have hne : x 0 ^ 2 + x 1 ^ 2 ≠ 0 := ne_of_gt hx
  rw [VectorField.lieBracket, (Bvac_deriv hx).2, (K_deriv x).2]
  ext i
  fin_cases i <;> simp [K, Bvac] <;> field_simp <;> ring

private theorem inner_K_Bvac {x : E3} (hx : x ∈ offAxis) : inner ℝ (K x) (Bvac x) = 1 := by
  have hne : x 0 ^ 2 + x 1 ^ 2 ≠ 0 := ne_of_gt hx
  rw [inner_eq]
  simp [K, Bvac]
  field_simp
  ring

public theorem N_witness_pair.proof : N_witness_pair :=
  ⟨circle, 2 * Real.pi, offAxis, Bvac, K, circle_isClosedCurve,
    { one_le := by simp
      isOpen := isOpen_offAxis
      curve_subset := range_circle_subset
      contDiffOn_B := contDiffOn_Bvac
      contDiffOn_u := contDiff_K.contDiffOn
      curl_B := fun _ hx => curl_Bvac hx
      div_B := fun _ hx => divergence_Bvac hx
      div_u := fun x _ => divergence_K x
      bracket := fun _ hx => bracket_K_Bvac hx
      inner_eq_one := fun _ hx => inner_K_Bvac hx
      B_ne_zero := fun t => by rw [Bvac_circle]; exact deriv_circle_ne_zero t
      B_tangent := fun t => by rw [Bvac_circle]; exact Submodule.mem_span_singleton_self _
      u_parallel := fun t => by
        rw [K_circle, Bvac_circle]; exact Submodule.mem_span_singleton_self _ }⟩

end QS
