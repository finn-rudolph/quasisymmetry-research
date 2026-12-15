module

public import QS.Proofs.CoreZeroElimTake
import Mathlib.Analysis.Calculus.ContDiff.Operations
import Mathlib.Analysis.Calculus.FDeriv.Add
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Count the slots other than Z and −iY. Passing to a subword cannot increase either count, even when derivatives hit coefficients. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

open Classical in
def miss (a : Slot) : Word → ℕ
  | [] => 0
  | c::l => miss a l + if c = a then 0 else 1

structure Fits (b : Background) (k h i : ℕ) (l : Word) : Prop where
  ok : Sound b k l
  z : miss (zo b) l ≤ h
  y : miss (yo b) l ≤ i

variable {b : Background} {a c : Slot} {k m n h i j t : ℕ} {l r : Word}

theorem miss_le (a : Slot) (l : Word) : miss a l ≤ l.length := by
  induction l with
  | nil => exact le_rfl
  | cons c l ih =>
    rw [miss,List.length_cons]
    split <;> omega

theorem miss_mem (h : miss a l < l.length) : a ∈ l := by
  induction l with
  | nil => simp at h
  | cons c l ih =>
    by_cases e : c = a
    · exact List.mem_cons.mpr (.inl e.symm)
    rw [miss,ite_eq_right e,List.length_cons] at h
    exact List.mem_cons_of_mem _ (ih (by omega))

theorem miss_perm (a : Slot) (p : l.Perm r) : miss a l = miss a r := by
  induction p with
  | nil => rfl
  | cons _ _ ih => rw [miss,miss,ih]
  | swap => rw [miss,miss,miss,miss,Nat.add_right_comm]
  | trans _ _ u v => exact u.trans v

theorem miss_sub (a : Slot) (p : l.Sublist r) : miss a l ≤ miss a r := by
  induction p with
  | slnil => exact le_rfl
  | cons _ _ ih => rw [miss]; omega
  | cons_cons _ _ ih => rw [miss,miss]; omega

namespace Fits

theorem sub (s : Fits b k h i l) (p : r.Sublist l) : Fits b k h i r :=
  ⟨s.ok.sub p,(miss_sub _ p).trans s.z,(miss_sub _ p).trans s.y⟩

theorem perm (s : Fits b k h i l) (p : l.Perm r) : Fits b k h i r :=
  ⟨fun _ q => s.ok _ (p.mem_iff.mpr q),(miss_perm _ p) ▸ s.z,(miss_perm _ p) ▸ s.y⟩

theorem relax (s : Fits b k h i l) (a : k ≤ m) (d : h ≤ j) (e : i ≤ t) : Fits b m j t l :=
  ⟨s.ok.up a,s.z.trans d,s.y.trans e⟩

theorem cons (s : Fits b k h i l) (p : Good b k a) : Fits b k (h+1) (i+1) (a::l) := by
  refine ⟨s.ok.cons p,?_,?_⟩
  · have u := s.z
    rw [miss]
    split <;> omega
  have u := s.y
  rw [miss]
  split <;> omega

theorem consZ (s : Fits b k h i l) (e : 2 ≤ k) : Fits b k h (i+1) (zo b::l) :=
  ⟨s.ok.cons ((Good.z b).up e),by simpa [miss] using s.z,(s.cons ((Good.z b).up e)).y⟩

theorem consY (s : Fits b k h i l) (e : 2 ≤ k) : Fits b k (h+1) i (yo b::l) :=
  ⟨s.ok.cons ((Good.y b).up e),(s.cons ((Good.y b).up e)).z,by simpa [miss] using s.y⟩

theorem tail (s : Fits b k h i (a::l)) : Fits b k h i l :=
  s.sub (.cons _ (.refl _))

theorem remove (s : Fits b k h i (a::l)) (z : a ≠ zo b) (y : a ≠ yo b) :
    Fits b k (h-1) (i-1) l := by
  have p := s.z
  have q := s.y
  rw [miss,ite_eq_right z] at p
  rw [miss,ite_eq_right y] at q
  exact ⟨s.ok.tail,by omega,by omega⟩

theorem swaps_mem (s : Fits b k h i l) (p : Good b k a) (e : 1 ≤ k) (r : Word)
    (t : r ∈ swaps a l) :
    Fits b (k+1) (h+1) (i+1) r ∧ r.length = l.length := by
  suffices u : Sound b (k+1) r ∧ r.length = l.length ∧ ∀ c, miss c r ≤ miss c l + 1 from
    ⟨⟨u.1,(u.2.2 _).trans (Nat.succ_le_succ s.z),(u.2.2 _).trans (Nat.succ_le_succ s.y)⟩,u.2.1⟩
  induction l generalizing r with
  | nil => simp [swaps] at t
  | cons c l ih =>
    rw [swaps,List.mem_cons,List.mem_map] at t
    rcases t with rfl|⟨w,t,rfl⟩
    · refine ⟨(s.ok.tail.up (Nat.le_succ _)).cons (p.change s.ok.head e),rfl,?_⟩
      intro d
      rw [miss,miss]
      split <;> omega
    obtain ⟨g,eq,h⟩ := ih s.tail _ t
    refine ⟨g.cons (s.ok.head.up (Nat.le_succ _)),by simp [eq],?_⟩
    intro d
    specialize h d
    rw [miss,miss]
    omega

end Fits

end
end QS.CoreZero.Elim
