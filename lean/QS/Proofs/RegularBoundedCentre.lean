module

public import QS.Statements.RegularBoundedCentre
import QS.Proofs.RegularBoundedVelocity
import QS.Proofs.BoundedLeadingProfile
import QS.Proofs.BoundedFlatMixed
import QS.Proofs.BoundedTransverse
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace QS
namespace TStar.RegularChartPoint

open Polynomial

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

private noncomputable abbrev S (p : RegularChartPoint k δ ν) := p.c+p.d
private noncomputable abbrev Y (p : RegularChartPoint k δ ν) := p.c-p.d
private noncomputable abbrev P (p : RegularChartPoint k δ ν) := δ (Y p)
private noncomputable abbrev h (p : RegularChartPoint k δ ν) := p.point (algebraMap ℂ ChartRing k.hF)
private noncomputable abbrev g (p : RegularChartPoint k δ ν) := p.point (algebraMap ℂ ChartRing k.omG)

/-- The bounded leading profile in the notation of X78, including the parabolic family. -/
private abbrev BoundedProfile := Bounded.Profile

/-- X75's mixed cubic and X78's leading H₃,W₃,H₄ coefficient comparisons. -/
private theorem bounded_leading_profile (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hc : 0 ≤ ν p.c) (he : 0 ≤ ν p.d) (hx : ResidueIndep ν ![p.x])
    (hC : ν p.t ≤ ν (δ (S p) + 3*S p*p.x + 2*h p*g p*p.x - 5*h p +
      algebraMap ℂ F k.hFF + (algebraMap ℂ F k.omF - 4)*p.x^2)) :
    0 < ν (S p) ∧ BoundedProfile k := Bounded.leading_profile p hd hc he hx

/-- The mixed cubic on the determined profile as an identity modulo tO. -/
private theorem bounded_mixed_cubic (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c)
    (he : 0 ≤ ν p.d) (hk : BoundedProfile k) :
    ν p.t ≤ ν (S p*((2*h p-8*p.x^2) + S p*(8*S p-10*p.x))) := by
  simpa only [S,h,AlgHom.commutes] using Bounded.mixed_cubic p hc he hk

private theorem sum_order (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c) (he : 0 ≤ ν p.d)
    (hx : ResidueIndep ν ![p.x]) (hS : 0 < ν (S p)) (hk : BoundedProfile k) :
    ν p.t ≤ ν (S p) := by
  let q : Polynomial ℂ := C (2*k.hF) - C 8*X^2
  have hq : q ≠ 0 := by
    intro he
    have H := congrArg (fun f : Polynomial ℂ => f.coeff 2) he
    simp only [q,coeff_sub,coeff_C,coeff_C_mul,coeff_X_pow,coeff_zero] at H
    norm_num at H
  have hu := hx.val_aeval q hq
  simp only [q,map_sub,map_mul,map_pow,aeval_C,aeval_X,map_ofNat] at hu
  have hrest : 0 < ν (S p*(8*S p-10*p.x)) := by
    rw [ν.map_mul]
    apply add_pos_of_pos_of_nonneg hS
    apply ν.map_le_sub
    · rw [ν.map_mul,show ν (8 : F) = 0 by simpa only [map_ofNat] using p.place.trivial_on_const (8 : ℂ) (by norm_num),zero_add]; exact hS.le
    · rw [ν.map_mul,show ν (10 : F) = 0 by simpa only [map_ofNat] using p.place.trivial_on_const (10 : ℂ) (by norm_num),hx.singleton_val,add_zero]
  have H := bounded_mixed_cubic p hc he hk
  simp only [h,AlgHom.commutes] at H
  rwa [ν.map_mul,ν.map_add_eq_of_lt_left (hu.trans_lt hrest),hu,add_zero] at H

/-- Trace equation through its leading coefficient, with a remainder divisible by t. -/
private theorem bounded_trace (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c)
    (he : 0 ≤ ν p.d) (hk : BoundedProfile k) (hS : ν p.t ≤ ν (S p)) :
    ν p.t ≤ ν (δ (P p)-p.x*(P p+2*p.beta*g p)) := by
  simpa only [P,Y,g,AlgHom.commutes] using Bounded.trace p hc he hk hS

