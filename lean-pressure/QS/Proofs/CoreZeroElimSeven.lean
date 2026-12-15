module

public import QS.Proofs.CoreZeroElimSix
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

/-! Recover the V coefficient one degree below the highest symbol in (53). The entire top stress block vanishes on the core. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

structure VanBlock (b : Background) : Prop where
  a : Vanishes b (nn b)
  d : Vanishes b (nl b)
  e : Vanishes b (ln b)
  g : Vanishes b (ll b)

variable {b : Background} {P Q : F → Prop} {u r v s t₀ : F} {l : Word} {j h i t d k : ℕ}

theorem Paid.xx (p : Paid b P j d (h+1) (i+1) u) (a : Closed b P) :
    Paid b P j (d+1) h i (xx b u) := by
  unfold Elim.xx
  rw [← op_basis]
  exact p.op a (.real ((rotN b).up (by decide)))

theorem Paid.yy (p : Paid b P j d (h+1) (i+1) u) (a : Closed b P) :
    Paid b P j (d+1) h i (yy b u) := by
  unfold Elim.yy
  rw [← op_basis]
  exact p.op a (.real ((rotL b).up (by decide)))

theorem VanBlock.stress (z : VanBlock b) (a : Levels b P Q)
    (s : Paid b P j 0 (k+2) (d+2) u)
    (p : Rep b Q (j+1) 0 (k+2) (d+2) u r) :
    Rep b P (j+1) 2 k d (stress b u) (fixed (lam b)*r) := by
  have x := a.top (j := j+1) ((s.xx a.small).xx a.small) ((p.normal a.large).normal a.large)
    ((nnn b).up (by decide)) z.a
  have y := a.top (j := j+1) ((s.yy a.small).xx a.small) ((p.side a.large).normal a.large)
    ((nnl b).up (by decide)) z.d
  have v := a.top (j := j+1) ((s.xx a.small).yy a.small) ((p.normal a.large).side a.large)
    ((nln b).up (by decide)) z.e
  have w := a.top (j := j+1) ((s.yy a.small).yy a.small) ((p.side a.large).side a.large)
    ((nll b).up (by decide)) z.g
  rw [← stress_factor]
  convert ((x.add a.small y).add a.small v).add a.small w using 1 <;> first | rfl | ring

theorem Seventh.read (e : Seventh b) (z : VanBlock b) (a : Levels b P Q)
    (f : Floor b P (j-1) (h+2) (i+2))
    (n : Floor b Q j (h+2) (i+2))
    (s : Paid b P j 0 (h+3) (i+3) (phi b))
    (v : Rep b P j 0 (h+2) (i+2) b.projected r)
    (u : Rep b Q (j+1) 0 (h+3) (i+3) (phi b) t₀)
    (m₀ : j ≤ 16) (w : Probe b j 2 h i 10 l) :
    P (fixed (doubleC b)*(fixed (lam b)*t₀) + fixed (pivot b)*(fixed (c b)*r)) := by
  have sm := a.small
  have q := ((z.stress a s u).normal sm).mul sm ((nc b).up (by decide))
  have t := (((v.normal sm).normal sm).mul sm ((nc b).up (by decide))).mul sm
    ((npivot b).up (by decide))
  have w' : Probe b (j+1) 3 h i 10 l := by
    have m := w.exactSize
    refine ⟨⟨w.toFits,w.start,?_,by omega⟩,w.transverse,by omega⟩
    omega
  have k := (q.four sm).eval w'
  have g := (t.twice sm).eval w
  have y := Weak.paid e a f (s.weaken le_rfl (by omega) (by omega)) n
  have p := sm.read (y.all w.toTest)
  have m := (fr_plus ((q.four sm).lower.order.sm (input b)) ((t.twice sm).lower.order.sm (input b)) l)
  have i := sm.eq p (m.mul factor)
  rw [mul_add] at i
  apply cancelTwo sm
  apply sm.change (sm.sub i (sm.add k g))
  rw [doubleC,show fixed ((fun _ => 2)*c b) = (2:F)*fixed (c b) from rfl]
  unfold readout four twice
  ring

theorem Seventh.solve (e : Seventh b) (z : VanBlock b) (g : System b)
    (b₀ : Stress15 b) (a : Closed b P) (p : Table j h i t)
    (n : Layer (j+1) k d) (kd : 9 ≤ d) (kh : j-8+3 ≤ k)
    (f : Floor b P (j-1) (h+1) i) (s : P (U b j))
    (cost : k+1 ≤ t) (cost' : d ≤ i-2) :
    Fade b P (Vj b j) (fixed (doubleC b)*(fixed (lam b)*U b (j+1)) +
      fixed (pivot b)*(fixed (c b)*Vj b j)) := by
  have q := a.levels (Vj b j)
  have r := g.reps a p f b₀ (a.mul s ((naturalShear b).up (by decide)))
  have f' : Floor b (Extend b P (Vj b j)) (j-1) (h+1) i := f.map (fun t => a.incl (Vj b j) t)
  have w : Floor b (Extend b P (Vj b j)) j t (i-2) := (r.map (fun x => a.incl (Vj b j) x)).floor g q.large p f'
    (a.incl _ s) (a.generator _)
  have y := g.uRep q.large n (w.weaken le_rfl cost cost')
  have v := n.zMin
  have l := n.yMin
  have m := n.hi
  have lo := p.left.lo
  have h₀ := p.le
  have h₁ := (n.pos).2
  have f₀ : Floor b (Fade b P (Vj b j)) (j-1) (h+1) i := f.map (fun x => a.introFade (Vj b j) x)
  have u := r.u.toPaid a (f.weaken le_rfl (Nat.le_succ _) le_rfl)
    (by omega) (by omega) s g.magU
  have pr := powers_probe (b := b) (j := j) (d := 2) (i := 6) (h := j-8)
    (m := 6) (n := j-8) (by omega) le_rfl le_rfl (by omega)
  exact e.read z q (f₀.weaken le_rfl (by omega) (by omega))
    (w.weaken le_rfl (by omega) (by omega))
    ((u.map (fun x => a.introFade (Vj b j) x)).weaken le_rfl (by omega) (by omega))
    ((r.v.map (fun x => a.introFade (Vj b j) x)).weaken (by omega) (by omega))
    (y.weaken (by omega) (by omega)) (by omega) pr

end
end QS.CoreZero.Elim
