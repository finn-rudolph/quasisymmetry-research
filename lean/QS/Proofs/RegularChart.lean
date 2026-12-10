module

public import QS.Lib.RegularPlaceResidue
public import QS.Proofs.Places
import QS.Lib.CertChart
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! A differential chart point at a regular place above the divisor of `t`. -/

public section
namespace QS.TStar

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

structure RegularChartPoint (k : Constants ℂ) (δ : Derivation ℂ F F)
    (ν : AddValuation F (WithTop ℤ)) where
  point : ChartRing →ₐ[ℂ] F
  deriv (f : ChartRing) : δ (point f) = point (D k f)
  vanishes (f : ChartRing) : f ∈ J k → point f = 0
  place : IsPlace ν
  regular : IsDRegular ν δ
  positive : 0 < ν (point (coord .t))

namespace RegularChartPoint

@[expose] noncomputable def ofPrime (I : Ideal ChartRing) [I.IsPrime] [Algebra (FunctionField I) F]
    [IsScalarTower ℂ (FunctionField I) F] (hJ : J k ≤ I) (hi : IsInduced k I δ)
    (hp : IsPlace ν) (hr : IsDRegular ν δ) (ht : 0 < ν (toExt I F (coord .t))) :
    RegularChartPoint k δ ν where
  point := ⟨toExt I F, fun c => by simp [toExt,toFF,← IsScalarTower.algebraMap_apply]⟩
  deriv := hi
  vanishes f hf := by
    have he := Ideal.Quotient.eq_zero_iff_mem.mpr (hJ hf)
    change algebraMap (FunctionField I) F (algebraMap ChartRing (FunctionField I) f) = 0
    rw [IsScalarTower.algebraMap_apply ChartRing (ChartRing ⧸ I) (FunctionField I)]
    change algebraMap (FunctionField I) F (algebraMap _ _ (Ideal.Quotient.mk I f)) = 0
    rw [he, map_zero,map_zero]
  place := hp
  regular := hr
  positive := ht

variable (p : RegularChartPoint k δ ν)

noncomputable abbrev t := p.point (coord .t)
noncomputable abbrev x := p.point (xMean k)
noncomputable abbrev z := p.point (spin k)
noncomputable abbrev l := p.point (ell k)
noncomputable abbrev c := p.point (coord .c)
noncomputable abbrev d := p.point (coord .d)
noncomputable abbrev beta (_p : RegularChartPoint k δ ν) := algebraMap ℂ F (-(k.dl / 2))

theorem t_ne : p.t ≠ 0 := ((Cert.isUnit_coord_t).map p.point).ne_zero
theorem c_ne : p.c ≠ 0 := ((Cert.isUnit_coord_c).map p.point).ne_zero
theorem d_ne : p.d ≠ 0 := ((Cert.isUnit_coord_d).map p.point).ne_zero

theorem beta_ne (hd : k.dl ≠ 0) : p.beta ≠ 0 :=
  (map_ne_zero (algebraMap ℂ F)).mpr (neg_ne_zero.mpr (div_ne_zero hd (by norm_num)))

theorem beta_val (hd : k.dl ≠ 0) : ν p.beta = 0 :=
  p.place.trivial_on_const _ (neg_ne_zero.mpr (div_ne_zero hd (by norm_num)))

theorem l_eq_log : p.l = -(δ p.t / p.t) := by
  have hi : p.t * p.point curv = 1 := by rw [← map_mul,coord_t_mul_curv,map_one]
  rw [l,ell,map_neg,map_mul,← p.deriv,← inv_eq_of_mul_eq_one_right hi, div_eq_mul_inv]

theorem l_bounded : 0 ≤ ν p.l := by
  rw [p.l_eq_log,ν.map_neg]
  exact regular_log_derivative p.place δ p.regular _

theorem l_eq_sum : p.l = 2 * (p.x - (p.c + p.d)) := by
  have he := congrArg p.point (xMean_eq k)
  simp only [map_mul,map_ofNat,map_add] at he
  rw [l,ell_eq,map_add,map_mul,map_mul,map_sub,map_sub,map_ofNat]
  dsimp only [x,c,d]
  linear_combination -he

theorem z_eq_diff : p.z = 2 * (p.c - p.d) - p.beta * p.t := by
  simp [z,spin,c,d,beta,t,map_ofNat]

theorem dx : δ p.x = algebraMap ℂ F k.hF - p.x^2 + p.beta * (p.t * p.z) := by
  have hd : algebraMap ℂ F k.dl = 2 * algebraMap ℂ F (k.dl / 2) := by
    rw [← map_ofNat (algebraMap ℂ F) 2,← map_mul]
    congr 1
    ring
  rw [x,p.deriv,xMean,map_add,Derivation.leibniz,Derivation.map_algebraMap,
    smul_zero,add_zero,smul_eq_mul,D_coord_a,D_coord_t]
  simp only [map_add,map_mul,map_sub,map_pow,map_ofNat,AlgHom.commutes,t,z,spin,beta,map_neg]
  rw [hd]
  ring

theorem x_bounded_of_quadrupoles (hc : 0 ≤ ν p.c) (hd : 0 ≤ ν p.d) : 0 ≤ ν p.x := by
  let : CharZero F := charZero_of_injective_ringHom (algebraMap ℂ F).injective
  have he : p.x = algebraMap ℂ F (1/2) * p.l + (p.c+p.d) := by
    rw [p.l_eq_sum,map_div₀,map_one,map_ofNat]; ring
  rw [he]
  apply ν.map_le_add _ (ν.map_le_add hc hd)
  rw [ν.map_mul]
  exact add_nonneg (place_const_nonneg p.place _) p.l_bounded

theorem tz_bounded (hd : k.dl ≠ 0) (hx : 0 ≤ ν p.x) : 0 ≤ ν (p.t*p.z) := by
  have he : p.beta * (p.t*p.z) = δ p.x - algebraMap ℂ F k.hF + p.x^2 := by
    linear_combination -p.dx
  have h := ν.map_le_add (ν.map_le_add (p.regular.1 _ hx)
    (show 0 ≤ ν (-(algebraMap ℂ F k.hF)) by rw [ν.map_neg]; exact place_const_nonneg p.place _))
    (show 0 ≤ ν (p.x^2) by rw [ν.map_pow]; exact nsmul_nonneg hx _)
  rwa [← sub_eq_add_neg,← he,ν.map_mul,p.beta_val hd,zero_add] at h

end RegularChartPoint
end QS.TStar
