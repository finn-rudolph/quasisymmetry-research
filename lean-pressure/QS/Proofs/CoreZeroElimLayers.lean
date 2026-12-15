module

public import QS.Proofs.CoreZeroElimSecondPair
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

/-! X196's three rows of divisibility budgets. The exceptional stress term at degree fifteen is discharged before using signs separately. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

structure Table (j h i t : ℕ) : Prop where
  left : Layer j h i
  right : Layer j t (i-1)
  le : t ≤ h
  cost : j ≠ 15 → t+1 ≤ h

theorem t15 : Table 15 14 15 14 :=
  ⟨⟨by decide,by decide,by decide,by decide,by decide,by decide⟩,
   ⟨by decide,by decide,by decide,by decide,by decide,by decide⟩,le_rfl,by simp⟩

theorem t16 : Table 16 13 13 12 :=
  ⟨⟨by decide,by decide,by decide,by decide,by decide,by decide⟩,
   ⟨by decide,by decide,by decide,by decide,by decide,by decide⟩,by decide,fun _ => le_rfl⟩

theorem t17 : Table 17 11 11 10 :=
  ⟨⟨by decide,by decide,by decide,by decide,by decide,by decide⟩,
   ⟨by decide,by decide,by decide,by decide,by decide,by decide⟩,by decide,fun _ => le_rfl⟩

def Stress15 (b : Background) :=
  ∀ {l}, Probe b 15 2 13 12 10 l → Low b (readout l (stress b (phi b)))

structure Reps (b : Background) (P : F → Prop) (j h i t : ℕ) : Prop where
  u : Rep b P j 0 h i (phi b) (U b j)
  z : Rep b P j 0 h (i-1) (psi b) (fixed (ii*(c b)⁻¹)*U b j)
  v : Rep b P j 0 t (i-1) b.projected (Vj b j)
  w : Rep b P j 0 t (i-2) (eta b) (fixed ii*Vj b j)

variable {b : Background} {P Q : F → Prop} {j h i t : ℕ}

theorem System.reps (g : System b) (a : Closed b P) (p : Table j h i t)
    (f : Floor b P (j-1) (h+1) i)
    (s : Stress15 b) (l : P (fixed (lam b)*U b j)) :
    Reps b P j h i t := by
  have u := g.uRep a p.left f
  have z := g.zRep a p.left f u
  have m := p.le
  have f' : Floor b P (j-1) (t+1) (i-1) := f.weaken le_rfl (Nat.succ_le_succ m) (Nat.sub_le i 1)
  have v : Rep b P j 0 t (i-1) b.projected (Vj b j) := by
    by_cases e : j = 15
    · subst j
      refine g.vRep a p.right f' ?_ (u.weaken m (Nat.sub_le _ _)) (z.weaken m le_rfl)
      intro r q
      have e := p.right.z
      have w := p.left.y
      exact a.low (s ⟨q.toTest.relax le_rfl (by omega) (by omega),q.transverse,q.exactSize⟩)
    exact g.vRep_next a p.right f'
      (u.weaken (p.cost e) (by have := p.left.pos; omega)) (z.weaken m le_rfl) l
  exact ⟨u,z,v,g.wRep a p.right f' v⟩

theorem Reps.map (s : Reps b P j h i t) (a : ∀ {u}, P u → Q u) : Reps b Q j h i t :=
  ⟨s.u.map a,s.z.map a,s.v.map a,s.w.map a⟩

theorem Reps.floor (r : Reps b P j h i t) (g : System b) (a : Closed b P)
    (p : Table j h i t) (f : Floor b P (j-1) (h+1) i) (x : P (U b j)) (y : P (Vj b j)) :
    Floor b P j t (i-2) := by
  have m := p.le
  have z := p.right.pos
  have q : Floor b P (j-1) h i := f.weaken le_rfl (Nat.le_succ _) le_rfl
  have u := r.u.toPaid a q (by omega) (by omega) x g.magU
  have s := r.z.toPaid a (q.weaken le_rfl le_rfl (by omega)) (by omega) (by omega)
    (a.mul x (Natural.i.mul (((nc b).inv (c_unit b)).up (by decide)))) g.magZ
  have v := r.v.toPaidV a (q.weaken le_rfl m (by omega)) (by omega) (by omega) y g.magV
    (by
      unfold xx
      rw [← op_basis]
      exact (u.weaken le_rfl (by omega) (by omega)).op a (.real ((rotN b).up (by decide))))
  have w := r.w.toPaidV a (q.weaken le_rfl m (by omega)) (by omega) (by omega)
    (a.mul y Natural.i) g.magW (by
      unfold yy
      rw [← op_basis]
      exact (u.weaken le_rfl (by omega) (by omega)).op a (.real ((rotL b).up (by decide))))
  intro f h
  cases h with
  | u => exact u.weaken le_rfl m (by omega)
  | z => exact s.weaken le_rfl m (by omega)
  | v => exact v.weaken le_rfl le_rfl (by omega)
  | w => exact w

end
end QS.CoreZero.Elim
