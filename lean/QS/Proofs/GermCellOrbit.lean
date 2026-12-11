module

public import QS.Proofs.GermCellState
public import QS.Lib.LaurentBoundary
public import QS.Defs.IsGerm
import QS.Lib.LaurentPrimitive
import QS.Proofs.Places
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Realize the Euler-jet coordinates in the given Laurent field. -/

@[expose] public section
namespace QS.GermCell
open TStar ChartCalc HahnSeries LaurentSeries LaurentBoundary
noncomputable section

def parameter (k : Constants ℂ) : ℕ → ℂ
  | 0 => k.dl | 1 => k.hF | 2 => k.hFF | 3 => k.hFFF | 4 => k.hFFFF | 5 => k.omF
  | 6 => k.omG | 7 => k.lFF | 8 => k.lFG | 9 => k.lGG | 10 => k.mFFF | 11 => k.mFFG
  | 12 => k.mFGG | 13 => k.mGGG | _ => 0

variable {K : Type*} [Field K] [Algebra ℂ K] (k : Constants ℂ)
    (ψ : ChartRing →ₐ[ℂ] LaurentSeries K)

def ofChart : State (LaurentSeries K) where
  t := ψ (coord .t)
  c := ψ (coord .c)
  d := ψ (coord .d)
  a := ψ (coord .a)
  u := ψ (coord .u)
  v := ψ (coord .v)
  eta := ψ (coord .eta)
  x := ψ (xMean k)
  l := ψ (ell k)
  z := ψ (spin k)
  param j := C (algebraMap ℂ K (parameter k j))
  theta := euler (ψ (coord .t))

