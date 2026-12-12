module

public import QS.Statements.NineRowsGenericFibre
import QS.Proofs.TStarChartDomain
import QS.Proofs.TStarPrimes
import QS.Lib.CertChart
import QS.Lib.PositionField
import QS.Lib.UniversalRowSpecialization
import QS.Lib.BoundaryChartPoints
import Mathlib.FieldTheory.IsAlgClosed.AlgebraicClosure
import Mathlib.Tactic.FinCases

public section
namespace QS.NineRowsGenericFibreProof

open TStar TStar.Grading MvPolynomial
open scoped nonZeroDivisors

/-- Ordinary differential closure contains every charged iterate of any of the seeds. -/
theorem nine_le_J (k : Constants ℂ) : nineRowIdeal k ≤ J k := by
  apply Ideal.span_le.mpr
  rintro _ ⟨i, rfl⟩
  let b : Fin 3 := ⟨i.val / 3, by omega⟩
  let m : ℤ := ![0,1,-1] b
  let step (f : ChartRing) := D k f + (m : ChartRing) * (coord .a - 2 * coord .c) * f
  have h (n : ℕ) : step^[n] (row k b.castSucc) ∈ J k := by
    induction n with
    | zero => exact Ideal.subset_span ⟨(0, b.castSucc), rfl⟩
    | succ n ih =>
      rw [Function.iterate_succ_apply']
      exact (J k).add_mem (isDStable_J k _ ih) ((J k).mul_mem_left _ ih)
  exact h (i.val % 3)

private theorem homogenizedAt_one_one {A : Type*} [CommRing A] (f : ℚ →+* A)
    (i : Fin 24) (v : Fin 24 → A) :
    homogenizedAt f i v 1 1 = eval₂ f v (universalRow i) := by
  simp only [homogenizedAt, eval₂_eq, Finsupp.prod, one_pow, mul_one]

/-- Evaluating the covered rows at h=1 in a field over the chart recovers the
charged rows. The chosen root w realizes the double cover. -/
theorem coveredRow_at_chart {F : Type*} [Field F] (φ : ChartRing →+* F)
    (κ : PositionK →+* F)
    (hκ : ∀ j : Fin 3,
      κ (algebraMap (MvPolynomial (Fin 3) ℂ) PositionK (X j)) = φ (coord (position j)))
    (hc : κ.comp (algebraMap ℂ PositionK) = φ.comp (algebraMap ℂ ChartRing))
    (w : F) (hw : 2*w^2 = φ (coord .eta)) (k : Constants ℂ) (i : Fin 9) :
    eval₂Hom κ ![φ (coord .a), φ (coord .u), φ (coord .v), w, 1] (coveredRow k i) =
      φ (chargedRow k i) := by
  let ν : Fin 5 → F := ![φ (coord .a), φ (coord .u), φ (coord .v), w, 1]
  let ψ := eval₂Hom κ ν
  have hC (x : PositionK) : ψ (C x) = κ x := eval₂Hom_C _ _ _
  have hX (j : Fin 5) : ψ (X j) = ν j := eval₂Hom_X' _ _ _
  have hinv (j : Fin 3) : (φ (coord (position j)))⁻¹ = φ (proj (xi j)) := by
    have h := congrArg φ (Cert.coord_mul_inv j)
    rw [map_mul, map_one] at h
    exact (inv_eq_of_mul_eq_one_right h)
  have hconst (x : ℂ) : κ (algebraMap ℂ PositionK x) = φ (algebraMap ℂ ChartRing x) :=
    DFunLike.congr_fun hc x
  let q (j : Fin 3) := algebraMap (MvPolynomial (Fin 3) ℂ) PositionK (X j)
  let vals := chartLetters (C.comp (algebraMap ℂ PositionK)) k
    (fun j => C (q j)) (fun j => C (q j)⁻¹) (X 0) (X 1) (X 2) (2*X 3^2) (A := Covered)
  have hv : (fun j => ψ (vals j)) = fun j => φ (Cert.chartSymbols k j) := by
    have hp (j : Fin 3) : ψ (C (q j)) = φ (coord (position j)) := (hC _).trans (hκ j)
    have hi (j : Fin 3) : ψ (C (q j)⁻¹) = φ (proj (xi j)) := by
      rw [hC, map_inv₀, show κ (q j) = _ from hκ j, hinv]
    have hprof (x : ℂ) : ψ (C (algebraMap ℂ PositionK x)) = φ (algebraMap ℂ ChartRing x) :=
      (hC _).trans (hconst x)
    have he : ψ (2 * X 3 ^ 2) = φ (coord .eta) := by
      rw [map_mul, map_ofNat, map_pow, hX]; exact hw
    funext j
    fin_cases j
    · exact hp 0
    · exact hp 1
    · exact hp 2
    · exact hX 0
    · exact hX 1
    · exact hX 2
    · exact he
    · exact hi 0
    · exact hi 1
    · exact hi 2
    all_goals exact hprof _
  change ψ (homogenizedAt _ _ vals 1 (X 4)) = _
  rw [map_homogenizedAt, map_one, hX, hv]
  change homogenizedAt _ _ _ 1 1 = _
  rw [homogenizedAt_one_one, ← chartSpecialization_nineRow k i]
  change _ = φ (eval₂ (algebraMap ℚ ChartRing) (Cert.chartSymbols k) _)
  rw [hom_eval₂]
  congr 1
  exact Subsingleton.elim _ _

/-- A generic covered radical equation forces an ordinary nonzero polynomial
in the three positions into the chart ideal, before taking its radical. -/
theorem position_equation_of_radical (k : Constants ℂ)
    (hh : (X 4 : Covered) ∈ (Ideal.span (Set.range (coveredRow k))).radical) :
    ∃ f : MvPolynomial (Fin 3) ℂ, f ≠ 0 ∧
      aeval (coord ∘ position) f ∈ nineRowIdeal k := by
  classical
  let P := MvPolynomial (Fin 3) ℂ
  let e : P →ₐ[ℂ] ChartRing := aeval (coord ∘ position)
  by_contra! hn
  let S := (nonZeroDivisors P).map e.toRingHom.toMonoidHom
  have hd : Disjoint (nineRowIdeal k : Set ChartRing) (S : Set ChartRing) := by
    rw [Set.disjoint_left]
    rintro _ h ⟨f, hf, rfl⟩
    exact hn f (mem_nonZeroDivisors_iff_ne_zero.mp hf) h
  obtain ⟨I, hI, hle, hdI⟩ := Ideal.exists_le_prime_disjoint _ S hd
  let L := AlgebraicClosure (FunctionField I)
  let π := algebraMap (FunctionField I) L
  let φ := π.comp (toFF I)
  let g := φ.comp e.toRingHom
  have hg : Function.Injective g := by
    apply (injective_iff_map_eq_zero _).mpr
    intro f hf
    by_contra hf0
    have hzero : toFF I (e f) = 0 := π.injective (hf.trans (map_zero π).symm)
    exact Set.disjoint_left.mp hdI ((toFF_eq_zero_iff_mem I _).mp hzero)
      ⟨f, mem_nonZeroDivisors_iff_ne_zero.mpr hf0, rfl⟩
  let κ : PositionK →+* L := IsFractionRing.lift hg
  have hκ (f : P) : κ (algebraMap P PositionK f) = g f := IsFractionRing.lift_algebraMap hg f
  have hpos (j : Fin 3) : κ (algebraMap P PositionK (X j)) = φ (coord (position j)) := by
    rw [hκ]; exact congrArg φ (aeval_X _ _)
  have hc : κ.comp (algebraMap ℂ PositionK) = φ.comp (algebraMap ℂ ChartRing) := by
    ext c
    change κ (algebraMap ℂ PositionK c) = _
    rw [IsScalarTower.algebraMap_apply ℂ P PositionK, hκ]
    exact congrArg φ (e.commutes c)
  obtain ⟨w, hw⟩ := IsAlgClosed.exists_pow_nat_eq (φ (coord .eta) / 2) (n := 2) (by decide)
  have htwo : (2 : L) ≠ 0 := by
    simpa only [map_ofNat] using (map_ne_zero κ).2 (show (2 : PositionK) ≠ 0 by norm_num)
  have hw' : 2*w^2 = φ (coord .eta) := by rw [hw, mul_comm]; exact div_mul_cancel₀ _ htwo
  let ν : Fin 5 → L := ![φ (coord .a), φ (coord .u), φ (coord .v), w, 1]
  let ψ := eval₂Hom κ ν
  have hker : Ideal.span (Set.range (coveredRow k)) ≤ RingHom.ker ψ := by
    apply Ideal.span_le.mpr
    rintro _ ⟨i, rfl⟩
    change eval₂Hom _ _ _ = 0
    rw [coveredRow_at_chart φ κ hpos hc w hw']
    exact (congrArg π ((toFF_eq_zero_iff_mem I _).mpr (hle (Ideal.subset_span ⟨i, rfl⟩)))).trans
      (map_zero π)
  obtain ⟨n, hn⟩ := hh
  have hz := hker hn
  change ψ ((X 4)^n) = 0 at hz
  rw [map_pow, show ψ (X 4) = 1 from eval₂Hom_X' κ ν 4, one_pow] at hz
  exact one_ne_zero hz

theorem chart_contraction (k : Constants ℂ)
    (hh : (X 4 : Covered) ∈ (Ideal.span (Set.range (coveredRow k))).radical) :
    ∃ p : ChartRing, p ∈ positions ∧ p ≠ 0 ∧ p ∈ nineRowIdeal k := by
  obtain ⟨p, hp, hI⟩ := position_equation_of_radical k hh
  have hi : Function.Injective position := by decide
  have hinj := algebraicIndependent_coord.comp position hi
  refine ⟨_, ?_, fun h => hp (hinj (h.trans (map_zero _).symm)), hI⟩
  clear hp hI
  induction p using MvPolynomial.induction_on with
  | C c => simpa only [aeval_C] using positions.algebraMap_mem c
  | add p q hp hq => simpa only [map_add] using positions.add_mem hp hq
  | mul_X p i hp =>
    rw [map_mul, aeval_X]
    exact positions.mul_mem hp (Algebra.subset_adjoin (Or.inl ⟨i, rfl⟩))

end QS.NineRowsGenericFibreProof
