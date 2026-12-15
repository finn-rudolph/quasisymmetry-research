module

public import QS.Proofs.CoreZeroElimTest
public import QS.Proofs.CoreZeroElimTarget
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

/-! All admissible transverse tests at a given degree share one representative modulo a specified row family. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {P : F → Prop} {a : Slot} {l : Word} {f : C}
  {u v r s : F} {k h i j d x y : ℕ}

def Transverse (b : Background) (l : Word) :=
  ∀ a ∈ l, a = zo b ∨ a = yo b ∨ a = basis (N b)

structure Probe (b : Background) (j d h i k : ℕ) (l : Word) : Prop
    extends Test b j d h i k l where
  transverse : Transverse b l
  exactSize : l.length + d = j

def readout (l : Word) (u : F) := fixed factor * fr l u

structure Rep (b : Background) (P : F → Prop) (j d h i : ℕ) (u r : F) : Prop where
  lower : Paid b P (j-1) d h i u
  eval : ∀ {k l}, Probe b j d h i k l → P (readout l u - r)

theorem Probe.cons (p : Probe b j (d+1) h i k l) (g : Good b 10 a)
    (q : a = zo b ∨ a = yo b ∨ a = basis (N b)) :
    Probe b j d (h+1) (i+1) k (a::l) := by
  refine ⟨p.toTest.cons (g.up p.start),?_,?_⟩
  · intro c h
    rcases List.mem_cons.mp h with rfl|t
    · exact q
    exact p.transverse _ t
  have u := p.exactSize
  simp only [List.length_cons]
  omega

theorem Closed.chain (c : Closed b P) (q : P (u-v)) (p : P (v-r)) : P (u-r) := by
  simpa only [sub_add_sub_cancel] using c.add q p

theorem Closed.change (_c : Closed b P) (q : P u) (p : u = v) : P v := p ▸ q

theorem Closed.scale (c : Closed b P) (p : P (u-v)) (t : Regular b f) :
    P (fixed f*u - fixed f*v) := by rw [← mul_sub]; exact c.mul p t

theorem Closed.back (c : Closed b P) (p : P (u-v)) (q : P v) : P u := by
  simpa only [sub_add_cancel] using c.add p q

theorem Closed.forward (c : Closed b P) (p : P (u-v)) (q : P u) : P v := by
  simpa only [sub_sub_cancel] using c.sub q p

theorem Closed.neg (c : Closed b P) (p : P u) : P (-u) := by
  simpa only [zero_sub] using c.sub c.zero p

theorem Closed.read (c : Closed b P) (p : P (fr l u)) : P (readout l u) :=
  c.mul p (factor_nat b)

theorem Closed.unread (c : Closed b P) (p : P (readout l u)) : P (fr l u) :=
  c.cancel (factor_nat b) (factor_unit b) p

theorem Paid.zeroRep (p : Paid b P j d h i u) (c : Closed b P) : Rep b P j d h i u 0 := by
  refine ⟨p.weaken (Nat.sub_le j 1) le_rfl le_rfl,?_⟩
  intro _ _ a
  rw [sub_zero]
  exact c.read (p.all a.toTest)

namespace Rep

theorem weaken (p : Rep b P j d h i u r) (q : x ≤ h) (t : y ≤ i) : Rep b P j d x y u r :=
  ⟨p.lower.weaken le_rfl q t,fun a =>
    p.eval ⟨a.toTest.relax le_rfl q t,a.transverse,a.exactSize⟩⟩

theorem sub (p : Rep b P j d h i u r) (c : Closed b P) (q : Rep b P j d h i v s) :
    Rep b P j d h i (u-v) (r-s) := by
  refine ⟨p.lower.sub c q.lower,?_⟩
  intro _ l t
  have g := (fr_sub (p.lower.order.sm (input b)) (q.lower.order.sm (input b)) l).mul factor
  apply c.eq _ (g.symm.sub (Same.refl _))
  rw [mul_sub,sub_sub_sub_comm]
  exact c.sub (p.eval t) (q.eval t)

theorem eq (p : Rep b P j d h i u r) (c : Closed b P) (e : Same b u v) :
    Rep b P j d h i v r :=
  ⟨p.lower.eq c e,fun t => c.eq (p.eval t) (((e.fr _).mul factor).sub (Same.refl _))⟩

theorem change (p : Rep b P j d h i u r) (c : Closed b P) (e : P (r-s)) :
    Rep b P j d h i u s :=
  ⟨p.lower,fun t => c.chain (p.eval t) e⟩

theorem mul (p : Rep b P j d h i u r) (c : Closed b P) (g : Natural b 10 f) :
    Rep b P j d h i (fixed f*u) (fixed f*r) := by
  refine ⟨p.lower.mul c g,?_⟩
  intro _ _ t
  apply c.chain _ (c.scale (p.eval t) (g.up (by decide)))
  unfold readout
  rw [mul_left_comm (fixed f)]
  exact c.scale (p.lower.mul_lead c t.toTest g) (factor_nat b)

theorem step (p : Rep b P j d (h+1) (i+1) u r) (c : Closed b P) (g : Good b 10 a)
    (q : a = zo b ∨ a = yo b ∨ a = basis (N b)) :
    Rep b P j (d+1) h i (op a u) r := by
  refine ⟨p.lower.op c g,?_⟩
  intro _ _ t
  exact c.chain (c.scale (p.lower.op_lead c t.toTest g) (factor_nat b)) (p.eval (t.cons g q))

theorem normal (p : Rep b P j d (h+1) (i+1) u r) (c : Closed b P) :
    Rep b P j (d+1) h i (act (N b) u) r := by
  rw [← op_basis]
  exact p.step c (Good.real ((rotN b).up (by decide))) (.inr (.inr rfl))

end Rep

end
end QS.CoreZero.Elim
