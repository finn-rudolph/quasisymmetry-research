module

public import QS.Data.CertMinorC3

@[expose] public section

namespace QS

open Cert

/-- Witness of `QS.CertMinorSound`: the check fails when one entry is changed so that the minor is singular mod
65521 (one segment), and when one checkpoint datum is changed. -/
def CertMinor_witness_control : Prop :=
  ¬ (minorHead Data.C3.minor161_singular = true ∧
      ∀ k, k ≤ Data.C3.minor161_singular.cps.length → minorSeg Data.C3.minor161_singular k = true) ∧
    ¬ (minorHead Data.C3.minor161_badcp = true ∧
      ∀ k, k ≤ Data.C3.minor161_badcp.cps.length → minorSeg Data.C3.minor161_badcp k = true)

end QS
