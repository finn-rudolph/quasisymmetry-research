module

public import QS.Proofs.CoreZeroElimNatural
import Mathlib.Tactic.Ring

/-! Linear combinations modulo jets through fourteen. All inverses are of coefficients proved nonzero along the core. -/

@[expose] public section

namespace QS.CoreZero.Elim

open Set Filter Topology Background CoreVariation
open scoped ContDiff

noncomputable section

variable {b : Background} {a d : C} {f g h k : F}

def Cong (b : Background) (f g : F) := Low b (f-g)

namespace Cong

theorem refl (f) : Cong b f f := by rw [Cong,sub_self]; exact .zero

theorem of_same (e : Same b f g) : Cong b f g := by
  apply Order.zero.eq
  filter_upwards [e] with x hx z
  exact (sub_eq_zero.mpr (hx z)).symm

theorem symm (e : Cong b f g) : Cong b g f := by
  simpa only [Cong,neg_sub] using (Order.neg e)

theorem trans (e : Cong b f g) (p : Cong b g h) : Cong b f h := by
  simpa only [Cong,sub_add_sub_cancel] using Order.add e p

theorem eq (e : Cong b f g) (p : g = h) : Cong b f h := p ▸ e
theorem left (e : Cong b f g) (p : f = h) : Cong b h g := p ▸ e

theorem add (e : Cong b f g) (p : Cong b h k) : Cong b (f+h) (g+k) := by
  rw [Cong,add_sub_add_comm]
  exact Order.add e p

theorem sub (e : Cong b f g) (p : Cong b h k) : Cong b (f-h) (g-k) := by
  rw [Cong,sub_sub_sub_comm]
  exact Order.sub e p

theorem mul (e : Cong b f g) (s : Sm b a) : Cong b (fixed a*f) (fixed a*g) := by
  rw [Cong,← mul_sub]
  exact Order.mul e s

theorem cancel (s : Sm b a) (p : UnitAt b a) (e : Cong b (fixed a*f) (fixed a*g)) :
    Cong b f g := by
  have k (h : F) : Cong b (fixed a⁻¹*(fixed a*h)) h := by
    apply of_same
    filter_upwards [p.near s] with x hx z
    exact inv_mul_cancel_left₀ hx _
  exact (k _).symm.trans ((e.mul (s.inv p)).trans (k _))

end Cong

/-- A span is an additive family containing all lower rows and
closed under coefficients with controlled angular derivatives. -/
structure Closed (b : Background) (P : F → Prop) : Prop where
  low : ∀ {f : F}, Low b f → P f
  sub : ∀ {f g : F}, P f → P g → P (f-g)
  mul : ∀ {f : F} {a : C}, P f → Regular b a → P (fixed a*f)

def Extend (b : Background) (P : F → Prop) (t f : F) : Prop :=
  ∃ a, Regular b a ∧ P (f-fixed a*t)

abbrev Span (b : Background) := Extend b (Low b)

variable {P Q : F → Prop} {t : F}

theorem base (b : Background) : Closed b (Low b) :=
  ⟨fun h => h,fun h k => h.sub k,fun h s => h.mul s.sm⟩

namespace Closed

theorem zero (p : Closed b P) : P 0 := p.low .zero

theorem add (p : Closed b P) (h : P f) (k : P g) : P (f+g) := by
  simpa only [zero_sub,sub_neg_eq_add] using p.sub h (p.sub p.zero k)

theorem congr (p : Closed b P) (h : P f) (e : Cong b f g) : P g := by
  simpa only [sub_sub_cancel] using p.sub h (p.low e)

theorem cancel (p : Closed b P) (s : Regular b a) (u : UnitAt b a) (e : P (fixed a*f)) : P f := by
  apply p.congr (p.mul e (s.inv u)) (Cong.of_same _)
  filter_upwards [u.near s.sm] with x hx z
  exact inv_mul_cancel_left₀ hx _

theorem extend (p : Closed b P) (t : F) : Closed b (Extend b P t) := by
  constructor
  · intro f h
    refine ⟨0,Natural.zero,?_⟩
    rw [show fixed (0:C) = 0 from rfl,zero_mul,sub_zero]
    exact p.low h
  · rintro f g ⟨a,sa,ha⟩ ⟨c,sc,hc⟩
    refine ⟨_,sa.sub sc,?_⟩
    rw [show fixed (a-c) = fixed a-fixed c from rfl,sub_mul,sub_sub_sub_comm]
    exact p.sub ha hc
  · rintro f a ⟨c,sc,hc⟩ sa
    refine ⟨_,sa.mul sc,?_⟩
    rw [show fixed (a*c) = fixed a*fixed c from rfl,mul_assoc,← mul_sub]
    exact p.mul hc sa

theorem incl (_p : Closed b P) (t : F) (h : P f) : Extend b P t f := by
  refine ⟨0,Natural.zero,?_⟩
  rwa [show fixed (0:C) = 0 from rfl,zero_mul,sub_zero]

theorem generator (p : Closed b P) (t : F) : Extend b P t t := by
  refine ⟨1,Natural.one,?_⟩
  rw [show fixed (1:C) = 1 from rfl,one_mul,sub_self]
  exact p.zero

theorem use (p : Closed b P) (inc : ∀ {f : F}, Q f → P f) (v : P t)
    (e : Extend b Q t f) : P f := by
  obtain ⟨a,s,k⟩ := e
  simpa only [sub_add_cancel] using p.add (inc k) (p.mul v s)

/-- Substitute a feedback term whose multiplier is zero on the core. -/
theorem feedback (p : Closed b P) (s : Regular b a) (z : Vanishes b a)
    (e : P (f-fixed a*f)) : P f := by
  apply p.cancel (Natural.one.sub s) (fun x hx => by
    rw [Pi.sub_apply,Pi.one_apply,z x hx,sub_zero]; exact one_ne_zero)
  rwa [show fixed (1-a) = 1-fixed a from rfl,sub_mul,one_mul]

end Closed

end
end QS.CoreZero.Elim
