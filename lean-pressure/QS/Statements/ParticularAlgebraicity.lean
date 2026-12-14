module

public import QS.Defs.PressureGerms

@[expose] public section

namespace QS

/-- [158f9204, 40380b5f], X153 theorem, X152 V, X158 A and reviews.
On a moving analytic arc, particular P4 with a finite Fourier value of
particular C₄₃ gives algebraic lower germs. Smooth data give such a subarc. -/
def ParticularAlgebraicity : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), IsPreconnected J → d.RegularOn J →
    d.MovesOn J → d.ParticularThrough J 2 → Pressure.P4 d J →
    Pressure.IsTrigOn (Pressure.C (d.without 3) 4 3) J →
      (d.AnalyticOn J → ∀ s ∈ J, d.LowerAlgebraicAt s) ∧
      ∃ U ⊆ J, U.Nonempty ∧ IsOpen U ∧ IsPreconnected U ∧
        (∀ l ∈ U, deriv d.k l ≠ 0) ∧
        ((∀ l ∈ U, 0 < d.Gc l) ∨ (∀ l ∈ U, d.Gc l = 0)) ∧
        d.AnalyticOn U ∧ ∀ s ∈ U, d.LowerAlgebraicAt s

end QS