theorem constant_value (r : ℂ) :
    ψ (algebraMap ℂ ChartRing r) = C (algebraMap ℂ K r) := by
  rw [ψ.commutes, HahnSeries.algebraMap_apply' ℤ, PowerSeries.algebraMap_apply, ofPowerSeries_C]

theorem chart_t_ne : ψ (coord .t) ≠ 0 := (Cert.isUnit_coord_t.map ψ).ne_zero
theorem chart_c_ne : ψ (coord .c) ≠ 0 := (Cert.isUnit_coord_c.map ψ).ne_zero
theorem chart_d_ne : ψ (coord .d) ≠ 0 := (Cert.isUnit_coord_d.map ψ).ne_zero

variable [CharZero K] [CharZero (LaurentSeries K)]

theorem source_value (j : Fin 24) :
    (sourceLetter j).value (ofChart k ψ).coordinates = ψ (Cert.chartSymbols k j) := by
  have hi (i : Fin 3) : ψ (proj (xi i)) = (ψ (coord (position i)))⁻¹ :=
    eq_inv_of_mul_eq_one_right (by rw [← map_mul, Cert.coord_mul_inv, map_one])
  fin_cases j <;>
    simp [sourceLetter, Expr.value, State.coordinates, ofChart, parameter, Cert.chartSymbols,
      symbols, HahnSeries.algebraMap_apply' ℤ, PowerSeries.algebraMap_apply, ofPowerSeries_C, hi, position] <;> field_simp [chart_c_ne ψ, chart_d_ne ψ]

theorem field_value (i : Coord) : (ofChart k ψ).field i = ψ (TStar.D k (coord i)) := by
  have hq (q : ℚ) : ψ (algebraMap ℚ ChartRing q) = algebraMap ℚ (LaurentSeries K) q := by
    exact RingHom.congr_fun (Subsingleton.elim ((ψ : ChartRing →+* LaurentSeries K).comp
      (algebraMap ℚ ChartRing)) (algebraMap ℚ (LaurentSeries K))) q
  rw [State.field, TermTable.eval, Cert.D_coord, map_mul, hq]
  rw [show ψ ((fieldTable i).numerator (Cert.chartSymbols k)) = _ from Cert.numerator_map ψ.toRingHom _ _]
  congr 2
  funext j
  exact source_value k ψ j

/-- Only the derivation clause and the positive, finite order of t enter the field equations. -/
theorem ofChart_solves {V : LaurentSeries K}
    (intertwine : ∀ f, ψ (TStar.D k f) = V * derivative K (ψ f))
    (htpos : 0 < (ψ (coord .t)).orderTop) : (ofChart k ψ).Solves := by
  let s := ofChart k ψ
  have ht := chart_t_ne ψ
  have ho := (order_eq_orderTop_of_ne_zero ht).symm
  have hn := WithTop.coe_lt_coe.mp (ho ▸ htpos : (0 : WithTop ℤ) < ((ψ (coord .t)).order : ℤ))
  have hd : derivative K (ψ (coord .t)) ≠ 0 := by
    have := derivative_orderTop_of_ne_zero_exponent _ ho hn.ne'
    intro hz
    rw [hz, orderTop_zero] at this
    exact WithTop.top_ne_coe this
  have hl : s.l = -(V * derivative K s.t / s.t) := by
    have hi : ψ curv = (ψ (coord .t))⁻¹ :=
      eq_inv_of_mul_eq_one_right (by rw [← map_mul, coord_t_mul_curv, map_one])
    simp only [s, ofChart, ell, map_neg, map_mul, hi, intertwine, div_eq_mul_inv]
  have flow (f : LaurentSeries K) : s.δ f = V * derivative K f := by
    rw [State.δ_apply, hl]
    change (- -(V * derivative K (ψ (coord .t)) / ψ (coord .t)) / 2) *
      (2*ψ (coord .t)/derivative K (ψ (coord .t)) * derivative K f) = _
    field_simp [ht, hd]
  have act (f : ChartRing) : s.δ (ψ f) = ψ (TStar.D k f) := (flow _).trans (intertwine f).symm
  have hhalf : ψ (algebraMap ℂ ChartRing (k.dl/2)) = s.param 0 / 2 := by
    rw [constant_value, map_div₀, map_div₀, map_ofNat, map_ofNat]
    rfl
  have hdl : ψ (algebraMap ℂ ChartRing k.dl) = s.param 0 := constant_value ψ _
  have hf : ψ (algebraMap ℂ ChartRing k.hF) = s.param 1 := constant_value ψ _
  have hs : ψ (TStar.sigma k) = s.sig := by
    simp only [TStar.sigma, map_add, map_mul, map_sub, map_ofNat, hdl]; rfl
  have hx : s.x = s.a + (s.param 0 / 2)*s.t := by
    change ψ (xMean k) = _
    rw [xMean, map_add, map_mul, hhalf]; rfl
  have hz : s.z = 2*(s.c-s.d)+s.param 0*s.t/2 := by
    change ψ (spin k) = _
    simp only [spin, map_add, map_sub, map_mul, map_ofNat, hhalf]
    change 2*(s.c-s.d)+s.param 0/2*s.t = _
    ring
  change s.Solves
  refine ⟨ht, chart_c_ne ψ, chart_d_ne ψ, ?_, ?_, ?_, ?_, hz, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · change 2*s.t/derivative K s.t * derivative K s.t = 2*s.t
    exact div_mul_cancel₀ _ hd
  · intro j
    change 2*s.t/derivative K s.t * derivative K (C _) = 0
    simp [C_apply, derivative_apply, hasseDeriv_single]
  · have he := congrArg ψ (ell_eq k)
    simp only [map_add, map_mul, map_sub, map_ofNat, hdl] at he
    change s.l = 2*(s.a-s.c-s.d)+s.param 0*s.t at he
    linear_combination he/2 - hx
  · linear_combination -hx
  · change s.δ (ψ (xMean k)) = _
    rw [act, xMean, map_add (TStar.D k), Derivation.leibniz, Derivation.map_algebraMap,
      smul_zero, add_zero, smul_eq_mul, D_coord_a, D_coord_t]
    simp only [map_add, map_sub, map_mul, map_pow, map_ofNat, hdl, hhalf, hf]
    change s.param 1-s.a^2-2*s.param 0*s.t*s.c + s.param 0/2*
      (s.t*(2*(s.c+s.d-s.a)-s.param 0*s.t)) = _
    rw [hx,hz]; ring
  · change s.δ (ψ (coord .c)) = _
    rw [act, D_coord_c, map_mul, map_add, hs]; rfl
  · change s.δ (ψ (coord .d)) = _
    rw [act, D_coord_d, map_mul, map_sub, hs]; rfl
  · exact (act _).trans (field_value k ψ .u).symm
  · exact (act _).trans (field_value k ψ .v).symm
  · exact (act _).trans (field_value k ψ .eta).symm

end
end QS.GermCell
