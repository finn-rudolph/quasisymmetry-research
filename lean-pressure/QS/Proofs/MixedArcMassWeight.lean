module

public import QS.Proofs.MixedArcZeroCases
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/-! The pole of wm sets the derivative loss d. The smaller angle degree sets an independent error gain in row 42. -/

@[expose] public section

namespace QS.RankMixed.MixedArc

open QS.MixedArc

noncomputable section

variable {K : Type*} [Field K] [Algebra ℝ K]

structure MassScale (K : Type*) [Field K] [Algebra ℝ K] where
  v : Place K
  d : ℚ
  t : ℚ
  lo : -2 ≤ d
  hi : d ≤ -1
  dt : d ≤ t
  nt : t ≤ 0

namespace MassScale

variable {s : MassScale K} {a b j A B J : ℤ} {x y u v : K}

def degree (s : MassScale K) (a b j : ℤ) := a*s.d+b*s.t-j

structure Grade (s : MassScale K) (a b j : ℤ) (x y : K) : Prop where
  bd : s.v.Bound x (s.degree a b j)
  main : s.v.Bound y (s.degree a b j)
  err : s.v.Bound (x-y) (s.degree a b j-2*s.t)

def Rem (s : MassScale K) (x y : K) := s.v.Bound (x-y) (5*s.d-1)

theorem same (h : s.v.Bound x (s.degree a b j)) : s.Grade a b j x x :=
  ⟨h,h,by rw [sub_self]; exact s.v.zero _⟩

theorem real (s : MassScale K) (c : ℝ) :
    s.Grade 0 0 0 (algebraMap ℝ K c) (algebraMap ℝ K c) :=
  same ((s.v.real c).mono (by norm_num [degree]))

theorem Grade.mul (hx : s.Grade a b j x y) (hu : s.Grade A B J u v) :
    s.Grade (a+A) (b+B) (j+J) (x*u) (y*v) := by
  have he : s.degree (a+A) (b+B) (j+J) = s.degree a b j+s.degree A B J := by
    simp only [degree,Int.cast_add]
    ring
  refine ⟨he ▸ hx.bd.mul hu.bd,he ▸ hx.main.mul hu.main,?_⟩
  rw [he,show x*u-y*v=(x-y)*u+y*(u-v) by ring]
  exact ((hx.err.mul hu.bd).mono (by linarith)).add ((hx.main.mul hu.err).mono (by linarith))

theorem Grade.pow (hx : s.Grade a b j x y) (n : ℕ) :
    s.Grade (a*n) (b*n) (j*n) (x^n) (y^n) := by
  induction n with
  | zero =>
    simp only [Int.natCast_zero,mul_zero,pow_zero]
    exact same (s.v.one.bound.mono (by norm_num [degree]))
  | succ n ih =>
    simp only [Nat.cast_succ,mul_add,mul_one,pow_succ]
    exact ih.mul hx

private theorem compare (s : MassScale K) {a b j : ℤ} (hb : 0 ≤ b)
    (h1 : a+b+j ≤ 6) (h2 : 2*(a+b)+j ≤ 11) : 5*s.d-1 ≤ s.degree a b j := by
  have he : (a:ℚ)+b+j ≤ 6 := by exact_mod_cast h1
  have hf : 2*((a:ℚ)+b)+j ≤ 11 := by exact_mod_cast h2
  have hg : 0 ≤ (b:ℚ) := by exact_mod_cast hb
  have h3 := mul_le_mul_of_nonneg_left s.dt hg
  have h4 := mul_le_mul_of_nonneg_right he (show 0 ≤ s.d+2 by linarith [s.lo])
  have h5 := mul_le_mul_of_nonneg_right hf (show 0 ≤ -1-s.d by linarith [s.hi])
  unfold degree
  linarith

theorem Grade.lower (hx : s.Grade a b j x y) (hb : 0 ≤ b)
    (h1 : a+b+j ≤ 6) (h2 : 2*(a+b)+j ≤ 11) : s.Rem x 0 := by
  unfold Rem
  rw [sub_zero]
  exact hx.bd.mono (s.compare hb h1 h2)

theorem Grade.pair (hx : s.Grade a b j x y) (hb : 0 ≤ b-2)
    (h1 : a+(b-2)+j ≤ 6) (h2 : 2*(a+(b-2))+j ≤ 11) : s.Rem x y := by
  have hh := s.compare hb h1 h2
  apply hx.err.mono
  unfold degree at *
  push_cast at *
  linarith

theorem keep (s : MassScale K) (x : K) : s.Rem x x := by
  unfold Rem
  rw [sub_self]
  exact s.v.zero _

theorem Rem.add (hx : s.Rem x y) (hu : s.Rem u v) : s.Rem (x+u) (y+v) := by
  unfold Rem at *
  rw [show x+u-(y+v)=x-y+(u-v) by ring]
  exact hx.add hu

theorem Rem.congr (hx : s.Rem x y) (he : y = u) : s.Rem x u := he ▸ hx

theorem Grade.band (hx : s.Grade a 0 j x y)
    (h1 : a+j ≤ 3) (h2 : 2*a+j ≤ 6) : s.v.Bound x (3*s.d) := by
  apply hx.bd.mono
  have he : (a:ℚ)+j ≤ 3 := by exact_mod_cast h1
  have hf : 2*(a:ℚ)+j ≤ 6 := by exact_mod_cast h2
  have h4 := mul_le_mul_of_nonneg_right he (show 0 ≤ s.d+2 by linarith [s.lo])
  have h5 := mul_le_mul_of_nonneg_right hf (show 0 ≤ -1-s.d by linarith [s.hi])
  simp only [degree,Int.cast_zero,zero_mul]
  linarith

end MassScale

end
end QS.RankMixed.MixedArc
