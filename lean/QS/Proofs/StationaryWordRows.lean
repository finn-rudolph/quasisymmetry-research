module

public import QS.Lib.WeightedChartWords
public import QS.Proofs.StationaryChartFaces
public import QS.Lib.CertChart
import Mathlib.Tactic

/-! Two equations in the stationary chart. The first derivative of the stationary
velocity relation solves for η. Its second derivative is obtained by the product rule
on the original chart letters, including the three inverse letters. -/

@[expose] public section
namespace QS.TStar.StationaryRows

open ChartWords

def pos (b : Bool) : Coord := if b then .d else .c
def vel (b : Bool) : Coord := if b then .v else .u
def sign (b : Bool) : ℚ := if b then -1 else 1

def fieldWords (i : Coord) := words (fieldTable i)

def derivLetters (i : Fin 24) : Row :=
  if h : i.val < 7 then fieldWords (![Coord.t, .c, .d, .a, .u, .v, .eta] ⟨i,h⟩)
  else if h' : i.val < 10 then
    times (-1) [i,i] (fieldWords (position ⟨i.val-7, by omega⟩))
  else []

def first (b : Bool) : Row := fieldWords (vel b) ++ times 4 [] (fieldWords (pos b))
def etaRow (b : Bool) : Row := (first b).filter (fun t => !(t.2.contains 6))
def speedRow (b : Bool) : Row := diff derivLetters (first b)
def fourthRow : Row := words Data.R0_Xi

def w : Fin 24 → ℤ := StationaryFaces.weight
def v (i : Fin 24) : ℤ := if i = 6 then 2 else if i = 8 ∨ i = 9 then 1 else 0
def zdeg (b : Bool) (i : Fin 24) : ℕ := if i = (if b then 4 else 5) ∨ i = 6 then 1 else 0

theorem eta_bounds (b : Bool) :
    bounded (etaRow b) w 2 ∧ bounded (etaRow b) v 2 ∧ degBound (etaRow b) (zdeg b) 1 := by
  cases b <;> decide +kernel

theorem speed_bounds (b : Bool) :
    bounded (speedRow b) w 3 ∧ bounded (speedRow b) v 3 ∧ degBound (speedRow b) (zdeg b) 2 := by
  cases b <;> decide +kernel

theorem fourth_bounds : bounded fourthRow w 4 ∧ bounded fourthRow v 4 := by decide +kernel

theorem eta_split {A : Type*} [CommRing A] [Algebra ℚ A] (b : Bool) (x : Fin 24 → A) :
    val x (first b) = val x (etaRow b) + algebraMap ℚ A (sign b) * x 6 := by
  have h : (first b).filter (fun t => t.2.contains 6) = [(sign b,[6])] := by cases b <;> decide +kernel
  have he := List.sum_map_filter_add_sum_map_filter_not
    (fun t : ℚ × Word => t.2.contains 6 = true) (fun t => algebraMap ℚ A t.1 * (t.2.map x).prod) (first b)
  rw [add_comm] at he
  simp only [List.contains_eq_mem] at h
  simpa [val,etaRow,h] using he.symm

variable {F : Type*} [Field F] [Algebra ℂ F] [CharZero F]
    (k : Constants ℂ) (φ : ChartRing →ₐ[ℂ] F)

noncomputable def inputs (i : Fin 24) : F := φ (Cert.chartSymbols k i)

theorem words_at (T : TermTable) :
    val (inputs k φ) (words T) = φ (proj (specialize k T)) := by
  rw [val_words, Cert.proj_specialize, map_mul, ← AlgHom.coe_toRingHom,
    RingHom.map_rat_algebraMap, Cert.numerator_map]
  rfl

theorem field_at (i : Coord) :
    val (inputs k φ) (fieldWords i) = φ (D k (coord i)) := by
  rw [fieldWords,words_at,D,chartDerivation_coord,field]

theorem diff_at (δ : Derivation ℂ F F) (he : ∀ f, δ (φ f) = φ (D k f)) (i : Fin 24) :
    val (inputs k φ) (derivLetters i) = δ (inputs k φ i) := by
  have invD (j : Fin 3) : D k (proj (xi j)) = -(proj (xi j))^2 * D k (coord (position j)) := by
    rw [D, chartDerivation_proj, chartDerivation_coord, polyDerivation, xi, MvPolynomial.mkDerivation_X]
    simp [xi] <;> ring
  fin_cases i <;> first
    | exact (field_at k φ _).trans (he _).symm
    | (change val _ (times (-1) _ (fieldWords _)) = δ (φ (proj (xi _)))
       rw [he, invD, val_times, field_at]
       simp [inputs, Cert.chartSymbols, symbols, map_mul, map_neg, pow_two]
       <;> ring)
    | (change val _ [] = δ (φ (algebraMap ℂ ChartRing _))
       simp [val, Derivation.map_algebraMap])

theorem stationary_vanish (δ : Derivation ℂ F F) (he : ∀ f, δ (φ f) = φ (D k f))
    (b : Bool) (A : ℂ) (h : φ (coord (vel b)) = 2 * algebraMap ℂ F A - 4 * φ (coord (pos b))) :
    val (inputs k φ) (first b) = 0 ∧ val (inputs k φ) (speedRow b) = 0 := by
  have dh := congrArg δ h
  have dc (n : ℕ) : δ (n : F) = 0 := by rw [← map_natCast (algebraMap ℂ F) n, Derivation.map_algebraMap]
  simp [Derivation.leibniz, Derivation.map_algebraMap, smul_eq_mul, he, show δ (2 : F) = 0 from dc 2, show δ (4 : F) = 0 from dc 4] at dh
  have hf : val (inputs k φ) (first b) = 0 := by
    rw [first, val_append, val_times, field_at, field_at]
    norm_num
    linear_combination dh
  exact ⟨hf, by rw [speedRow, val_diff δ _ _ (diff_at k φ δ he) _, hf, map_zero]⟩

end QS.TStar.StationaryRows
