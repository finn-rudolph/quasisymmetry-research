module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Proofs.CurveNoPoleIIElimination
public import QS.Lib.CurveNoPoleIICompact
public import QS.Proofs.M152Elimr0Accept
public import QS.Data.CurveNoPoleIIReplayData16

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Reindex the compact operands into the 56-letter M152 alphabet.
set_option maxHeartbeats 8000000

private theorem inputF : convertInput [28] 29 Data.M152Elimr0.cert.f = some p755 := by decide +kernel

private theorem inputG : convertInput [28] 29 Data.M152Elimr0.cert.g = some p761 := by decide +kernel

theorem resultr0 (y : ℕ → ℂ) (ha : eval y p755 = 0)
    (hb : eval y p761 = 0) : elimEval (projectPoint y [28]) Data.M152Elimr0.cert.elim = 0 := by
  have hz := elim_zero Data.M152Elimr0.cert M152Elimr0Accept.proof (by decide +kernel) (by decide +kernel)
    (projectPoint y [28]) (y 29) ((convertInput_eval y _ _ inputF).symm.trans ha)
    ((convertInput_eval y _ _ inputG).symm.trans hb)
  exact hz

end
end QS.CurveNoPoleIIProof.Replay
