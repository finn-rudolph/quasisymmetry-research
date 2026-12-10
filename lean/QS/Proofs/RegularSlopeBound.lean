module

public import QS.Proofs.RegularVelocity
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Exclusion of a pole of the mean by the two frozen velocity components.
Normalize by `s = 1/x`. The scaled quadrupoles `4 β t s² c` and
`4 β t s² d` then have respective residues 1 and −1. -/

public section
namespace QS.TStar.RegularChartPoint

/-- `16 β² t s⁶` times the velocity row, with the inverse slope eliminated.
Here `P = 2 s (c+d)`, `j = 2 β t s² (c-d)`. -/
private def scaledRow {R : Type*} [CommRing R] (s t b P j m n U V W h f o g : R) : R :=
  let H := U+V
  4*b*s^4*(m*U+n*V) +
    8*b^2*t*(3*P*s^4 + 4*h*g*s^5 + 2*(f-5*h)*s^6 + 2*(o-4)*s^4) +
    16*b^4*t^3*((4-o)*s^6 - 2*P*g*s^5) +
    8*b^2*t*j*((4*o-18)*s^4+4*g*s^3) +
    m*n*(s^2*(-8*H^2+4*H*b*t-8*V*b*t-8*W+16*b^2*t^2+4*h) -
      8*H*P*s - 4*H*s - 12*j + 4*P)

private theorem scaled_identity {F : Type} [Field F] (x t b c d U V W h f o g : F)
    (hx : x ≠ 0) :
    let s := x⁻¹
    scaledRow s t b (2*s*(c+d)) (2*b*t*s^2*(c-d)) (4*b*t*s^2*c) (4*b*t*s^2*d)
      U V W h f o g = 16*b^2*t*s^6*velocityRow t c d x b U V W h f o g := by
  dsimp only [scaledRow,velocityRow]
  field_simp
  ring

private def poleRow {R : Type*} [CommRing R] (s t b l r U V W h f o g : R) : R :=
  let P := 2-l*s
  let j := 1 + r*s - h*s^2 + b^2*t^2*s^2
  scaledRow s t b P j (b*t*s*P+j) (b*t*s*P-j) U V W h f o g

private theorem map_poleRow {R S : Type*} [CommRing R] [CommRing S] (φ : R →+* S)
    (s t b l r U V W h f o g : R) :
    φ (poleRow s t b l r U V W h f o g) =
      poleRow (φ s) (φ t) (φ b) (φ l) (φ r) (φ U) (φ V) (φ W)
        (φ h) (φ f) (φ o) (φ g) := by
  simp only [poleRow,scaledRow,map_add,map_sub,map_mul,map_pow,map_ofNat,map_neg,map_one]

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

private theorem poleRow_zero (p : RegularChartPoint k δ ν) (hx : p.x ≠ 0) :
    poleRow p.x⁻¹ p.t p.beta p.l (δ p.x / p.x) p.logC p.logD (δ (p.logC+p.logD))
      (algebraMap ℂ F k.hF) (algebraMap ℂ F k.hFF) (algebraMap ℂ F k.omF)
      (algebraMap ℂ F k.omG) = 0 := by
  let s := p.x⁻¹
  have hs : s*p.x = 1 := inv_mul_cancel₀ hx
  have hP : 2-p.l*s = 2*s*(p.c+p.d) := by rw [p.l_eq_sum]; linear_combination -2 * hs
  have hj : 1 + δ p.x/p.x*s - algebraMap ℂ F k.hF*s^2 + p.beta^2*p.t^2*s^2 =
      2*p.beta*p.t*s^2*(p.c-p.d) := by
    rw [div_eq_mul_inv, ← show s = p.x⁻¹ from rfl,p.dx,p.z_eq_diff]
    linear_combination -(s*p.x+1)*hs
  change poleRow s _ _ _ _ _ _ _ _ _ _ _ = 0
  simp only [poleRow,hP,hj]
  rw [show p.beta*p.t*s*(2*s*(p.c+p.d))+2*p.beta*p.t*s^2*(p.c-p.d) =
      4*p.beta*p.t*s^2*p.c by ring,
    show p.beta*p.t*s*(2*s*(p.c+p.d))-2*p.beta*p.t*s^2*(p.c-p.d) =
      4*p.beta*p.t*s^2*p.d by ring]
  rw [scaled_identity _ _ _ _ _ _ _ _ _ _ _ _ hx,p.velocityRow_zero,mul_zero]

/-- The mean is bounded even without a residue hypothesis or chart-row vanishing.
Only the field components for `t,a,c,d,u,v` enter the proof. -/
theorem x_bounded (p : RegularChartPoint k δ ν) : 0 ≤ ν p.x := by
  by_contra! hpole
  have hx : p.x ≠ 0 := by intro he; simp [he] at hpole
  have hpos : 0 < ν p.x⁻¹ := by
    obtain ⟨n,hn⟩ := WithTop.ne_top_iff_exists.mp (ν.ne_top_iff.mpr hx)
    rw [ν.map_inv,←hn]
    change ((0 : ℤ) : WithTop ℤ) < ((-n : ℤ) : WithTop ℤ)
    exact WithTop.coe_lt_coe.mpr (neg_pos.mpr (WithTop.coe_lt_coe.mp (hn ▸ hpole)))
  let O := valRing ν
  let lift (y : F) (hy : 0 ≤ ν y) : O := ⟨y,(mem_valRing _ _).mpr hy⟩
  let C := placeConstants p.place
  let s := lift _ hpos.le
  let t := lift _ p.positive.le
  let l := lift _ p.l_bounded
  let r := lift _ (regular_log_derivative p.place δ p.regular p.x)
  let U := lift _ (regular_log_derivative p.place δ p.regular p.c)
  let V := lift _ (regular_log_derivative p.place δ p.regular p.d)
  let W := lift _ (p.regular.1 _ (ν.map_le_add ((mem_valRing _ _).mp U.2)
      ((mem_valRing _ _).mp V.2)))
  have hz : poleRow s t (C (-(k.dl/2))) l r U V W (C k.hF) (C k.hFF) (C k.omF) (C k.omG) = 0 := by
    apply Subtype.ext
    exact (map_poleRow (valRing ν).subtype s t (C (-(k.dl/2))) l r U V W
      (C k.hF) (C k.hFF) (C k.omF) (C k.omG)).trans (poleRow_zero p hx)
  have he := congrArg (resMap ν) hz
  have hs : resMap ν s = 0 := (resMap_eq_zero_iff _).mpr hpos
  let := ((resMap ν).comp C).toAlgebra
  let : CharZero (ResField ν) := charZero_of_injective_ringHom ((resMap ν).comp C).injective
  rw [map_poleRow,map_zero,hs] at he
  norm_num [poleRow,scaledRow] at he

end QS.TStar.RegularChartPoint
