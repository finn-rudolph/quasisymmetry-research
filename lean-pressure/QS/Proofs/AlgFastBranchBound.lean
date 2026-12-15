module

public import QS.Proofs.AlgFastBranchResidue
public import QS.Proofs.AlgFastBranchTransfer
import Mathlib.Tactic.Ring

/-! Apply the common pole estimate directly in the original place,
before specializing the scaled derivative. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch

open MomentField LaurentSeries

noncomputable section

namespace Place

variable {k G x y : Germ} (v : Place k G)

def V : ValuationSubring Germ where
  carrier := {x | OrdGe v.o x 0}
  zero_mem' := OrdGe.zero _
  one_mem' := OrdGe.of_eq v.order.one
  neg_mem' := v.order.ge_neg
  add_mem' := v.order.ge_add
  mul_mem' := fun hx hy => (v.order.ge_mul hx hy).mono (by norm_num)
  mem_or_inv_mem' := by
    intro x
    by_cases h : x = 0
    · exact .inl (.inl h)
    rcases le_total 0 (v.o x) with h'|h'
    · exact .inl (.inr h')
    exact .inr (.inr (by rw [v.order.inv h]; exact neg_nonneg.mpr h'))

theorem small_iff : v.Small x ↔ v.V.valuation x < 1 := by
  by_cases hx : x = 0
  · rw [hx,map_zero]; exact iff_of_true (.inl rfl) zero_lt_one
  have hn := inv_ne_zero hx
  have hv := (map_ne_zero_iff v.V.valuation).mpr hx
  rw [← one_lt_inv₀ (zero_lt_iff.mpr hv),← map_inv₀,← not_le,
    v.V.valuation_le_one_iff]
  change x = 0 ∨ 0 < v.o x ↔ ¬ (x⁻¹ = 0 ∨ 0 ≤ v.o x⁻¹)
  rw [v.order.inv hx]
  simp [hx,hn]

variable {v}

theorem At.bounded {a : ℂ} (h : v.At x a) : OrdGe v.o x 0 := by
  have hh : v.Small (x-algebraMap ℂ Germ a) := h
  simpa only [sub_add_cancel] using v.order.ge_add hh.bounded
    (v.bounded ((base k).algebraMap_mem a))

theorem At.zero {a : ℂ} (h : v.At x a) (hx : v.Small x) : a = 0 := by
  have he := hx.sub h
  rw [sub_sub_cancel] at he
  exact (map_eq_zero_iff _ (algebraMap ℂ Germ).injective).mp
    (he.unique ((base k).algebraMap_mem a))

theorem scaled {N c H : Germ} (hv : PoleBound N) (hc : v.Small c)
    (hh : OrdGe v.o H 0) (hf : OrdGe v.o (H*N) 0) :
    v.Small (H*(c*derivative ℂ N)) := by
  rw [mul_left_comm,v.small_iff]
  exact scaled_small hv v.V.valuation
    (fun a => (v.V.valuation_le_one_iff _).mpr (v.bounded ((base k).algebraMap_mem a)))
    (v.small_iff.mp hc) ((v.V.valuation_le_one_iff _).mpr hh)
    ((v.V.valuation_le_one_iff _).mpr hf)

end Place

variable {w : Polar} {v : Place w.k w.G} {N : Germ}

structure Leading (w : Polar) (v : Place w.k w.G) (N : Germ) (a f : ℂ) : Prop where
  top : v.At (w.c^7*N) f
  diff : v.At (w.c^7*w.D N) (7*a*f)

theorem Leading.zero {a f : ℂ} (l : Leading w v N a f)
    (hv : PoleBound N) (hc : v.Small w.c) : 0 + 7*a*f = 0 := by
  rw [zero_add]
  apply l.diff.zero
  rw [w.apply]
  exact Place.scaled hv hc (by simpa using v.order.ge_pow hc.bounded 7) l.top.bounded

end

end QS.ParticularAlg.Fast.Branch
