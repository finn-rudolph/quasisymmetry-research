module

public import QS.Proofs.RegularChart
import QS.Lib.CertChart
import Mathlib.Algebra.CharP.Algebra
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! The sum of the two frozen velocity equations after clearing `8 c d t`.
The logarithmic derivatives `U = Dc/c` and `V = Dd/d` stay bounded even at a pole. -/

public section
namespace QS.TStar.RegularChartPoint

/-- The cleared velocity sum in mean and logarithmic coordinates. Here `W = D(U+V)`. -/
@[expose] def velocityRow {R : Type*} [CommRing R] (t c d x b U V W h f o g : R) : R :=
  let S := c+d
  let Y := c-d
  let H := U+V
  c*U+d*V + 3*S*x + 2*h*g*x - 5*h + f + (o-4)*x^2 +
    b^2*t^2*(4-o-4*S*g) + b*t*Y*(4*o+4*g*x-18) +
    c*d*t*(-8*H^2+4*H*b*t-16*H*S-4*H*x-8*V*b*t-8*W+
      16*b^2*t^2-24*b*Y*t+8*S*x+4*h)

private theorem trace_tables {F : Type} [Field F] [CharZero F] (w : Fin 24 → F)
    (ht : w 0 ≠ 0) (hc : w 1 ≠ 0) (hd : w 2 ≠ 0)
    (hti : w 7 = (w 0)⁻¹) (hci : w 8 = (w 1)⁻¹) (hdi : w 9 = (w 2)⁻¹) :
    let σ := w 10 * w 0 + 2*(w 1 - w 2)
    velocityRow (w 0) (w 1) (w 2) (w 3 + w 10 / 2 * w 0) (-(w 10 / 2))
      (w 4 + σ) (w 5 - σ) ((Data.D_u.numerator w + Data.D_v.numerator w) / 32)
      (w 11) (w 12) (w 15) (w 16) = 0 := by
  have f7 : factors 7 = [6] := by decide +kernel
  have f8 : factors 8 = [7] := by decide +kernel
  have f12 : factors 12 = [11] := by decide +kernel
  have f52 : factors 52 = [3, 1] := by decide +kernel
  have f53 : factors 53 = [4, 1] := by decide +kernel
  have f54 : factors 54 = [5, 1] := by decide +kernel
  have f76 : factors 76 = [3, 2] := by decide +kernel
  have f77 : factors 77 = [4, 2] := by decide +kernel
  have f78 : factors 78 = [5, 2] := by decide +kernel
  have f101 : factors 101 = [4, 3] := by decide +kernel
  have f102 : factors 102 = [5, 3] := by decide +kernel
  have f125 : factors 125 = [4, 4] := by decide +kernel
  have f126 : factors 126 = [5, 4] := by decide +kernel
  have f150 : factors 150 = [5, 5] := by decide +kernel
  have f227 : factors 227 = [10, 8] := by decide +kernel
  have f251 : factors 251 = [10, 9] := by decide +kernel
  have f635 : factors 635 = [10, 1, 0] := by decide +kernel
  have f707 : factors 707 = [10, 4, 0] := by decide +kernel
  have f4666 : factors 4666 = [9, 1, 7] := by decide +kernel
  have f4827 : factors 4827 = [2, 8, 7] := by decide +kernel
  have f4828 : factors 4828 = [3, 8, 7] := by decide +kernel
  have f4830 : factors 4830 = [5, 8, 7] := by decide +kernel
  have f4852 : factors 4852 = [3, 9, 7] := by decide +kernel
  have f4853 : factors 4853 = [4, 9, 7] := by decide +kernel
  have f5464 : factors 5464 = [15, 10, 8] := by decide +kernel
  have f6040 : factors 6040 = [15, 10, 9] := by decide +kernel
  have f116028 : factors 116028 = [11, 9, 8, 7] := by decide +kernel
  have f116029 : factors 116029 = [12, 9, 8, 7] := by decide +kernel
  have f127001 : factors 127001 = [16, 10, 3, 8] := by decide +kernel
  have f130283 : factors 130283 = [10, 3, 9, 8] := by decide +kernel
  have f140825 : factors 140825 = [16, 10, 3, 9] := by decide +kernel
  have f476633 : factors 476633 = [16, 10, 10, 9, 0] := by decide +kernel
  have f2784484 : factors 2784484 = [3, 3, 9, 8, 7] := by decide +kernel
  have f3126808 : factors 3126808 = [15, 10, 3, 9, 8] := by decide +kernel
  have f3130865 : factors 3130865 = [16, 11, 10, 9, 8] := by decide +kernel
  have f66827632 : factors 66827632 = [15, 3, 3, 9, 8, 7] := by decide +kernel
  have f66827825 : factors 66827825 = [16, 11, 3, 9, 8, 7] := by decide +kernel
  simp only [velocityRow,TermTable.numerator,Data.D_u,Data.D_v,Data.D_u_terms0,
    Data.D_v_terms0,List.map_cons,List.map_nil,List.sum_cons,List.sum_nil,
    f7,f8,f12,f52,f53,f54,f76,f77,
    f78,f101,f102,f125,f126,f150,f227,f251,
    f635,f707,f4666,f4827,f4828,f4830,f4852,f4853,
    f5464,f6040,f116028,f116029,f127001,f130283,f140825,f476633,
    f2784484,f3126808,f3130865,f66827632,f66827825,
    List.prod_cons,List.prod_nil,hti,hci,hdi,add_zero,mul_one]
  push_cast
  field_simp
  ring