/-- The two first transverse coefficients in X78's H₄−H₃ and mixed-trace combinations. -/
private theorem bounded_transverse (p : RegularChartPoint k δ ν) (hc : 0 ≤ ν p.c)
    (he : 0 ≤ ν p.d) (hk : BoundedProfile k) (hS : ν p.t ≤ ν (S p))
    (hP : ν p.t ≤ ν (δ (P p)-p.x*(P p+2*p.beta*g p))) :
    0 < ν (p.x^2*(Y p)^2) ∧
    0 < ν (8*p.x*Y p*(p.x*(Y p)^2-Y p*P p+S p/p.t-Y p*p.beta*g p) + 2*p.beta*h p) := by
  simpa only [Y,P,S,h,g,AlgHom.commutes] using Bounded.transverse p hc he hk hS
    (by simpa only [Y,P,g,AlgHom.commutes] using hP)

/-- The C₃/t coefficient of 2βY is a unit. Its error belongs to
(Y,P)² + t(Y,P) + t²O after the three successive trace and radial pivots. -/
private theorem flat_radial_order (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hc : 0 ≤ ν p.c) (he : 0 ≤ ν p.d) (hx : ResidueIndep ν ![p.x])
    (hk : BoundedProfile k) (hh : k.hF = 0) (hg : k.omG = 0)
    (hS : ν p.t ≤ ν (S p)) (hY : 0 < ν (Y p)) :
    min (2 • ν (Y p)) (min (ν p.t + ν (Y p)) (2 • ν p.t)) ≤ ν (2*p.beta*Y p) := by
  have H := Bounded.flat_radial p hc he hx hk hh hg hS
  rcases le_total (ν p.t) (ν (Y p)) with hty | hyt
  · rw [min_eq_left hty] at H
    exact (min_le_right _ _).trans ((min_le_right _ _).trans H)
  · rw [min_eq_right hyt] at H
    exact (min_le_left _ _).trans H

/-- The flat mixed row is −32 β³ t³ modulo t⁴ once Y and DY belong to t²O. -/
private theorem flat_mixed_order (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hc : 0 ≤ ν p.c) (he : 0 ≤ ν p.d) (hx : ResidueIndep ν ![p.x])
    (hk : BoundedProfile k) (hh : k.hF = 0) (hg : k.omG = 0)
    (hS : ν p.t ≤ ν (S p)) (hY : 2 • ν p.t ≤ ν (Y p)) :
    4 • ν p.t ≤ ν (-32*p.beta^3*p.t^3) := Bounded.flat_mixed p hc he hx hk hh hg hS hY

