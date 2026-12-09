module

public import QS.Lib.CertBranchDilation
import QS.Lib.CertBranchPivot

/-! A successful step preserves the existence of a countermodel. A successful factor
check at a countermodel supplies a zero factor from the listed alternatives. -/

public section

namespace QS.Cert.Branch

variable {K : Type*} [Field K] [CharZero K] {st : State} {x : ℕ → K}

omit [CharZero K] in
private theorem replaceEq {i : ℕ} {p : CPoly} (hm : Counter st x) (hp : Value st.arity x p 0) :
    Counter { st with eqs := st.eqs.set i p } x := by
  refine ⟨?_, hm.hyps, hm.target⟩
  intro f hf
  rcases List.mem_or_eq_of_mem_set hf with he | rfl
  · exact hm.eqs _ he
  · exact hp

theorem applyStep_model [IsAlgClosed K] {st' : State} (op : Step) (hm : Counter st x)
    (hc : applyStep st op = some st') : ∃ y : ℕ → K, Counter st' y := by
  cases op with
  | lincomb s p terms =>
    simp only [applyStep, Option.bind_eq_bind, Option.bind_eq_some_iff, requireB_some,
      Bool.and_eq_true, Option.pure_def, Option.some.injEq] at hc
    obtain ⟨_, ⟨_, hc⟩, rfl⟩ := hc
    exact ⟨x, hm.addEq (fun y hy => cofactors_zero hc y
      fun _ _ he => hm.eqs _ (List.mem_of_getElem? he) y hy)⟩
  | divide i s den q =>
    simp only [applyStep, Option.bind_eq_bind, Option.bind_eq_some_iff, requireB_some,
      Bool.and_eq_true, Option.pure_def, Option.some.injEq] at hc
    obtain ⟨f, hf, D, hD, _, ⟨_, hc⟩, rfl⟩ := hc
    obtain ⟨d, hv, hd⟩ := hm.unitValue hD
    refine ⟨x, replaceEq hm (fun y hy => ?_)⟩
    have he := (combination_eval hc y).2
    rw [hm.eqs f (List.mem_of_getElem? hf) y hy] at he
    simpa [hv y hy, hd] using he.symm
  | reduce i j s q r =>
    simp only [applyStep, Option.bind_eq_bind, Option.bind_eq_some_iff, requireB_some,
      Bool.and_eq_true, Option.pure_def, Option.some.injEq] at hc
    obtain ⟨f, hf, h, hh, _, ⟨_, hc⟩, rfl⟩ := hc
    refine ⟨x, replaceEq hm (fun y hy => ?_)⟩
    have he := (combination_eval hc y).2
    simpa [hm.eqs f (List.mem_of_getElem? hf) y hy, hm.eqs h (List.mem_of_getElem? hh) y hy]
      using he.symm
  | keep indices =>
    simp only [applyStep, Option.bind_eq_bind, Option.bind_eq_some_iff, Option.pure_def,
      Option.some.injEq] at hc
    obtain ⟨eqs, he, rfl⟩ := hc
    refine ⟨x, ?_, hm.hyps, hm.target⟩
    intro f hf
    obtain ⟨i, _, hi⟩ := collect_mem he hf
    exact hm.eqs _ (List.mem_of_getElem? hi)
  | nonzeroDivisor i s g q =>
    simp only [applyStep, Option.bind_eq_bind, Option.bind_eq_some_iff, requireB_some,
      Bool.and_eq_true, Option.pure_def, Option.some.injEq] at hc
    obtain ⟨⟨p, inv⟩, hp, _, ⟨⟨⟨_, hscope⟩, _⟩, hc⟩, rfl⟩ := hc
    obtain ⟨_, v, hv, hnz, _⟩ := hm.hyps _ (List.mem_of_getElem? hp)
    obtain ⟨hs, he⟩ := combination_eval hc x
    apply hm.addHyp
    refine ⟨_, inScope_value hscope x, fun hz => ?_⟩
    have hzero : (s : K) * v = 0 := by simpa [hv.atPoint, hz] using he
    exact mul_ne_zero (Nat.cast_ne_zero.mpr hs.ne') hnz hzero
  | define den b =>
    simp only [applyStep, Option.bind_eq_bind, Option.bind_eq_some_iff, requireB_some,
      Option.pure_def, Option.some.injEq] at hc
    obtain ⟨_, hb, D, hD, lhs, hl, rfl⟩ := hc
    obtain ⟨d, hv, hd⟩ := hm.unitValue hD
    let v := eval x b / d
    let y := Function.update x st.arity v
    have hy : Agree st.arity y x := agree_update x st.arity v
    have hn := Nat.le_succ st.arity
    refine ⟨y, ?_, fun h hh => (hm.hyps h hh).extend hn hy, fun t ht => (hm.target t ht).extend hn hy⟩
    intro f hf
    rcases (show f ∈ st.eqs ∨ f = addP lhs (negP b) by simpa [State.addEq] using hf) with hf | rfl
    · exact (hm.eqs _ hf).extend hn hy
    · intro z hz
      have ha := (hz.restrict hn).trans hy
      have hzv : z st.arity = v := (hz _ (Nat.lt_succ_self _)).trans (Function.update_self ..)
      rw [eval_addP, checkedMul_eval hl, eval_coord, eval_negP, inScope_value hb x z ha, hv z ha, hzv]
      simp [v, mul_comm d, hd]
  | pivot i j s den b => exact applyPivot_model hm hc
  | normalize j i ws => exact applyNormalize_model hm hc

theorem checkFactors_zero {i s : ℕ} {c : ℤ} {fs : List (CPoly × ℕ)}
    (hm : Counter st x) (hc : checkFactors st i s c fs = true) :
    ∃ t ∈ fs, Value st.arity x t.1 0 := by
  unfold checkFactors at hc
  generalize he : (st.eqs[i]? >>= _) = o at hc
  cases o with
  | none => contradiction
  | some ok =>
    obtain rfl : ok = true := hc
    simp only [Option.bind_eq_bind, Option.bind_eq_some_iff, requireB_some, Bool.and_eq_true,
      Option.pure_def, Option.some.injEq] at he
    obtain ⟨f, hf, _, ⟨hc, hscope⟩, p, hp, _, hcomb⟩ := he
    have hc' : (c : K) ≠ 0 := by
      apply Int.cast_ne_zero.mpr
      intro h
      simp [(intIsZero_iff c).mpr h] at hc
    have he := (combination_eval hcomb x).2
    have hz : eval x p = 0 := by simpa [(hm.eqs _ (List.mem_of_getElem? hf)).atPoint] using he.symm
    rw [powerProduct_eval hp, eval_intTerm] at hz
    obtain ⟨t, ht, heq⟩ := List.mem_map.mp (List.prod_eq_zero_iff.mp ((mul_eq_zero.mp hz).resolve_left hc'))
    have hv : eval x t.1 = 0 := by by_contra hn; exact pow_ne_zero _ hn heq
    exact ⟨t, ht, hv ▸ inScope_value (List.all_eq_true.mp hscope t ht) x⟩

end QS.Cert.Branch
