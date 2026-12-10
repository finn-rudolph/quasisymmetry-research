module

public import QS.Statements.IsGerm_witness
import QS.Data.GermOrbit
import QS.Lib.LaurentDerivative
import QS.Proofs.Places
import QS.Proofs.TStarPrimes
import QS.Proofs.TStar4WitnessPoint
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum

/-! Exact substitution on the zero-constant orbit. The entries of the frozen tables evaluate
to rational monomials in the parameter. Each table is homogeneous after zero terms are removed,
so its surviving exponent and the sum of its rational coefficients determine the whole series. -/

public section

namespace QS

open TStar HahnSeries

private abbrev Series := LaurentSeries ℂ
private abbrev Monomial := ℤ × ℚ

private def zeroConstants : Constants ℂ := ⟨0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0⟩

private def orbit : Coord → Monomial
  | .t => (2, -1/4)
  | .c | .d => (-1, 1/2)
  | .a => (-1, 0)
  | .u | .v => (-1, -1)
  | .eta => (-2, 0)

private def inverseOrbit (j : Fin 3) : Monomial :=
  let (e, q) := orbit (position j)
  (-e, q⁻¹)

private def letters : Fin 24 → Monomial :=
  symbols (orbit .t) (orbit .c) (orbit .d) (orbit .a) (orbit .u) (orbit .v)
    (orbit .eta) (inverseOrbit 0) (inverseOrbit 1) (inverseOrbit 2) (fun _ => (0, 0)) zeroConstants

private noncomputable def monomial (e : ℤ) : ℚ →+ Series :=
  (single.addMonoidHom e).comp (Rat.castHom ℂ).toAddMonoidHom

private theorem monomial_apply (e : ℤ) (q : ℚ) : monomial e q = single e (q : ℂ) := rfl

private theorem monomial_mul (e d : ℤ) (q r : ℚ) :
    monomial e q * monomial d r = monomial (e + d) (q * r) := by
  simp [monomial_apply, single_mul_single]

private theorem monomial_neg (e : ℤ) (q : ℚ) :
    -(monomial e q) = monomial e (-q) := (map_neg _ _).symm

private noncomputable def evaluatePoly : Poly →ₐ[ℂ] Series :=
  MvPolynomial.aeval (fun i => let m := Sum.elim orbit inverseOrbit i; monomial m.1 m.2)

private theorem evaluate_x (i : Coord) :
    evaluatePoly (x i) = monomial (orbit i).1 (orbit i).2 := by simp [x, evaluatePoly]

private theorem evaluate_xi (j : Fin 3) :
    evaluatePoly (xi j) = monomial (inverseOrbit j).1 (inverseOrbit j).2 := by simp [xi, evaluatePoly]

private theorem relations_zero : relations ≤ RingHom.ker evaluatePoly.toRingHom := by
  apply Ideal.span_le.mpr
  rintro _ ⟨j, rfl⟩
  change evaluatePoly (relation j) = 0
  rw [relation, map_sub, map_one, map_mul, evaluate_x, evaluate_xi]
  change monomial (orbit (position j)).1 (orbit (position j)).2 *
    monomial (inverseOrbit j).1 (inverseOrbit j).2 - 1 = 0
  rw [monomial_mul]
  fin_cases j <;> norm_num [inverseOrbit, position, orbit, monomial_apply]

private noncomputable def ψ : ChartRing →ₐ[ℂ] Series :=
  Ideal.Quotient.liftₐ relations evaluatePoly (fun _ h => relations_zero h)

private theorem ψ_proj (f : Poly) : ψ (proj f) = evaluatePoly f := rfl

private theorem ψ_coord (i : Coord) : ψ (coord i) = monomial (orbit i).1 (orbit i).2 := by
  simp [coord, ψ_proj, x, evaluatePoly]

private def termDegree (m : ℕ) : ℤ := ((factors m).map fun i => (letters i).1).sum

private def termValue (m : ℕ) : ℚ := ((factors m).map fun i => (letters i).2).prod

private def blockHomogeneous (e : ℤ) (b : List (ℤ × ℕ)) : Bool :=
  b.all fun t => termValue t.2 == 0 || termDegree t.2 == e

private def homogeneous (s : TermTable) (e : ℤ) : Bool :=
  s.chunks.all (blockHomogeneous e)

private def coefficient (s : TermTable) : ℚ :=
  s.scale * s.numerator (fun i => (letters i).2)

