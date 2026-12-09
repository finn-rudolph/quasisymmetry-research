module

public import QS.Data.CertBranchControls
public import Mathlib.Algebra.Field.Rat

@[expose] public section

namespace QS

open Cert.Branch

/-- CertBranchSound.md, Witnesses. An accepted division by a nonzero variable has a
rational point satisfying every original equation, nonzero condition and the identity. -/
def CertBranch_witness_point : Prop :=
  let c := Controls.pointed
  let x : ℕ → ℚ := fun _ => 1
  check c = true ∧ (∀ f ∈ c.equations, Cert.eval x f = 0) ∧
    (∀ h ∈ c.nonzero, Cert.eval x h ≠ 0) ∧ c.target.map (Cert.eval x) = some 0

end QS
