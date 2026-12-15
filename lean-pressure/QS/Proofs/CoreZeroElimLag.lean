module

public import QS.Proofs.CoreZeroElimNatural
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Track a first derivative carrying one small coefficient. A derivative hitting that coefficient costs the preceding jet instead. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {n : ℕ} {f g : F} {a : C} {X : VF}

/-- Small coefficients may lose their smallness after differentiation. -/
structure Small (b : Background) (a : C) : Prop where
  sm : Sm b a
  bound : Bound b (fixed a) (fixed (size b.Ψ))

def scale (b : Background) (n : ℕ) : Weight := fun z x => b.jets n z x * size b.Ψ x
def cost (b : Background) (n : ℕ) : Weight := scale b (n+1) + b.jets n

theorem Small.price (s : Small b a) (h : Row b n f) :
    Bound b (fixed a*f) (scale b n) := by
  obtain ⟨M,p,q⟩ := s.bound
  obtain ⟨N,r,t⟩ := h.jets
  refine ⟨N*M,by positivity,?_⟩
  filter_upwards [q,t] with x hx tx z
  rw [Pi.mul_apply,Pi.mul_apply,norm_mul,mul_comm ‖fixed a z x‖]
  exact (mul_le_mul (tx z) (hx z) (norm_nonneg _) (mul_nonneg r.le (jet_pos _ _ _ _))).trans_eq
    (by unfold scale fixed; ring)

theorem cost_scale (b : Background) (n : ℕ) (z x : E3) :
    scale b (n+1) z x ≤ cost b n z x :=
  le_add_of_nonneg_right (jet_pos b n z x)

theorem cost_jets (b : Background) (n : ℕ) (z x : E3) :
    b.jets n z x ≤ cost b n z x :=
  le_add_of_nonneg_left (mul_nonneg (jet_pos _ _ _ _) (add_nonneg (norm_nonneg _) (norm_nonneg (fderiv ℝ (fderiv ℝ b.Ψ) x))))

theorem act_mul {h : F} (p : Sm b a) (q : Smooth b h) (X : VF) :
    Same b (act X (fixed a*h)) (fixed a*act X h + fixed (D X a)*h) := by
  filter_upwards [p.df,q] with x hx qx z
  refine (diff_mul hx ((qx z).differentiableAt (by simp)) (X x)).trans ?_
  simp only [fixed,act,Pi.add_apply,Pi.mul_apply,D,mul_comm]

theorem act_sub (p : Smooth b f) (q : Smooth b g) (X : VF) :
    Same b (act X (f-g)) (act X f - act X g) := by
  filter_upwards [p,q] with x hx qx z
  simp only [act,Pi.sub_apply,D,fderiv_sub ((hx z).differentiableAt (by simp))
    ((qx z).differentiableAt (by simp)),sub_apply]

theorem Same.symm (e : Same b f g) : Same b g f :=
  e.mono fun _ h z => (h z).symm

/-- A magnetic or angular derivative of a lower row has this form.
This description survives any number of further spatial derivatives. -/
inductive Lag (b : Background) (n : ℕ) : F → Prop
  | row {f : F} (h : Row b n f) : Lag b n f
  | small {f : F} {a : C} (h : Row b (n+1) f) (s : Small b a) : Lag b n (fixed a*f)
  | sub {f g : F} (h : Lag b n f) (k : Lag b n g) : Lag b n (f-g)
  | eq {f g : F} (h : Lag b n f) (e : Same b f g) : Lag b n g

namespace Lag

theorem add (h : Lag b n f) (k : Lag b n g) : Lag b n (f+g) := by
  simpa only [zero_sub,sub_neg_eq_add] using h.sub ((Lag.row Order.zero).sub k)

theorem mul (h : Lag b n f) (s : Sm b a) : Lag b n (fixed a*f) := by
  induction h with
  | row h => exact .row (h.mul s)
  | small h q => rw [mul_left_comm]; exact .small (h.mul s) q
  | sub _ _ i j => rw [mul_sub]; exact i.sub j
  | eq _ e i => exact i.eq (e.mono fun _ h z => congrArg (_ * ·) (h z))

theorem represented (h : Lag b n f) : Row b (n+1) f := by
  induction h with
  | row h => exact h.up (Nat.le_succ _)
  | small h q => exact h.mul q.sm
  | sub _ _ i j => exact i.sub j
  | eq _ e i => exact i.eq e

theorem bound (h : Lag b n f) : Bound b f (cost b n) := by
  induction h with
  | row h => exact h.jets.weaken (cost_jets b n)
  | small h s => exact (s.price h).weaken (cost_scale b n)
  | sub _ _ i j => exact i.sub j
  | eq _ e i => exact i.eq e

theorem dir (h : Lag b n f) (s : Sm b X) : Lag b (n+1) (act X f) := by
  induction h with
  | row h => exact .row (h.dir (input _) s)
  | small h q =>
    exact ((Lag.small (h.dir (input _) s) q).add
      (.row (h.mul (q.sm.dir s)))).eq (act_mul q.sm (h.sm (input _)) _).symm
  | sub h k i j =>
    exact (i.sub j).eq (act_sub (h.represented.sm (input _))
      (k.represented.sm (input _)) _).symm
  | eq _ e i => exact i.eq (e.dir X)

end Lag

/-- The undivided form of the angular estimate (O2), only at degree 14. -/
def Transport (b : Background) : Prop :=
  ∀ {f}, Low b f → Lag b 14 (act b.K f)

def Discount (b : Background) (f : F) :=
  Low b f ∧ Bound b f (scale b 14) ∧ ∀ {X}, Sm b X → Lag b 14 (act X f)

theorem Small.discount (s : Small b a) (h : Low b f) : Discount b (fixed a*f) :=
  ⟨h.mul s.sm,s.price h,fun p =>
    ((Lag.small (h.dir (input _) p) s).add (.row (h.mul (s.sm.dir p)))).eq
      (act_mul s.sm (h.sm (input _)) _).symm⟩

theorem Discount.add (h : Discount b f) (k : Discount b g) : Discount b (f+g) := by
  refine ⟨h.1.add k.1,h.2.1.add k.2.1,fun s => ((h.2.2 s).add (k.2.2 s)).eq ?_⟩
  filter_upwards [h.1.sm (input _),k.1.sm (input _)] with x hx kx z
  simp only [act,D,Pi.add_apply,fderiv_add ((hx z).differentiableAt (by simp))
    ((kx z).differentiableAt (by simp)),add_apply]

theorem Discount.eq (h : Discount b f) (e : Same b f g) : Discount b g :=
  ⟨h.1.eq e,h.2.1.eq e,fun s => (h.2.2 s).eq (e.dir _)⟩

end
end QS.CoreZero.Elim
