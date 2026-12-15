module

public import QS.Proofs.CoreZeroElimCalculus
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Congruence calculus retaining the represented lower terms. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {n k m : ℕ} {u v f g w : F} {a : C} {X : VF}

/-- Congruence modulo natural differential expressions of degree ≤ n. -/
def Mod (b : Background) (k n : ℕ) (u v : F) := Lin b k n (u-v)

namespace Mod

theorem refl (u : F) : Mod b k n u u := by rw [Mod,sub_self]; exact .zero

theorem same (e : Same b u v) : Mod b k n u v := by
  apply Lin.zero.eq
  exact e.mono fun _ h z => (sub_eq_zero.mpr (h z)).symm

theorem symm (p : Mod b k n u v) : Mod b k n v u := by
  unfold Mod
  rw [← neg_sub]
  exact Lin.neg p

theorem trans (p : Mod b k n u v) (q : Mod b k n v w) : Mod b k n u w :=
  (Lin.add p q).shift (sub_add_sub_cancel ..)

theorem eq (p : Mod b k n u v) (e : v = w) : Mod b k n u w := e ▸ p
theorem left (p : Mod b k n u v) (e : u = w) : Mod b k n w v := e ▸ p
theorem up (p : Mod b k n u v) (e : k ≤ m) : Mod b m n u v := Lin.up p e
theorem raise (p : Mod b k n u v) : Mod b k (n+1) u v := Lin.raise p

theorem add (p : Mod b k n u v) (q : Mod b k n f g) : Mod b k n (u+f) (v+g) := by
  rw [Mod,add_sub_add_comm]
  exact Lin.add p q

theorem sub (p : Mod b k n u v) (q : Mod b k n f g) : Mod b k n (u-f) (v-g) := by
  rw [Mod,sub_sub_sub_comm]
  exact Lin.sub p q

theorem neg (p : Mod b k n u v) : Mod b k n (-u) (-v) := by
  simpa only [zero_sub] using (Mod.refl 0).sub p

theorem mul (p : Mod b k n u v) (s : Natural b k a) : Mod b k n (fixed a*u) (fixed a*v) := by
  rw [Mod,← mul_sub]
  exact Lin.mul p s

theorem twice (p : Mod b k n u v) : Mod b k n (twice u) (twice v) := p.add p
theorem four (p : Mod b k n u v) : Mod b k n (four u) (four v) := p.twice.twice

theorem dir (p : Mod b k n u v) (s : Smooth b u) (t : Smooth b v) (x : Rot b k X) :
    Mod b k (n+1) (act X u) (act X v) :=
  (Lin.dir p x).eq (act_sub s t X)

theorem pull (p : Mod b k n u v) (s : Lin b k n v) : Lin b k n u :=
  (Lin.add p s).shift (sub_add_cancel ..)

theorem drop (p : Lin b k n u) : Mod b k n u 0 := by
  rwa [Mod,sub_zero]

theorem product (p : Lin b k n u) (s : Natural b k a) (x : Rot b k X) (w : 1 ≤ k) :
    Mod b (k+1) n (act X (fixed a*u)) (fixed a*act X u) := by
  apply (Mod.same (act_mul s.sm p.sm X)).trans
  rw [Mod,add_sub_cancel_left]
  exact (p.up (Nat.le_succ _)).mul (s.dir x w)

end Mod

theorem Lin.join (p : Lin b k n u) (q : Lin b k n v) (s : u+v = w) : Lin b k n w :=
  (p.add q).shift s

theorem Lin.dmul (p : Lin b k n u) (q : Lin b k n (act X u))
    (s : Natural b k a) (x : Rot b k X) (w : 1 ≤ k) : Lin b (k+1) n (act X (fixed a*u)) :=
  (Mod.product p s x w).pull ((q.mul s).up (Nat.le_succ _))

end
end QS.CoreZero.Elim
