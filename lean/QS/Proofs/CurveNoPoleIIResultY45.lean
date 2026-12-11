module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Proofs.CurveNoPoleIIElimination
public import QS.Lib.CurveNoPoleIICompact
public import QS.Proofs.M152ElimY45Accept
public import QS.Data.CurveNoPoleIIReplayData16

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Reindex the compact operands into the 56-letter M152 alphabet.
set_option maxHeartbeats 8000000

private theorem inputF : convertInput [28, 29] 23 Data.M152ElimY45.cert.f = some p765 := by decide +kernel

private theorem inputG : convertInput [28, 29] 23 Data.M152ElimY45.cert.g = some p757 := by decide +kernel

private theorem output : convertElim [28, 29] Data.M152ElimY45.cert.elim = some p768 := by decide +kernel

theorem resultY45 (y : ℕ → ℂ) (ha : eval y p765 = 0)
    (hb : eval y p757 = 0) : eval y p768 = 0 := by
  have hz := elim_zero Data.M152ElimY45.cert M152ElimY45Accept.proof (by decide +kernel) (by decide +kernel)
    (projectPoint y [28, 29]) (y 23) ((convertInput_eval y _ _ inputF).symm.trans ha)
    ((convertInput_eval y _ _ inputG).symm.trans hb)
  exact (convertElim_eval y _ output).trans hz

end
end QS.CurveNoPoleIIProof.Replay
