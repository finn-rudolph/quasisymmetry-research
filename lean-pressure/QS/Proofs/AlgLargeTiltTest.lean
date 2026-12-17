module

public import QS.Proofs.AlgLargeTiltParticular
public import QS.Proofs.AlgLargeTiltInputs

/-! The actual chart input to the large-tilt test of 20. -/

public section

namespace QS.ParticularAlg.Fast.Branch.LargeTilt

variable {d : PressureData} {J : Set ℝ} {s : ℝ}

/-- X304. Use QS.ParticularAlg.Fast.Branch.largeTiltReady h hx. -/
theorem prepared (h : Chart d J s) (hx : (polar h).X ≠ 0) :
    QS.LargeTilt.Prepared (raw (polar h)) := sorry

end QS.ParticularAlg.Fast.Branch.LargeTilt
