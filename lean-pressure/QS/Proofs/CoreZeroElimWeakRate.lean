module

public import QS.Proofs.CoreZeroElimSixth
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Differentiated lower terms for the seventh pressure equation. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {u v : F} {a : C} {X : VF} {k : ℕ}

theorem Weak.shift (p : Weak b u) (e : u = v) : Weak b v := e ▸ p
theorem Weak.neg (p : Weak b u) : Weak b (-u) :=
  ((Weak.low Lin.zero).sub p).shift (zero_sub _)

theorem Weak.add (p : Weak b u) (q : Weak b v) : Weak b (u+v) :=
  (p.sub q.neg).shift (sub_neg_eq_add ..)

theorem Weak.twice (p : Weak b u) : Weak b (twice u) := p.add p
theorem Weak.six (p : Weak b u) : Weak b (six u) := ((p.add p).add p).twice

theorem Weak.magSum (s : Weak b (dd b u)) (t : Weak b (dd b v))
    (p : Smooth b u) (q : Smooth b v) : Weak b (dd b (u+v)) :=
  (s.add t).eq (act_add p q b.B).symm

theorem Weak.vanish (p : Lin b 10 2 u) (q : Lin b 10 2 (dd b u))
    (s : Natural b 9 a) (z : Vanishes b a) : Weak b (dd b (fixed a*u)) :=
  ((Weak.fade q (s.up (by decide)) z).add
    (Weak.fade p (s.dir ((rotB b).up (by decide)) (by decide)) (s.zeroD (by decide)))).eq
      (act_mul s.sm p.sm b.B).symm

theorem Weak.low_rate (p : Lin b 7 1 u) : Weak b (dd b u) :=
  (p.mag1 (by decide)).weak (by decide)

theorem Weak.recover (p : Mod b 7 1 u v) (s : Smooth b u) (t : Smooth b v)
    (q : Weak b (dd b v)) : Weak b (dd b u) :=
  (((Weak.low_rate p).eq (act_sub s t b.B)).add q).shift (sub_add_cancel ..)

theorem Weak.hess_rate (p : Lin b 3 0 u) (t : Lin b 3 0 (dd b u))
    (x : Rot b 2 X) (s : Natural b 7 a) (z : Vanishes b a) :
    Weak b (dd b (fixed a*act X (xx b u))) := by
  have n := (rotN b).up (by decide : 2 ≤ 3)
  have y := x.up (by decide : 2 ≤ 3)
  exact vanish (((p.dir n).dir y).up (by decide))
    ((p.mag2 t y n (by decide)).up (by decide)) (s.up (by decide)) z

theorem Cut.rate (p : Cut b u) (s : Smooth b u) : Weak b (dd b u) := by
  obtain ⟨a,d,g,x,y,z,l,m,n,e⟩ := p
  have h := Weak.hess_rate (.var .u) (magU b) (rotN b) x l
  have j := Weak.hess_rate (.var .u) (magU b) (rotL b) y m
  have r := Weak.hess_rate (.var .z) (magZ b) (rotN b) z n
  have t := (rotN b).sm
  have f := ((phi_order b).sm (input b)).dir t
  have u₁ := (f.dir t).mul x.sm
  have u₂ := (f.dir (rotL b).sm).mul y.sm
  have u₃ := ((((psi_order b).sm (input b)).dir t).dir t).mul z.sm
  exact Weak.recover e s ((u₁.add u₂).add u₃)
    ((h.magSum j u₁ u₂).magSum r (u₁.add u₂) u₃)

theorem VanOne.spatial (p : VanOne b u) (x : Rot b 4 X) : Weak b (act X u) := by
  induction p with
  | term s z h =>
    have m := h.dir x
    exact ((Weak.fade (m.up (by decide)) (s.up (by decide)) z).add
      (Weak.low ((h.up (by decide)).mul ((s.dir x (by decide)).up (by decide))))).eq
        (act_mul s.sm h.sm _).symm
  | add a d s t => exact (s.add t).eq (act_add a.lin.sm d.lin.sm _).symm
  | eq _ e s => exact s.eq (e.dir _)

end
end QS.CoreZero.Elim
