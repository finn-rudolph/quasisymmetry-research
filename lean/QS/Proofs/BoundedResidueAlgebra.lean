module

public import QS.Proofs.BoundedLeadingRows
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! The residue equations hold in any differential quotient killing t. In
particular the mixed cubic can be used before passing to the residue field. -/

@[expose] public section
namespace QS.TStar.Bounded

def Profile (k : Constants ℂ) : Prop :=
  k.omF = 4 ∧ k.hFF = 5*k.hF ∧ k.hF*k.omG = 0 ∧ k.lFF = -4 ∧
  k.lFG = -2*k.omG ∧ k.lGG = -k.omG^2 ∧ k.mFFF = 8 ∧ k.mFFG = 6*k.omG ∧
  k.mFGG = 4*k.omG^2 ∧ k.mGGG = 2*k.omG^3 ∧ k.hFFF = 11*k.hF ∧ k.hFFFF = 6*k.hF

namespace State

variable {R : Type} [CommRing R] {a : State R} {k : Constants ℂ}

theorem cancel (a : State R) (m : ℕ) (hm : m ≠ 0) {u : R} (h : (m : R)*u = 0) : u = 0 := by
  have hu := (isUnit_iff_ne_zero.mpr (Nat.cast_ne_zero.mpr hm : (m : ℂ) ≠ 0)).map a.const
  rw [map_natCast] at hu
  exact hu.mul_right_inj.mp (h.trans (mul_zero _).symm)

theorem dnum (d : Derivation ℤ R R) (n : ℕ) [n.AtLeastTwo] : d (ofNat(n) : R) = 0 := d.map_natCast n

theorem d_two (d : Derivation ℤ R R) (u : R) : d (2*u) = 2*d u := by simp [two_mul]

theorem Equations.ds (e : Equations a k) :
    a.D a.s = (4-a.const k.omF)*a.x^2 - 3*a.x*a.s + 5*a.const k.hF -
      a.const k.hFF - 2*a.const k.omG*a.const k.hF*a.x := by
  have h := e.rows .radial
  norm_num [Row.first,Data.firstC3,values,complete,baseAt,Function.iterate_succ_apply',d_two,dnum] at h
  apply sub_eq_zero.mp
  apply a.cancel 4 (by decide)
  linear_combination -h

def cubic (x s h f o g : R) : R :=
  8*s^3 - 10*x*s^2 - 2*o*x^2*s + (16-4*o)*x^3 - 6*h*g*x^2 - 4*h*g*x*s +
  (2*h*o+2*h-2*f)*x + (12*h-2*f)*s + 2*h^2*g

theorem Equations.cubic_zero (e : Equations a k) :
    cubic a.x a.s (a.const k.hF) (a.const k.hFF) (a.const k.omF) (a.const k.omG) = 0 := by
  have h := e.rows .difference
  norm_num [Row.first,Data.firstW31,values,complete,baseAt,Function.iterate_succ_apply',d_two,dnum] at h
  have hd := congrArg a.D e.ds
  simp only [map_add,map_sub,a.D.leibniz,a.D.leibniz_pow,smul_eq_mul,nsmul_eq_mul,
    Nat.cast_ofNat,Nat.reduceSub,pow_one,e.dconst,e.dx,dnum,mul_zero,zero_mul,add_zero,zero_add,sub_zero] at hd
  rw [hd,e.ds] at h
  unfold cubic
  apply a.cancel 2 (by decide)
  linear_combination h

theorem Equations.profile_cubic (e : Equations a k) (hk : Profile k) :
    a.s*((2*a.const k.hF-8*a.x^2)+a.s*(8*a.s-10*a.x)) = 0 := by
  have h := e.cubic_zero
  obtain ⟨ho,hf,hhg,_⟩ := hk
  have hz := congrArg a.const hhg
  simp only [map_mul,map_zero] at hz
  simp only [cubic,ho,hf,map_ofNat,map_mul] at h
  linear_combination h + (6*a.x^2+4*a.x*a.s-2*a.const k.hF)*hz

theorem Equations.profile_trace (e : Equations a k) (hk : Profile k) (hs : a.s = 0) :
    a.D (a.D a.y) - a.x*(a.D a.y+2*a.beta k*a.const k.omG) = 0 := by
  have h := e.rows .trace
  obtain ⟨ho,_,_,hff,hfg,hgg,_⟩ := hk
  norm_num [Row.first,Data.firstW11,values,complete,baseAt,Function.iterate_succ_apply',
    d_two,dnum,ho,hff,hfg,hgg,hs,map_ofNat] at h
  apply a.cancel 4 (by decide)
  simp only [beta,map_neg]
  linear_combination -h

end State

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

theorem mixed_cubic (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c) (hd : 0 ≤ ν p.d)
    (hk : Profile k) :
    ν p.t ≤ ν ((p.c+p.d)*((2*algebraMap ℂ F k.hF-8*p.x^2)+(p.c+p.d)*(8*(p.c+p.d)-10*p.x))) := by
  let q := quotientMap p 1
  obtain ⟨D,hD⟩ := quotient_derivation p hc hd
  have eqs := reduced_equations p hc hd q D (by simpa using parameter_zero p 1) hD
  let s := sO p hc hd
  let x := xO p hc hd
  let target := s*((2*C p k.hF-8*x^2)+s*(8*s-10*x))
  have H : q target = 0 := by
    simp only [target,map_mul,map_add,map_sub,map_pow,map_ofNat]
    exact eqs.profile_cubic hk
  have hr := (quotient_zero_iff p 1 target).mp H
  rw [one_smul] at hr
  exact hr

theorem trace (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c) (hd : 0 ≤ ν p.d)
    (hk : Profile k) (hs : ν p.t ≤ ν (p.c+p.d)) :
    ν p.t ≤ ν (δ (δ (p.c-p.d))-p.x*(δ (p.c-p.d)+2*p.beta*algebraMap ℂ F k.omG)) := by
  let q := quotientMap p 1
  obtain ⟨D,hD⟩ := quotient_derivation p hc hd
  have eqs := reduced_equations p hc hd q D (by simpa using parameter_zero p 1) hD
  have hzero : q (sO p hc hd) = 0 := (quotient_zero_iff p 1 _).mpr (by rw [one_smul]; exact hs)
  let y := yO p hc hd
  let x := xO p hc hd
  let b := C p (-(k.dl/2))
  let target := DV p (DV p y) - x*(DV p y+2*b*C p k.omG)
  have H := eqs.profile_trace hk hzero
  change D (D (q y))-q x*(D (q y)+2*q b*q (C p k.omG)) = 0 at H
  have hh : q target = 0 := by
    rw [hD,hD] at H
    dsimp only [target]
    simp only [map_sub,map_mul,map_add,map_ofNat]
    exact H
  have hr := (quotient_zero_iff p 1 target).mp hh
  rw [one_smul] at hr
  exact hr

end QS.TStar.Bounded
