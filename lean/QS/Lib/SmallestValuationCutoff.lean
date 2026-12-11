module

public import QS.Lib.ValuationCutoffQuotient
import Mathlib.Data.Finset.Max
import Mathlib.Tactic

/-! Reduction at the first surviving order of a finite vector. -/

public section
namespace QS.TStar
variable {F : Type} [Field F] {ν : AddValuation F (WithTop ℤ)}

theorem exists_first_cutoff {ι : Type*} [Fintype ι] [Nonempty ι]
    (v : ι → valRing ν) (w : valRing ν) (hw : (w:F) ≠ 0)
    (hpos : ∀ i, 0 < ν (v i:F)) (i₀ : ι) (hord : ν (v i₀:F) = ν (w:F)) :
    ∃ n : ℤ, 0 < n ∧
      let q := Ideal.Quotient.mk (cutoffIdeal ν n)
      (q w)^2=0 ∧ (∀ i j, q (v i)*q (v j)=0) ∧ ∃ i, q (v i) ≠ 0 := by
  classical
  obtain ⟨a,_,hm⟩ := Finset.univ.exists_min_image (fun j => ν (v j:F)) Finset.univ_nonempty
  have le (i : ι) := hm i (Finset.mem_univ i)
  have fin : ν (v a:F) ≠ ⊤ := ne_top_of_le_ne_top (ν.ne_top_iff.mpr hw) ((le i₀).trans_eq hord)
  obtain ⟨n,hn⟩ := WithTop.ne_top_iff_exists.mp fin
  have hn' : (n:WithTop ℤ) < (n:WithTop ℤ)+(n:WithTop ℤ) := by
    rw [←WithTop.coe_add,WithTop.coe_lt_coe]
    have h := hpos a
    rw [←hn] at h
    exact lt_add_of_pos_right _ (WithTop.coe_pos.mp h)
  have hnle (i : ι) : (n:WithTop ℤ) ≤ ν (v i:F) := hn.trans_le (le _)
  refine ⟨n,WithTop.coe_pos.mp (hn ▸ hpos a),?_,?_,a,?_⟩
  · rw [←map_pow,Ideal.Quotient.eq_zero_iff_mem]
    change (n:WithTop ℤ) < ν ((w:F)^2)
    rw [pow_two,ν.map_mul]
    exact hn'.trans_le (add_le_add ((hnle i₀).trans_eq hord) ((hnle i₀).trans_eq hord))
  · intro i j
    rw [←map_mul,Ideal.Quotient.eq_zero_iff_mem]
    change (n:WithTop ℤ) < ν ((v i:F)*(v j:F))
    rw [ν.map_mul]
    exact hn'.trans_le (add_le_add (hnle _) (hnle _))
  · intro h
    exact (lt_irrefl (n:WithTop ℤ)) ((Ideal.Quotient.eq_zero_iff_mem.mp h :
      (n:WithTop ℤ) < ν (v a:F)).trans_eq hn.symm)

end QS.TStar
