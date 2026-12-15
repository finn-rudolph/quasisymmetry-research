module

public import QS.Lib.ClockCurveExclusionJet
public import QS.Lib.ActiveClockFieldRewrite
import Mathlib.Tactic.Ring

/-! Kernel-checked arithmetic for the value and first coefficient
of a scaled row. All terms are obtained directly from CPoly. -/

@[expose] public section

namespace QS.ClockCurve.Curve.Slice

open ActiveClock Packed Cert

noncomputable section

structure Pair where
  hi : Packed
  lo : Packed

namespace Pair

def zeroP : Packed := raw []
def numP (n : ℤ) : Pair := ⟨const n,zeroP⟩
def zero : Pair := ⟨zeroP,zeroP⟩
def add (p q : Pair) : Pair := ⟨plus p.hi q.hi,plus p.lo q.lo⟩

def mul (p q : Pair) : Pair :=
  ⟨times p.hi q.hi,plus (times p.hi q.lo) (times p.lo q.hi)⟩

def powP (p : Pair) : ℕ → Pair
  | 0 => numP 1
  | 1 => p
  | n+2 => (powP p (n+1)).mul p

def down (p : Pair) : Pair := ⟨⟨[],p.lo.ok⟩,p.hi⟩

def ok (p : Pair) := p.hi.ok && p.lo.ok

def Fits {u : Curve} (w : EndPlace u) (X : ℕ → ℂ) (p : Pair) (x : Ser) :=
  p.ok = true → Jet w x (val X p.hi) (val X p.lo)

variable {u : Curve} {w : EndPlace u} {X : ℕ → ℂ} {p q : Pair} {x y : Ser}

theorem val_zero (X : ℕ → ℂ) : val X zeroP = 0 := eval_nil X

theorem fits_num (w : EndPlace u) (X : ℕ → ℂ) (a : ℤ) :
    Fits w X (numP a) (a : Ser) := by
  intro _
  change Jet w (a:Ser) (val X (const a)) (val X zeroP)
  rw [num X a rfl,val_zero,← map_intCast c]
  exact Jet.const w _

theorem fits_zero (w : EndPlace u) (X : ℕ → ℂ) : Fits w X zero 0 := by
  intro _
  change Jet w 0 (val X zeroP) (val X zeroP)
  rw [val_zero]
  simpa only [map_zero] using Jet.const w 0

theorem Fits.add (hp : Fits w X p x) (hq : Fits w X q y) :
    Fits w X (p.add q) (x+y) := by
  intro h
  change (p.hi.ok && q.hi.ok && (p.lo.ok && q.lo.ok)) = true at h
  simp only [Bool.and_eq_true] at h
  have h₁ : p.ok = true := Bool.and_eq_true.mpr ⟨h.1.1,h.2.1⟩
  have h₂ : q.ok = true := Bool.and_eq_true.mpr ⟨h.1.2,h.2.2⟩
  simp only [Pair.add,val,plus,eval_addP]
  exact (hp h₁).add (hq h₂)

theorem Fits.mul (hk : w.o u.k < 0) (hp : Fits w X p x) (hq : Fits w X q y) :
    Fits w X (p.mul q) (x*y) := by
  intro h
  have h' := h
  simp only [ok,Pair.mul,plus,times,Bool.and_eq_true] at h'
  have h₁ : p.ok = true := Bool.and_eq_true.mpr ⟨h'.1.1.1,h'.2.2.1.1⟩
  have h₂ : q.ok = true := Bool.and_eq_true.mpr ⟨h'.1.1.2,h'.2.1.1.2⟩
  have hv (q : Packed) : Gives X q (val X q) := fun _ => rfl
  have H := Bool.and_eq_true.mp h
  change Jet w (x*y) (val X (times p.hi q.hi))
    (val X (plus (times p.hi q.lo) (times p.lo q.hi)))
  rw [((hv p.hi).mul (hv q.hi)) H.1,
    (((hv p.hi).mul (hv q.lo)).add ((hv p.lo).mul (hv q.hi))) H.2]
  exact (hp h₁).mul hk (hq h₂)

theorem Fits.pow (hk : w.o u.k < 0) (hp : Fits w X p x) (n : ℕ) :
    Fits w X (p.powP n) (x^n) := by
  induction n with
  | zero => simpa only [powP,pow_zero,Int.cast_one] using fits_num w X 1
  | succ n ih =>
    cases n with
    | zero => simpa only [powP,pow_one] using hp
    | succ j =>
      rw [powP,pow_succ x (j+1)]
      exact ih.mul hk hp

end Pair

end

end QS.ClockCurve.Curve.Slice
