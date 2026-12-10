module

public import QS.Proofs.ExceptionalWallFaces
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

namespace QS.TStar.PolarFace

private theorem deriv_num {K : Type} [Field K] (d : Derivation ℤ K K) (n : ℕ) [n.AtLeastTwo] :
    d (ofNat(n) : K) = 0 := d.map_natCast n

/-- A quadratic in a moving letter with constant coefficients has zero
coefficients. This works over any extension of the differential constants. -/
private theorem quadratic_constant {K : Type} [Field K] [CharZero K] (D : Derivation ℤ K K)
    {A B C l : K} (a : D A = 0) (b : D B = 0) (c : D C = 0) (hl : D l ≠ 0)
    (e : A*l^2+B*l+C = 0) : A = 0 ∧ B = 0 ∧ C = 0 := by
  have e1 := congrArg D e
  simp only [map_zero,map_add,D.leibniz,D.leibniz_pow,a,b,c,smul_eq_mul,mul_zero,add_zero,
    nsmul_eq_mul,Nat.cast_ofNat,Nat.reduceSub,pow_one] at e1
  have e' : 2*A*l+B = 0 := (mul_eq_zero.mp (show (2*A*l+B)*D l = 0 by linear_combination e1)).resolve_right hl
  have e2 := congrArg D e'
  simp only [map_zero,map_add,D.leibniz,deriv_num,a,b,smul_eq_mul,mul_zero,add_zero] at e2
  have ha : A = 0 := (mul_eq_zero.mp (show A*(D l) = 0 by linear_combination e2/2)).resolve_right hl
  exact ⟨ha,by simpa [ha] using e',by grobner⟩

private def yn {K : Type*} [CommRing K] (b l : K) :=
  (2*b^2-14*b+6)*l^2 + (-3*b^2+35*b-20)*l + 2*b^2-30*b+16
private def un {K : Type*} [CommRing K] (b l : K) :=
  2*(l-2)*(b^2*l+b^2-10*b*l+6*b+12*l-16)

private theorem fixed_chart {K : Type} [Field K] [CharZero K] (E : Derivation ℤ K K)
    (b l y u : K) (hb : b ≠ 0) (h4 : b ≠ 4) (db : E b = 0)
    (dy : E y = -2*y*(y-1)) (hy : E y ≠ 0) (dl : E l = u-l*(y-1))
    (w : 2*(2*b+1)*u+(-4*b-8)*y-b*l+6*b+9*l^2-26*l+24 = 0)
    (m : 2*(-22*b^2+32*b+35)*u+2*(20*b^2+18*b-140)*y+(2*b^2-122*b+267)*l^2+
      (8*b^2+313*b-750)*l-64*b^2-174*b+712 = 0) : False := by
  let g := 4*b*(b-4)
  have hg : g ≠ 0 := mul_ne_zero (mul_ne_zero (by norm_num) hb) (sub_ne_zero.mpr h4)
  have hy' : g*y = yn b l := by unfold g yn; grobner
  have hu' : g*u = un b l := by unfold g un; grobner
  have dg : E g = 0 := by simp [g,E.leibniz,db,deriv_num]
  have e := congrArg E hy'
  simp only [yn,map_add,map_sub,map_neg,E.leibniz,E.leibniz_pow,deriv_num,dg,db,smul_eq_mul,
    nsmul_eq_mul,Nat.cast_ofNat,Nat.reduceSub,pow_one,mul_zero,zero_mul,add_zero,sub_zero,zero_sub] at e
  have hl : E l ≠ 0 := by
    intro he
    rw [he] at e
    apply hy
    exact (mul_eq_zero.mp (by simpa using e : g * E y = 0)).resolve_left hg
  let A := 2*b^4-24*b^3+132*b^2-422*b+168
  let B := 7*b^4-40*b^3-75*b^2+1052*b-512
  let C := -2*b^4+2*b^3+56*b^2-656*b+384
  have he : (l-2)*(A*l^2+B*l+C) = 0 := by
    rw [dl,dy] at e
    rw [(eq_div_iff hg).mpr ((mul_comm y g).trans hy'),
      (eq_div_iff hg).mpr ((mul_comm u g).trans hu')] at e
    field_simp [hg] at e
    dsimp only [A,B,C,g,yn,un] at e ⊢
    linear_combination -e
  have h2 : l-2 ≠ 0 := fun h => hl (by rw [sub_eq_zero.mp h,deriv_num])
  obtain ⟨a,b',c⟩ := quadratic_constant E (A := A) (B := B) (C := C)
    (by simp [A,E.leibniz,E.leibniz_pow,db,deriv_num])
    (by simp [B,E.leibniz,E.leibniz_pow,db,deriv_num])
    (by simp [C,E.leibniz,E.leibniz_pow,db,deriv_num]) hl ((mul_eq_zero.mp he).resolve_left h2)
  unfold A at a
  unfold B at b'
  unfold C at c
  grobner

/-- The two mixed faces alone exclude fixed nonzero amplitude outside four
when h and DX are nonzero. They also exclude the unit amplitude. -/
public theorem constant_amplitude_false {K : Type} [Field K] [CharZero K]
    (j : Jet K) (m : WallMotion j) (hh : j.k.hF ≠ 0) (hx : j.x ≠ 0)
    (hdx : m.d j.x ≠ 0) (hb : j.b ≠ 0) (h4 : j.b ≠ 4) (hc : m.d j.b = 0)
    (w : value j .w11 = 0) (r : value j .w30 = 0) : False := by
  obtain ⟨hp,hv,_⟩ := m.half_jets hb hc
  simp only [value,w11,w30,hp,hv] at w r
  let E := j.x⁻¹ • m.d
  let y := j.k.hF/j.x^2
  let l := j.l/j.x
  let u := j.dl/j.x^2
  have dy : E y = -2*y*(y-1) := by
    simp only [E,y,smul_apply,smul_eq_mul,m.d.leibniz_div,m.d.leibniz_pow,m.dx,m.dh,
      nsmul_eq_mul,Nat.cast_ofNat,Nat.reduceSub,pow_one]
    field_simp <;> ring
  apply fixed_chart E j.b l y u hb h4 (by simp [E,hc]) dy
  · rw [dy]; apply mul_ne_zero (mul_ne_zero (by norm_num) (div_ne_zero hh (pow_ne_zero 2 hx)))
    intro he
    have h : j.k.hF = j.x^2 := by
      have hy := sub_eq_zero.mp he
      simpa [y,div_eq_iff (pow_ne_zero 2 hx)] using hy
    exact hdx (by rw [m.dx,h,sub_self])
  · simp only [E,l,u,y,smul_apply,smul_eq_mul,m.d.leibniz_div,m.dx,m.dl]
    field_simp <;> ring
  · dsimp only [u,l,y]; field_simp; linear_combination 2*w
  · dsimp only [u,l,y]; field_simp; linear_combination 2*r

end QS.TStar.PolarFace
