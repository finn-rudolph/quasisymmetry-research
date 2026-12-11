module

public import QS.Proofs.TypeIIJetAlgebra
public import QS.Lib.LaurentRegularLead
public import QS.Proofs.TypeIIArclength
public import QS.Proofs.StationaryWordRows
import QS.Proofs.Places
public import QS.Lib.LaurentDerivative
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic

public section
namespace QS.TStar.TypeIIJets

open HahnSeries LaurentSeries ChartWords

variable {K : Type*} [Field K] [Algebra ℂ K] [CharZero K]

noncomputable abbrev par (K : Type*) [Field K] : LaurentSeries K := single 1 1

theorem par_ne_zero : par K ≠ 0 := single_ne_zero one_ne_zero

theorem t_canonical {t : LaurentSeries K} (h : t = single (2 : ℤ) (-1/4)) :
    t = (-1/4) * (par K)^2 := by
  have e : (-1/4 : LaurentSeries K) = HahnSeries.C (-1/4 : K) := by simp only [map_div₀,map_neg,map_one,map_ofNat]
  rw [h,e,HahnSeries.C_apply,pow_two,par,single_mul_single,single_mul_single]
  norm_num

theorem differential_t_canonical {t : LaurentSeries K} (h : t = single (2 : ℤ) (-1/4)) :
    derivative K t = (-1/2) * par K := by
  have e : (-1/2 : LaurentSeries K) = HahnSeries.C (-1/2 : K) := by simp only [map_div₀,map_neg,map_one,map_ofNat]
  rw [h,e,HahnSeries.C_apply,par,single_mul_single,derivative_apply,hasseDeriv_single]
  norm_num [zsmul_eq_mul]

