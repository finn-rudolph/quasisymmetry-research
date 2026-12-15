module

public import QS.Lib.ClockCurveExclusionJetMono
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Truncate a packed row at the top two integer layers. -/

@[expose] public section

namespace QS.ClockCurve.Curve.Slice

open ActiveClock Packed Cert

noncomputable section

def guard (d : ℤ) (a : ℤ × ℕ) :=
  Nat.blt a.2 (256^39) && decide (degree a.2 39 ≤ d)

def term (p : ℕ → Pair) (d : ℤ) (a : ℤ × ℕ) : Pair :=
  let q := degree a.2 39
  if q = d then (Pair.numP a.1).mul (mon p a.2 39)
  else if q+1 = d then ((Pair.numP a.1).mul (mon p a.2 39)).down
  else Pair.zero

def reduce (p : ℕ → Pair) (d : ℤ) : CPoly → Pair
  | [] => Pair.zero
  | a :: l => (term p d a).add (reduce p d l)

def verified (p : ℕ → Pair) (d : ℤ) (l : CPoly) :=
  l.all (guard d) && (reduce p d l).ok

variable {u : Curve} {w : EndPlace u} {X : ℕ → ℂ} {p : ℕ → Pair} {y : ℕ → Ser}

theorem drop {x : Ser} {s d : ℤ} {a b : ℂ} (hk : w.o u.k < 0)
    (h : Jet w (scale u s x) a b) (hd : s+2 ≤ d) :
    Jet w (scale u d x) 0 0 := by
  have he : ∀ n : ℕ, Jet w (scale u (s+2+n) x) 0 0 := by
    intro n
    induction n with
    | zero =>
      rw [Nat.cast_zero,add_zero,show s+2 = s+1+1 by ring,next,next]
      exact (h.step hk).step hk
    | succ n ih =>
      rw [Nat.cast_succ,← add_assoc,next]
      exact ih.step hk
  simpa only [Int.toNat_of_nonneg (sub_nonneg.mpr hd),add_sub_cancel] using he (d-(s+2)).toNat

namespace Input

variable (h : Input w X p y)
include h

theorem term_eval {d : ℤ} {a : ℤ × ℕ} (ha : guard d a = true) :
    Pair.Fits w X (term p d a) (scale u d ((a.1:Ser)*mono y a.2)) := by
  obtain ⟨hm,hd⟩ := Bool.and_eq_true.mp ha
  have hm' := Nat.blt_eq.mp hm
  have hh := of_decide_eq_true hd
  have he : Pair.Fits w X ((Pair.numP a.1).mul (mon p a.2 39))
      (scale u (degree a.2 39) ((a.1:Ser)*mono y a.2)) := by
    have ht := (Pair.fits_num w X a.1).mul h.pole (h.coeffs hm')
    simpa only [scale,mul_assoc] using ht
  unfold term
  dsimp only
  split
  · rename_i heq
    rwa [← heq]
  split
  · rename_i heq
    intro hg
    rw [← heq,next]
    have hg' := Bool.and_eq_true.mp hg
    have hi := he (Bool.and_eq_true.mpr ⟨hg'.2,hg'.1⟩)
    exact hi.step h.pole
  · obtain ⟨a₀,b₀,hz⟩ := h.bounded hm'
    have ht := (Jet.const w (a.1:ℂ)).mul h.pole hz
    rw [map_intCast,scale,← mul_assoc,← scale] at ht
    intro _
    change Jet w _ (val X Pair.zeroP) (val X Pair.zeroP)
    rw [Pair.val_zero]
    exact drop h.pole ht (by omega)

theorem row {d : ℤ} {l : CPoly} (hl : l.all (guard d) = true) :
    Pair.Fits w X (reduce p d l) (scale u d (eval y l)) := by
  induction l with
  | nil =>
    rw [reduce,eval_nil,scale,zero_mul]
    exact Pair.fits_zero _ _
  | cons a l ih =>
    obtain ⟨ha,hb⟩ := Bool.and_eq_true.mp hl
    rw [reduce,eval_cons,scale,add_mul]
    exact (h.term_eval ha).add (ih hb)

theorem both {d : ℤ} {l : CPoly} (hl : verified p d l = true) (he : eval y l = 0) :
    val X (reduce p d l).hi = 0 ∧ val X (reduce p d l).lo = 0 := by
  obtain ⟨h₁,h₂⟩ := Bool.and_eq_true.mp hl
  have hh := h.row h₁ h₂
  rw [he,scale,zero_mul] at hh
  exact hh.coeffs h.pole

end Input

end

end QS.ClockCurve.Curve.Slice
