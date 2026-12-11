module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Proofs.CurveNoPoleIIElimination
public import QS.Lib.CurveNoPoleIICompact
public import QS.Proofs.M152ElimRUzY3PAccept
public import QS.Data.CurveNoPoleIIReplayData25

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Reindex the compact operands into the 56-letter M152 alphabet.
set_option maxHeartbeats 8000000

private theorem inputF : convertInput [48] 45 Data.M152ElimRUzY3P.cert.f = some p839 := by decide +kernel

private theorem inputG : convertInput [48] 45 Data.M152ElimRUzY3P.cert.g = some p849 := by decide +kernel

theorem resultRUzY3P (y : ℕ → ℂ) (ha : eval y p839 = 0)
    (hb : eval y p849 = 0) : elimEval (projectPoint y [48]) Data.M152ElimRUzY3P.cert.elim = 0 := by
  have hz := elim_zero Data.M152ElimRUzY3P.cert M152ElimRUzY3PAccept.proof (by decide +kernel) (by decide +kernel)
    (projectPoint y [48]) (y 45) ((convertInput_eval y _ _ inputF).symm.trans ha)
    ((convertInput_eval y _ _ inputG).symm.trans hb)
  exact hz

end
end QS.CurveNoPoleIIProof.Replay
