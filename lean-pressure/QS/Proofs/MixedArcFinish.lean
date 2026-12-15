module

public import QS.Proofs.MixedArcHigh
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/-! Final dimension reduction for companion 14. The remaining surface has independent w and G. -/

@[expose] public section

namespace QS.RankMixed.MixedArc

open QS.RankOne QS.MomentField QS.MixedArc

noncomputable section

variable {K : Type*} [Field K] [CharZero K] [Algebra ℝ K]

variable {v : Place K} {I L N w G iw m f x y : K} {D : K → K} {c : Profile}

/-- High-angle projection chart. Here L = w/G, N = G/m² are independent
and have order zero, while ord m = −1. The two components of the angular
vector have cancelling poles of the same order d < −1. -/
theorem high_projection_false {d : ℚ} (h : HighProjection v I L N c w iw m f x y d) :
    False := h.impossible

/-- The independent pair w, G generates a field over which m is algebraic. -/
theorem System.algebraic_m (s : System D I c w iw m f x y) :
    IsAlgebraic (base I w (x^2+y^2)) m := by
  by_contra hm
  obtain ⟨v,L,N,d,_,h⟩ := high_projection s hm
  exact high_projection_false h

/-- X157/lsurface. The field is stable under D and algebraic over the
independent pair. This chart needs no projection or curve argument. -/
theorem surface_false (s : System D I c w iw m f x y)
    (hw : Transcendental (IntermediateField.adjoin ℝ ({I} : Set K)) w)
    (hg : Transcendental (coeff I w) (x^2+y^2))
    {F : IntermediateField ℝ K} (hfg : ∃ S : Set K, S.Finite ∧ F = IntermediateField.adjoin ℝ S)
    (h : ClosedArc D I w m f x y F) (ha : ∀ a ∈ F, IsAlgebraic (base I w (x^2+y^2)) a) :
    False := sorry

theorem exclude (s : System D I c w iw m f x y) : False := by
  obtain ⟨F,hfg,hi,hw,hm,hx,hy,hf,hcl,ha⟩ := s.surface_field s.algebraic_m
  exact surface_false s s.trans_w s.norm_trans hfg ⟨hi,hw,hm,hf,hx,hy,hcl⟩ ha

theorem formal : FormalMovingArc := by
  apply formal_of_field
  intro D I c w iw m f x y s
  letI : CharZero (LaurentSeries ℂ) :=
    charZero_of_injective_algebraMap (algebraMap ℂ (LaurentSeries ℂ)).injective
  exact exclude s

end
end QS.RankMixed.MixedArc
