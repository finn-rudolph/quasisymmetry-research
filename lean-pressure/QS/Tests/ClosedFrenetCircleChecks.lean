module

import QS.Proofs.ClosedFrenetCircle
import QS.Proofs.ClosedFrenetCircle_witness
import QS.Proofs.ClosedFrenetCircleClosure
import QS.Lib.FrenetCross

/-! Checks of the orientation and period conclusions of 08 on the radius-two witness. -/

namespace QS

-- Orientation: on the witness, the normal selected by the corollary is `-e`, not `e`.
example (n : E3)
    (hn : (n = !₂[0, 0, 1] ∨ n = -!₂[0, 0, 1]) ∧
      ∀ x ∈ Set.range (fun s : ℝ => (!₂[2 * Real.cos (s / 2), 2 * Real.sin (s / 2), 0] : E3)),
        (!₂[x 1, -x 0, 0] : E3) = cross n (x - 0)) :
    n = -!₂[0, 0, 1] := by
  obtain ⟨-, -, -, -, hcirc, horb⟩ := ClosedFrenetCircle_witness.proof
  obtain ⟨-, huniq⟩ := ClosedFrenetCircle.proof.2 _ _ _ _ hcirc _ _ _ horb
  refine huniq.unique hn ⟨Or.inr rfl, fun x _ => ?_⟩
  apply eq_of_coords <;> simp [cross_coord0, cross_coord1, cross_coord2]

-- Period: the doubly traversed witness has `P = 8π = 2 · (2π / κ)`, so the injectivity
-- hypothesis of the one-turn conclusion cannot be dropped.
example : ∃ n : ℕ, 0 < n ∧ 8 * Real.pi = n * (2 * Real.pi / (1 / 2)) ∧ 8 * Real.pi ≠ 2 * Real.pi / (1 / 2) := by
  obtain ⟨-, -, h8, -, -, -⟩ := ClosedFrenetCircle_witness.proof
  obtain ⟨n, hn, hP⟩ := h8.exists_nat_period
  refine ⟨n, hn, hP, ?_⟩
  have := Real.pi_pos
  intro h
  field_simp at h
  linarith

end QS