private theorem product_letters (l : List (Fin 24)) :
    (l.map fun i => monomial (letters i).1 (letters i).2).prod =
      monomial ((l.map fun i => (letters i).1).sum) ((l.map fun i => (letters i).2).prod) := by
  induction l with
  | nil => simp [monomial_apply]
  | cons i l ih => simp [ih, monomial_mul]

private theorem table_monomial (s : TermTable) (e : ℤ) (h : homogeneous s e = true) :
    evaluatePoly (specialize zeroConstants s) = monomial e (coefficient s) := by
  let y : Fin 24 → Series := fun i => monomial (letters i).1 (letters i).2
  have hletters :
      evaluatePoly.toRingHom ∘ symbols (x .t) (x .c) (x .d) (x .a) (x .u) (x .v)
        (x .eta) (xi 0) (xi 1) (xi 2) MvPolynomial.C zeroConstants = y := by
    funext i
    fin_cases i <;> simp [y, evaluatePoly, x, xi, symbols, letters, zeroConstants, monomial_apply]
  have hterm (b : List (ℤ × ℕ)) (hb : b ∈ s.chunks) (t : ℤ × ℕ) (ht : t ∈ b) :
      (t.1 : Series) * ((factors t.2).map y).prod = monomial e (t.1 * termValue t.2) := by
    change _ * ((factors t.2).map fun i => monomial (letters i).1 (letters i).2).prod = _
    have hc : (t.1 : Series) = monomial 0 (t.1 : ℚ) := by
      simp [monomial_apply, single_zero_intCast]
    rw [hc, product_letters, monomial_mul, zero_add]
    change monomial (termDegree t.2) (↑t.1 * termValue t.2) = _
    have ok := List.all_eq_true.mp (List.all_eq_true.mp h b hb) t ht
    simp only [Bool.or_eq_true, beq_iff_eq] at ok
    rcases ok with hv | he
    · simp [hv]
    · rw [he]
  have hnum : s.numerator y = monomial e (s.numerator (fun i => (letters i).2)) := by
    simp only [TermTable.numerator, map_list_sum, List.map_map, Function.comp_def]
    congr 1
    apply List.map_congr_left
    intro b hb
    congr 1
    apply List.map_congr_left
    intro t ht
    exact hterm b hb t ht
  have hs : algebraMap ℚ Series s.scale = monomial 0 s.scale := by
    simp [monomial_apply, single_zero_ratCast]
  change evaluatePoly.toRingHom (_ * _) = _
  rw [map_mul, RingHom.map_rat_algebraMap, TStar.Witness.map_numerator, hletters, hnum, hs,
    monomial_mul, zero_add]
  rfl

private theorem derivative_monomial (e : ℤ) (q : ℚ) :
    LaurentSeries.derivative ℂ (monomial e q) = monomial (e - 1) (e * q) := by
  simp [monomial_apply, zsmul_eq_mul]

private theorem orbit_field (i : Coord) :
    evaluatePoly (field zeroConstants i) = LaurentSeries.derivative ℂ (monomial (orbit i).1 (orbit i).2) := by
  have hh : homogeneous (fieldTable i) ((orbit i).1 - 1) = true := by cases i <;> decide +kernel
  have hc : coefficient (fieldTable i) = (orbit i).1 * (orbit i).2 := by cases i <;> decide +kernel
  rw [field, table_monomial _ _ hh, hc, derivative_monomial]

private theorem differential (f : ChartRing) :
    ψ (D zeroConstants f) = LaurentSeries.derivative ℂ (ψ f) := by
  obtain ⟨P, rfl⟩ := Ideal.Quotient.mkₐ_surjective ℂ relations f
  change ψ (D _ (proj P)) = LaurentSeries.derivative ℂ (ψ (proj P))
  rw [D, chartDerivation_proj, ψ_proj, ψ_proj]
  induction P using MvPolynomial.induction_on with
  | C c =>
    simp [polyDerivation, evaluatePoly, HahnSeries.algebraMap_apply' ℤ,
      ofPowerSeries_C, C_apply]
  | add P Q hP hQ => simp only [map_add, hP, hQ]
  | mul_X P i hP =>
    rw [Derivation.leibniz, smul_eq_mul, smul_eq_mul, map_add, map_mul, map_mul,
      map_mul, laurentDerivative_mul, hP]
    congr 2
    cases i with
    | inl j => simpa [polyDerivation, evaluatePoly] using orbit_field j
    | inr j =>
      simp only [polyDerivation, MvPolynomial.mkDerivation_X, Sum.elim_inr, map_mul,
        map_neg, map_pow, orbit_field]
      change -evaluatePoly (xi j)^2 * _ = LaurentSeries.derivative ℂ (evaluatePoly (xi j))
      rw [evaluate_xi]
      change -(monomial (inverseOrbit j).1 (inverseOrbit j).2)^2 *
          LaurentSeries.derivative ℂ (monomial (orbit (position j)).1 (orbit (position j)).2) =
        LaurentSeries.derivative ℂ (monomial (inverseOrbit j).1 (inverseOrbit j).2)
      rw [pow_two, monomial_mul, monomial_neg, derivative_monomial, derivative_monomial, monomial_mul]
      fin_cases j <;> norm_num [inverseOrbit, position, orbit]


