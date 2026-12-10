module

public import QS.Statements.CertMinor_witness_accept

namespace QS

open Cert

/-! One theorem per segment: the kernel's memory grows within a declaration (M173, REVIEW verdict 9). -/

private theorem minor161_head : minorHead Data.C3.minor161 = true := by decide +kernel

private theorem minor161_seg0 : minorSeg Data.C3.minor161 0 = true := by decide +kernel

private theorem minor161_seg1 : minorSeg Data.C3.minor161 1 = true := by decide +kernel

public theorem CertMinor_witness_accept.proof : CertMinor_witness_accept := by
  refine ⟨minor161_head, fun k hk => ?_⟩
  have hl : Data.C3.minor161.cps.length = 1 := rfl
  rw [hl] at hk
  rcases (by omega : k = 0 ∨ k = 1) with rfl | rfl
  · exact minor161_seg0
  · exact minor161_seg1

end QS
