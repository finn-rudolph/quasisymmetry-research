module

public import QS.Proofs.CoreZeroElimPressure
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

/-! At degree fifteen, XS vanishes. Tests containing Z already give λU, so trading the first −iY for 2Z−X pays for the test with no spare Z. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {n : ℕ} {u : F}

theorem Order.xx (s : Row b n u) : Row b (n+1) (xx b u) :=
  s.dir (input b) (rotN b).sm
theorem Order.yy (s : Row b n u) : Row b (n+1) (yy b u) :=
  s.dir (input b) (rotL b).sm

theorem Order.stress (s : Row b n u) : Row b (n+2) (stress b u) :=
  ((((s.xx.xx.mul (nnn b).sm).add (s.yy.xx.mul (nnl b).sm)).add
    (s.xx.yy.mul (nln b).sm))).add (s.yy.yy.mul (nll b).sm)

theorem Order.cancel {a : C} (s : Row b n (fixed a*u)) (p : Sm b a) (e : UnitAt b a) :
    Row b n u := by
  apply (s.mul (p.inv e)).eq
  filter_upwards [e.near p] with x hx z
  exact inv_mul_cancel_left₀ hx _

theorem Order.halve (s : Row b n (twice u)) : Row b n u := by
  apply Order.cancel (a := fun _ => 2) _ (Sm.cnst _) (fun _ _ => two_ne_zero)
  rw [show fixed (fun _ => (2:ℂ)) = (2:F) from rfl,two_mul]
  exact s

theorem Seventh.xs (p : Seventh b) : Row b 2 (xx b (stress b (phi b))) := by
  have v := (((projected_order b).xx.xx).mul (nc b).sm).mul (npivot b).sm
  have h := (Weak.order p).order
  unfold main7 diagV at h
  have g := h.sub (v.add v)
  unfold twice at g
  rw [add_sub_cancel_right] at g
  exact g.halve.halve.cancel (nc b).sm (c_unit b)

theorem System.u15 (g : System b) :
    Rep b (Low b) 15 0 14 15 (phi b) (U b 15) :=
  g.uRep (base b) t15.left (Floor.low (base b) le_rfl)

theorem System.vanishSU (g : System b) (p : Seventh b) :
    Low b (fixed (lam b)*U b 15) := by
  have a := base b
  have e := (g.u15.stress a).normal a
  have q : Paid b (Low b) 15 3 11 12 (xx b (stress b (phi b))) :=
    (Paid.low (j := 14) a p.xs le_rfl).raise
  exact e.zeroValue a q (powers_probe (m := 6) (n := 6) rfl (by decide) (by decide) (by decide))

theorem System.stress15 (g : System b) (p : Seventh b) : Stress15 b := by
  have a := base b
  have t := (phi_order b).stress
  have q := g.u15.stress a
  intro l h
  cases l with
  | nil => have e := h.exactSize; simp at e
  | cons c l =>
    have m := h.exactSize
    rw [List.length_cons] at m
    have r := h.transverse
    have k := h.ok.tail
    have z : Probe b 15 2 12 13 10 (zo b::l) := by
      have y : Fits b 10 12 12 l := ⟨k,(miss_le _ _).trans (by omega),(miss_le _ _).trans (by omega)⟩
      refine ⟨⟨y.consZ (by decide),le_rfl,?_,?_⟩,?_,h.exactSize⟩
      · simp only [List.length_cons]; omega
      · simp only [List.length_cons]; omega
      intro x hx
      rcases List.mem_cons.mp hx with rfl|u
      · exact .inl rfl
      exact r x (List.mem_cons_of_mem _ u)
    have u := a.back (q.eval z) (g.vanishSU p)
    have y : Test b 15 3 12 12 10 l :=
      ⟨⟨k,(miss_le _ _).trans (by omega),(miss_le _ _).trans (by omega)⟩,
       le_rfl,by omega,by omega⟩
    have v := (Paid.low (h := 13) (i := 13) a t le_rfl).op_lead a y
      (.real ((rotN b).up (by decide)))
    rw [op_basis] at v
    have x := a.read (a.forward v ((p.xs.fr k.live).up (by omega)))
    rcases r c (List.mem_cons_self ..) with e|e|e <;> subst c
    · exact u
    · rw [resN] at x
      exact a.forward x (a.add u u)
    exact x

end
end QS.CoreZero.Elim
