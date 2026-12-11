module

public import QS.Proofs.CurveNoPoleIIFieldCheck
import QS.Lib.CertChart
import Mathlib.Tactic

public section
namespace QS.CurveNoPoleIIProof

open TStar Cert.Place Cert.Data.M152CurveIiAlt2Series

noncomputable section
variable {k : Constants ℂ} (c : Canonical k) [CharZero (LaurentSeries ℂ)]

theorem inv_coord (i : Fin 3) : (c.φ (coord (position i)))⁻¹ = c.φ (proj (xi i)) := by
  apply inv_eq_of_mul_eq_one_right
  rw [← map_mul,Cert.coord_mul_inv,map_one]

theorem symbol_value (i : Fin 24) :
    (symbol i).value (point c) = StationaryRows.inputs k c.φ i := by
  fin_cases i <;> first | rfl | exact inv_coord c 0 | exact inv_coord c 1 | exact inv_coord c 2

private theorem coord_model (i : Fin 24) (hi : i ≠ 6) :
    Models c (image i) (StationaryRows.inputs k c.φ i) := by
  have inv (i : Fin 3) {a : Expr} (w : Window) (h : Models c a (c.φ (coord (position i)))) :
      Models c (.inv a w) (c.φ (proj (xi i))) := (congrArg Inv.inv h).trans (inv_coord c i)
  fin_cases i
  · exact chart_t_value c
  · exact chart_c_value c
  · exact chart_d_value c
  · exact chart_a_value c
  · exact chart_u_value c
  · exact chart_v_value c
  · exact (hi rfl).elim
  · exact inv 0 _ (chart_t_value c)
  · exact inv 1 _ (chart_c_value c)
  · exact inv 2 _ (chart_d_value c)
  · exact (letter c 23).trans (const_eq c k.dl)
  · exact (letter c 24).trans (const_eq c k.hF)
  · exact (letter c 25).trans (const_eq c k.hFF)
  · exact (letter c 26).trans (const_eq c k.hFFF)
  · exact (letter c 27).trans (const_eq c k.hFFFF)
  · exact (letter c 28).trans (const_eq c k.omF)
  · exact (letter c 29).trans (const_eq c k.omG)
  · exact (letter c 30).trans (const_eq c k.lFF)
  · exact (letter c 31).trans (const_eq c k.lFG)
  · exact (letter c 32).trans (const_eq c k.lGG)
  · exact (letter c 33).trans (const_eq c k.mFFF)
  · exact (letter c 34).trans (const_eq c k.mFFG)
  · exact (letter c 35).trans (const_eq c k.mFGG)
  · exact (letter c 36).trans (const_eq c k.mGGG)

private theorem eval_formula (ok : Fin 24 → Bool)
    (hh : ∀ i, ok i → Models c (image i) (StationaryRows.inputs k c.φ i))
    (e : Formula) (he : e.usesOnly ok = true) :
    Models c (e.fill image) ((e.polynomial symbol).value (point c)) := by
  induction e with
  | v i => exact (hh i he).trans (symbol_value c i).symm
  | num n d =>
    change value c (.coeff _) = (((n : ℚ)/d : ℚ) : LaurentSeries ℂ)
    rw [integer, Rat.cast_div, Rat.cast_natCast, Rat.cast_natCast]
    change ((n : ℤ) : LaurentSeries ℂ) / _ = _
    rw [Int.cast_natCast]
  | neg _ ih => exact (ih he).neg
  | pow _ n ih => exact (ih he).pow n
  | add _ _ ih₁ ih₂ =>
    obtain ⟨ha,hb⟩ := Bool.and_eq_true_iff.mp he
    exact (ih₁ ha).add (ih₂ hb)
  | mul _ _ ih₁ ih₂ =>
    obtain ⟨ha,hb⟩ := Bool.and_eq_true_iff.mp he
    exact (ih₁ ha).mul (ih₂ hb)

private theorem chart_unit : Cert.mono (point c) 65793 ≠ 0 := by
  rw [Cert.mono_eq_prod_of_lt (point c) (N := 3) (by decide)]
  norm_num [Finset.prod_range_succ,Cert.digit,point,Cert.chartSymbols,symbols]
  exact ⟨⟨(Cert.isUnit_coord_t.map c.φ).ne_zero,(Cert.isUnit_coord_c.map c.φ).ne_zero⟩,
    (Cert.isUnit_coord_d.map c.φ).ne_zero⟩

private theorem field_eval (i : Coord) :
    (field i).value (point c) = c.φ (D k (coord i)) := by
  rw [field,ChartCalc.Expr.chart_value,show (fun j => (symbol j).value (point c)) =
    StationaryRows.inputs k c.φ from funext (symbol_value c)]
  rw [← ChartWords.val_words]
  exact StationaryRows.field_at k c.φ i

theorem average_value :
    value c chart_A = c.φ (D k (coord .u)) + (c.φ (coord .u))^2 - c.φ (coord .eta) := by
  have e := eval_formula c (fun i => i != 6) (fun i h => coord_model c i (by simpa using h))
    average average_uses
  rw [average_fill] at e
  have h := ChartCalc.Expr.value_zero_of_check (point c) (chart_unit c) _ average_check
  change (average.polynomial symbol).value (point c) +
    ((symbol 6).value (point c) + -((symbol 4).value (point c))^2) + -(field .u).value (point c) = 0 at h
  rw [field_eval,symbol_value,symbol_value] at h
  change _ + (c.φ (coord .eta) + -(c.φ (coord .u))^2) + -c.φ (D k (coord .u)) = 0 at h
  exact Eq.trans e (by linear_combination h)

theorem chart_e_value : value c chart_e = c.φ (coord .eta) := by
  change c.W * LaurentSeries.derivative ℂ (value c chart_u) + (value c chart_u)^2 + -(value c chart_A) = _
  rw [chart_u_value,average_value,← c.germ.2.1]
  ring

theorem image_model (i : Fin 24) : Models c (image i) (StationaryRows.inputs k c.φ i) := by
  by_cases h : i = 6
  · subst i; exact chart_e_value c
  · exact coord_model c i h

private theorem field_of_check (e : Formula) (i : Coord)
    (h : ((e.polynomial symbol).add (field i).neg).zeroCheck 65793 = true) :
    Models c (e.fill image) (c.φ (D k (coord i))) := by
  have htrue (f : Formula) : f.usesOnly (fun _ => true) = true := by induction f <;> simp_all [Formula.usesOnly]
  have m := eval_formula c _ (fun j _ => image_model c j) e (htrue e)
  have z := ChartCalc.Expr.value_zero_of_check (point c) (chart_unit c) _ h
  change _ + -(field i).value (point c) = 0 at z
  rw [field_eval] at z
  exact Eq.trans m (add_neg_eq_zero.mp z)

theorem chart_D_v_value : value c chart_D_v = c.φ (D k (coord .v)) := by
  rw [← velocity_fill]
  exact field_of_check c _ _ velocity_check

theorem chart_D_e_value : value c chart_D_e = c.φ (D k (coord .eta)) := by
  rw [← eta_fill]
  exact field_of_check c _ _ eta_check

end
end QS.CurveNoPoleIIProof
