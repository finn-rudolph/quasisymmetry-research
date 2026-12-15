module

public import QS.Proofs.CoreZeroElimExterior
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

/-! Clear both appearances of the shear after all three components have been recovered. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {W : Set E3}

theorem Laws.lower (g : Laws b) : Floor b (Span b b.amplitude) 16 12 11 := by
  obtain ⟨u,v,w⟩ := g.first.solve ((naturalShear b).up (by decide)) g.zero
  have p := (base b).extend b.amplitude
  have e : Span b b.amplitude (fixed (lam b)*b.amplitude) :=
    p.mul ((base b).generator _) ((naturalShear b).up (by decide))
  have y := p.fromSpan e w
  have m := p.fromSpan e u
  have n := p.fromSpan e v
  have h := p.eq ((base b).generator b.amplitude) (amplitude_eq b).symm
  intro u₀ h₀
  exact Floor.map g.f16 (fun t => p.use (fun q =>
    p.use (fun r => p.use (fun u => p.fromSpan m u) n r) y q) h t) h₀

theorem Laws.finish (g : Laws b) (hw : b.Ready W) (hs : b.SmallFit W) (tr : Transport b) :
    ∃ V, V ⊆ W ∧ IsOpen V ∧ b.Γ ⊆ V ∧ ∃ w, b.Elimination V w := by
  obtain ⟨_,_,_,s⟩ := g.links
  have a := (base b).extend b.amplitude
  have k := a.back (a.low s.u_row) (a.mul ((base b).generator _) s.u)
  have f : Floor b (Span b b.amplitude) 16 12 11 := fun {_} t => g.lower t
  have r := g.system.reps a t17 f g.stress k
  obtain ⟨γ,eq,m⟩ := (g.system.partial f r.u r.v).gradient
  exact (Geometry.full hw hs).assemble hw tr (amplitude_sm b) s eq m

end
end QS.CoreZero.Elim
