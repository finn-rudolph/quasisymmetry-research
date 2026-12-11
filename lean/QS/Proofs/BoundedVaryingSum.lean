module

public import QS.Proofs.BoundedAffine

/-! The exceptional affine sum would force x²Y to be a polynomial. The
constant term of the trace, after substituting its first two derivatives,
is a nonzero multiple of β. -/

public section
namespace QS.TStar.Bounded.State
open ShortSquare Polynomial

variable {R : Type} [Field R] {a : State R} {k : Constants ℂ}

private theorem trace_obstruction (hi : a.Independent)
    (dc : ∀ c, a.D (a.const c) = 0) (dx : a.D a.x = -a.x^2)
    {b g gg u₀ u₁ u₂ u₃ : ℂ}
    (hp : 60*a.x^2*a.y = a.const u₀+a.const u₁*a.x+a.const u₂*a.x^2+a.const u₃*a.x^3)
    (ht : 15*a.const b-8*a.D (a.D a.y)-20*a.x*a.const b*a.const g-4*a.x*a.D a.y +
      16*a.const b*a.x^2*((a.const g)^2+a.const gg) +24*a.x^2*a.y = 0) : b = 0 := by
  have hx : a.x ≠ 0 := by
    intro hz
    apply (X_ne_zero : (X : ℂ[X]) ≠ 0)
    apply hi
    rw [ev_X,hz,map_zero]
  have hp' : -120*a.x^3*a.y+60*a.x^2*a.D a.y =
      -(a.const u₁*a.x^2+2*a.const u₂*a.x^3+3*a.const u₃*a.x^4) := by
    have H := congrArg a.D hp
    simp only [map_add,a.D.leibniz,a.D.leibniz_pow,dnum,dc,dx,smul_eq_mul,nsmul_eq_mul,
      Nat.cast_ofNat,Nat.reduceSub,pow_one] at H
    linear_combination H
  have hp'' := congrArg a.D hp'
  simp only [map_add,map_neg,a.D.leibniz,a.D.leibniz_pow,dnum,dc,dx,smul_eq_mul,nsmul_eq_mul,
    Nat.cast_ofNat,Nat.reduceSub,pow_one] at hp''
  obtain ⟨c,_,_,_,_⟩ := compare_coeffs a.const a.x hi (900*b) (20*u₁-1200*b*g)
    (24*u₂+960*b*(g^2+gg)) (12*u₃) 0 (by
      apply (mul_eq_zero.mp ?_).resolve_left (pow_ne_zero 2 hx)
      simp only [map_add,map_sub,map_mul,map_pow,map_ofNat,map_zero,zero_mul,add_zero]
      linear_combination 60*a.x^2*ht + 36*a.x*hp' + 8*hp'')
  linear_combination c/900

theorem Equations.varying_false (e : Equations a k) (hi : a.Independent)
    (hd : k.dl ≠ 0) (hs : a.s = a.const (3/4)*a.x) (ho : k.omF = 5/2)
    (hf : k.hFF = 0) (hh : k.hF = 0) : False := by
  let : CharZero R := charZero_of_injective_ringHom a.const.injective
  have dx : a.D a.x = -a.x^2 := by rw [e.dx,hh,map_zero,zero_sub]
  have dr : a.D (3/4) = 0 := by simpa only [map_div₀,map_ofNat] using e.dconst (3/4)
  have ds : a.D a.s = -(3/4)*a.x^2 := by
    conv_lhs => rw [hs,a.D.leibniz]
    simp only [smul_eq_mul,dx,map_div₀,map_ofNat,dr]
    ring
  have H := e.rows .cubic
  norm_num [Row.first,Data.firstH03,values,complete,baseAt,Function.iterate_succ_apply',
    d_two,dnum,dr,dx,ds,hs,hh,hf,ho,map_ofNat] at H
  obtain ⟨c₀,_,c₂,c₃,_⟩ := compare_coeffs a.const a.x hi (-16*k.hFFF) 0
    (-3*(16*k.lFF+37)) (-8*(4*k.lFG+5*k.omG)) 0 (by
      simp only [map_add,map_neg,map_mul,map_ofNat,map_zero,zero_mul,add_zero]
      linear_combination H)
  have hff : k.lFF = -37/16 := by linear_combination -c₂/48
  have hfg : k.lFG = -5/4*k.omG := by linear_combination -c₃/32
  have W := e.rows .mixed
  have T := e.rows .trace
  norm_num [Row.first,Data.firstW11,Data.firstW30,values,complete,baseAt,Function.iterate_succ_apply',
    d_two,dnum,dr,dx,ds,hs,hh,hf,ho,hff,hfg,map_ofNat] at W T
  let b := -(k.dl/2)
  let g := k.omG
  let gg := k.lGG
  let u₀ := b*(32*k.mFFF-199)
  let u₁ := 96*b*(k.mFFG-2*g)
  let u₂ := b*(96*k.mFGG-40*g^2+200*gg)
  let u₃ := 32*b*(g^3+3*g*gg+k.mGGG)
  have hp : 60*a.x^2*a.y = a.const u₀+a.const u₁*a.x+a.const u₂*a.x^2+a.const u₃*a.x^3 := by
    simp only [u₀,u₁,u₂,u₃,b,g,gg,map_add,map_sub,map_neg,map_mul,map_pow,map_div₀,map_ofNat]
    linear_combination 35*T-W
  have hb := trace_obstruction hi e.dconst dx hp (b := b) (g := g) (gg := gg) (by
    simp only [b,g,gg,map_neg,map_div₀,map_ofNat]
    linear_combination 2*T)
  exact (neg_ne_zero.mpr (div_ne_zero hd (by norm_num))) hb

end QS.TStar.Bounded.State
