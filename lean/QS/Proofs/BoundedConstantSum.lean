module

public import QS.Proofs.BoundedAffine

/-! In the constant-sum branch the highest quartic coefficient fixes the
remaining second profile derivative. Its constant coefficient fixes hFFFF. -/

public section
namespace QS.TStar.Bounded.State
open ShortSquare

variable {R : Type} [Field R] {a : State R} {k : Constants ℂ}

theorem beta_ne (a : State R) (hd : k.dl ≠ 0) : a.beta k ≠ 0 :=
  (map_ne_zero a.const).mpr (neg_ne_zero.mpr (div_ne_zero hd (by norm_num)))

theorem Equations.constant_profile (e : Equations a k) (hi : a.Independent)
    (hd : k.dl ≠ 0) (hs : a.s = 0) (ho : k.omF = 4) (hf : k.hFF = 5*k.hF)
    (hg : k.hF*k.omG = 0) : Profile k := by
  rcases k with ⟨d,h,f,i,j,o,g,ff,fg,gg,fff,ffg,fgg,ggg⟩
  change o = 4 at ho
  change f = 5*h at hf
  subst o f
  have H := e.rows .cubic
  norm_num [Row.first,Data.firstH03,values,complete,baseAt,Function.iterate_succ_apply',
    d_two,dnum,hs,map_ofNat] at H
  obtain ⟨c₀,_,c₂,c₃,_⟩ := compare_coeffs a.const a.x hi (i-11*h)
    (3*h*(2*fg+11*g)) (3*(ff+g^2*h+gg*h+4)) (2*(fg+2*g)) 0 (by
      simp only [map_add,map_sub,map_mul,map_pow,map_ofNat,map_zero,zero_mul,add_zero]
      apply a.cancel 16 (by decide)
      linear_combination -H)
  have h₃ : i = 11*h := sub_eq_zero.mp c₀
  have hfg : fg = -2*g := by linear_combination c₃/2
  have T := e.rows .trace
  have W := e.rows .mixed
  norm_num [Row.first,Data.firstW11,Data.firstW30,values,complete,baseAt,Function.iterate_succ_apply',
    d_two,dnum,hs,map_ofNat] at T W
  obtain ⟨w₀,w₁,w₂,w₃,_⟩ := compare_coeffs a.const a.x hi (4*ff+fff+8)
    (3*ff*g+3*ffg+17*fg+28*g) (6*fg*g+3*fgg+13*g^2+13*gg) (g^3+3*g*gg+ggg) 0 (by
      simp only [map_add,map_mul,map_pow,map_ofNat,map_zero,zero_mul,add_zero]
      apply (mul_eq_zero.mp ?_).resolve_left (a.beta_ne hd)
      apply a.cancel 32 (by decide)
      simp only [beta,map_neg,map_div₀,map_ofNat]
      linear_combination W - 35*T)
  have H₄ := e.rows .quartic
  norm_num [Row.first,Data.firstH04,values,complete,baseAt,Function.iterate_succ_apply',
    d_two,dnum,hs,map_ofNat] at H₄
  obtain ⟨r₀,_,_,_,r₄⟩ := compare_coeffs a.const a.x hi (2*(9*i+j-105*h))
    (8*i*g+24*ffg*h+300*fg*h+703*g*h)
    (6*(21*ff+2*fff+8*fg*g*h+4*fgg*h+31*g^2*h+31*gg*h+68))
    (4*(2*ff*g+4*ffg+35*fg+2*g^3*h+6*g*gg*h+54*g+2*ggg*h))
    (2*(2*fg*g+3*fgg+4*g^2+12*gg)) (by
      simp only [map_add,map_sub,map_mul,map_pow,map_ofNat]
      apply a.cancel 8 (by decide)
      linear_combination -H₄)
  have hgg : gg = -g^2 := by linear_combination w₂-r₄/2-4*g*hfg
  have hff : ff = -4 := by linear_combination c₂/3-h*hgg
  refine ⟨rfl,rfl,hg,hff,hfg,hgg,?_,?_,?_,?_,h₃,?_⟩
  · linear_combination w₀-4*hff
  · linear_combination w₁/3-g*hff-17*hfg/3
  · linear_combination w₂/3-2*g*hfg-13*hgg/3
  · linear_combination w₃-3*g*hgg
  · linear_combination r₀/2-9*h₃

end QS.TStar.Bounded.State
