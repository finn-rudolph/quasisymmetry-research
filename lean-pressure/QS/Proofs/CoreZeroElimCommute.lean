module

public import QS.Proofs.CoreZeroElimRealSlots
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
import Mathlib.Tactic.FinCases

/-! Commuting the magnetic derivative through the Cartesian jet list costs a commutator at the original order. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {n : ℕ} {f g : F} {X : VF} {i : Fin 3} {l : List (Fin 3)}

def cart (l : List (Fin 3)) : Word := (l.map unit).map basis

theorem cart_length (l : List (Fin 3)) : (cart l).length = l.length := by simp [cart]

theorem cart_live (b : Background) (l : List (Fin 3)) : Live b (cart l) := by
  intro a ha
  obtain ⟨X,h,rfl⟩ := List.mem_map.mp ha
  obtain ⟨i,_,rfl⟩ := List.mem_map.mp h
  exact .basis (Sm.unit _)

theorem cart_cons (i : Fin 3) (l : List (Fin 3)) (f : F) :
    fr (cart (i::l)) f = fr (cart l) (act (unit i) f) := by
  change fr (basis (unit i)::cart l) f = _
  rw [fr]
  funext z x
  fin_cases i <;> simp [bySlot,basis,fixed,liftR,unit]

def Costed (b : Background) (n : ℕ) (f : F) :=
  ∀ (l : List (Fin 3)), l.length+n ≤ 14 → Lag b 14 (fr (cart l) f)

theorem Order.costed (p : Row b n f) : Costed b n f := by
  intro l h
  exact .row ((p.fr (cart_live b l)).up (by rw [cart_length]; omega))

theorem Costed.eq (p : Costed b n f) (t : Same b f g) : Costed b n g :=
  fun l h => (p l h).eq (t.fr _)

theorem Costed.sub (p : Costed b n f) (q : Costed b n g) (s : Smooth b f) (t : Smooth b g) :
    Costed b n (f-g) :=
  fun l h => ((p l h).sub (q l h)).eq (fr_sub s t _).symm

theorem Costed.pd (p : Costed b n f) (i : Fin 3) : Costed b (n+1) (act (unit i) f) := by
  intro l h
  rw [← cart_cons]
  exact p _ (by rw [List.length_cons]; omega)

theorem Costed.dir (p : Costed b n (act b.B f)) (q : Row b n f) (i : Fin 3) :
    Costed b (n+1) (act b.B (act (unit i) f)) := by
  have s := q.sm (input b)
  have t := Sm.unit (b := b) i
  have a := smoothB b
  have w : Sm b (CoreZero.bracket (unit i) b.B) := (a.dir t).sub (t.dir a)
  apply ((p.pd i).sub (q.dir (input _) w).costed ((s.dir a).dir t) (s.dir w)).eq
  filter_upwards [t,a,s] with x hx kx sx z
  exact sub_eq_iff_eq_add.mpr (sub_eq_iff_eq_add.mp (commute hx kx (sx z)) |>.trans
    (add_comm _ _))

theorem Gain15.grad (p : Gain15 b) (i) : Costed b 0 (act (unit i) (phi b)) := by
  intro l h
  rw [← cart_cons]
  apply p ((i::l).map unit) (by simp; omega)
  intro X hx
  obtain ⟨i,_,rfl⟩ := List.mem_map.mp hx
  exact Sm.unit _

theorem Costed.get (p : Costed b n f) (e : n ≤ 14) : Lag b 14 f :=
  p [] (by simpa using e)

end
end QS.CoreZero.Elim
