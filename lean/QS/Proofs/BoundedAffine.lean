module

public import QS.Lib.ShortDifferentialSquare
public import QS.Proofs.BoundedResidueAlgebra
import Mathlib.Tactic.LinearCombination

/-! The leading H₃ row is quadratic in S. Completing its square bounds the
degree of S without a growth argument on an algebraic cover. -/

@[expose] public section
namespace QS.TStar.Bounded.State
open Polynomial ShortSquare

variable {R : Type} [Field R] {a : State R} {k : Constants ℂ}
abbrev Independent (a : State R) := Function.Injective (ev a.const a.x)

theorem Equations.affine (e : Equations a k) (hi : a.Independent) :
    ∃ A B : ℂ, a.s = a.const A*a.x + a.const B := by
  let l := 48*k.omF-176
  let m := 48*k.hF*k.omG
  let q₀ := -224*k.hF+80*k.hFF-16*k.hFFF
  let q₁ := 16*k.hF*k.omG-96*k.hF*k.lFG-48*k.hFF*k.omG
  let q₂ := -48*k.hF*(k.omG^2+k.lGG)-64*k.omF-48*k.lFF+64
  let q₃ := -16*k.omF*k.omG-32*k.lFG
  let w := 96*a.s + a.const l*a.x + a.const m
  have eq := e.rows .cubic
  norm_num [Row.first,Data.firstH03,values,complete,baseAt,Function.iterate_succ_apply',d_two,dnum] at eq
  rw [e.ds] at eq
  have hs : w^2 = a.const (m^2-192*q₀) + a.const (2*l*m-192*q₁)*a.x +
      a.const (l^2-192*q₂)*a.x^2 + a.const (-192*q₃)*a.x^3 := by
    simp only [w,l,m,q₀,q₁,q₂,q₃,map_sub,map_mul,map_add,map_neg,map_ofNat,map_pow]
    linear_combination 192*eq
  let U := poly4 (96*(5*k.hF-k.hFF)+l*k.hF) (-192*k.hF*k.omG+3*m) (96*(4-k.omF)+2*l) 0 0
  have dw : a.D w = -3*a.x*w + ev a.const a.x U := by
    simp only [w,U,ev4,map_add,map_sub,map_mul,map_neg,map_zero,map_ofNat,e.dconst,
      a.D.leibniz,smul_eq_mul,e.dx,e.ds,dnum,mul_zero,zero_mul,add_zero]
    ring
  obtain ⟨A,B,h⟩ := ShortSquare.affine _ _ hi _ e.dconst e.dx w U dw _ _ _ _ hs
  refine ⟨(A-l)/96,(B-m)/96,?_⟩
  have hn : (96:R) ≠ 0 := by
    rw [← map_ofNat a.const 96]
    exact (map_ne_zero a.const).mpr (by norm_num)
  simp only [map_div₀,map_sub,map_ofNat]
  field_simp
  dsimp only [w] at h
  linear_combination h

theorem Equations.affine_cases (e : Equations a k) (hi : a.Independent) :
    (a.s = 0 ∧ k.omF = 4 ∧ k.hFF = 5*k.hF ∧ k.hF*k.omG = 0) ∨
    (a.s = a.const (3/4)*a.x ∧ k.omF = 5/2 ∧ k.hFF = 0 ∧ k.hF = 0) := by
  obtain ⟨A,B,hS⟩ := e.affine hi
  have hd := congrArg a.D hS
  simp only [map_add,a.D.leibniz,e.dconst,e.dx,smul_eq_mul,mul_zero,add_zero] at hd
  rw [e.ds,hS] at hd
  obtain ⟨hc,hb,ha,_,_⟩ := compare_coeffs a.const a.x hi (A*k.hF-5*k.hF+k.hFF)
    (3*B+2*k.omG*k.hF) (2*A+k.omF-4) 0 0 (by
      simp only [map_add,map_sub,map_mul,map_ofNat,map_zero,zero_mul,add_zero]
      linear_combination -hd)
  have ho : k.omF = 4-2*A := by linear_combination ha
  have hf : k.hFF = (5-A)*k.hF := by linear_combination hc
  have H := e.cubic_zero
  rw [hS] at H
  unfold cubic at H
  obtain ⟨_,c₁,c₂,c₃,_⟩ := compare_coeffs a.const a.x hi
    (8*B^3+(12*k.hF-2*k.hFF)*B+2*k.hF^2*k.omG)
    (24*A*B^2-10*B^2-4*k.hF*k.omG*B+(2*k.hF*k.omF+2*k.hF-2*k.hFF)+(12*k.hF-2*k.hFF)*A)
    (24*A^2*B-20*A*B-2*k.omF*B-6*k.hF*k.omG-4*k.hF*k.omG*A)
    (8*A^3-10*A^2-2*k.omF*A+16-4*k.omF) 0 (by
      simp only [map_add,map_sub,map_mul,map_ofNat,map_pow,map_zero,zero_mul,add_zero]
      linear_combination H)
  rw [ho] at c₃ c₂ c₁
  have hA : A^2*(4*A-3) = 0 := by linear_combination c₃/2
  rcases mul_eq_zero.mp hA with hz | hz
  · have h0 : A = 0 := pow_eq_zero_iff (by decide : 2 ≠ 0) |>.mp hz
    subst A
    have hg : k.hF*k.omG = 0 := by linear_combination -3*c₂/2 - 4*hb
    have hB : B = 0 := by linear_combination hb/3 - 2*hg/3
    simp [hB] at hS
    exact Or.inl ⟨hS,by simpa using ho,by simpa using hf,hg⟩
  · have hA' : A = 3/4 := by linear_combination hz/4
    subst A
    have hg : k.hF*k.omG = 0 := by linear_combination -3*c₂/14 - 13*hb/28
    have hB : B = 0 := by linear_combination hb/3 - 2*hg/3
    rw [hB,hf] at c₁
    have hh : k.hF = 0 := by linear_combination 8*c₁/9
    exact Or.inr ⟨by simpa [hB] using hS,by linear_combination ho,by simp [hf,hh],hh⟩

end QS.TStar.Bounded.State
