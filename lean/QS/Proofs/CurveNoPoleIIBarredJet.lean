module

public import QS.Proofs.ChartNormalizedJets
public import QS.Data.CurveNoPoleIIBarredJet

@[expose] public section
namespace QS.CurveNoPoleIIProof

open Cert Cert.ChartJet TStar

noncomputable section

-- The fifth jet has 2,726 terms, and the check differentiates its full numerator.
set_option maxHeartbeats 4000000 in
theorem sixthBarred_check : checkDeriv B 4 comps s5
    (addP (shiftP 64 0 sixthBarred) (shiftP (-512) (B + 256^5) s5)) = true := by
  decide +kernel

theorem sixthBarred_packed (k : Constants ℂ) :
    Packed k sixthBarred sixthDen 5 (ChartRows.ringJet k true 6) := by
  exact packed_next k (j := 5) (fac := 64) (by decide +kernel) (by decide) sixthBarred_check
    (by decide +kernel) (by decide +kernel) (packed_s5 k)

end
end QS.CurveNoPoleIIProof
