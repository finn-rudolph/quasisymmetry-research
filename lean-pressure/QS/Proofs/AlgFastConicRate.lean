module

public import QS.Proofs.AlgFastConicPrime
public import QS.Proofs.AlgFastConicChart

/-! A change of speed on the Laurent series, compatible with the
integer derivations used in the polynomial calculations. -/

@[expose] public section

namespace QS.Conic20

open ParticularAlg ParticularAlg.EndPoint ParticularAlg.Fast.Branch ActiveClock

noncomputable section

def rate (e : Germ) : Derivation ℂ Germ Germ := relative e⁻¹

theorem rate_apply (e z : Germ) : rate e z = e*laurentD.intDeriv z := by
  rw [rate,relative_apply,div_eq_inv_mul,inv_inv]
  rfl

variable {R : Subalgebra ℂ Germ} {e : Germ} {V : ValuationSubring Germ}

theorem inside {S : Set Germ} (hc : ∀ c, algebraMap ℂ Germ c ∈ V)
    (hs : S ⊆ V) : ∀ z ∈ Algebra.adjoin ℂ S, V.valuation z ≤ 1 := by
  intro z hz
  apply (V.valuation_le_one_iff _).mpr
  induction hz using Algebra.adjoin_induction with
  | mem z hz => exact hs hz
  | algebraMap c => exact hc c
  | add _ _ _ _ ih jh => exact V.toSubring.add_mem ih jh
  | mul _ _ _ _ ih jh => exact V.toSubring.mul_mem ih jh

theorem stable_on {S : Set Germ} (e : Germ) (hg : R = Algebra.adjoin ℂ S)
    (h : ∀ z ∈ S, rate e z ∈ R) : Stable R (rate e) := by
  subst R
  intro z hz
  induction hz using Algebra.adjoin_induction with
  | mem z hz => exact h z hz
  | algebraMap c => rw [(rate e).map_algebraMap]; exact zero_mem _
  | add _ _ _ _ ih jh => rw [map_add]; exact add_mem ih jh
  | mul _ _ hx hy ih jh =>
    rw [(rate e).leibniz,smul_eq_mul,smul_eq_mul]
    exact add_mem (mul_mem hx jh) (mul_mem hy ih)

def restricted (h : Stable R (rate e)) : Derivation ℤ R.toSubring R.toSubring :=
  let f : R.toSubring →+ R.toSubring :=
    ⟨⟨fun a => ⟨_,h _ a.property⟩,Subtype.ext (map_zero (rate e))⟩,
      fun a b => Subtype.ext (map_add (rate e) a.val b.val)⟩
  Derivation.mk' f.toIntLinearMap fun a b => Subtype.ext ((rate e).leibniz a.val b.val)

theorem restricted_apply (h : Stable R (rate e)) (z : R.toSubring) :
    (restricted h z).val = (e • laurentD.intDeriv) z.val := rate_apply e z.val

end

end QS.Conic20
