module

public import QS.Proofs.CoreZeroElimLayers
public import QS.Proofs.CoreZeroElimFade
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

/-! Precise unprolonged forms of (52) and (53), separating the two nonzero diagonal coefficients. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable (b : Background)

def twice (u : F) := u+u
def thrice (u : F) := u+u+u
def four (u : F) := twice (twice u)
def six (u : F) := twice (thrice u)

def diagU := fixed (pivot b) * xx b (xx b (phi b))
def diagV := fixed (pivot b) * (fixed (c b) * xx b (xx b b.projected))
def main6 := twice (diagU b) + twice (fixed (c b)*xx b (vel b b.projected (eta b))) -
  six (stress b (dd b (phi b)))
def main7 := four (fixed (c b)*xx b (stress b (phi b))) + twice (diagV b)

/-- The row at second order. The unknown coefficients multiply only
the three displayed Hessians. In particular there is no unaccounted
v or w column of that order. -/
def Sixth :=
  ∃ f a d g, Lin b 10 0 f ∧ Natural b 10 a ∧ Natural b 10 d ∧ Natural b 10 g ∧
    Vanishes b a ∧ Vanishes b d ∧ Vanishes b g ∧
    Lin b 10 1 (main6 b - (lapZ b f + fixed a*xx b (xx b (phi b)) +
      fixed d*yy b (xx b (phi b)) + fixed g*xx b (xx b (psi b))))

/-- The seventh row has arbitrary lower terms through first order.
At order two retain u Hessians and all columns with vanishing multipliers. -/
inductive Weak (b : Background) : F → Prop
  | low {u : F} (h : Lin b 10 1 u) : Weak b u
  | phi2 {X Y : VF} (s : Rot b 10 X) (t : Rot b 10 Y) :
      Weak b (act X (act Y (phi b)))
  | fade {a : C} {u : F} (h : Lin b 10 2 u) (s : Natural b 10 a) (z : Vanishes b a) :
      Weak b (fixed a*u)
  | sub {u v : F} (s : Weak b u) (t : Weak b v) : Weak b (u-v)
  | mul {a : C} {u : F} (s : Weak b u) (t : Natural b 10 a) : Weak b (fixed a*u)
  | eq {u v : F} (s : Weak b u) (e : Same b u v) : Weak b v

def Seventh := Weak b (main7 b)

variable {b} {l : Word} {P Q : F → Prop} {u v r s : F} {h i j d k : ℕ}

theorem Weak.order (p : Weak b u) : Lin b 10 2 u := by
  induction p with
  | low p => exact p.raise
  | phi2 s t => exact ((Lin.var .u).dir t).dir s
  | fade h s _ => exact h.mul s
  | sub _ _ s t => exact s.sub t
  | mul _ t s => exact s.mul t
  | eq _ e s => exact s.eq e

theorem Weak.paid (p : Weak b u) (g : Levels b P Q)
    (f : Floor b P (j-1) (h+2) (i+2))
    (m : Paid b P j 0 (h+2) (i+2) (phi b)) (n : Floor b Q j (h+2) (i+2)) :
    Paid b P j 2 h i u := by
  induction p with
  | low p => exact p.lower g.small le_rfl (f.weaken le_rfl (by omega) (by omega))
  | phi2 s t =>
    rw [← op_basis,← op_basis]
    exact (m.op g.small (.real t)).op g.small (.real s)
  | fade a s z =>
    exact g.fade (a.paid g.small le_rfl f) (a.paid g.large le_rfl n) s z
  | sub _ _ a d => exact a.sub g.small d
  | mul _ t a => exact a.mul g.small t
  | eq _ e a => exact a.eq g.small e

theorem Rep.twice (p : Rep b P j d h i u r) (a : Closed b P) :
    Rep b P j d h i (twice u) (twice r) := p.add a p

theorem Rep.four (p : Rep b P j d h i u r) (a : Closed b P) :
    Rep b P j d h i (four u) (four r) := (p.twice a).twice a

theorem Rep.six (p : Rep b P j d h i u r) (a : Closed b P) :
    Rep b P j d h i (six u) (six r) := ((p.add a p).add a p).twice a

theorem Rep.zeroValue (p : Rep b P j d h i u r) (a : Closed b P)
    (q : Paid b P j d h i u) (s : Probe b j d h i k l) : P r :=
  a.forward (p.eval s) (a.read (q.all s.toTest))

end
end QS.CoreZero.Elim
