module

public import QS.Proofs.GermPoleLeading
public import QS.Proofs.GermPoleResults
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

/-! Interpret the face decisions at integral lower bounds, also for a zero series. -/

@[expose] public section
namespace QS.GermPole
open HahnSeries LaurentBoundary
open GermCell (State Chart exponent scaled)
noncomputable section

variable {K : Type*} [Field K] [CharZero K] [CharZero (LaurentSeries K)]

structure Frame (K : Type*) [Field K] [CharZero K] [CharZero (LaurentSeries K)] where
  s : State (LaurentSeries K)
  hs : s.Solves
  rows : RowsVanish s
  param : ℕ → K
  hparam : ∀ i, s.param i = C (param i)
  dl : param 0 ≠ 0
  hf : param 1 ≠ 0
  theta : s.theta = euler s.t
  n : ℤ
  hn : 0 < n
  κ : K
  hκ : κ ≠ 0
  ot : s.t.orderTop = n
  atT : At κ s.t n 1

namespace Frame
variable (g : Frame K)
def point (ch : Chart) (a e j : ℤ) := boundaryPoint g.s ch g.param g.κ g.n a e j

theorem faces (ch : Chart) {a e j : ℤ} (hx : (a : WithTop ℤ) ≤ g.s.x.orderTop)
    (hl : (e : WithTop ℤ) ≤ g.s.l.orderTop) (hp : (j : WithTop ℤ) ≤ (g.s.primary ch).orderTop) :
    FaceSystem ch (g.point ch a e j) :=
  boundary_faces g.s g.rows ch g.param g.hparam g.theta g.hκ g.hn g.atT hx hl hp

theorem exp_zero : exponent g.n 0 = 0 := by simp [exponent]

theorem exp_pos {j : ℤ} : 0 < exponent g.n j ↔ j < 0 := by
  rw [← g.exp_zero, GermCell.exponent_lt g.hn]

theorem exp_nonneg {j : ℤ} : 0 ≤ exponent g.n j ↔ j ≤ 0 := by
  rw [← not_lt, ← g.exp_zero, GermCell.exponent_lt g.hn, not_lt]

theorem exp_eq_one {j : ℤ} : exponent g.n j = 1 ↔ j+j+g.n = 0 := by
  unfold exponent
  rw [div_eq_iff (by exact_mod_cast g.hn.ne' : (g.n : ℚ) ≠ 0)]
  constructor <;> intro h
  · exact_mod_cast (show (j : ℚ)+j+g.n = 0 by linarith)
  · have h' : (j : ℚ)+j+g.n = 0 := by exact_mod_cast h
    linarith

theorem order_sum {f : LaurentSeries K} {j : ℤ} (ho : f.orderTop = j) (hj : j+j+g.n = 0) :
    2 • f.orderTop + g.s.t.orderTop = 0 := by
  rw [ho, g.ot, two_nsmul, ← WithTop.coe_add, ← WithTop.coe_add, hj, WithTop.coe_zero]

def BoundedCell : Prop :=
  0 < (g.s.x^2-g.s.param 1).orderTop ∧
    (0 < (g.s.l-g.s.x).orderTop ∨ 0 < (g.s.l-2*g.s.x).orderTop) ∧ 0 ≤ g.s.z.orderTop

def WallCell : Prop :=
  g.s.x.orderTop = 0 ∧ g.s.l.orderTop = 0 ∧ 2 • g.s.z.orderTop+g.s.t.orderTop = 0 ∧
    (0 < (g.s.l-2*g.s.x).orderTop ∨
      (0 < (3*g.s.l-4*g.s.x).orderTop ∧ 0 < (g.s.t*g.s.z^2-4).orderTop))

def IICell : Prop :=
  2 • g.s.l.orderTop+g.s.t.orderTop = 0 ∧ 0 < (g.s.t*g.s.l^2+1).orderTop ∧
    (g.s.z.orderTop = 0 ∨ g.s.t.orderTop < 2 • g.s.z.orderTop) ∧
    (g.s.x.orderTop = 0 ∨ (2 • g.s.x.orderTop = g.s.t.orderTop ∧
       g.s.t.orderTop < 2 • (g.s.x-2*g.s.param 1*g.s.t*g.s.l).orderTop))

def PolarCell : Prop :=
  2 • g.s.x.orderTop+g.s.t.orderTop = 0 ∧ g.s.x.orderTop < (g.s.l+2*g.s.x).orderTop ∧
    ((0 ≤ g.s.z.orderTop ∧ (0 < (9*g.s.t*g.s.x^2+1).orderTop ∨ 0 < (583*g.s.t*g.s.x^2-5).orderTop)) ∨
      (2 • g.s.z.orderTop+g.s.t.orderTop = 0 ∧ 0 < (57904*g.s.t*g.s.x^2+3711).orderTop ∧
        0 < (14476*g.s.t*g.s.z^2+119795).orderTop))

theorem polarSpin {j : ℤ} (hj : j < 0 → g.s.z.orderTop = j) (hq : 0 < exponent g.n j) :
    scaled g.κ g.s.z j ≠ 0 := GermCell.scaled_ne g.hκ (hj (g.exp_pos.mp hq))

end Frame

theorem at_rat (κ : K) (q : ℚ) : At κ (q : LaurentSeries K) 0 (q : K) := by
  rw [← map_ratCast (C : K →+* LaurentSeries K)]
  exact At.constant κ _

theorem at_scale {κ : K} (hκ : κ ≠ 0) {f : LaurentSeries K} {j : ℤ} {a : K}
    (h : At κ f j a) (q : ℚ) : At κ ((q : LaurentSeries K)*f) j ((q : K)*a) := by
  simpa only [zero_add] using (at_rat κ q).mul h hκ

theorem at_sub {κ : K} {f h : LaurentSeries K} {j : ℤ} {a b : K}
    (ha : At κ f j a) (hb : At κ h j b) : At κ (f-h) j (a-b) := by
  simpa only [sub_eq_add_neg] using ha.add hb.neg

theorem at_tsquare {κ : K} {t f : LaurentSeries K} {n j : ℤ} {a : K}
    (hk : κ ≠ 0) (ht : At κ t n 1) (hf : At κ f j a) (hj : j+j+n = 0) :
    At κ (t*f^2) 0 (a^2) := by
  have h := ht.mul (hf.mul hf hk) hk
  simpa only [show n+(j+j)=0 by omega,one_mul,← sq] using h

theorem at_affine_pos {κ : K} {f : LaurentSeries K} {a : K} (hk : κ ≠ 0)
    (hf : At κ f 0 a) (r t : ℚ) (h : (r:K)*a+t = 0) :
    0 < ((r : LaurentSeries K)*f+t).orderTop := by
  have he := (at_scale hk hf r).add (at_rat κ t)
  rw [h] at he
  exact he.strict

end
end QS.GermPole
