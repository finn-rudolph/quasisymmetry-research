module

public import QS.Defs.IsodynamicJoin

@[expose] public section

namespace QS

/-- B4.4c, M280 B4.4 §§2,4, M181 Theorem 2 and M287 §1.3 A1 [f78b2eda].
At nonzero pairing and finite transverse order, flat agreement gives a
two-sided rotation collar. The given translation includes the joining torus. -/
def IsodynamicNonzeroPairingJoin : Prop :=
  ∀ d : IsoJoin, d.Valid → d.A d.t₀ ≠ 0 →
    ∀ (X : ℝ → ℝ × ℝ → E3) (M N : ℤ),
      IsFamilyTranslation d.V d.B d.s d.I X M N d.Φ d.K →
      (∃ n, ¬ HasFluxStrengthJet d.B X d.t₀ n) →
        ∀ D : Set ℝ, IsBandInterval d.I D → d.t₀ ∈ D → d.Collar D

end QS