private def blockValue (b : List (ℤ × ℕ)) : ℚ :=
  (b.map fun t => t.1 * termValue t.2).sum

-- Check one frozen block of 96 terms at a time. The largest row has 99 blocks.
set_option maxHeartbeats 3000000 in
private theorem row_homogeneous (j : Fin 4) :
    homogeneous (rowTable j) (GermOrbit.rowDegree j) = true := by
  fin_cases j <;>
    simp [homogeneous, rowTable, GermOrbit.rowDegree, Data.R0_Xi, Data.R1_W12,
      Data.R2_W21, Data.R3_H04, List.all_cons] <;>
    (repeat' apply And.intro) <;> decide +kernel

-- The 169 rational block sums are checked against the frozen tables, then summed by row.
set_option maxHeartbeats 3000000 in
private theorem row_blocks (j : Fin 4) :
    (rowTable j).chunks.map blockValue = GermOrbit.blockSums j := by
  fin_cases j <;>
    simp [rowTable, GermOrbit.blockSums, Data.R0_Xi, Data.R1_W12, Data.R2_W21, Data.R3_H04] <;>
    (repeat' apply And.intro) <;> decide +kernel

private theorem orbit_rows (j : Fin 4) : ψ (row zeroConstants j) = 0 := by
  have total : (GermOrbit.blockSums j).sum = 0 := by fin_cases j <;> decide +kernel
  have hc : coefficient (rowTable j) = 0 := by
    change _ * ((rowTable j).chunks.map blockValue).sum = 0
    rw [row_blocks, total, mul_zero]
  rw [row, ψ_proj, table_monomial _ _ (row_homogeneous j), hc, map_zero]

theorem IsGerm_witness.proof : IsGerm_witness := by
  have stable : IsDStable zeroConstants (RingHom.ker ψ.toRingHom) := by
    intro f hf
    change ψ f = 0 at hf
    change ψ (D _ f) = 0
    rw [differential, hf, map_zero]
  have kill : J zeroConstants ≤ RingHom.ker ψ.toRingHom :=
    (J_le_iff_rows stable).2 orbit_rows
  have hx : ψ (xMean zeroConstants) = 0 := by
    simp [xMean, zeroConstants, ψ_coord, orbit]
  have hy : ψ (coord .c - coord .d) = 0 := by simp [ψ_coord, orbit]
  have hl : ψ (ell zeroConstants) = monomial (-1) (-2) := by
    rw [ell, map_neg, map_mul, differential, ψ_coord]
    rw [curv, ψ_proj, evaluate_xi]
    rw [derivative_monomial, monomial_mul, monomial_neg]
    norm_num [inverseOrbit, position, orbit]
  have ht : ψ (coord .t) = monomial 2 (-1/4) := ψ_coord .t
  have hbalance : ψ (coord .t * ell zeroConstants ^ 2 + 1) = 0 := by
    rw [map_add, map_mul, map_pow, map_one, ht, hl, pow_two, monomial_mul, monomial_mul]
    norm_num [monomial_apply, single_zero_intCast]
  change ∃ _ : ChartRing →ₐ[ℂ] Series, _
  refine ⟨ψ, ?_, ?_⟩
  · change IsGerm zeroConstants ψ 1
    refine ⟨kill, fun f => (differential f).trans (one_mul _).symm, one_ne_zero, ?_⟩
    rw [ht]
    norm_num [monomial_apply]
  · change 0 ≤ (ψ (xMean zeroConstants)).orderTop ∧
      0 ≤ (ψ (coord .c - coord .d)).orderTop ∧ (ψ (ell zeroConstants)).orderTop < 0 ∧
      2 • (ψ (ell zeroConstants)).orderTop + (ψ (coord .t)).orderTop = 0 ∧
      0 < (ψ (coord .t * ell zeroConstants ^ 2 + 1)).orderTop
    rw [hx, hy, hbalance, ht, hl]
    norm_num [monomial_apply]
    decide

end QS
