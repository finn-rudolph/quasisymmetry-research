module

public import QS.Data.CurveNoPoleIJetS6
public import QS.Proofs.ChartNormalizedJets

public section
namespace QS.CurveNoPoleIProof
open Cert Cert.ChartJet TStar

-- The 8901-term sixth jet is checked against the frozen fifth jet and field.
set_option maxHeartbeats 3000000 in
private theorem step_s5 : checkDeriv B 4 comps s5
    (addP (shiftP 64 0 s6) (shiftP (-512) (B+256^5) s5)) = true := by decide +kernel

theorem packed_s6 (k : Constants ℂ) : Packed k s6 s6Den 5 (ChartRows.ringJet k true 6) :=
  packed_next k (j := 5) (d' := s6Den) (by decide +kernel) (by decide +kernel)
    step_s5 (by decide +kernel) (by decide +kernel) (packed_s5 k)

end QS.CurveNoPoleIProof
