module

public import QS.Defs.IsGerm
public import Mathlib.FieldTheory.IsAlgClosed.Basic

@[expose] public section

namespace QS

open TStar

/-- `swarm/M176/b400eeac_place.md` §§5–6, Lemmas A and I (`swarm/M176/K4_sheet.md` §2.3, G2; [58f63063] (ii)).
The constant coefficient X of the bounded centre in a type-(ii) germ satisfies 2X² = h_F. -/
def GermTypeIIFirst : Prop :=
  ∀ k : Constants ℂ,
    ∀ (K : Type*) [Field K] [Algebra ℂ K] [IsAlgClosed K]
      (ψ : ChartRing →ₐ[ℂ] LaurentSeries K) (V : LaurentSeries K), IsGerm k ψ V →
      let ord : ChartRing → WithTop ℤ := fun f => (ψ f).orderTop
      0 ≤ ord (xMean k) → 0 ≤ ord (coord .c - coord .d) → ord (ell k) < 0 →
      2 • ord (ell k) + ord (coord .t) = 0 → 0 < ord (coord .t * ell k ^ 2 + 1) →
        2 * ((ψ (xMean k)).coeff 0) ^ 2 = algebraMap ℂ K k.hF

end QS
