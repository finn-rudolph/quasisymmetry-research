module

public import QS.Proofs.RegularPolarFaces
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

namespace QS.TStar.PolarFace

/-- Cancel the two mixed-row derivatives. On the second root, differentiating
twice before substituting in W₃₁ produces the nonzero cubic. -/
public theorem subwall_speed {K : Type} [Field K] [CharZero K]
    (d : Derivation ℤ K K) (j : Jet K) (hb : j.b = 0)
    (dx : d j.x = j.k.hF-j.x^2) (dl : d j.l = j.dl) (d2l : d j.dl = j.ddl)
    (dh : d j.k.hF = 0) (hx : j.x ≠ 0) (hpiv : 3*j.k.hF-5*j.x^2 ≠ 0)
    (hw : value j .w11 = 0) (hm : value j .w30 = 0) (hd : value j .w31 = 0) :
    j.l = 2*j.x ∧ j.dp = j.p*(j.x-j.p) := by
  simp only [value,w11,w30,w31,hb,zero_pow (by decide : 2 ≠ 0),zero_mul,mul_zero,
    zero_add,add_zero,zero_sub,sub_zero,neg_zero] at hw hm hd
  have d2 : d (2 : K) = 0 := by simpa only [Nat.cast_ofNat] using d.map_natCast 2
  have d3 : d (3 : K) = 0 := by simpa only [Nat.cast_ofNat] using d.map_natCast 3
  have d4 : d (4 : K) = 0 := by simpa only [Nat.cast_ofNat] using d.map_natCast 4
  have hf : (j.l-2*j.x)*(3*j.l-4*j.x) = 0 := by linear_combination (35*hw-hm)/8
  have hL : j.l = 2*j.x := by
    rcases mul_eq_zero.mp hf with h | h
    · exact sub_eq_zero.mp h
    have H : 3*j.l = 4*j.x := sub_eq_zero.mp h
    have hU := congrArg d H
    simp only [d.leibniz,d2,d3,d4,smul_zero,mul_zero,add_zero,smul_eq_mul,dl,dx] at hU
    have hDU := congrArg d hU
    simp only [d.leibniz,map_sub,d.leibniz_pow,d2,d3,d4,smul_zero,mul_zero,add_zero,
      smul_eq_mul,nsmul_eq_mul,Nat.cast_ofNat,Nat.reduceSub,pow_one,d2l,dh,dx] at hDU
    have hL' : j.l = 4*j.x/3 := by linear_combination H/3
    have hU' : j.dl = 4*(j.k.hF-j.x^2)/3 := by linear_combination hU/3
    have hD' : j.ddl = -8*j.x*(j.k.hF-j.x^2)/3 := by linear_combination hDU/3
    rw [hL',hU',hD'] at hd
    exact ((mul_ne_zero hx hpiv) (by linear_combination 27*hd/16)).elim
  have hU := congrArg d hL
  simp only [d.leibniz,d2,d3,d4,smul_zero,mul_zero,add_zero,smul_eq_mul,dl,dx] at hU
  rw [hL,hU] at hw
  exact ⟨hL,by linear_combination -hw/2⟩

end QS.TStar.PolarFace

namespace QS.TStar.RegularChartPoint

open PolarFace Polynomial

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

public theorem subwall_leading (p : RegularChartPoint k δ ν) (hx : ResidueIndep ν ![p.x])
    (hz : ν p.z < 0) (hB : 0 < ν (spinAmplitude p)) (hrows : ∀ i, p.point (row8 k i) = 0) :
    let j := (polarJet p hx.singleton_val.ge hB.le).map (resMap ν)
    j.l = 2*j.x ∧ j.dl = 2*(j.k.hF-j.x^2) ∧ j.dp = j.p*(j.x-j.p) := by
  let := ((resMap ν).comp (placeConstants p.place)).toAlgebra
  let : CharZero (ResField ν) := charZero_resField p.place
  let a := polarJet p hx.singleton_val.ge hB.le
  let j := a.map (resMap ν)
  have ht := hx.transcendental_residue p.place a.x
  obtain ⟨d,dx,dl,d2l,_,_,_,dc⟩ := p.polar_residue_motion hx.singleton_val.ge hB.le hz
  have hB0 : j.b = 0 := (resMap_eq_zero_iff _).mpr hB
  have hX0 : j.x ≠ 0 := (resMap_ne_zero_iff _).mpr hx.singleton_val
  have hpiv : 3*j.k.hF - 5*j.x^2 ≠ 0 := by
    intro he
    apply ht
    refine ⟨C (3*k.hF) - C 5 * X^2,fun hp => ?_,?_⟩
    · have H := congrArg (fun f : Polynomial ℂ => f.coeff 2) hp
      simp only [coeff_sub,coeff_C,coeff_C_mul,coeff_X_pow,coeff_zero] at H
      norm_num at H
    · simpa only [map_sub,map_pow,map_mul,aeval_C,aeval_X,map_ofNat] using! he
  have faces := p.residue_face_zero hz hx.singleton_val.ge hB.le hrows
  obtain ⟨hL,hP⟩ := subwall_speed d j hB0 dx dl d2l (dc k.hF) hX0 hpiv
    (faces .w11 (.inr (.inl rfl))) (faces .w30 (.inr (.inr (.inl rfl))))
    (faces .w31 (Or.inl (Or.inr (Or.inl rfl))))
  have hU := congrArg d hL
  have dTwo : d (2 : ResField ν) = 0 := by simpa only [Nat.cast_ofNat] using d.map_natCast 2
  change d j.l = j.dl at dl
  change d j.x = j.k.hF-j.x^2 at dx
  simp only [d.leibniz,dTwo,dl,dx,smul_eq_mul,mul_zero,add_zero] at hU
  exact ⟨hL,hU,hP⟩

end QS.TStar.RegularChartPoint
