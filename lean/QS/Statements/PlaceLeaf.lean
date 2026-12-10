module

public import QS.Defs.Places
public import Mathlib.RingTheory.LaurentSeries

@[expose] public section

namespace QS

open TStar

/-- `swarm/M176/b400eeac_place.md` §3, Lemma L (clause L of [b3997828] as proposed in M176 REVIEW §3),
and `swarm/M176/REVIEW.md` §2 item 2.
A transversal valuation trivial on ℂ embeds the differential field into Laurent series over
its residue field, preserving order, reduction and the chosen parameter. -/
def PlaceLeaf : Prop :=
  ∀ (F : Type) [Field F] [Algebra ℂ F] (δ : Derivation ℂ F F)
    (ν : AddValuation F (WithTop ℤ)), (∀ c : ℂ, c ≠ 0 → ν (algebraMap ℂ F c) = 0) →
    ∀ s : ℤ, IsTransversal ν δ s → ∀ p : F, ν p = 1 →
      ∃ Ψ : F →+* LaurentSeries (ResField ν), Function.Injective Ψ ∧
        (∀ c : ℂ, ∃ g : valRing ν, (g : F) = algebraMap ℂ F c ∧
          Ψ (algebraMap ℂ F c) = HahnSeries.single (0 : ℤ) (resMap ν g)) ∧
        Ψ p = HahnSeries.single 1 1 ∧ (∀ f : F, (Ψ f).orderTop = ν f) ∧
        (∀ g : valRing ν, (Ψ (g : F)).coeff 0 = resMap ν g) ∧
        (Ψ (δ p)).orderTop = ((s + 1 : ℤ) : WithTop ℤ) ∧
        ∀ f : F, Ψ (δ f) = Ψ (δ p) * LaurentSeries.derivative (ResField ν) (Ψ f)

end QS
