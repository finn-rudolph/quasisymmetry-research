module

public import QS.Statements.ForceFreeProfile_witness
import QS.Proofs.ForceFreeExampleFilling

/-! Proof of the force-free witness (lane M199). The realization is the field of
`statements/ForceFreeProfile.md`, Witnesses, divided by 4 so that it is `e_φ` on the core:
`B = (1/4) ∇s × ∇φ + √(1 - 2s) ∇φ` with `s = (q - 1)² + 4 (2 - q) z²` on `U = {q < 2, s < 1/4}`,
`Γ` the unit circle, `I = (0, 1/4)`, `p = 0` and `μ = -4/√(1 - 2s)` (the English `-16/H(s)`).
See `QS.ForceFreeExample` in `QS/Proofs/ForceFreeExample*.lean`. -/

open QS.ForceFreeExample QS.FillingExample in
public theorem QS.ForceFreeProfile_witness.proof : QS.ForceFreeProfile_witness :=
  ⟨dom, Γ, field, lab, I, mult, isAngularFilling_ff, force_free_ff, mult_varies⟩
