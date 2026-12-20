module

public import QS.Defs.IsodynamicJoin

@[expose] public section

namespace QS

def IsodynamicZeroPairingJoin : Prop :=
  ∀ d : IsoJoin, d.Valid → d.A d.t₀ = 0 →
    ∀ D : Set ℝ, IsBandInterval d.I D → d.t₀ ∈ D → d.Collar D

end QS
