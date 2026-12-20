module

public import QS.Defs.IsodynamicJoin

@[expose] public section

namespace QS

/-- B4.4b, M280 B4.4 §2, M181 Theorem 1 and companion 34 [f78b2eda].
At zero pairing, flat agreement on an isodynamic join gives a two-sided
rotation collar with no order assumption. -/
def IsodynamicZeroPairingJoin : Prop :=
  ∀ d : IsoJoin, d.Valid → d.A d.t₀ = 0 →
    ∀ D : Set ℝ, IsBandInterval d.I D → d.t₀ ∈ D → d.Collar D

end QS
