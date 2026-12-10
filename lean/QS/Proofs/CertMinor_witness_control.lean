module

public import QS.Statements.CertMinor_witness_control

namespace QS

open Cert

private theorem singular_seg0 : minorSeg Data.C3.minor161_singular 0 = false := by decide +kernel

private theorem badcp_seg0 : minorSeg Data.C3.minor161_badcp 0 = false := by decide +kernel

public theorem CertMinor_witness_control.proof : CertMinor_witness_control :=
  ⟨fun h => Bool.false_ne_true (singular_seg0.symm.trans (h.2 0 (Nat.zero_le _))),
    fun h => Bool.false_ne_true (badcp_seg0.symm.trans (h.2 0 (Nat.zero_le _)))⟩

end QS
