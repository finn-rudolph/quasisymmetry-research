module

public import QS.Proofs.CoreZeroElimAxes
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Commutators with the square of a transverse direction and control of their first-order terms. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

/-- Exact first derivatives of one specified source. This distinguishes
remainders which stay first order on one further magnetic derivative. -/
inductive SingleDir (b : Background) (k : ℕ) (f : F) : F → Prop
  | dir {X : VF} (s : Rot b k X) : SingleDir b k f (act X f)
  | add {u v : F} (s : SingleDir b k f u) (t : SingleDir b k f v) : SingleDir b k f (u+v)
  | sub {u v : F} (s : SingleDir b k f u) (t : SingleDir b k f v) : SingleDir b k f (u-v)
  | mul {u : F} {a : C} (s : SingleDir b k f u) (t : Natural b k a) : SingleDir b k f (fixed a*u)
  | eq {u v : F} (s : SingleDir b k f u) (e : Same b u v) : SingleDir b k f v

variable {b : Background} {k n : ℕ} {X Y : VF} {u v f : F} {a : C}

theorem SingleDir.lin (p : SingleDir b k f u) (s : Lin b k 0 f) : Lin b k 1 u := by
  induction p with
  | dir x => exact s.dir x
  | add _ _ m n => exact m.add n
  | sub _ _ m n => exact m.sub n
  | mul _ g m => exact m.mul g
  | eq _ e m => exact m.eq e

theorem Lin.actD (s : Lin b k 0 f) (p : Lin b k 0 (Elim.dd b f))
    (x : Rot b k X) (e : 1 ≤ k) : Lin b (k+1) 1 (Elim.dd b (act X f)) :=
  (((p.dir x).up (Nat.le_succ _)).add
    ((s.up (Nat.le_succ _)).dir (((rotB b).up e).comm x e))).eq
      (act_swap s.sm (smoothB b) x.sm).symm

theorem SingleDir.mag (p : SingleDir b k f u) (s : Lin b k 0 f)
    (t : Lin b k 0 (dd b f)) (e : 1 ≤ k) : Lin b (k+1) 1 (dd b u) := by
  induction p with
  | dir x => exact s.actD t x e
  | add a d m n => exact (m.add n).eq (act_add (a.lin s).sm (d.lin s).sm _).symm
  | sub a d m n => exact (m.sub n).eq (act_sub (a.lin s).sm (d.lin s).sm _).symm
  | mul a g m =>
    exact (Mod.product (a.lin s) g ((rotB b).up e) e).pull (m.mul (g.up (Nat.le_succ _)))
  | eq _ h m => exact m.eq (h.dir _)

theorem act_twice (s : Smooth b u) (X : VF) :
    Same b (act X (twice u)) (twice (act X u)) := act_add s s X

theorem act_triple (s : Smooth b u) (p : Sm b X) (q : Sm b Y) :
    Same b (act X (act Y (act Y u)))
      (act Y (act Y (act X u)) + twice (act Y (act (CoreZero.bracket X Y) u)) +
        act (CoreZero.bracket (CoreZero.bracket X Y) Y) u) := by
  have r : Sm b (CoreZero.bracket X Y) := (q.dir p).sub (p.dir q)
  apply (act_swap (s.dir q) p q).trans
  have t := ((act_swap s p q).dir Y).trans (act_add ((s.dir p).dir q) (s.dir r) _)
  apply (t.add (act_swap s r q)).eq
  unfold twice
  ring

theorem SingleDir.twice (p : SingleDir b k f u) : SingleDir b k f (twice u) := p.add p

def split2 (b : Background) (X Y : VF) (f : F) :=
  fixed (ax b Y)*act X (xx b f) + fixed (ay b Y)*act X (yy b f) +
  fixed (atime b Y)*act X (dd b f)

theorem split_first (s : Smooth b f) (p : Rot b 3 X) (q : Rot b 3 Y) :
    SingleDir b 4 f (act X (act Y f) - split2 b X Y f) := by
  have n := q.ax (by decide)
  have l := q.ay (by decide)
  have m := q.atime (by decide)
  have u := s.dir (rotN b).sm
  have v := s.dir (rotL b).sm
  have w := s.dir (smoothB b)
  have h := (resolveAct b Y f).dir X
  have t := (act_add ((u.mul n.sm).add (v.mul l.sm)) (w.mul m.sm) X).trans
    (((act_add (u.mul n.sm) (v.mul l.sm) X).trans
      ((act_mul n.sm u X).add (act_mul l.sm v X))).add (act_mul m.sm w X))
  have a : SingleDir b 4 f (xx b f) := .dir ((rotN b).up (by decide))
  have d : SingleDir b 4 f (yy b f) := .dir ((rotL b).up (by decide))
  have g : SingleDir b 4 f (dd b f) := .dir ((rotB b).up (by decide))
  apply (((a.mul (n.dir p (by decide))).add (d.mul (l.dir p (by decide)))).add
    (g.mul (m.dir p (by decide)))).eq
  apply Same.symm
  apply ((h.trans t).sub (Same.refl _)).eq
  unfold split2 xx yy dd
  ring

end
end QS.CoreZero.Elim
