module

public import QS.Statements.CurveNoPoleII
public import QS.Proofs.CurveNoPoleIINormalForm
import QS.Proofs.CurveNoPoleIIFinite
import QS.Proofs.CurveNoPoleIIFieldZeros
import QS.Proofs.CurveNoPoleIIZeros0
import QS.Proofs.CurveNoPoleIIZeros1
import QS.Proofs.CurveNoPoleIIZeros2
import QS.Proofs.CurveNoPoleIIZeros5
import QS.Proofs.CurveNoPoleIIZeros7

namespace QS
open TStar CurveNoPoleIIProof

namespace CurveNoPoleIIProof

private theorem initial_of_canonical {k : Constants ℂ} (c : Canonical k) (hk : k.dl * k.hF ≠ 0) :
    Initial (letters c) := by
  obtain ⟨hv,hh⟩ := first_coefficients c
  have hf := right_ne_zero_of_mul hk
  refine ⟨left_ne_zero_of_mul hk,?_,hv,hh.symm,da_zeros c,dv_zeros c,de_zeros c,
    r0_zeros c,r1_zeros c,r2_zeros c,r5_zeros c,r7_zeros c⟩
  change (c.φ (xMean k)).coeff 0 ≠ 0
  intro h
  exact hf (by simpa [h] using hh.symm)

/-- The coefficient contradiction holds for every formal germ in the canonical
type-II chart satisfying the frozen guard. -/
public theorem canonical_impossible {k : Constants ℂ} (c : Canonical k) (hk : k.dl * k.hF ≠ 0) :
    False := Replay.finite (initial_of_canonical c hk)

end CurveNoPoleIIProof

public theorem CurveNoPoleII.proof : CurveNoPoleII := by
  intro k hk I hi hj hd hm ht ν hν
  dsimp only
  intro hp hx hy hr
  obtain ⟨c⟩ := canonical_of_place k I hi hj hd hm ht ν hν hp hx hy hr
  exact canonical_impossible c hk

end QS
