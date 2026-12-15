module

public import QS.Proofs.CoreZeroElimContract
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Use unit inverses in the two diagonal solves and perform the three lower substitutions. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {P : F → Prop} {u v r : F}
theorem Closed.fromSpan (p : Closed b P) (s : P u) (h : Span b u v) : P v :=
  p.use (fun t => p.low t) s h

theorem Laws.first (g : Laws b) :
    First b (lam b) b.amplitude (U b 15) (Vj b 15) (U b 16) := by
  refine ⟨g.e15.reverse (base b),g.d15.reverse (closed15 b),?_⟩
  let χ := fixed (lam b) * b.amplitude
  let P := Extend b (Extend b (Span b χ) (Vj b 15)) (U b 15)
  have m := (base b).extend χ
  have n := m.extend (Vj b 15)
  have p : Closed b P := n.extend _
  have u : P (U b 15) := n.generator _
  have v : P (Vj b 15) := n.incl _ (m.generator _)
  have x : P χ := n.incl _ (m.incl _ ((base b).generator _))
  have y : P (fixed (lam b)*Vj b 16) := p.eq x ((amplitude_eq b).symm.mul _)
  exact p.use (fun t => p.use (fun k => p.fromSpan u k) v t) y
    (g.e16.reverse (closed16 b))

theorem Laws.last (g : Laws b) :
    ∃ a h, Last b (lam b) b.amplitude (U b 15) (Vj b 15) (U b 16)
      (U b 17) (Vj b 17) a h := by
  obtain ⟨a,t,h,m⟩ := g.d16
  obtain ⟨d,f,w,n⟩ := g.e17
  refine ⟨a,d,t,f,h,w,(closed16u b).eq m ((Same.refl _).sub ((amplitude_eq b).mul a)),?_⟩
  let A := Span b b.amplitude
  let B := Extend b A (U b 15)
  let C' := Extend b B (Vj b 15)
  let P := Extend b C' (U b 16)
  have x : Closed b A := (base b).extend _
  have y : Closed b B := x.extend _
  have z : Closed b C' := y.extend _
  have p : Closed b P := z.extend _
  have q : P (U b 16) := z.generator _
  have u : P (U b 15) := z.incl _ (y.incl _ (x.generator _))
  have v : P (Vj b 15) := z.incl _ (y.generator _)
  have c : P b.amplitude := z.incl _ (y.incl _ (x.incl _ ((base b).generator _)))
  have e : P (Vj b 16) := p.eq c (amplitude_eq b).symm
  exact p.use (fun t => p.use (fun k => p.use (fun r => p.fromSpan u r) v k) q t) e n

theorem Laws.links (g : Laws b) :
    ∃ a h d, Links b (lam b) b.amplitude (U b 17) (Vj b 17) a h d := by
  obtain ⟨_,h,j⟩ := g.last
  obtain ⟨a,d,s⟩ := j.solve ((naturalShear b).up (by decide)) g.zero g.first
  exact ⟨a,h,d,s⟩

end
end QS.CoreZero.Elim
