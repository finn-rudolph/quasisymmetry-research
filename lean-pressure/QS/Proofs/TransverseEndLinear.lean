module

public import QS.Proofs.TransverseEndQuadratic
public import QS.Proofs.TransverseEndMixTrial
public import QS.Proofs.TransverseEndMixRemove
public import QS.Proofs.TransverseInvPath
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Translate the linear profile calculation and isolate the mixed profile's higher-order obstruction. -/

@[expose] public section

namespace QS.RankTransverse.V

open QS.MomentField

noncomputable section

variable {F E : Type*} [Field F] [Field E] [Algebra ℝ F] [CharZero F] [CharZero E]
variable {o : F → ℚ} {K x y : F} {a b : ℚ} {A B : E}

variable [CharZero LField] {z : Jet LField} {o' : LField → ℚ}
variable {s : Scale o' z.K E} {J u : LField} {θ σ : ℚ} {Y T : E}

/-- The mixed case has a nonzero spin of order k. Its first three
correction equations are needed even for the leading-profile test. -/
theorem Growing.mixed_excluded (w : Growing z s J 1 Y) (h : Path z)
    (p : PlaceData z o' J u θ σ) (hk : o' z.K < 0)
    (scale : s.m = -o' z.K/2) (pi0 : z.c.higher 1 3 = z.c.e*z.c.j/4)
    (t : s.Top z.T 1 T) (r : MixedRoot z Y T) : False := by
  obtain ⟨g⟩ := complexChart s p.imag h.toFlow
  obtain ⟨y,q,e,h2⟩ := r
  have a : (T/Y)^2 = -119795/3711 := by rw [div_pow,y,q];norm_num
  obtain ⟨S,hs,eq⟩ := g.liftSquare _ a
  obtain ⟨d,v,l⟩ := mixedTrial z S hs e pi0 h2
  have f : MixPoint z s J Y g d.S := by
    refine ⟨w,?_,y⟩
    rw [v,eq,mul_div_cancel₀ _ w.nz]
    exact t
  exact Mix.impossible l (f.test h.toCorrect l) pi0 h2

theorem PlaceData.linearLimit (p : PlaceData z o' J u θ σ) (h : Path z)
    (hk : o' z.K < 0) (x : ¬ OrdGe o' z.X 0) : ∃ y : ℝ, LinearEnd z o' y := by
  obtain ⟨E,f,c,s,Y,m,k,n,d⟩ := p.infinityScale hk
  have w := d.linear h.toCorrect k n x p.imag
  obtain ⟨T,t⟩ := w.of_first h.toCorrect le_rfl
  rcases w.roots h.toCorrect t with ⟨_,y,r⟩|r
  · exact ⟨y,r.linearEnd w h.toCorrect⟩
  exact (w.mixed_excluded h p hk m (w.crossProfile h.toCorrect le_rfl) t r).elim

end

end QS.RankTransverse.V
