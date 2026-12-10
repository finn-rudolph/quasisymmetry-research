module

public import QS.Statements.EightRowsAreFour
import QS.Proofs.CertA1
import QS.Proofs.CertA2
import QS.Proofs.CertA3
import QS.Proofs.CertA4
import QS.Lib.CertChart
import QS.Lib.IdealUnitPivot
import Mathlib.Tactic.FinCases

namespace QS

open TStar

private theorem eight_mem (k : Constants ℂ) (I : Ideal ChartRing)
    (hg : ∀ j, theoremAGenerators k j ∈ I) : ∀ j, row8 k j ∈ I := by
  have expMem (i : Fin 4) : upperRowExpansion k i ∈ I :=
    I.sum_mem fun j _ => I.mul_mem_left _ (hg j)
  have a1 : row8 k 4 = _ := CertA1.proof k
  intro j
  fin_cases j
  · exact hg 0
  · exact hg 1
  · exact hg 2
  · exact hg 3
  · change row8 k 4 ∈ I
    rw [a1]
    exact I.sub_mem (I.add_mem (I.mul_mem_left _ (hg 3)) (I.mul_mem_left _ (hg 1)))
      (I.mul_mem_left _ (hg 0))
  · exact (CertA2.proof k).symm ▸ expMem 1
  · exact (CertA3.proof k).symm ▸ expMem 2
  · exact (CertA4.proof k).symm ▸ expMem 3

private theorem constant_unit (k : Constants ℂ) (T : TermTable)
    (hc : T.chunks = [[(1, 0)]]) (hs : T.scale ≠ 0) : IsUnit (proj (specialize k T)) := by
  rw [Cert.proj_specialize]
  simpa [TermTable.numerator, hc, factors] using (isUnit_iff_ne_zero.mpr hs).map (algebraMap ℚ ChartRing)

private theorem six_mem (k : Constants ℂ) : ∀ j, theoremAGenerators k j ∈ Ideal.span (Set.range (row8 k)) := by
  let I := Ideal.span (Set.range (row8 k))
  let c (i : Fin 4) (j : Fin 6) := proj (specialize k (UpperSeed.coefficients i j))
  have hr (j : Fin 8) : row8 k j ∈ I := Ideal.subset_span ⟨j, rfl⟩
  have low (j : Fin 6) (hj : j < 4) : theoremAGenerators k j ∈ I := by
    fin_cases j
    · exact hr 0
    · exact hr 1
    · exact hr 2
    · exact hr 3
    · exact False.elim ((by decide : ¬ (4 : Fin 6) < 4) hj)
    · exact False.elim ((by decide : ¬ (5 : Fin 6) < 4) hj)
  have hzero : c 1 5 = 0 := by
    change proj (specialize k (⟨1, []⟩ : TermTable)) = 0
    simp [Cert.proj_specialize, TermTable.numerator]
  have h4 : theoremAGenerators k 4 ∈ I := by
    apply I.mem_of_unit_pivot (c 1) (theoremAGenerators k) 4
    · exact constant_unit k _ rfl (by decide +kernel)
    · change upperRowExpansion k 1 ∈ I
      rw [← CertA2.proof k]
      exact hr 5
    · intro j hj
      by_cases h : j < 4
      · exact I.mul_mem_left _ (low j h)
      · have h5 : j = 5 := by omega
        simp [h5, hzero]
  have h5 : theoremAGenerators k 5 ∈ I := by
    apply I.mem_of_unit_pivot (c 2) (theoremAGenerators k) 5
    · exact constant_unit k _ rfl (by decide +kernel)
    · change upperRowExpansion k 2 ∈ I
      rw [← CertA3.proof k]
      exact hr 6
    · intro j hj
      by_cases h : j < 4
      · exact I.mul_mem_left _ (low j h)
      · have h4' : j = 4 := by omega
        exact I.mul_mem_left _ (h4' ▸ h4)
  intro j
  by_cases h : j < 4
  · exact low j h
  · have hj : j = 4 ∨ j = 5 := by omega
    rcases hj with rfl | rfl
    · exact h4
    · exact h5

public theorem EightRowsAreFour.proof : EightRowsAreFour := by
  intro k
  constructor
  · apply le_antisymm <;> apply Ideal.span_le.mpr
    · rintro _ ⟨j, rfl⟩
      exact eight_mem k (Ideal.span (Set.range (theoremAGenerators k))) (fun i => Ideal.subset_span ⟨i, rfl⟩) j
    · rintro _ ⟨j, rfl⟩
      exact six_mem k j
  · apply eight_mem
    intro j
    fin_cases j
    · exact Ideal.subset_span ⟨(0, 0), rfl⟩
    · exact Ideal.subset_span ⟨(0, 1), rfl⟩
    · exact Ideal.subset_span ⟨(0, 2), rfl⟩
    · exact Ideal.subset_span ⟨(0, 3), rfl⟩
    · exact Ideal.subset_span ⟨(1, 1), rfl⟩
    · exact Ideal.subset_span ⟨(1, 2), rfl⟩

end QS
