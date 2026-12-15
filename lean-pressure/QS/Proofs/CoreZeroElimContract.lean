module

public import QS.Proofs.CoreZeroElimDiagonal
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

/-! The five actual contracted rows from the successive pressure equations. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable (b : Background)

def row15 := Span b (U b 15)
def row16 := Extend b (row15 b) (Vj b 15)
def row16u := Extend b (row16 b) (U b 16)
def row17 := Extend b (row16u b) (Vj b 16)

theorem closed15 : Closed b (row15 b) := (base b).extend _
theorem closed16 : Closed b (row16 b) := (closed15 b).extend _
theorem closed16u : Closed b (row16u b) := (closed16 b).extend _
theorem closed17 : Closed b (row17 b) := (closed16u b).extend _

structure Laws : Prop where
  system : System b
  six : Sixth b
  seven : Seventh b
  block : VanBlock b
  stress : Stress15 b
  zero : Vanishes b (lam b)

variable {b}

theorem Laws.f15 (g : Laws b) : Floor b (row16 b) 15 14 13 := by
  have p := closed16 b
  have u : row16 b (U b 15) := (closed15 b).incl _ ((base b).generator _)
  have f : Floor b (row16 b) 14 15 15 := Floor.low (h := 15) (i := 15) (j := 14) p le_rfl
  have r := g.system.reps p t15 f g.stress (p.mul u ((naturalShear b).up (by decide)))
  exact fun {_} t => r.floor g.system p t15 f u ((closed15 b).generator _) t

theorem Laws.f16 (g : Laws b) : Floor b (row17 b) 16 12 11 := by
  have p := closed17 b
  have u : row17 b (U b 16) := (closed16u b).incl _ ((closed16 b).generator _)
  have f : Floor b (row17 b) 15 14 13 := Floor.map g.f15 fun t => (closed16u b).incl (Vj b 16) ((closed16 b).incl (U b 16) t)
  have r := g.system.reps p t16 f g.stress (p.mul u ((naturalShear b).up (by decide)))
  exact fun {_} t => r.floor g.system p t16 f u ((closed16u b).generator _) t

theorem Laws.e15 (g : Laws b) :
    UnitLink b (Low b) (fixed (lam b)*Vj b 15) (U b 15) :=
  g.six.link g.system (base b) t15 (by decide) (Floor.low (base b) le_rfl) g.stress g.zero

theorem Laws.d15 (g : Laws b) :
    UnitLink b (row15 b) (fixed (lam b)*U b 16) (Vj b 15) :=
  g.seven.link g.block g.system g.stress (closed15 b) t15 t16.left (by decide) (by decide)
    (Floor.low (closed15 b) le_rfl) ((base b).generator _) le_rfl le_rfl

theorem Laws.e16 (g : Laws b) :
    UnitLink b (row16 b) (fixed (lam b)*Vj b 16) (U b 16) :=
  g.six.link g.system (closed16 b) t16 (by decide) g.f15 g.stress g.zero

theorem Laws.d16 (g : Laws b) :
    UnitLink b (row16u b) (fixed (lam b)*U b 17) (Vj b 16) :=
  g.seven.link g.block g.system g.stress (closed16u b) t16 t17.left (by decide) (by decide)
    (Floor.map g.f15 (fun t => (closed16 b).incl _ t)) ((closed16 b).generator _) le_rfl le_rfl

theorem Laws.e17 (g : Laws b) :
    UnitLink b (row17 b) (fixed (lam b)*Vj b 17) (U b 17) :=
  g.six.link g.system (closed17 b) t17 (by decide) g.f16 g.stress g.zero

end
end QS.CoreZero.Elim
