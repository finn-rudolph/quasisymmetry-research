module

public import QS.Proofs.CoreZeroElimPowers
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

/-! Extend transverse representatives to all slots by the magnetic transport. The derivative of a frozen direction is charged at the next lower order. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {P : F → Prop} {u r : F} {a : Slot} {k j d h i m n : ℕ}
  {l q : Word}

theorem readout_perm (s : Smooth b u) (p : l.Perm q) :
    Same b (readout l u) (readout q u) := (fr_perm s p).mul _

theorem resN (b : Background) (u : F) (l : Word) :
    readout (basis (N b)::l) u =
      readout (zo b::l) u + readout (zo b::l) u - readout (yo b::l) u := by
  unfold readout
  rw [zo,fr_mult,fr_add]
  funext z x
  simp only [Pi.add_apply,Pi.sub_apply,Pi.mul_apply,fixed]
  ring

theorem powers_rep (c : Closed b P) (p : Paid b P (j-1) 0 h i u)
    (e : ∀ m n, m+n = j → m ≤ i → n ≤ h → P (readout (powers b m n) u-r)) :
    Rep b P j 0 h i u r := by
  refine ⟨p,?_⟩
  intro k l t
  apply compress (A := fun a => a = zo b ∨ a = yo b ∨ a = basis (N b))
    (R := fun l => P (readout l u-r)) (by have := t.start; omega)
    (.inl rfl) (.inr (.inl rfl)) _ e _ t.toFits t.exactSize t.transverse
  · intro v w g s
    exact c.eq s ((readout_perm (p.order.sm (input b)) g).sub (Same.refl _))
  intro a l g _ _ _ n m z y
  have h := (g.resolve_left n).resolve_left m
  subst a
  rw [resN]
  exact c.change (c.sub (c.add z z) y) (by ring)

theorem Rep.promote (c : Closed b P) (p : Rep b P j 0 h i u r)
    (s : P r) (eh : 0 < h) (ei : 0 < i) (d : Paid b P j 1 (h-1) (i-1) (act b.B u)) :
    Paid b P j 0 h i u := by
  refine ⟨p.lower.order,?_⟩
  intro k l t
  by_cases w : l.length ≤ 14
  · exact c.low ((p.lower.order.fr t.ok.live).up (by omega))
  have e := t.top
  by_cases f : l.length ≤ j-1
  · exact p.lower.all ⟨t.toFits,t.start,t.finish,f⟩
  have g : l.length = j := by omega
  have i₀ := t.finish
  have k₀ := t.start
  have v : k ≤ 12 := by omega
  apply compress (A := fun _ => True) (R := fun l => P (fr l u))
    (by omega) trivial trivial _ _ _ t.toFits g (fun _ _ => trivial)
  · intro a w h q
    exact c.eq q (fr_perm (p.lower.order.sm (input b)) h)
  · intro m n u x y
    exact c.unread (c.back (p.eval (powers_probe u x y (by omega))) s)
  intro a w _ q len h' z y j₁ j₂
  apply c.split q v j₁ j₂
  have b₀ : Good b 10 (basis b.B) := .real ((rotB b).up (by decide))
  have r : Test b j 1 (h-1) (i-1) k w := ⟨h',k₀,by omega,len.le⟩
  have p' := p.lower.weaken le_rfl (show h-1+1 ≤ h by omega) (show i-1+1 ≤ i by omega)
  have a' := p'.op_lead c r b₀
  rw [op_basis] at a'
  exact c.forward a' (d.all r)

end
end QS.CoreZero.Elim
