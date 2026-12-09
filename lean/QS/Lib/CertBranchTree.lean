module

public import QS.Lib.CertBranchSteps

/-! Every accepted tree excludes countermodels. The factor-child recursion in the
checker pairs a vanishing listed factor with an accepted child at that factor. -/

public section

namespace QS.Cert.Branch

private theorem factor_child {i s c fs children st}
    (hc : checkTree (.factors i s c fs children) st = true) {t : CPoly × ℕ} (ht : t ∈ fs) :
    ∃ child ∈ children, checkTree child (st.addEq t.1) = true := by
  change (checkFactors st i s c fs && _) = true at hc
  rw [Bool.and_eq_true] at hc
  obtain ⟨hf, hk⟩ := hc
  clear hf
  induction children generalizing fs with
  | nil =>
    change fs.isEmpty = true at hk
    simp at hk
    simp [hk] at ht
  | cons ch cs ih =>
    cases fs with
    | nil => simp at ht
    | cons f fs =>
      change (checkTree ch (st.addEq f.1) && _) = true at hk
      rw [Bool.and_eq_true] at hk
      rcases List.mem_cons.mp ht with rfl | ht
      · exact ⟨ch, List.mem_cons_self, hk.1⟩
      · obtain ⟨child, hm, hv⟩ := ih ht hk.2
        exact ⟨child, .tail _ hm, hv⟩

variable {K : Type*} [Field K] [CharZero K] [IsAlgClosed K]

theorem checkTree_excludes (tree : Tree) :
    ∀ st (x : ℕ → K), checkTree tree st = true → Counter st x → False := by
  let P := fun t : Tree => ∀ st (x : ℕ → K), checkTree t st = true → Counter st x → False
  apply Tree.rec (motive_1 := P) (motive_2 := fun cs => ∀ t ∈ cs, P t) _ _ _ _ _ _ _ tree
  · intro s cof st x hc hm
    have hg := cofactors_zero hc x fun i g hi => (hm.generator i g hi).atPoint
    simp at hg
  · intro s cof st x hc hm
    change st.target.elim false _ = true at hc
    cases ht : st.target with
    | none => simp [ht] at hc
    | some t =>
      rw [ht, Option.elim_some] at hc
      obtain ⟨v, hv, hnz⟩ := hm.target t (by simp [ht])
      exact hnz (hv.atPoint.symm.trans (cofactors_zero hc x
        fun i g hi => (hm.generator i g hi).atPoint))
  · intro op child ih st x hc hm
    change (applyStep st op).elim false (checkTree child) = true at hc
    cases hs : applyStep st op with
    | none => simp [hs] at hc
    | some st' =>
      obtain ⟨y, hy⟩ := applyStep_model op hm hs
      exact ih st' y (by simpa [hs] using hc) hy
  · intro p zero nonzero iz inz st x hc hm
    change (inScope st.arity p && !isNil p && checkTree zero (st.addEq p) &&
      checkTree nonzero (st.addHyp p)) = true at hc
    simp only [Bool.and_eq_true] at hc
    obtain ⟨⟨⟨hs, _⟩, hz⟩, hn⟩ := hc
    have hv := inScope_value hs x
    by_cases he : eval x p = 0
    · exact iz _ x hz (hm.addEq (he ▸ hv))
    · obtain ⟨y, hy⟩ := hm.addHyp ⟨_, hv, he⟩
      exact inz _ y hn hy
  · intro i s c fs cs ih st x hc hm
    have h : (checkFactors st i s c fs && _) = true := hc
    rw [Bool.and_eq_true] at h
    obtain ⟨f, hf, hv⟩ := checkFactors_zero hm h.1
    obtain ⟨child, hchild, hcheck⟩ := factor_child hc hf
    exact ih child hchild _ x hcheck (hm.addEq hv)
  · simp
  · intro ch cs ih₁ ih₂ t ht
    rcases List.mem_cons.mp ht with rfl | ht
    · exact ih₁
    · exact ih₂ t ht

end QS.Cert.Branch
