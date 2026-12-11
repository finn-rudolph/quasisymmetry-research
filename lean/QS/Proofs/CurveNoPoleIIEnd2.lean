module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Proofs.CurveNoPoleIIUnivariate
public import QS.Proofs.M152ElimgStep2Accept
public import QS.Proofs.CurveNoPoleIIResultRUY3PY34
public import QS.Proofs.CurveNoPoleIIResultRUY3PY45

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Align the stored descending eliminant with the ascending gcd operand.
set_option maxHeartbeats 8000000

private theorem align1 : Data.M152ElimRUY3PY34.cert.elim.reverse = shifted 5 Data.M152ElimgStep2.cert0.P1 := by decide +kernel

private theorem align2 : Data.M152ElimRUY3PY45.cert.elim.reverse = shifted 7 Data.M152ElimgStep2.cert0.P2 := by decide +kernel

theorem end2 (y : ℕ → ℂ) (hw : y 48 ≠ 0)
    (h1 : elimEval (projectPoint y [48]) Data.M152ElimRUY3PY34.cert.elim = 0)
    (h2 : elimEval (projectPoint y [48]) Data.M152ElimRUY3PY45.cert.elim = 0) : False := by
  apply no_common_root Data.M152ElimgStep2.cert0 M152ElimgStep2Accept.proof rfl rfl (y 48)
  · exact terminal_root y 48 5 _ _ align1 (by decide +kernel) (pow_ne_zero _ hw) h1
  · exact terminal_root y 48 7 _ _ align2 (by decide +kernel) (pow_ne_zero _ hw) h2

end
end QS.CurveNoPoleIIProof.Replay
