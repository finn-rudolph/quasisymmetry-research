module

public import QS.Lib.ClockCurveExclusionEuler
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

/-! A coefficient strictly between orders zero and two, off the
integer lattice. The unknown multiple of 1/k is deliberately hidden.
This makes the same first-variation test work on both sides of 1. -/

@[expose] public section

namespace QS.ClockCurve.Curve

open ActiveClock TaylorField LaurentSeries IntermediateField

noncomputable section

structure Fraction {u : Curve} (w : EndPlace u) where
  pole : w.o u.k < 0
  e : Ser
  alg : e ∈ u.E
  nz : e ≠ 0
  pos : 0 < w.o e
  off : w.o e ≠ -w.o u.k
  bound : w.o e < -(2*w.o u.k)

namespace Fraction

variable {u : Curve} {w : EndPlace u} (f : Fraction w)

def Has (x : Ser) (a d : ℂ) :=
  ∃ b : ℂ, w.small ((x-c a-c b/u.k)/f.e-c d)

theorem little : w.small f.e := Or.inr f.pos

theorem short : w.small (u.k⁻¹^2/f.e) := by
  right
  rw [w.law.div (pow_ne_zero 2 (inv_ne_zero u.nk)) f.nz,w.law.pow (inv_ne_zero u.nk),
    w.law.inv u.nk]
  norm_num
  linarith [f.bound]

theorem const (a : ℂ) : f.Has (c a) a 0 := by
  refine ⟨0,Or.inl ?_⟩
  simp only [sub_self,map_zero,zero_div]

variable {f} {x y : Ser} {a b d r : ℂ}

theorem Has.first (h : f.Has x a d) : w.small (x-c a) := by
  obtain ⟨l,hl⟩ := h
  have hm := w.reg.add_mem hl.regular (w.const d)
  rw [sub_add_cancel] at hm
  convert (f.little.mul hm).add ((w.small_inv f.pole).mul (w.const l)) using 1
  rw [mul_div_cancel₀ _ f.nz,div_eq_mul_inv,mul_comm u.k⁻¹,sub_add_cancel]

theorem Has.reg (h : f.Has x a d) : x ∈ w.reg := by
  simpa only [sub_add_cancel] using w.reg.add_mem h.first.regular (w.const a)

theorem Has.coeffs (h : f.Has 0 a d) : a = 0 ∧ d = 0 := by
  have ha := h.first
  rw [zero_sub,← map_neg] at ha
  have ha' := neg_eq_zero.mp ha.const_zero
  refine ⟨ha',?_⟩
  obtain ⟨l,hl⟩ := h
  rw [ha',map_zero,sub_self,zero_sub,show -(c l/u.k) = c (-l)/u.k by rw [map_neg]; ring] at hl
  by_contra hd
  obtain ⟨hn,ho⟩ := hl.unit hd
  have h₁ : c (-l)/u.k ≠ 0 := by intro hh; rw [hh,zero_div] at hn; contradiction
  have h₂ : c (-l) ≠ 0 := by intro hh; rw [hh,zero_div] at h₁; contradiction
  rw [w.law.div h₁ f.nz,w.law.div h₂ u.nk,w.trivial _ ((map_ne_zero c).mp h₂)] at ho
  exact f.off (by linarith)

theorem Has.add (h : f.Has x a d) (g : f.Has y b r) : f.Has (x+y) (a+b) (d+r) := by
  obtain ⟨l,hl⟩ := h
  obtain ⟨m,hm⟩ := g
  refine ⟨l+m,?_⟩
  convert hl.add hm using 1
  rw [map_add,map_add,map_add]
  ring

theorem Has.mul (h : f.Has x a d) (g : f.Has y b r) :
    f.Has (x*y) (a*b) (a*r+d*b) := by
  have hy₀ := g.first
  have hy := g.reg
  obtain ⟨l,hl⟩ := h
  obtain ⟨m,hm⟩ := g
  refine ⟨l*b+a*m,?_⟩
  have hc := w.reg.add_mem hm.regular (w.const r)
  rw [sub_add_cancel] at hc
  have hh := ((w.small_inv f.pole).mul hc).mul (w.const l)
  convert ((((hl.mul hy).add (hm.mul (w.const a))).add hh).add
    (f.short.mul (w.const (l*m)))).add (hy₀.mul (w.const d)) using 1
  simp only [map_mul,map_add]
  ring

theorem Has.step (h : f.Has x a d) : f.Has (x*u.k⁻¹) 0 0 := by
  have hi : f.Has u.k⁻¹ 0 0 := by
    refine ⟨1,Or.inl ?_⟩
    simp only [map_zero,sub_zero,map_one,one_div,sub_self,zero_div]
  simpa only [mul_zero,add_zero] using h.mul hi

end Fraction

end

end QS.ClockCurve.Curve
