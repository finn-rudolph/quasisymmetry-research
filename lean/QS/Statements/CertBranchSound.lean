module

public import QS.Defs.CertBranch
public import Mathlib.Algebra.Field.Defs
public import Mathlib.Algebra.CharZero.Defs

@[expose] public section

namespace QS

/-- M152/1, Steps (algebraic closings); `lean/statements/CertBranchSound.md`. At every point
of the original equations and nonzero hypotheses over a characteristic-zero field, an accepted
tree gives the claimed contradiction or the vanishing of the original target. -/
def CertBranchSound.{u} : Prop :=
  ∀ c : Cert.Branch.Certificate, Cert.Branch.check c = true →
    ∀ (K : Type u) [Field K] [CharZero K] (x : ℕ → K),
      (∀ f ∈ c.equations, Cert.eval x f = 0) →
      (∀ h ∈ c.nonzero, Cert.eval x h ≠ 0) →
      match c.target with
      | none => False
      | some t => Cert.eval x t = 0

end QS
