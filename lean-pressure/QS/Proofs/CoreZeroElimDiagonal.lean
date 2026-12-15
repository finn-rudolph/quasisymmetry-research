module

public import QS.Proofs.CoreZeroElimSeven
import QS.Lib.FrenetCross
import QS.Lib.Vector3
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Calculus.FDeriv.CompCLM
import Mathlib.Tactic.Module
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Both diagonal coefficients survive. Only invert 2c or a unit modified by a coefficient vanishing on the core. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {P : F → Prop} {j h i t k d : ℕ} {u v : F} {a : C}

def UnitLink (b : Background) (P : F → Prop) (v u : F) :=
  ∃ a, Regular b a ∧ UnitAt b a ∧ P (v-fixed a*u)

theorem unitLink (s : Closed b P) (e : Regular b a) (w : UnitAt b a)
    (p : Fade b P u (fixed (doubleC b)*v - fixed a*u)) : UnitLink b P v u := by
  obtain ⟨f,t,z,m⟩ := p
  have h : UnitAt b (a+f) := fun x hx => by
    simpa only [Pi.add_apply,z x hx,add_zero] using w x hx
  have g := doubleC_unit b
  have q := doubleC_nat b
  refine ⟨_,(q.inv g).mul (e.add t),g.inv.mul h,?_⟩
  apply s.eq (s.mul m (q.inv g))
  filter_upwards [g.near q.sm] with x hx y
  simp only [fixed,Pi.mul_apply,Pi.sub_apply,Pi.add_apply,Pi.inv_apply]
  rw [mul_sub,mul_sub,inv_mul_cancel_left₀ hx]
  ring

theorem UnitLink.forward (p : UnitLink b P v u) (s : Closed b P) : Extend b P u v := by
  obtain ⟨f,t,_,m⟩ := p
  exact ⟨f,t,m⟩

theorem UnitLink.reverse (p : UnitLink b P v u) (s : Closed b P) : Extend b P v u := by
  obtain ⟨f,t,w,m⟩ := p
  refine ⟨_,t.inv w,?_⟩
  apply s.eq (s.neg (s.mul m (t.inv w)))
  filter_upwards [w.near t.sm] with x hx y
  simp only [fixed,Pi.mul_apply,Pi.sub_apply,Pi.inv_apply,Pi.neg_apply]
  rw [mul_sub,inv_mul_cancel_left₀ hx,neg_sub]

theorem Sixth.link (g : Sixth b) (w : System b) (a : Closed b P) (p : Table j h i t)
    (bound : 11 ≤ i) (f : Floor b P (j-1) (h+1) i) (s : Stress15 b) (z : Vanishes b (lam b)) :
    UnitLink b P (fixed (lam b)*Vj b j) (U b j) :=
  unitLink a ((npivot b).up (by decide)) (pivot_unit b) (g.solve w a p bound f s z)

theorem Seventh.link (e : Seventh b) (z : VanBlock b) (g : System b)
    (b₀ : Stress15 b) (a : Closed b P) (p : Table j h i t)
    (n : Layer (j+1) k d) (kd : 9 ≤ d) (kh : j-8+3 ≤ k)
    (f : Floor b P (j-1) (h+1) i) (s : P (U b j))
    (cost : k+1 ≤ t) (cost' : d ≤ i-2) :
    UnitLink b P (fixed (lam b)*U b (j+1)) (Vj b j) := by
  have w := e.solve z g b₀ a p n kd kh f s cost cost'
  have r : UnitAt b (-(pivot b*c b)) :=
    fun x hx => neg_ne_zero.mpr (((pivot_unit b).mul (c_unit b)) x hx)
  apply unitLink a ((((npivot b).mul (nc b)).neg).up (by decide)) r
  rw [show fixed (-(pivot b*c b)) = -(fixed (pivot b)*fixed (c b)) from rfl,
    neg_mul,mul_assoc,sub_neg_eq_add]
  exact w

end
end QS.CoreZero.Elim
