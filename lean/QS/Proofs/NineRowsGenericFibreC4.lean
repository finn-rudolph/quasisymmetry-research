module

public import QS.Proofs.NineRowsGenericFibreC4Input
import QS.Proofs.CertBranchRankSound

public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.BranchRank
noncomputable section

theorem closed_jet_lower (d : Direction) (b : Centre) (K : Type) [Field K] [CharZero K] :
    7 ≤ Module.finrank K (JetRing K b.order ⧸
      jetIdeal (fun _ => (0 : K)) b.order (closedCertificate d b).generators) := by
  let c := closedCertificate d b
  have h := (CertBranchRankSound.proof c (closed_checks d b)).2.2 K (fun _ => 0)
  have hs : (c.order+3).choose 3 = 7+c.rank := by cases d <;> cases b <;> decide
  rw [hs] at h
  have hh := Nat.le_of_add_le_add_right h
  cases d <;> cases b <;> exact hh

end
end QS.NineRowsGenericFibreProof
