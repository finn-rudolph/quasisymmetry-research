module

public import QS.Lib.AlgIsolatedScale
public import QS.Lib.AlgIsolatedTests
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Move the leading series to a field for the two differential
tests. The derivation on this field acts only on the Taylor variable. -/

@[expose] public section

namespace QS.Spin

open MomentField RankTransverse.V IsLocalRing PowerSeries

noncomputable section

variable {F : Type} [Field F] [Algebra ℝ F]
  {w : Chart F} {f g r t : F} {n m : ℕ}

abbrev Chart.L (w : Chart F) := LaurentSeries w.Res

def Chart.δ (w : Chart F) : Derivation w.Res w.L w.L where
  toFun x := LaurentSeries.derivative w.Res x
  map_add' x y := map_add _ _ _
  map_smul' c x := by
    let := charZero_of_injective_algebraMap (algebraMap ℝ F).injective
    let := w.v.char
    rw [Algebra.smul_def, RingHom.id_apply, LaurentSeries.algebraMap_apply,
      TaylorField.derivative_mul, TaylorField.derivative_C, zero_mul, zero_add]
    exact HahnSeries.single_zero_mul_eq_smul
  map_one_eq_zero' := TaylorField.derivative_one
  leibniz' x y := by
    change LaurentSeries.derivative w.Res (x*y) =
      x * LaurentSeries.derivative w.Res y + y * LaurentSeries.derivative w.Res x
    rw [TaylorField.derivative_mul]; ring

def lift (w : Chart F) := HahnSeries.ofPowerSeries ℤ w.Res

theorem lift_deriv (y : w.Res⟦X⟧) :
    w.δ (lift w y) = lift w (derivative y) := TaylorField.derivative_ofPowerSeries y

def Motion (w : Chart F) (r t : F) (n : ℕ) (f : F) (a : w.L) : Prop :=
  ∃ y, Lead w r t n f y ∧ lift w y = a

theorem Lead.motion {y : w.Res⟦X⟧} (h : Lead w r t n f y) :
    Motion w r t n f (lift w y) := ⟨y,h,rfl⟩

namespace Motion

variable {a b : w.L}

theorem diff (h : Motion w r t n f a) : Motion w r t (n+1) (w.D f) (w.δ a) := by
  obtain ⟨y,h,rfl⟩ := h
  exact ⟨_,h.diff,(lift_deriv y).symm⟩

theorem eq [CharZero F] (h : Motion w r t n f a) (k : Motion w r t n g b) (e : f = g) : a = b := by
  obtain ⟨y,h,rfl⟩ := h
  obtain ⟨z,k,rfl⟩ := k
  exact congrArg (lift w) (h.eq k e)

theorem nz [CharZero F] (h : Motion w r t n f a) (hf : f ≠ 0) (ht : t*r^n ≠ 0)
    (ho : w.o f = w.o (t*r^n)) : a ≠ 0 := by
  obtain ⟨y,h,rfl⟩ := h
  exact fun e => h.nz hf ht ho
    (HahnSeries.ofPowerSeries_injective (e.trans (map_zero (lift w)).symm))

theorem num (k : ℕ) [k.AtLeastTwo] : Motion w r 1 0 (OfNat.ofNat k) (OfNat.ofNat k) :=
  ⟨_,Lead.num k,map_ofNat _ _⟩

theorem add (h : Motion w r t n f a) (k : Motion w r t n g b) :
    Motion w r t n (f+g) (a+b) := by
  obtain ⟨y,h,rfl⟩ := h
  obtain ⟨z,k,rfl⟩ := k
  exact ⟨_,h.add k,map_add _ _ _⟩

theorem neg (h : Motion w r t n f a) : Motion w r t n (-f) (-a) := by
  obtain ⟨y,h,rfl⟩ := h
  exact ⟨_,h.neg,map_neg _ _⟩

theorem sub (h : Motion w r t n f a) (k : Motion w r t n g b) :
    Motion w r t n (f-g) (a-b) := by
  rw [sub_eq_add_neg,sub_eq_add_neg]; exact h.add k.neg

theorem mul (h : Motion w r 1 n f a) (k : Motion w r t m g b) :
    Motion w r t (n+m) (f*g) (a*b) := by
  obtain ⟨y,h,rfl⟩ := h
  obtain ⟨z,k,rfl⟩ := k
  exact ⟨_,h.mul k,map_mul _ _ _⟩

theorem sq (h : Motion w r 1 n f a) : Motion w r 1 (n+n) (f^2) (a^2) := by
  rw [pow_two,pow_two]; exact h.mul h

theorem move (h : Motion w r 1 4 f a) (q : Finer w r t)
    {c : w.Res} (e : Value w (r^4/t) c) : Motion w r t 0 f (lift w (C c)*a) := by
  obtain ⟨y,h,rfl⟩ := h
  exact ⟨_,Lead.move (n := 0) h q.ne q.nt e,map_mul _ _ _⟩

theorem off [CharZero F] (h : Motion w r t n f a) (k : Motion w r t n (f-g) 0)
    (l : Motion w r t n g b) : a = b := by
  simpa only [zero_add] using h.eq (k.add l) (sub_add_cancel _ _).symm

end Motion

variable [CharZero F]

theorem Scale.get (q : Scale w r) (h : Form w n f) : ∃ a, Motion w r 1 n f a := by
  obtain ⟨_,he⟩ := q.realize h
  exact ⟨_,he.motion⟩

theorem Scale.skip (q : Scale w r) (h : Form w (n+1) f) : Motion w r 1 n f 0 :=
  ⟨_, q.drop h, map_zero _⟩

theorem Finer.get (q : Finer w r t) (h : Fine w 0 f) : ∃ a, Motion w r t 0 f a := by
  obtain ⟨_,he⟩ := q.realize h
  exact ⟨_,he.motion⟩

end
end QS.Spin
