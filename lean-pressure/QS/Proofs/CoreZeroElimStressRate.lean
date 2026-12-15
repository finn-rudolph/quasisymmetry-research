module

public import QS.Proofs.CoreZeroElimCut
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Commute the magnetic derivative with the stress of phi in the sixth row. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {u v f g : F} {a : C} {X Y : VF} {k : ℕ}

theorem act_pair (s : Smooth b u) (m : Sm b X) (n : Sm b Y) :
    Same b (dd b (act X (act Y u)))
      (act X (act Y (dd b u)) + act X (act (CoreZero.bracket b.B Y) u) +
        act (CoreZero.bracket b.B X) (act Y u)) := by
  have t := smoothB b
  have j : Sm b (CoreZero.bracket b.B Y) := (n.dir t).sub (t.dir n)
  have h := ((act_swap s t n).dir X).trans (act_add ((s.dir t).dir n) (s.dir j) _)
  exact (act_swap (s.dir n) t m).trans (h.add (Same.refl _))

theorem Lin.mag2 (s : Lin b k 0 u) (t : Lin b k 0 (Elim.dd b u))
    (x : Rot b k X) (y : Rot b k Y) (e : 1 ≤ k) :
    Lin b (k+1) 2 (Elim.dd b (act X (act Y u))) := by
  have m := (rotB b).up e
  have d := Nat.le_succ k
  exact (((((t.dir y).dir x).up d).add
    (((s.up d).dir (m.comm y e)).dir (x.up d))).add
      (((s.dir y).up d).dir (m.comm x e))).eq (act_pair s.sm x.sm y.sm).symm

theorem pair_diff (x : Rot b 2 X) (y : Rot b 2 Y) :
    Principal b 6 (dd b (act X (act Y (phi b))) - act X (act Y (dd b (phi b)))) := by
  have m := (rotB b).up (by decide : 1 ≤ 2)
  have a := Principal.hess (x.up (by decide : 2 ≤ 6)) ((m.comm y (by decide)).up (by decide))
  have d := Principal.hess ((m.comm x (by decide)).up (by decide : 3 ≤ 6)) (y.up (by decide))
  apply (a.add d).eq
  apply Same.symm
  apply ((act_pair ((phi_order b).sm (input _)) x.sm y.sm).sub (Same.refl _)).eq
  ring

theorem stress_piece (x : Rot b 2 X) (y : Rot b 2 Y) (s : Natural b 3 a)
    (z : Vanishes b a) :
    ModSix b (dd b (fixed a*act X (act Y (phi b)))) (fixed a*act X (act Y (dd b (phi b)))) := by
  have d := s.dir ((rotB b).up (by decide)) (by decide)
  have p := Cut.hess (pair_diff x y) (s.up (by decide)) z
  have r := Cut.hess (Principal.hess (x.up (by decide)) (y.up (by decide)))
    (d.up (by decide)) (s.zeroD (by decide))
  have t := (((phi_order b).sm (input _)).dir y.sm).dir x.sm
  apply (ModSix.same (act_mul s.sm t b.B)).trans
  apply (p.add r).shift
  unfold dd
  ring

theorem ModSix.mag_add (s : ModSix b (dd b u) f) (t : ModSix b (dd b v) g)
    (p : Smooth b u) (q : Smooth b v) : ModSix b (dd b (u+v)) (f+g) :=
  (ModSix.same (act_add p q b.B)).trans (s.add t)

theorem VanBlock.stressD (s : VanBlock b) :
    ModSix b (dd b (Elim.stress b (phi b))) (Elim.stress b (dd b (phi b))) := by
  have n := rotN b
  have l := rotL b
  have a := stress_piece n n (nnn b) s.a
  have d := stress_piece n l (nnl b) s.d
  have e := stress_piece l n (nln b) s.e
  have g := stress_piece l l (nll b) s.g
  have m := (phi_order b).sm (input b)
  have v := m.dir n.sm
  have w := m.dir l.sm
  have x := (v.dir n.sm).mul (nnn b).sm
  have y := (w.dir n.sm).mul (nnl b).sm
  have u := (v.dir l.sm).mul (nln b).sm
  have t := (w.dir l.sm).mul (nll b).sm
  exact ((a.mag_add d x y).mag_add e (x.add y) u).mag_add g ((x.add y).add u) t

end
end QS.CoreZero.Elim