theorem const_lead (c : ℂ) : RegularLead (algebraMap ℂ (LaurentSeries K) c) (algebraMap ℂ K c) := by
  rw [HahnSeries.algebraMap_apply', PowerSeries.algebraMap_apply, ofPowerSeries_C]
  exact regularLead_const _

/-- The initial normalized coordinates for a parameter p, allowing arbitrary
ramification. The input on pD sends each integral series to residue zero. -/
theorem low_leads_in_parameter (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] LaurentSeries K)
    (B p W : LaurentSeries K) (hg : IsGerm k φ B)
    (hp : p ≠ 0) (Lp : RegularLead p 0) (ht : φ (coord .t) = (-1/4)*p^2)
    (hWdef : B*derivative K p = W) (Lw : RegularLead W 1)
    (hE : ∀ g a, RegularLead g a → RegularLead (p*B*derivative K g) 0)
    (hx : 0 ≤ (φ (xMean k)).orderTop) (hy : 0 ≤ (φ (coord .c - coord .d)).orderTop) :
    RegularLead (p*φ (coord .c)) (1/2) ∧ RegularLead (p*φ (coord .d)) (1/2) ∧
    RegularLead (p*φ (coord .a)) 0 ∧ RegularLead (p*φ (coord .u)) (-1) ∧
    RegularLead (p*φ (coord .v)) (-1) := by
  let : CharZero (LaurentSeries K) := charZero_of_injective_algebraMap (algebraMap K (LaurentSeries K)).injective
  let t := φ (coord .t)
  let c := φ (coord .c)
  let d := φ (coord .d)
  let a := φ (coord .a)
  let x := φ (xMean k)
  let y := φ (coord .c - coord .d)
  let beta := algebraMap ℂ (LaurentSeries K) (k.dl/2)
  have b2 : algebraMap ℂ (LaurentSeries K) k.dl = 2 * beta := by
    rw [← map_ofNat (algebraMap ℂ (LaurentSeries K)) 2, ← map_mul]
    congr 1; ring
  have hx' : x = a + beta*t := by simp [x,xMean,a,beta,t]
  have hy' : y = c-d := map_sub ..
  have ht' : t = (-1/4)*p^2 := ht
  have hd := hg.2.1 (coord .t)
  rw [D_coord_t,map_mul,map_sub,map_mul,map_sub,map_add,map_mul,map_ofNat,AlgHom.commutes,b2] at hd
  change t*(2*(c+d-a)-2*beta*t) = B*derivative K t at hd
  have dcurv : B * derivative K t = (-1/2)*p*W := by
    rw [ht',← laurentDerivation_apply,Derivation.leibniz,Derivation.leibniz_pow,
      show laurentDerivation K (-1/4 : LaurentSeries K) = 0 from by
        simpa only [map_div₀,map_neg,map_one,map_ofNat] using (laurentDerivation K).map_algebraMap (-1/4 : K)]
    simp only [Nat.reduceSub,pow_one,nsmul_eq_mul,smul_eq_mul,mul_zero,add_zero,
      laurentDerivation_apply]
    rw [← hWdef]; push_cast; ring
  have hW : W = p*(c+d-x) := by
    rw [dcurv,ht'] at hd
    rw [hx',ht']
    apply mul_left_cancel₀ hp
    linear_combination 2*hd
  have Lx := regularLead_of_order x hx
  have Ly := regularLead_of_order y hy
  have half : RegularLead (1/2 : LaurentSeries K) (1/2) := by
    simpa only [map_div₀,map_neg,map_one,map_ofNat] using (regularLead_const (1/2 : K))
  have quart : RegularLead (-1/4 : LaurentSeries K) (-1/4) := by
    simpa only [map_div₀,map_neg,map_one,map_ofNat] using (regularLead_const (-1/4 : K))
  have Lc : RegularLead (p*c) (1/2) := by
    have e : p*c = (1/2)*(W+p*x+p*y) := by rw [hW,hy']; ring
    rw [e]
    simpa using half.mul ((Lw.add (Lp.mul Lx)).add (Lp.mul Ly))
  have Ld : RegularLead (p*d) (1/2) := by
    have e : p*d = (1/2)*(W+p*x-p*y) := by rw [hW,hy']; ring
    rw [e]
    simpa using half.mul ((Lw.add (Lp.mul Lx)).sub (Lp.mul Ly))
  have Lt : RegularLead t 0 := by rw [ht',pow_two]; simpa using quart.mul (Lp.mul Lp)
  have La : RegularLead (p*a) 0 := by
    rw [show a = x-beta*t by rw [hx']; ring]
    simpa using Lp.mul (Lx.sub ((const_lead (K := K) _).mul Lt))
  have sigmaEq : φ (sigma k) = 2*y + algebraMap ℂ (LaurentSeries K) k.dl*t := by
    simp only [sigma,map_add,map_mul,map_sub,map_ofNat,AlgHom.commutes,hy',t,c,d]; ring
  have two : RegularLead (2 : LaurentSeries K) (2 : K) := by simpa only [map_ofNat] using regularLead_const (2 : K)
  have Lσ := Lp.mul ((two.mul Ly).add ((const_lead (K := K) k.dl).mul Lt))
  rw [← sigmaEq, zero_mul] at Lσ
  have logV (g : LaurentSeries K) (L : RegularLead (p*g) (1/2)) :
      RegularLead (p^2*B*derivative K g * (p*g)⁻¹) (-1) := by
    have he : p^2*B*derivative K g = p*B*derivative K (p*g)-W*(p*g) := by
      rw [laurentDerivative_mul,← hWdef]; ring
    rw [he]
    convert ((hE _ _ L).sub (Lw.mul L)).mul (L.inv (by norm_num)) using 1
    norm_num
  have hnc : c ≠ 0 := (Cert.isUnit_coord_c.map φ).ne_zero
  have hnd : d ≠ 0 := (Cert.isUnit_coord_d.map φ).ne_zero
  have dc := hg.2.1 (coord .c)
  have dd := hg.2.1 (coord .d)
  rw [D_coord_c,map_mul,map_add] at dc
  rw [D_coord_d,map_mul,map_sub] at dd
  refine ⟨Lc,Ld,La,?_,?_⟩
  · have e : p*φ (coord .u) = p^2*B*derivative K c*(p*c)⁻¹-p*φ (sigma k) := by
      rw [mul_assoc (p^2) B,← dc]
      change _ = p^2*(c*(_+_))*(p*c)⁻¹-_
      field_simp
      ring
    rw [e]
    simpa using (logV c Lc).sub Lσ
  · have e : p*φ (coord .v) = p^2*B*derivative K d*(p*d)⁻¹+p*φ (sigma k) := by
      rw [mul_assoc (p^2) B,← dd]
      change _ = p^2*(d*(_-_))*(p*d)⁻¹+_
      field_simp
      ring
    rw [e]
    simpa using (logV d Ld).add Lσ

/-- The initial position, slope, and velocity coefficients follow from the four
low field components alone. The two poles in the positions have the same residue. -/
theorem low_leads (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] LaurentSeries K)
    (W : LaurentSeries K) (hg : IsGerm k φ W) (ht : φ (coord .t) = single (2 : ℤ) (-1/4))
    (hw : 0 ≤ W.orderTop) (hw0 : W.coeff 0 = 1) (hx : 0 ≤ (φ (xMean k)).orderTop)
    (hy : 0 ≤ (φ (coord .c - coord .d)).orderTop) :
    let p := par K
    RegularLead (p*φ (coord .c)) (1/2) ∧ RegularLead (p*φ (coord .d)) (1/2) ∧
    RegularLead (p*φ (coord .a)) 0 ∧ RegularLead (p*φ (coord .u)) (-1) ∧
    RegularLead (p*φ (coord .v)) (-1) := by
  let p := par K
  have hp : derivative K p = 1 := by simp [p,par,derivative_apply,hasseDeriv_single]
  have Lw := regularLead_of_order W hw
  rw [hw0] at Lw
  apply low_leads_in_parameter k φ W p W hg par_ne_zero regularLead_p (t_canonical ht)
    (by rw [hp,mul_one]) Lw _ hx hy
  intro g a hg
  convert Lw.mul hg.euler using 1 <;> first | ring | simp

end QS.TStar.TypeIIJets
