module

-- Certificate replay assembled by lean/gen/curve_no_pole_ii_replay.py.
public import QS.Proofs.CurveNoPoleIIUnivariate
public import QS.Proofs.M152ElimgStep0Accept
public import QS.Proofs.CurveNoPoleIIResultR0
public import QS.Proofs.CurveNoPoleIIResultR1

public section
namespace QS.CurveNoPoleIIProof.Replay
open QS.Cert
noncomputable section

-- Align the stored descending eliminant with the ascending gcd operand.
set_option maxHeartbeats 8000000

private theorem align1 : Data.M152Elimr0.cert.elim.reverse = shifted 0 Data.M152ElimgStep0.cert0.P1 := by decide +kernel

private theorem align2 : Data.M152Elimr1.cert.elim.reverse = shifted 0 Data.M152ElimgStep0.cert0.P2 := by decide +kernel

theorem end0 (y : ℕ → ℂ)
    (h1 : elimEval (projectPoint y [28]) Data.M152Elimr0.cert.elim = 0)
    (h2 : elimEval (projectPoint y [28]) Data.M152Elimr1.cert.elim = 0) : False := by
  apply no_common_root Data.M152ElimgStep0.cert0 M152ElimgStep0Accept.proof rfl rfl (y 28)
  · exact terminal_root y 28 0 _ _ align1 (by decide +kernel) (by simp) h1
  · exact terminal_root y 28 0 _ _ align2 (by decide +kernel) (by simp) h2

end
end QS.CurveNoPoleIIProof.Replay
