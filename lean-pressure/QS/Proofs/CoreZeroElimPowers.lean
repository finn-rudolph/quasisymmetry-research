module

public import QS.Proofs.CoreZeroElimDecompose
public import QS.Proofs.CoreZeroElimRepresentative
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

/-! Compression to the monomials Zᵐ(−iY)ⁿ. Replacing an arbitrary direction respects both bounds. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {P : F → Prop} {u r : F} {a : Slot} {k j d h i m n : ℕ}
  {l q : Word}

def powers (b : Background) (m n : ℕ) : Word :=
  List.replicate m (zo b) ++ List.replicate n (yo b)

theorem powers_len (b : Background) (m n : ℕ) : (powers b m n).length = m+n := by
  simp [powers]

theorem powers_z (b : Background) (m n : ℕ) : powers b (m+1) n = zo b :: powers b m n := by
  rw [powers,List.replicate_succ,List.cons_append,powers]

theorem powers_y (b : Background) (m n : ℕ) :
    (powers b m (n+1)).Perm (yo b :: powers b m n) := by
  rw [powers,List.replicate_succ,powers]
  exact List.perm_middle

theorem powers_demand (b : Background) (m n : ℕ) :
    miss (zo b) (powers b m n) = n ∧ miss (yo b) (powers b m n) = m := by
  induction m with
  | zero =>
    induction n with
    | zero => exact ⟨rfl,rfl⟩
    | succ n ih =>
      rw [miss_perm _ (powers_y ..),miss_perm _ (powers_y ..)]
      simp only [miss,ite_eq_right (zo_ne b).symm,ite_true,ih.1,ih.2,add_zero,and_self]
  | succ m ih =>
    rw [powers_z]
    simp [miss,zo_ne b,ih]

theorem powers_all {A : Slot → Prop} (p : A (zo b)) (q : A (yo b)) (m n : ℕ) :
    ∀ a ∈ powers b m n, A a := by
  intro a ha
  simp only [powers,List.mem_append,List.mem_replicate] at ha
  rcases ha with ⟨_,rfl⟩|⟨_,rfl⟩
  · exact p
  exact q

theorem powers_fits (e : 2 ≤ k) (p : m ≤ i) (q : n ≤ h) :
    Fits b k h i (powers b m n) :=
  ⟨powers_all ((Good.z b).up e) ((Good.y b).up e) _ _,
    (powers_demand b m n).1.le.trans q,(powers_demand b m n).2.le.trans p⟩

theorem powers_probe (a : m+n+d = j) (p : m ≤ i) (q : n ≤ h) (e : j ≤ 17) :
    Probe b j d h i 10 (powers b m n) := by
  refine ⟨⟨powers_fits (by decide) p q,le_rfl,?_,?_⟩,?_,?_⟩
  · rw [powers_len]; omega
  · rw [powers_len,a]
  · exact powers_all (A := fun t => t = zo b ∨ t = yo b ∨ t = basis (N b))
      (.inl rfl) (.inr (.inl rfl)) _ _
  rw [powers_len,a]

theorem compress {A : Slot → Prop} {R : Word → Prop}
    (start : 2 ≤ k) (_z : A (zo b)) (_y : A (yo b))
    (move : ∀ {l q : Word}, l.Perm q → R l → R q)
    (pure : ∀ m n, m+n = j → m ≤ i → n ≤ h → R (powers b m n))
    (repair : ∀ a (l : Word), A a → Good b k a → l.length + 1 = j →
      Fits b k (h-1) (i-1) l → a ≠ zo b → a ≠ yo b →
      R (zo b::l) → R (yo b::l) → R (a::l))
    (s : Fits b k h i l) (d : l.length = j) (t : ∀ a ∈ l, A a) : R l := by
  suffices e : ∀ (l : Word) (m n : ℕ), Fits b k h i (l ++ powers b m n) →
      (l ++ powers b m n).length = j → (∀ a ∈ l, A a) → R (l ++ powers b m n) by
    simpa [powers] using e l 0 0 (by simpa [powers]) (by simpa [powers]) t
  intro w
  induction w with
  | nil =>
    intro m n u v _
    simp only [List.nil_append,powers_len] at v
    exact pure m n v ((powers_demand b m n).2.symm.le.trans u.y)
      ((powers_demand b m n).1.symm.le.trans u.z)
  | cons a w ih =>
    intro m n u v g
    rw [List.cons_append] at u v ⊢
    have q : ∀ a ∈ w, A a := fun _ h => g _ (List.mem_cons_of_mem _ h)
    have rZ (p : Fits b k h i (zo b::(w ++ powers b m n))) :
        R (zo b::(w ++ powers b m n)) := by
      have e : (w ++ powers b (m+1) n).Perm (zo b::(w ++ powers b m n)) := by
        rw [powers_z]; exact List.perm_middle
      exact move e (ih _ _ (p.perm e.symm) (e.length_eq.trans v) q)
    have rY (p : Fits b k h i (yo b::(w ++ powers b m n))) :
        R (yo b::(w ++ powers b m n)) := by
      have e := ((powers_y b m n).append_left w).trans List.perm_middle
      exact move e (ih _ _ (p.perm e.symm) (e.length_eq.trans v) q)
    by_cases o : a = zo b
    · subst a; exact rZ u
    by_cases f : a = yo b
    · subst a; exact rY u
    have k₁ := u.z
    have k₂ := u.y
    rw [miss,ite_eq_right o] at k₁
    rw [miss,ite_eq_right f] at k₂
    have p := u.remove o f
    exact repair a _ (g _ (List.mem_cons_self ..)) u.ok.head v p o f
      (rZ ((p.consZ start).relax le_rfl (by omega) (by omega)))
      (rY ((p.consY start).relax le_rfl (by omega) (by omega)))

end
end QS.CoreZero.Elim
