module

public import QS.Defs.IsGerm
public import Mathlib.FieldTheory.IsAlgClosed.Basic

@[expose] public section

namespace QS

open TStar

/-- `swarm/M176/K4_sheet.md` §2.3, G1 [58f63063], with `swarm/M176/REVIEW.md` §2 items 3–4.
On a germ with bounded centre and polar ℓ, tℓ² has residue −1 and the spin is bounded. -/
def GermCellII : Prop :=
  ∀ k : Constants ℂ, k.dl * k.hF ≠ 0 →
    ∀ (K : Type*) [Field K] [Algebra ℂ K] [IsAlgClosed K]
      (ψ : ChartRing →ₐ[ℂ] LaurentSeries K) (V : LaurentSeries K), IsGerm k ψ V →
      let ord : ChartRing → WithTop ℤ := fun f => (ψ f).orderTop
      0 ≤ ord (xMean k) → ord (ell k) < 0 →
        2 • ord (ell k) + ord (coord .t) = 0 ∧
        0 < ord (coord .t * ell k ^ 2 + 1) ∧ 0 ≤ ord (spin k)

end QS
