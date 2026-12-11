module

public import QS.Defs.TStarGradings
import QS.Data.VelocityFieldWords
import QS.Lib.CertChart
import Mathlib.Tactic.Algebra.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp

namespace QS.TStar.Grading

open MvPolynomial

private abbrev chartWeight := Sum.elim coordVelocityWeight (fun _ : Fin 3 => 0)

private noncomputable abbrev chartAlphabet (k : Constants ℂ) :=
  symbols (x .t) (x .c) (x .d) (x .a) (x .u) (x .v) (x .eta) (xi 0) (xi 1) (xi 2) C k

private theorem chartAlphabet_homogeneous (k : Constants ℂ) (i : Fin 24) :
    ((chartAlphabet k) i).IsWeightedHomogeneous chartWeight (velocityWeight i) := by
  fin_cases i
  · exact isWeightedHomogeneous_X (R := ℂ) chartWeight (.inl .t)
  · exact isWeightedHomogeneous_X (R := ℂ) chartWeight (.inl .c)
  · exact isWeightedHomogeneous_X (R := ℂ) chartWeight (.inl .d)
  · exact isWeightedHomogeneous_X (R := ℂ) chartWeight (.inl .a)
  · exact isWeightedHomogeneous_X (R := ℂ) chartWeight (.inl .u)
  · exact isWeightedHomogeneous_X (R := ℂ) chartWeight (.inl .v)
  · exact isWeightedHomogeneous_X (R := ℂ) chartWeight (.inl .eta)
  · exact isWeightedHomogeneous_X (R := ℂ) chartWeight (.inr 0)
  · exact isWeightedHomogeneous_X (R := ℂ) chartWeight (.inr 1)
  · exact isWeightedHomogeneous_X (R := ℂ) chartWeight (.inr 2)
  all_goals exact isWeightedHomogeneous_C chartWeight _

private theorem field_word_bound (j : Coord) :
    (fieldTable j).chunks.flatten.all (fun t => decide (((factors t.2).map velocityWeight).sum ≤
      coordVelocityWeight j + 1)) = true := by
  cases j <;> decide +kernel

public theorem velocityField_degree_le (k : Constants ℂ) (j : Coord) :
    weightedTotalDegree (Sum.elim coordVelocityWeight (fun _ : Fin 3 => 0)) (field k j) ≤ coordVelocityWeight j + 1 := by
  classical
  apply Finset.sup_le
  intro m hm
  by_contra! h
  let n := Finsupp.weight chartWeight m
  change coordVelocityWeight j + 1 < n at h
  have hempty : (fieldTable j).wordsOfWeight velocityWeight n = [] := by
    apply List.filter_eq_nil_iff.mpr
    intro t ht
    have hb := of_decide_eq_true (List.all_eq_true.mp (field_word_bound j) t ht)
    simp only [beq_iff_eq]
    omega
  have he := TermTable.component_eval (fieldTable j) chartWeight velocityWeight (chartAlphabet k)
    (chartAlphabet_homogeneous k) n
  rw [hempty] at he
  change m ∈ ((fieldTable j).eval (chartAlphabet k)).support at hm
  apply MvPolynomial.mem_support_iff.mp hm
  simpa [coeff_weightedHomogeneousComponent, n] using congrArg (fun f : Poly => f.coeff m) he

private theorem velocityField_words (k : Constants ℂ) (j : Coord) :
    velocityField k j = algebraMap ℚ ChartRing (fieldTable j).scale *
      ((((fieldTable j).wordsOfWeight velocityWeight (coordVelocityWeight j+1)).map
        (fun t => (t.1, factors t.2))).map fun (t : ℤ × List (Fin 24)) =>
          (t.1 : ChartRing) * (t.2.map (Cert.chartSymbols k)).prod).sum := by
  let w := Sum.elim coordVelocityWeight (fun _ : Fin 3 => 0)
  let v := symbols (x .t) (x .c) (x .d) (x .a) (x .u) (x .v) (x .eta) (xi 0) (xi 1) (xi 2) C k
  have hv := chartAlphabet_homogeneous k
  change proj (weightedHomogeneousComponent w _ ((fieldTable j).eval v)) = _
  rw [TermTable.component_eval _ _ velocityWeight v hv, map_mul, map_list_sum]
  have he : (⇑proj) ∘ v = Cert.chartSymbols k := Cert.proj_symbols k
  congr 1
  simp only [List.map_map, Function.comp_def, map_mul, map_intCast, map_list_prod]
  rw [show (fun x => proj (v x)) = Cert.chartSymbols k from he]

public theorem velocityField_eq (k : Constants ℂ) :
    let a := coord .a
    let u := coord .u
    let v := coord .v
    let e := coord .eta
    let s := u+v
    let G := algebraMap ℂ ChartRing (profileG k / 16) * proj (xi 0) * proj (xi 1) * proj (xi 2)
    let rat := algebraMap ℚ ChartRing
    velocityField k = fun
      | .t => -2 * a * coord .t
      | .c => coord .c * u
      | .d => coord .d * v
      | .a => -a^2
      | .u => G * a^2 - rat (1/4) * a * s + e - u * s
      | .v => G * a^2 - rat (1/4) * a * s - e - v * s
      | .eta => rat (5/4) * a^2 * (v-u) + rat (5/2) * a * e - e * s := by
  dsimp only
  funext j
  rw [velocityField_words]
  have g : profileG k / 16 = (k.omF - 4) * algebraMap ℚ ℂ (1/16) := by
    simp [profileG, div_eq_mul_inv]
  have tower (r : ℚ) : algebraMap ℂ ChartRing (algebraMap ℚ ℂ r) = algebraMap ℚ ChartRing r :=
    (IsScalarTower.algebraMap_apply ..).symm
  cases j
  all_goals
    simp only [coordVelocityWeight, Nat.reduceAdd, Nat.zero_add]
    first | rw [velocityWords_t] | rw [velocityWords_c] | rw [velocityWords_d]
          | rw [velocityWords_a] | rw [velocityWords_u] | rw [velocityWords_v] | rw [velocityWords_eta]
    simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, List.prod_cons, List.prod_nil,
      fieldTable, Cert.chartSymbols, symbols, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.cons_val_succ, Matrix.head_cons, Matrix.tail_cons,
      Data.D_t, Data.D_c, Data.D_d, Data.D_a, Data.D_u, Data.D_v, Data.D_e,
      g, map_mul, map_sub, map_ofNat, tower]
    algebra with ℚ

end QS.TStar.Grading
