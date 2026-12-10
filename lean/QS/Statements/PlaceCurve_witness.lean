module

public import QS.Defs.Places

@[expose] public section

namespace QS

open TStar

/-- Witness for `QS.PlaceCurve`: a moving `D`-stable prime of transcendence degree 1 with a place.
Expected at all fourteen constants zero, with the ideal (a, η, c − d, u − v, 2c + u, 4tu² + 1) of the
scaling orbit (t, c, d, a, u, v, η) = (−1/(4λ²), −λ/2, −λ/2, 0, λ, λ, 0) (M174 REVIEW §3). -/
def PlaceCurve_witness : Prop :=
  ∃ (k : Constants ℂ) (I : Ideal ChartRing), I.IsPrime ∧ IsDStable k I ∧ Moving k I ∧
    trdegMod I = 1 ∧ ∃ ν : AddValuation (FunctionField I) (WithTop ℤ), IsPlace ν

end QS
