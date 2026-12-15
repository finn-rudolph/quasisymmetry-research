module

public import QS.Proofs.AlgFastBranchFlow
public import QS.Proofs.AlgFastBranchAxis
public import QS.Proofs.AlgFastBranchSaddle
public import QS.Proofs.AlgFastBranchGeneric

/-! The two charts on the surface, the Euler arc at a saddle and
the curve dimension bound. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch

noncomputable section

variable {w : Polar} (u : Signed w)

theorem Signed.horizon_le : u.horizon ≤ u.ring := by
  apply Algebra.adjoin_le
  intro x hx
  simp only [Signed.basic, Set.mem_insert_iff, Set.mem_singleton_iff] at hx
  rcases hx with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
  · exact u.X.property
  · exact u.T.property
  · exact u.A.property
  · exact u.B.property
  · exact u.S.property
  · exact u.Y.property
  · exact u.C.property
  · rw [Polar.ell,u.ik]
    exact pow_mem (mul_mem u.C.property u.R.property) _

def Signed.inc := Subalgebra.inclusion u.horizon_le

end

end QS.ParticularAlg.Fast.Branch