variable {F : Type} [Field F] [Algebra ℂ F] {k : Constants ℂ}
    {δ : Derivation ℂ F F} {ν : AddValuation F (WithTop ℤ)}

noncomputable abbrev logC (p : RegularChartPoint k δ ν) := δ p.c / p.c
noncomputable abbrev logD (p : RegularChartPoint k δ ν) := δ p.d / p.d

/-- The velocity trace uses only the chart homomorphism and its differential equation. -/
theorem velocityRow_of_chart (φ : ChartRing →ₐ[ℂ] F) (hi : ∀ z, δ (φ z) = φ (D k z)) :
    let c₀ := φ (coord .c)
    let d₀ := φ (coord .d)
    let X := φ (xMean k)
    let b := algebraMap ℂ F (-(k.dl/2))
    let U := δ c₀ / c₀
    let V := δ d₀ / d₀
    velocityRow (φ (coord .t)) c₀ d₀ X b U V (δ (U+V))
      (algebraMap ℂ F k.hF) (algebraMap ℂ F k.hFF) (algebraMap ℂ F k.omF)
      (algebraMap ℂ F k.omG) = 0 := by
  intro c₀ d₀ X b U V
  have ht := ((Cert.isUnit_coord_t).map φ).ne_zero
  have hc := ((Cert.isUnit_coord_c).map φ).ne_zero
  have hd := ((Cert.isUnit_coord_d).map φ).ne_zero
  let : CharZero F := charZero_of_injective_ringHom (algebraMap ℂ F).injective
  let w := φ.toRingHom ∘ Cert.chartSymbols k
  have hinv (i : Fin 3) : φ (proj (xi i)) = (φ (coord (position i)))⁻¹ := by
    symm
    apply inv_eq_of_mul_eq_one_right
    rw [← map_mul,Cert.coord_mul_inv,map_one]
  have h := trace_tables w ht hc hd (hinv 0) (hinv 1) (hinv 2)
  have hU : U = w 4 + φ (sigma k) := by
    change δ (φ (coord .c)) / φ (coord .c) = _
    rw [hi,D_coord_c,map_mul,map_add,mul_div_cancel_left₀ _ hc]
    rfl
  have hV : V = w 5 - φ (sigma k) := by
    change δ (φ (coord .d)) / φ (coord .d) = _
    rw [hi,D_coord_d,map_mul,map_sub,mul_div_cancel_left₀ _ hd]
    rfl
  have hsum : U+V = φ (coord .u) + φ (coord .v) := by
    rw [hU,hV]
    change _ = w 4 + w 5
    ring
  have hnum (i : Coord) (hs : (fieldTable i).scale * 32 = 1) :
      (fieldTable i).numerator w = 32 * δ (φ (coord i)) := by
    rw [hi,D,chartDerivation_coord,field]
    have he := congrArg φ (Cert.numerator_eq k (fieldTable i) 32 hs)
    change φ.toRingHom _ = φ.toRingHom _ at he
    simpa [w,Cert.numerator_map,map_mul,map_natCast,Nat.cast_ofNat,map_ofNat] using he
  have hu := hnum .u (by norm_num [fieldTable,Data.D_u])
  have hv := hnum .v (by norm_num [fieldTable,Data.D_v])
  change Data.D_u.numerator w = _ at hu
  change Data.D_v.numerator w = _ at hv
  rw [hu,hv] at h
  have he : (32 * δ (φ (coord .u)) + 32 * δ (φ (coord .v))) / 32 =
      δ (U+V) := by rw [hsum,map_add]; ring
  rw [he] at h
  have hdl : w 10 = algebraMap ℂ F k.dl := φ.commutes _
  have hsig : φ (sigma k) = w 10 * w 0 + 2*(w 1-w 2) := by
    rw [hdl]; simp only [sigma,map_add,map_sub,map_mul,map_ofNat,AlgHom.commutes]; rfl
  have hx : X = w 3 + w 10 / 2 * w 0 := by
    rw [hdl]; simp only [X,xMean,map_add,map_mul,AlgHom.commutes,map_div₀,map_ofNat]; rfl
  have hb : b = -(w 10/2) := by simp only [b,map_neg,map_div₀,map_ofNat,hdl]
  dsimp only at h
  rw [←hsig,←hU,←hV,←hx,←hb] at h
  have hf : w 11 = algebraMap ℂ F k.hF := φ.commutes _
  have hff : w 12 = algebraMap ℂ F k.hFF := φ.commutes _
  have ho : w 15 = algebraMap ℂ F k.omF := φ.commutes _
  have hg : w 16 = algebraMap ℂ F k.omG := φ.commutes _
  rwa [hf,hff,ho,hg] at h

theorem velocityRow_zero (p : RegularChartPoint k δ ν) :
    velocityRow p.t p.c p.d p.x p.beta p.logC p.logD (δ (p.logC+p.logD))
      (algebraMap ℂ F k.hF) (algebraMap ℂ F k.hFF) (algebraMap ℂ F k.omF)
      (algebraMap ℂ F k.omG) = 0 := by
  exact velocityRow_of_chart p.point p.deriv

end QS.TStar.RegularChartPoint
