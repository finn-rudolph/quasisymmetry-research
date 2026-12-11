module

public import QS.Lib.CertBranchRankInput
public import QS.Lib.CertBranchRankIdeal
import QS.Lib.CertSum

public section
namespace QS.Cert.BranchRank
noncomputable section

private def valueCol {K : Type} [Field K] (c : Certificate) (x : ℕ → K) (j : ℕ) : Row c → K :=
  fun i => Cert.eval x (((productRow c.order i.2.val c.generators[i.1]).lookup j).getD [])

private theorem sum_entries {K : Type} [Field K] (x : ℕ → K) (row v : List (ℕ × CPoly)) :
    ((v.filterMap fun t => (row.lookup t.1).map fun b => (t.2,b)).map
      fun t => Cert.eval x t.1 * Cert.eval x t.2).sum =
      (v.map fun t => Cert.eval x t.2 * Cert.eval x ((row.lookup t.1).getD [])).sum := by
  induction v with
  | nil => simp
  | cons t ts ih =>
    cases h : row.lookup t.1 <;> simp [h,ih]

private theorem annihilates_equation {K : Type} [Field K] (x : ℕ → K) {row : List (ℕ × CPoly)}
    {r : Relation} (h : annihilates row r = true) :
    Cert.eval x r.diagonal * Cert.eval x ((row.lookup r.col).getD []) +
      (r.weights.map fun t => Cert.eval x t.2 * Cert.eval x ((row.lookup t.1).getD [])).sum = 0 := by
  have hh := checkSum_sound x _ h
  rwa [sum_entries x row ((r.col,r.diagonal)::r.weights)] at hh

private theorem sum_fun_apply {K I : Type} [Field K] (x : ℕ → K) (f : ℕ → I → K)
    (w : List (ℕ × CPoly)) (i : I) :
    ((w.map fun t => Cert.eval x t.2 • f t.1).sum) i =
      (w.map fun t => Cert.eval x t.2 * f t.1 i).sum := by
  induction w with
  | nil => rfl
  | cons t ts ih => simp only [List.map_cons,List.sum_cons,Pi.add_apply,Pi.smul_apply,smul_eq_mul,ih]

private theorem relation_eq {K : Type} [Field K] (c : Certificate) (x : ℕ → K) {r : Relation}
    (hr : r ∈ c.relations) (hg : c.generators.all (generatorCheck c) = true) :
    Cert.eval x r.diagonal • valueCol c x r.col +
      (r.weights.map fun t => Cert.eval x t.2 • valueCol c x t.1).sum = 0 := by
  ext i
  rw [Pi.add_apply, Pi.smul_apply,smul_eq_mul, sum_fun_apply]
  let row := productRow c.order i.2.val c.generators[i.1]
  change Cert.eval x r.diagonal * Cert.eval x ((row.lookup r.col).getD []) +
    (r.weights.map fun t => Cert.eval x t.2 * Cert.eval x ((row.lookup t.1).getD [])).sum = 0
  have hf := List.all_eq_true.mp hg c.generators[i.1] (List.getElem_mem i.1.isLt)
  have hb := List.all_eq_true.mp hf i.2.val (List.mem_toFinset.mp i.2.property)
  change (row.isEmpty || c.relations.all (annihilates row)) = true at hb
  rcases Bool.or_eq_true_iff.mp hb with hz | ha
  · have hnil : row = [] := List.isEmpty_iff.mp hz
    simp [hnil]
  · exact annihilates_equation x (List.all_eq_true.mp ha _ hr)

/-- Each free column belongs to the span of the named pivot columns over the parameter field. -/
theorem generic_rank_le (c : Certificate) (hh : HeadInfo c)
    (hg : c.generators.all (generatorCheck c) = true) :
    (matrixAt c (genericPoint c.point.length)).rank ≤ c.rank := by
  classical
  let L := Generic c.point.length
  let x := genericPoint c.point.length
  let pivot (i : Fin c.pivots.length) : Row c → L := valueCol c x c.pivots[i]
  let S := Submodule.span L (Set.range pivot)
  have hpivot (j : ℕ) (hj : j ∈ c.pivots) : valueCol c x j ∈ S := by
    obtain ⟨k,hk,rfl⟩ := List.getElem_of_mem hj
    exact Submodule.subset_span ⟨⟨k,hk⟩,rfl⟩
  have hspan : Submodule.span L (Set.range (matrixAt c x).col) ≤ S := by
    apply Submodule.span_le.mpr
    rintro _ ⟨j,rfl⟩
    change valueCol c x j.val ∈ S
    by_cases hj : j.val ∈ c.pivots
    · exact hpivot _ hj
    obtain ⟨r,hr,he⟩ := hh.covered _ (List.mem_toFinset.mp j.property) hj
    have hd : Cert.eval x r.diagonal ≠ 0 := diagonal_ne (hh.diagonal r hr).2 (hh.diagonal r hr).1
    have hsum : (r.weights.map fun t => Cert.eval x t.2 • valueCol c x t.1).sum ∈ S := by
      apply S.list_sum_mem
      intro v hv
      obtain ⟨t,ht,rfl⟩ := List.mem_map.mp hv
      exact S.smul_mem _ (hpivot _ (hh.weights r hr t ht))
    have eqn := eq_neg_of_add_eq_zero_left (relation_eq c x hr hg)
    have hs : Cert.eval x r.diagonal • valueCol c x j.val ∈ S := he ▸ eqn ▸ S.neg_mem hsum
    have := S.smul_mem (Cert.eval x r.diagonal)⁻¹ hs
    simpa only [smul_smul,inv_mul_cancel₀ hd,one_smul] using this
  rw [Matrix.rank_eq_finrank_span_cols,hh.rank_len]
  exact (Submodule.finrank_mono hspan).trans (finrank_range_le_card pivot |>.trans_eq (Fintype.card_fin _))

end
end QS.Cert.BranchRank
