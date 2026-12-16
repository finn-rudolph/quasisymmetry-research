module

public import QS.Proofs.TransverseEndFast
public import QS.Proofs.TransverseEndSetup
public import QS.Proofs.TransverseInvPath
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Translate the fast leading test back into the ambient order. In particular L²/K has residue −1/4. -/

@[expose] public section

namespace QS.RankTransverse.V

open QS.MomentField

noncomputable section

variable {F E : Type*} [Field F] [Field E] [Algebra ℝ F] [CharZero F] [CharZero E]
variable {o : F → ℚ} {K x y : F} {a b : ℚ} {A B : E}

variable {z : Jet F} {J u : F} {θ σ : ℚ}

def FastLead (z : Jet F) (o : F → ℚ) (θ : ℚ) : Prop :=
  OrdGe o z.X 0 ∧ OrdGe o z.T 0 ∧ θ = -o z.K/2 ∧
    Higher o (z.r*(z.p-z.X)^2-algebraMap ℝ F (-1/4)) 0

theorem PlaceData.fast_lead (d : PlaceData z o J u θ σ) (h : Correct z) (hk : o z.K < 0)
    (x : OrdGe o z.X 0) (l : ¬ OrdGe o (z.p-z.X) 0) : FastLead z o θ := by
  obtain ⟨E,f,c,s,Y,m,k,n,w⟩ := d.infinityScale hk
  obtain ⟨X,v⟩ := s.coeffAtZero x
  have pt : 0 < θ := by
    by_contra! a
    exact l (Or.inr (by rw [d.speed_order hk.ne]; linarith))
  obtain ⟨e,y,t⟩ := w.fast h k n (div_pos pt s.pos) v d.imag
  have eq : θ = s.m := by simpa using (div_eq_iff s.pos.ne').mp e
  refine ⟨x,t,eq.trans m,?_⟩
  apply Scale.Top.lin s k ((w.speedInf k).change e) h.unit
  rw [map_div₀,map_neg,map_one,map_ofNat]
  linear_combination y/4

end

end QS.RankTransverse.V
