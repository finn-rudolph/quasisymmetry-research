module

public import QS.Proofs.MixedArcHigh
public import QS.Proofs.MixedArcMassEnd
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

variable {F : IntermediateField ℝ K}

/-- At w = 0, x has a simple pole and m + i/w, T, DS are regular. -/
theorem simple_fiber_false {i T J g k : K}
    (hfg : ∃ S : Set K, S.Finite ∧ F = IntermediateField.adjoin ℝ S)
    (sf : SimpleFiber v I c w iw m f x y F i T J G g k) : False := sorry

/-- At w = 0, wm has a pole dominating x. -/
theorem mass_fiber_false {d : ℚ}
    (hfg : ∃ S : Set K, S.Finite ∧ F = IntermediateField.adjoin ℝ S)
    (hf : MassFiber v I c w iw m f x y F d) (hd : d ≤ -2) : False := sorry

/-- Choose a place over generic G with w of order one. -/
theorem surface_false (s : System D I c w iw m f x y)
    (hfg : ∃ S : Set K, S.Finite ∧ F = IntermediateField.adjoin ℝ S)
    (h : ClosedArc D I w m f x y F) (ha : ∀ a ∈ F, IsAlgebraic (base I w (x^2+y^2)) a) :
    False := by
  obtain ⟨v,_,hq⟩ := at_zero s h ha
  rcases hq.cases with ⟨i,T,J,G,g,k,sf⟩|⟨d,hf⟩
  · exact simple_fiber_false hfg sf
  · exact mass_fiber_false hfg hf hf.high

theorem exclude (s : System D I c w iw m f x y) : False := by
  obtain ⟨F,hfg,hi,hw,hm,hx,hy,hf,hcl,ha⟩ := s.surface_field s.algebraic_m
  exact surface_false s hfg ⟨hi,hw,hm,hf,hx,hy,hcl⟩ ha

theorem formal : FormalMovingArc := by
  apply formal_of_field
  intro D I c w iw m f x y s
  letI : CharZero (LaurentSeries ℂ) :=
    charZero_of_injective_algebraMap (algebraMap ℂ (LaurentSeries ℂ)).injective
  exact exclude s

end
end QS.RankMixed.MixedArc
