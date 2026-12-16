module

public import QS.Proofs.AlgFastConicResidue
public import QS.Proofs.AlgFastConicGround
public import QS.Proofs.AlgFastConicScale
import Mathlib.Tactic.NormNum

/-! A direction with only the coordinate of weight two nonzero
is impossible. This is purely a consequence of the quartic and
needs no derivative on the square-root cover. -/

@[expose] public section

namespace QS.Conic20

open ParticularAlg ActiveClock ActiveClock.Polar IndependentClock MomentField
  IndependentClock.Pole.Formula

noncomputable section

variable {K : Type} [Field K] {x : ℕ → K} {e : K}

theorem order_one : ∀ i ∈ Slice.weights, Shell.order i = 1 := by decide +kernel

theorem on_rates {R : Subring K}
    (hs : ∀ i ∈ slow, x i ∈ R) (hz : x 43 ∈ R)
    (hu : ∀ i ∈ Slice.weights, e*x i ∈ R) (hw : e^2*x 42 ∈ R) :
    Contains R (Shell.point e x) rates := by
  intro i hi
  by_cases hm : i ∈ Slice.weights
  · rw [Shell.point,order_one _ hm,pow_one]; exact hu _ hm
  by_cases h42 : i = 42
  · subst i; exact hw
  have hh : ∀ i ∈ rates, i ∉ Slice.weights → i ≠ 42 →
      Shell.order i = 0 ∧ (i = 43 ∨ i ∈ slow) := by decide +kernel
  obtain ⟨ho,hg⟩ := hh _ hi hm h42
  rw [Shell.point,ho,pow_zero,one_mul]
  exact hg.elim (fun h => h.symm ▸ hz) (hs _)

theorem pure_quartic [CharZero K] (hr : value x Shell.quartic = 0)
    (hu : ∀ i ∈ Slice.weights, x i = 0) : x 42^2 = 0 := by
  have h4 := hu 4 (by decide)
  have h5 := hu 5 (by decide)
  have h12 := hu 12 (by decide)
  have h40 := hu 40 (by decide)
  have h41 := hu 41 (by decide)
  norm_num [Shell.quartic,Shell.cubic,Shell.quadratic,Shell.mixed,Shell.base,Shell.p,
    Pole.Formula.x,t,a,b,s,add,mul,value,h4,h5,h12,h40,h41] at hr
  simpa using hr

theorem pure [CharZero K] {o : K → ℚ} (ho : IsOrder o)
    (j : ℂ →+* K) (hj : ∀ c, OrdGe o (j c) 0)
    (h : Identities x) (hs : ∀ i ∈ slow, OrdGe o (x i) 0)
    (hz : Higher o (x 43) 0) (he : Higher o e 0)
    (hu : ∀ i ∈ Slice.weights, Higher o (e*x i) 0)
    (hw : e^2*x 42 = 1) : False := by
  let R := ho.valuationSubring.toSubring
  let r : R := ⟨e,ho.mem_valuationSubring.mpr he.ge⟩
  have hr : Contains R (Shell.point r.val x) rates :=
    on_rates (fun i hi => ho.mem_valuationSubring.mpr (hs i hi))
      (ho.mem_valuationSubring.mpr hz.ge) (fun i hi => ho.mem_valuationSubring.mpr (hu i hi).ge) (hw.symm ▸ R.one_mem)
  have hc : (24:K)⁻¹ ∈ R := by
    have hh : j (24⁻¹) ∈ R := ho.mem_valuationSubring.mpr (hj _)
    rwa [map_inv₀,map_ofNat] at hh
  obtain ⟨y,l⟩ := Shell.lift_of (h.extend hc hr)
  obtain ⟨F,_,_,π,hπ,_⟩ := residue_field ho j hj
  let := charZero_of_injective_algebraMap (algebraMap ℂ F).injective
  have h0 : π (y 43) = 0 := by
    rw [hπ,l 43 (by decide),Shell.point,show Shell.order 43 = 0 by decide,pow_zero,one_mul]
    exact hz
  have hk : Shell.Kill π r y := ⟨(hπ _).mpr he,by rw [h0,zero_mul],
    by rw [h0,zero_mul],by rw [h0,zero_mul]⟩
  have q := h.equations l hk (fun n hn => isUnit_iff_ne_zero.mpr (Nat.cast_ne_zero.mpr hn))
  have hh (i : ℕ) (hi : i ∈ Slice.weights) : (π ∘ y) i = 0 := by
    have hv : ∀ i ∈ Slice.weights, i ∈ quad := by decide
    rw [Function.comp_apply,hπ,l i (hv _ hi),Shell.point,order_one _ hi,pow_one]
    exact hu _ hi
  have ht := pure_quartic q.quartic hh
  have hw' : y 42 = 1 := Subtype.ext ((l 42 (by decide)).trans hw)
  simp [hw'] at ht

end

end QS.Conic20
