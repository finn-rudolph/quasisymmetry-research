module

public import QS.Proofs.CoreZeroElimReality
public import QS.Proofs.CoreZeroElimContract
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

/-! The first contracted row at degree fifteen suffices for all unmarked directions, using the reality of φ. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {l : List VF} {n : ℕ} {r : Word} {X : VF} {u : F}

theorem lag_closed (b : Background) : Closed b (Lag b 14) :=
  ⟨fun h => .row h,fun h k => h.sub k,fun h q => h.mul q.sm⟩

theorem Lag.frame (s : Sm b X)
    (x : Lag b n (fr (basis (N b)::r) u)) (y : Lag b n (fr (basis (L b)::r) u))
    (z : Lag b n (fr (basis b.B::r) u)) : Lag b n (fr (basis X::r) u) := by
  apply Lag.eq _ (fr_congr (basis_split b X) _ _)
  rw [fr_add,fr_add,fr_mult,fr_mult,fr_mult]
  exact ((x.mul (s.dot (rotN b).sm).complex).add (y.mul (s.dot (rotL b).sm).complex)).add
    (z.mul ((s.dot (smoothB b)).complex.mul ((nsq b).sm.inv (sq_unit b))))

theorem stretch (h : Smooth b u) (r : Word) (l : List VF) (s : ∀ X ∈ l, Sm b X)
    (p : ∀ q : Word, q.length = l.length → Sound b 10 q → Lag b n (fr (q++r) u)) :
    Lag b n (fr (l.map basis++r) u) := by
  induction l generalizing r with
  | nil => exact p [] rfl (fun _ h => by cases h)
  | cons X l ih =>
    have d : ∀ Y ∈ l, Sm b Y := fun _ t => s _ (List.mem_cons_of_mem _ t)
    have k (Y : VF) (e : Rot b 10 Y) : Lag b n (fr (basis Y::(l.map basis++r)) u) := by
      apply Lag.eq _ (fr_perm h List.perm_middle)
      apply ih _ d
      intro q w v
      exact (p (basis Y::q) (by simp [w]) (v.cons (.real e))).eq
        (fr_perm h List.perm_middle.symm)
    exact Lag.frame (s _ (List.mem_cons_self ..)) (k _ ((rotN b).up (by decide)))
      (k _ ((rotL b).up (by decide))) (k _ ((rotB b).up (by decide)))

theorem fillSlot (s : ∀ X ∈ l, Sm b X) (u : F) (h : Smooth b u) (a : Slot)
    (p : ∀ q : Word, q.length = l.length → Sound b 10 q → Lag b n (fr (a::q) u)) :
    Lag b n (fr (a::l.map basis) u) := by
  apply Lag.eq _ (fr_perm h (List.perm_append_singleton _ _))
  apply stretch h [a] l s
  intro q t e
  exact (p q t e).eq (fr_perm h (List.perm_append_singleton _ _).symm)

def Gain15 (b : Background) :=
  ∀ l : List VF, l.length ≤ 15 → (∀ X ∈ l, Sm b X) → Lag b 14 (fr (l.map basis) (phi b))

theorem Laws.plus15 (g : Laws b) (s : Small b (lam b)) :
    Paid b (Lag b 14) 15 0 14 15 (phi b) := by
  have v : Row b 15 (Vj b 15) := by
    have w := (projected_order b).fr (liveSig b 15)
    exact (w.up (by simp [sig])).mul (Sm.cnst _)
  have p := lag_closed b
  have h := p.fromSpan (Lag.small v s) g.first.first
  exact (g.system.u15.map (fun h => p.low h)).toPaid p (Floor.low p le_rfl)
    (by decide) (by decide) h g.system.magU

theorem Laws.gain15 (g : Laws b) (s : Small b (lam b)) : Gain15 b := by
  intro l w t
  have r := phi_order b
  have h := r.sm (input b)
  have m := g.plus15 s
  have p := lag_closed b
  by_cases e : l.length ≤ 14
  · have x : Live b (l.map basis) := by
      intro a ha
      obtain ⟨X,u,rfl⟩ := List.mem_map.mp ha
      exact .basis (t _ u)
    exact .row ((r.fr x).up (by simp [e]))
  cases l with
  | nil => simp at e
  | cons X l =>
    rw [List.length_cons] at e w
    have y : l.length = 14 := by omega
    have v : ∀ X ∈ l, Sm b X := fun _ a => t _ (List.mem_cons_of_mem _ a)
    have q : Lag b 14 (fr (zo b::l.map basis) (phi b)) := by
      apply fillSlot v _ h
      intro a m₁ m₂
      have z : Fits b 10 14 14 a :=
        ⟨m₂,(miss_le _ _).trans (by omega),(miss_le _ _).trans (by omega)⟩
      exact m.all ⟨z.consZ (by decide),le_rfl,by rw [List.length_cons]; omega,
        by rw [List.length_cons]; omega⟩
    obtain ⟨n,w⟩ := join_real l q
    apply Lag.frame (t X (List.mem_cons_self ..)) n w
    apply fillSlot v _ h
    intro a m₁ m₂
    have z : Fits b 10 14 14 a :=
      ⟨m₂,(miss_le _ _).trans (by omega),(miss_le _ _).trans (by omega)⟩
    have test : Test b 15 1 14 14 10 a := ⟨z,le_rfl,by omega,by omega⟩
    have m₃ := (Paid.low (h := 15) (i := 15) p r le_rfl).op_lead p test
      (.real ((rotB b).up (by decide)))
    rw [op_basis] at m₃
    exact p.forward m₃ (p.low ((g.system.magU.order.fr m₂.live).up (by omega)))

end
end QS.CoreZero.Elim
