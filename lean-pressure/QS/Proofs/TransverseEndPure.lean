module

public import QS.Proofs.TransverseEndTrial
public import QS.Proofs.TransverseEndConvert
public import QS.Proofs.TransverseInvRoot
public import QS.Proofs.TransverseEndQuadratic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Find the pure profile at any place with the specified slope. Mixing with the third root is ruled out by the coefficient e alone. -/

@[expose] public section

namespace QS.RankTransverse.V

open QS.MomentField

noncomputable section

variable {F E : Type*} [Field F] [Field E] [Algebra ℝ F] [CharZero F] [CharZero E]
variable {o : F → ℚ} {K x y : F} {a b : ℚ} {A B : E}

variable [CharZero LField] {z : Jet LField} {g : LField → ℚ} {v : LField} {r : ℝ}

theorem Path.purePoint (h : Path z) (ho : Over g) (hk : g z.K < 0)
    (a : LinearEnd z g r) (w : Oriented z g r v) :
    ∃ (E : Type) (_ : Field E) (_ : CharZero E) (s : Scale g z.K E) (J : LField) (Y : E),
      PurePoint z s J Y r := by
  let J := algebraMap ℂ LField Complex.I
  have hj : J^2 = -1 := by dsimp [J]; rw [← map_pow,Complex.I_sq,map_neg,map_one]
  obtain ⟨u,θ,σ,p⟩ := h.at_end hj ho hk.ne
  obtain ⟨E,f,c,s,Y,_,k,m,d⟩ := p.infinityScale hk
  obtain ⟨n,e⟩ := w.head ho
  have t := d.linear h.toCorrect k m (fun q => w.pole.not_ge (e ▸ q.resolve_left n)) hj
  obtain ⟨T,b⟩ := t.of_first h.toCorrect le_rfl
  rcases t.roots h.toCorrect b with ⟨rfl,y,sq,ey,_⟩|⟨_,_,ey,_⟩
  · have i : y=r := by linarith [a.1]
    subst y
    exact ⟨E,f,c,s,J,Y,t,b,sq⟩
  rcases a with ⟨e,⟨rfl,_⟩|⟨rfl,_⟩,_⟩ <;> linarith

end

end QS.RankTransverse.V