private theorem bounded_false (p : RegularChartPoint k δ ν) (hd : k.dl ≠ 0)
    (hc : 0 ≤ ν p.c) (he : 0 ≤ ν p.d) (hx : ResidueIndep ν ![p.x]) : False := by
  have hC := p.bounded_velocity hc he
  obtain ⟨hS,hk⟩ := bounded_leading_profile p hd hc he hx (by simpa only [S,h,g,AlgHom.commutes] using hC)
  have hs := sum_order p hc he hx hS hk
  have htrace := bounded_trace p hc he hk hs
  obtain ⟨hY2,hmix⟩ := bounded_transverse p hc he hk hs htrace
  have hY : 0 < ν (Y p) := by
    rw [ν.map_mul,ν.map_pow,ν.map_pow,hx.singleton_val,nsmul_zero,zero_add] at hY2
    by_contra! H
    exact hY2.not_ge (nsmul_nonpos H _)
  have hP := p.regular.2 _ hY
  have hβ : ν (2*p.beta) = 0 := by
    rw [ν.map_mul,show ν (2 : F) = 0 by simpa only [map_ofNat] using p.place.trivial_on_const (2 : ℂ) (by norm_num),p.beta_val hd,add_zero]
  have hbr : 0 ≤ ν (p.x*(Y p)^2-Y p*P p+S p/p.t-Y p*p.beta*g p) := by
    apply ν.map_le_sub
    · apply ν.map_le_add _ (val_div_nonneg_of_le p.t_ne hs)
      apply ν.map_le_sub
      · rw [ν.map_mul,ν.map_pow,hx.singleton_val,zero_add]
        exact nsmul_nonneg hY.le _
      · rw [ν.map_mul]; exact add_nonneg hY.le hP.le
    · rw [ν.map_mul,ν.map_mul,p.beta_val hd,add_zero,g,AlgHom.commutes]
      exact add_nonneg hY.le (place_const_nonneg p.place _)
  have hfront : 0 < ν (8*p.x*Y p) := by
    rwa [ν.map_mul,ν.map_mul,hx.singleton_val,show ν (8 : F) = 0 by simpa only [map_ofNat] using p.place.trivial_on_const (8 : ℂ) (by norm_num),add_zero,zero_add]
  have hh : k.hF = 0 := by
    by_contra H
    have hz : ν (2*p.beta*h p) = 0 := by
      rw [ν.map_mul,hβ,h,AlgHom.commutes,p.place.trivial_on_const _ H,add_zero]
    have hprod := add_pos_of_pos_of_nonneg hfront hbr
    rw [← ν.map_mul] at hprod
    rw [ν.map_add_eq_of_lt_right (hz.trans_lt hprod),hz] at hmix
    exact (lt_irrefl _ hmix)
  have hg : k.omG = 0 := by
    by_contra H
    have hz : ν (2*p.beta*g p) = 0 := by
      rw [ν.map_mul,hβ,g,AlgHom.commutes,p.place.trivial_on_const _ H,add_zero]
    have hu : ν (p.x*(P p+2*p.beta*g p)) = 0 := by
      rw [ν.map_mul,ν.map_add_eq_of_lt_right (hz.trans_lt hP),hx.singleton_val,hz,add_zero]
    rw [ν.map_sub_eq_of_lt_right (hu.trans_lt (p.regular.2 _ hP)),hu] at htrace
    exact p.positive.not_ge htrace
  have hr := flat_radial_order p hd hc he hx hk hh hg hs hY
  rw [ν.map_mul,hβ,zero_add] at hr
  have hy : 2 • ν p.t ≤ ν (Y p) := by
    by_contra! H
    obtain ⟨v,hv⟩ := WithTop.ne_top_iff_exists.mp (lt_top_iff_ne_top.mp (lt_of_lt_of_le H le_top))
    obtain ⟨n,hn⟩ := WithTop.ne_top_iff_exists.mp (ν.ne_top_iff.mpr p.t_ne)
    rw [← hv,← hn,← WithTop.coe_nsmul,← WithTop.coe_nsmul,← WithTop.coe_add,
      ← WithTop.coe_min,← WithTop.coe_min,WithTop.coe_le_coe] at hr
    have hp : (0 : ℤ) < v := WithTop.coe_lt_coe.mp (hv ▸ hY)
    have ht : (0 : ℤ) < n := WithTop.coe_lt_coe.mp (hn ▸ p.positive)
    rw [← hv,← hn,← WithTop.coe_nsmul,WithTop.coe_lt_coe] at H
    simp only [nsmul_eq_mul,Nat.cast_ofNat] at H hr
    omega
  have hw := flat_mixed_order p hd hc he hx hk hh hg hs hy
  rw [ν.map_mul,ν.map_mul,ν.map_neg,show ν (32 : F) = 0 by simpa only [map_ofNat] using p.place.trivial_on_const (32 : ℂ) (by norm_num),
    ν.map_pow,ν.map_pow,p.beta_val hd,nsmul_zero,zero_add,zero_add] at hw
  obtain ⟨n,hn⟩ := WithTop.ne_top_iff_exists.mp (ν.ne_top_iff.mpr p.t_ne)
  have ht : (0 : ℤ) < n := WithTop.coe_lt_coe.mp (hn ▸ p.positive)
  rw [← hn,← WithTop.coe_nsmul,← WithTop.coe_nsmul,WithTop.coe_le_coe] at hw
  simp only [nsmul_eq_mul,Nat.cast_ofNat] at hw
  omega

end TStar.RegularChartPoint

open TStar

public theorem RegularBoundedCentre.proof : RegularBoundedCentre := by
  intro k hd I hI hJ _ _ F _ _ _ _ _ δ hi ν hp val ht hr hc he
  let p := RegularChartPoint.ofPrime I hJ hi hp hr ht
  have hn := RegularChartPoint.bounded_false p hd hc he
  obtain ⟨b,hb⟩ := exists_const_residue_of_not_indep hp (p.x_bounded_of_quadrupoles hc he) hn
  refine ⟨b,?_⟩
  change 0 < ν (p.point (xMean k - algebraMap ℂ ChartRing b))
  rwa [map_sub,AlgHom.commutes]

end QS
