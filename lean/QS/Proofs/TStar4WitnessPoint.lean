module

public import QS.Defs.TStarSystem
public import QS.Data.TStar4Witness
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum

/-! The two witnesses use the same rational point (1,1,-1,2,0,0,0). Evaluation at this
point factors through the quotient. The numerator of a specialized table can be checked
in ℤ before mapping to ℂ. -/

@[expose] public section

namespace QS.TStar.Witness


def complexify (k : Constants ℤ) : Constants ℂ :=
  ⟨k.dl, k.hF, k.hFF, k.hFFF, k.hFFFF, k.omF, k.omG, k.lFF, k.lFG, k.lGG,
    k.mFFF, k.mFFG, k.mFGG, k.mGGG⟩

def values (k : Constants ℤ) : Fin 24 → ℤ := symbols 1 1 (-1) 2 0 0 0 1 1 (-1) id k

def coordinateValue : Coord → ℤ
  | .t | .c => 1
  | .d => -1
  | .a => 2
  | .u | .v | .eta => 0

noncomputable section

def polyPoint : Poly →ₐ[ℂ] ℂ :=
  MvPolynomial.aeval (Sum.elim (fun i => (coordinateValue i : ℂ))
    (fun j => (coordinateValue (position j) : ℂ)))

theorem relations_vanish : relations ≤ RingHom.ker polyPoint.toRingHom := by
  apply Ideal.span_le.mpr
  rintro _ ⟨i, rfl⟩
  change polyPoint (relation i) = 0
  fin_cases i <;> norm_num [relation, polyPoint, position, x, xi, coordinateValue]

def point : ChartRing →ₐ[ℂ] ℂ := Ideal.Quotient.liftₐ relations polyPoint (fun _ hp => relations_vanish hp)

theorem point_proj (p : Poly) : point (proj p) = polyPoint p := rfl

theorem map_numerator {A B : Type*} [CommRing A] [CommRing B] (f : A →+* B)
    (s : TermTable) (z : Fin 24 → A) : f (s.numerator z) = s.numerator (f ∘ z) := by
  simp [TermTable.numerator, map_list_sum, map_list_prod, List.map_map, Function.comp_def]

theorem polyPoint_specialize (k : Constants ℤ) (s : TermTable) :
    polyPoint (specialize (complexify k) s) =
      algebraMap ℚ ℂ s.scale * ((s.numerator (values k) : ℤ) : ℂ) := by
  change polyPoint.toRingHom (_ * _) = _ * Int.castRingHom ℂ _
  rw [map_mul, RingHom.map_rat_algebraMap, map_numerator, map_numerator]
  congr 2
  funext i
  fin_cases i <;> simp [symbols, complexify, x, xi, polyPoint, values, coordinateValue, position]

theorem point_row_zero (k : Constants ℤ) (j : Fin 4)
    (h : (rowTable j).numerator (values k) = 0) : point (row (complexify k) j) = 0 := by
  rw [row, point_proj, polyPoint_specialize, h, Int.cast_zero, mul_zero]

theorem point_Dcoord (k : Constants ℤ) (i : Coord) :
    point (D (complexify k) (coord i)) =
      algebraMap ℚ ℂ (fieldTable i).scale * (((fieldTable i).numerator (values k) : ℤ) : ℂ) := by
  rw [D, chartDerivation_coord, point_proj, field, polyPoint_specialize]

/-- At a zero of all seven components, every differentiated polynomial evaluates to zero. -/
theorem point_D_zero (k : Constants ℤ) (h : ∀ i, (fieldTable i).numerator (values k) = 0)
    (g : ChartRing) : point (D (complexify k) g) = 0 := by
  have hf (i : Coord) : polyPoint (field (complexify k) i) = 0 := by
    rw [field, polyPoint_specialize, h, Int.cast_zero, mul_zero]
  obtain ⟨p, rfl⟩ := (Ideal.Quotient.mkₐ_surjective ℂ relations) g
  change point (D _ (proj p)) = 0
  rw [D, chartDerivation_proj, point_proj]
  induction p using MvPolynomial.induction_on with
  | C r => simp
  | add p q hp hq => simp [hp, hq]
  | mul_X p i hp =>
    rw [Derivation.leibniz, smul_eq_mul, smul_eq_mul, map_add, map_mul, map_mul, hp,
      mul_zero, add_zero]
    cases i <;> simp [polyDerivation, hf]

end
end QS.TStar.Witness
