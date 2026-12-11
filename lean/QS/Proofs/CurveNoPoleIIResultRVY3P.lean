module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Proofs.CurveNoPoleIIElimination
public import QS.Lib.CurveNoPoleIICompact
public import QS.Proofs.M152ElimRVY3PAccept
public import QS.Data.CurveNoPoleIIReplayData24

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Reindex the compact operands into the 56-letter M152 alphabet.
set_option maxHeartbeats 8000000

private theorem inputF : convertInput [45, 48] 46 Data.M152ElimRVY3P.cert.f = some p825 := by decide +kernel

private theorem inputG : convertInput [45, 48] 46 Data.M152ElimRVY3P.cert.g = some p829 := by decide +kernel

private theorem output : convertElim [45, 48] Data.M152ElimRVY3P.cert.elim = some p833 := by decide +kernel

theorem resultRVY3P (y : ℕ → ℂ) (ha : eval y p825 = 0)
    (hb : eval y p829 = 0) : eval y p833 = 0 := by
  have hz := elim_zero Data.M152ElimRVY3P.cert M152ElimRVY3PAccept.proof (by decide +kernel) (by decide +kernel)
    (projectPoint y [45, 48]) (y 46) ((convertInput_eval y _ _ inputF).symm.trans ha)
    ((convertInput_eval y _ _ inputG).symm.trans hb)
  exact (convertElim_eval y _ output).trans hz

end
end QS.CurveNoPoleIIProof.Replay
