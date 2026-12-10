module

public import QS.Lib.ChartCoordinatePlace
public import QS.Lib.CoordinateDerivation
import QS.Lib.CertChart
import QS.Proofs.Places
import Mathlib.Tactic.FinCases

/-! At the coordinate divisor a = 0, all chart functions and their chart derivatives
are integral. Negative exact shifts are therefore transversal. -/

-- The proof files supply primality of the zero ideal from the chart domain theorem.
set_option linter.concreteInstances false

public section
namespace QS.TStar

theorem isDStable_bot (k : Constants ℂ) : IsDStable k ⊥ := fun x hx => by
  rw [Ideal.mem_bot] at hx ⊢
  simp [hx]

theorem fieldCoord_t_derivative (k : Constants ℂ) {D' : Derivation ℂ ChartField ChartField}
    (hD : IsInduced k ⊥ D') :
    D' (fieldCoord .t) = fieldCoord .t *
      (2 * (fieldCoord .c + fieldCoord .d - fieldCoord .a) - algebraMap ℂ ChartField k.dl * fieldCoord .t) := by
  have h := hD (coord .t)
  change D' (fieldCoord .t) = toFF ⊥ (D k (coord .t)) at h
  rw [h,D_coord_t]
  simp only [map_mul,map_sub,map_add,map_ofNat]
  rfl

theorem fieldCoord_a_derivative (k : Constants ℂ) {D' : Derivation ℂ ChartField ChartField}
    (hD : IsInduced k ⊥ D') :
    D' (fieldCoord .a) = algebraMap ℂ ChartField k.hF - fieldCoord .a ^ 2 -
      2 * algebraMap ℂ ChartField k.dl * fieldCoord .t * fieldCoord .c := by
  have h := hD (coord .a)
  change D' (fieldCoord .a) = toFF ⊥ (D k (coord .a)) at h
  rw [h,D_coord_a]
  simp only [map_mul,map_sub,map_pow,map_ofNat]
  rfl

variable [(⊥ : Ideal ChartRing).IsPrime]

theorem exists_a_divisor (k : Constants ℂ) {D' : Derivation ℂ ChartField ChartField}
    (hD : IsInduced k ⊥ D') :
    ∃ ν : AddValuation ChartField (WithTop ℤ), IsPlace ν ∧ ν (fieldCoord .a) = 1 ∧
      (∀ x ∈ otherCoordinateField .a, x ≠ (0 : ChartField) → ν x = 0) ∧
      ∀ s : ℤ, IsExactShift ν D' s → s < 0 → IsTransversal ν D' s := by
  obtain ⟨ν,hp,ha,hc,hres⟩ := chart_coordinate_place .a
  have hk {x : ChartField} (hx : x ∈ otherCoordinateField .a) (hn : x ≠ 0) : ν x = 0 :=
    hc ⟨x,hx⟩ (fun he => hn (congrArg Subtype.val he))
  have hK (x : ChartField) (hx : x ∈ otherCoordinateField .a) : 0 ≤ ν x := by
    by_cases hn : x = 0
    · simp [hn]
    · exact (hk hx hn).ge
  have hν (j : Coord) (hj : j ≠ .a) : ν (fieldCoord j) = 0 :=
    hk (otherCoordinate_mem hj) (fieldCoord_independent.ne_zero j)
  have hchart (g : ChartRing) : toFF ⊥ g ∈ valRing ν := by
    obtain ⟨P,rfl⟩ := Ideal.Quotient.mkₐ_surjective ℂ relations g
    induction P using MvPolynomial.induction_on with
    | C c => exact (placeConstants hp c).2
    | add u v hu hv => rw [map_add,map_add]; exact (valRing ν).toSubring.add_mem hu hv
    | mul_X u j hu =>
      rw [map_mul,map_mul]
      apply (valRing ν).toSubring.mul_mem hu
      apply (mem_valRing _ _).mpr
      cases j with
      | inl j =>
        change 0 ≤ ν (fieldCoord j)
        by_cases hj : j = .a
        · simp [hj,ha]
        · exact (hν _ hj).ge
      | inr j =>
        have he : fieldCoord (position j) * toFF ⊥ (proj (xi j)) = 1 := by
          change toFF ⊥ _ * toFF ⊥ _ = 1
          rw [← map_mul,Cert.coord_mul_inv,map_one]
        change 0 ≤ ν (toFF ⊥ (proj (xi j)))
        rw [← inv_eq_of_mul_eq_one_right he,ν.map_inv,hν _ (by fin_cases j <;> decide)]
        simp
  have hdK (c : otherCoordinateField .a) : 0 ≤ ν (D' (c : ChartField)) :=
    deriv_integral_on_adjoined_field D' _ hK (fun x hx => by
      obtain ⟨j,_,rfl⟩ := hx
      have h := hD (coord j)
      change D' (fieldCoord j) = toFF ⊥ (D k (coord j)) at h
      rw [h]
      exact (mem_valRing _ _).mp (hchart _)) c c.2
  exact ⟨ν,hp,ha,fun _ hx hn => hk hx hn,fun _ hs hneg =>
    transversal_of_negative_shift D' hp _ (fun c => hK c c.2) hdK hres hs hneg⟩

/-- Nonvanishing as a polynomial in the seven independent coordinates can be tested at
the point with all seven coordinates one. -/
theorem fieldCoord_aeval_ne_zero (P : MvPolynomial Coord ℂ)
    (hp : MvPolynomial.eval (fun _ => (1 : ℂ)) P ≠ 0) : MvPolynomial.aeval fieldCoord P ≠ 0 := by
  intro he
  exact hp (by rw [fieldCoord_independent.eq_zero_of_aeval_eq_zero P he,map_zero])

end QS.TStar
