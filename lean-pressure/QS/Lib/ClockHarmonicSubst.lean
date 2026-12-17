module

public import QS.Lib.ClockHarmonicProjection

/-! Substitute the actual entries of the disk input tables.
Zero high digits do not need a value. -/

@[expose] public section

namespace QS.ClockCurve.Curve.Harmonic

open Cert ActiveClock Packed

noncomputable section

def monoSub (σ : ℕ → Packed) : ℕ → ℕ → ℕ → Packed
  | 0, _, m => ⟨[(1,0)],Nat.beq m 0⟩
  | n+1, i, m =>
    if m = 0 then Packed.const 1 else
    let r := monoSub σ n (i+1) (m / 256)
    if m % 256 = 0 then r else times (raise (σ i) (m % 256)) r

def put (σ : ℕ → Packed) (n : ℕ) (p : CPoly) : Packed :=
  collect (p.map fun a => times (Packed.const a.1) (monoSub σ n 0 a.2))

variable {σ : ℕ → Packed} {x y : ℕ → Ser} {N : ℕ}
    (h : ∀ i, i < N → Gives x (σ i) (y i))
include h

theorem monoSub_ok (n i m : ℕ) (hi : i+n ≤ N) :
    Gives x (monoSub σ n i m) (mono (fun j => y (i+j)) m) := by
  induction n generalizing i m with
  | zero =>
    intro hg
    have hm : m = 0 := by simpa only [monoSub,Nat.beq_eq] using hg
    subst m
    simp [monoSub,val,mono_zero]
  | succ n ih =>
    rw [monoSub]
    split
    · subst m
      simpa only [mono_zero,Int.cast_one] using num x 1
    rw [mono_head]
    have ht := ih (i+1) (m/256) (by omega)
    simp only [Nat.add_assoc,Nat.add_comm 1] at ht
    split
    · next hz => rw [digit_zero,hz,pow_zero,one_mul]; exact ht
    · rw [digit_zero,Nat.add_zero]
      exact (raise_ok (h i (by omega)) _).mul ht

theorem put_ok (p : CPoly) : Gives x (put σ N p) (eval y p) := by
  intro hg
  rw [put,collect_val hg,List.map_map]
  unfold eval
  congr 1
  apply List.map_congr_left
  intro a ha
  have ht := monoSub_ok h N 0 a.2 (by omega)
  simp only [Nat.zero_add] at ht
  exact ((num x a.1).mul ht) (List.all_eq_true.mp hg _ (List.mem_map.mpr ⟨_,ha,rfl⟩))

end
end QS.ClockCurve.Curve.Harmonic
