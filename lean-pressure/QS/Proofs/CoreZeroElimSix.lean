module

public import QS.Proofs.CoreZeroElimColumn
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

/-! Contract (52). The coefficient on V is exactly −4cλ, while the core coefficient on U is 2c²/F. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {P Q : F → Prop} {j h i t d k : ℕ}

theorem System.dst (g : System b) (a : Closed b P) (r : Reps b P j h i t)
    (p : Table j h i t) (s : P (fixed (lam b)*U b j))
    (m : k+2 ≤ t) (n : d+2 ≤ i-2) :
    Rep b P j 2 k d (stress b (dd b (phi b))) (fixed (c b)*(fixed (lam b)*Vj b j)) := by
  obtain ⟨f,w,hf,hw,e⟩ := g.d
  have x := (r.v.weaken m (show d+2 ≤ i-1 by omega)).mul a ((nc b).up (by decide))
  have y := (r.u.weaken (m.trans p.le) (show d+2 ≤ i by omega)).mul a hf
  have z := (r.z.weaken (m.trans p.le) (show d+2 ≤ i-1 by omega)).mul a hw
  have u := (((x.add a y).add a z).eq a e.symm).stress a
  apply u.change a
  have l := a.mul s (hf.up (by decide))
  have q := a.mul (a.mul s ((show Regular b ii from Natural.i).mul (((nc b).inv (c_unit b)).up (by decide))))
    (hw.up (by decide))
  exact a.change (a.add l q) (by ring)

theorem System.main6 (g : System b) (a : Closed b P) (r : Reps b P j h i t)
    (p : Table j h i t) (s : P (fixed (lam b)*U b j))
    (m : k+2 ≤ t) (n : d+2 ≤ i-2) :
    Rep b P j 2 k d (main6 b) (twice (fixed (pivot b)*U b j) -
      four (fixed (c b)*(fixed (lam b)*Vj b j))) := by
  have x := (((r.u.weaken (m.trans p.le) (show d+2 ≤ i by omega)).normal a).normal a).mul a
    ((npivot b).up (by decide))
  have y := ((r.v.weaken m (show d+2 ≤ i-1 by omega)).vel (r.w.weaken m n) a).normal a
  have v := y.mul a ((nc b).up (by decide))
  have u := g.dst a r p s m n
  have e := ((x.twice a).add a (v.twice a)).sub a (u.six a)
  apply e.change a
  convert a.zero using 1
  unfold four six thrice twice
  ring

def doubleC (b : Background) := (fun _ => 2) * c b
theorem doubleC_nat (b : Background) : Regular b (doubleC b) :=
  (Natural.const _).mul ((nc b).up (by decide))
theorem doubleC_unit (b : Background) : UnitAt b (doubleC b) :=
  UnitAt.mul (f := fun _ => 2) (fun _ _ => two_ne_zero) (c_unit b)

theorem cancelTwo {u : F} (a : Closed b P) (h : P (twice u)) : P u := by
  apply a.cancel (Natural.const (2:ℂ)) (fun _ _ => two_ne_zero)
  rw [show fixed (fun _ => (2:ℂ)) = (2:F) from rfl,two_mul]
  exact h

theorem Sixth.solve (g : Sixth b) (w : System b) (a : Closed b P) (p : Table j h i t) (bound : 11 ≤ i)
    (f : Floor b P (j-1) (h+1) i) (s : Stress15 b) (z : Vanishes b (lam b)) :
    Fade b P (U b j) (fixed (doubleC b)*(fixed (lam b)*Vj b j) - fixed (pivot b)*U b j) := by
  have q := a.levels (U b j)
  have u := a.generator (U b j)
  have l := q.drop u ((naturalShear b).up (by decide)) z
  have f' : Floor b (Fade b P (U b j)) (j-1) (h+1) i := f.map (fun t => a.introFade (U b j) t)
  have r := w.reps q.small p f' s l
  have m := p.right.zMin
  have n := p.right.yMin
  have y := p.left.lo
  have e : j-9+2 ≤ t := by omega
  have o : 7+2 ≤ i-2 := by omega
  obtain ⟨v,v₀,d⟩ := g.discard q p r u e o
  have h₀ := p.le
  have x := d.lower (h := j-9) (i := 7) (j := j) q.small le_rfl
    (f'.weaken le_rfl (by omega) (by omega))
  have pr := powers_probe (b := b) (j := j) (d := 2) (i := 7) (h := j-9)
    (m := 7) (n := j-9) (by omega) le_rfl le_rfl p.left.hi
  have pv := (v₀.rewrite q.small x).eval pr
  rw [sub_zero] at pv
  have k := (w.main6 q.small r p l e o).eval pr
  have k := q.small.forward k pv
  apply cancelTwo q.small
  apply q.small.change (q.small.neg k)
  rw [doubleC,show fixed ((fun _ => 2)*c b) = (2:F)*fixed (c b) from rfl]
  unfold four twice
  ring

end
end QS.CoreZero.Elim
