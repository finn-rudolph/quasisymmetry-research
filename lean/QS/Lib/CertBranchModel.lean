module

public import QS.Lib.CertBranchEval
import Mathlib.Tactic.Ring

/-! A countermodel has a nonvanishing target, if one is requested. Its values are
fixed by the current coordinates, even after subsequent inverse slots are filled. -/

public section

namespace QS.Cert.Branch

variable {K : Type*} [Field K]

@[expose] def HypOK (n : ℕ) (x : ℕ → K) (h : CPoly × ℕ) : Prop :=
  h.2 < n ∧ ∃ v, Value n x h.1 v ∧ v ≠ 0 ∧ v * x h.2 = 1

@[expose] def NonzeroValue (n : ℕ) (x : ℕ → K) (p : CPoly) : Prop :=
  ∃ v, Value n x p v ∧ v ≠ 0

structure Counter (st : State) (x : ℕ → K) : Prop where
  eqs : ∀ f ∈ st.eqs, Value st.arity x f 0
  hyps : ∀ h ∈ st.hyps, HypOK st.arity x h
  target : ∀ t ∈ st.target, NonzeroValue st.arity x t

omit [Field K] in
theorem Agree.restrict {n m : ℕ} {x y : ℕ → K} (h : Agree m y x) (hn : n ≤ m) :
    Agree n y x := fun i hi => h i (lt_of_lt_of_le hi hn)

omit [Field K] in
theorem Agree.trans {n : ℕ} {x y z : ℕ → K} (hy : Agree n y x) (hx : Agree n x z) :
    Agree n y z := fun i hi => (hy i hi).trans (hx i hi)

omit [Field K] in
theorem agree_update (x : ℕ → K) (n : ℕ) (v : K) : Agree n (Function.update x n v) x :=
  fun _ hi => Function.update_of_ne hi.ne v x

theorem HypOK.extend {n m x y h} (hh : HypOK (K := K) n x h) (hn : n ≤ m) (ha : Agree n y x) :
    HypOK m y h := by
  obtain ⟨hi, v, hv, hnz, he⟩ := hh
  exact ⟨lt_of_lt_of_le hi hn, v, hv.extend hn ha, hnz, (ha h.2 hi) ▸ he⟩

theorem NonzeroValue.extend {n m x y p} (h : NonzeroValue (K := K) n x p) (hn : n ≤ m)
    (ha : Agree n y x) : NonzeroValue m y p := by
  obtain ⟨v, hv, hnz⟩ := h
  exact ⟨v, hv.extend hn ha, hnz⟩

theorem Counter.addEq {st x p} (h : Counter (K := K) st x) (hp : Value st.arity x p 0) :
    Counter (st.addEq p) x := by
  refine ⟨?_, h.hyps, h.target⟩
  intro g hg
  obtain hg | rfl : g ∈ st.eqs ∨ g = p := by simpa [State.addEq] using hg
  · exact h.eqs _ hg
  · exact hp

theorem Counter.addHyp {st x p} (h : Counter (K := K) st x) (hp : NonzeroValue st.arity x p) :
    ∃ y : ℕ → K, Counter (st.addHyp p) y := by
  obtain ⟨v, hv, hnz⟩ := hp
  let y := Function.update x st.arity v⁻¹
  have ha : Agree st.arity y x := agree_update x st.arity v⁻¹
  have hn := Nat.le_succ st.arity
  refine ⟨y, fun f hf => (h.eqs f hf).extend hn ha, ?_,
    fun t ht => (h.target t ht).extend hn ha⟩
  intro g hg
  obtain hg | rfl : g ∈ st.hyps ∨ g = (p, st.arity) := by simpa [State.addHyp] using hg
  · exact (h.hyps _ hg).extend hn ha
  · exact ⟨Nat.lt_succ_self _, v, hv.extend hn ha, hnz, by simp [y, hnz]⟩

theorem Counter.generator {st x} (h : Counter (K := K) st x) (i : GenRef) (g : CPoly)
    (hg : st.generator i = some g) : Value st.arity x g 0 := by
  cases i with
  | eq i => exact h.eqs _ (List.mem_of_getElem? hg)
  | hyp i =>
    simp only [State.generator, Option.bind_eq_bind, Option.bind_eq_some_iff, Option.pure_def,
      Option.some.injEq] at hg
    obtain ⟨⟨p, j⟩, he, q, hm, rfl⟩ := hg
    obtain ⟨hi, v, hv, _, hr⟩ := h.hyps _ (List.mem_of_getElem? he)
    intro y hy
    rw [eval_addP, checkedMul_eval hm, eval_coord, hv y hy, hy j hi, hr, eval_intTerm]
    simp

theorem Counter.unitValue [CharZero K] {st x d p} (h : Counter (K := K) st x)
    (hp : st.unitValue d = some p) : NonzeroValue st.arity x p := by
  simp only [State.unitValue, Option.bind_eq_bind, Option.bind_eq_some_iff, requireB_some,
    Bool.not_eq_true'] at hp
  obtain ⟨_, hc, fs, hf, hm⟩ := hp
  have hc' : (d.coeff : K) ≠ 0 := by
    apply Int.cast_ne_zero.mpr
    intro hz
    have := (intIsZero_iff _).mpr hz
    simp_all
  have facts (t) (ht : t ∈ fs) : ∃ v, Value st.arity x t.1 v ∧ v ≠ 0 := by
    obtain ⟨⟨i, e⟩, _, he⟩ := collect_mem hf ht
    simp only [Option.bind_eq_some_iff, Option.pure_def,
      Option.some.injEq] at he
    obtain ⟨⟨q, j⟩, hq, rfl⟩ := he
    obtain ⟨_, v, hv, hnz, _⟩ := h.hyps _ (List.mem_of_getElem? hq)
    exact ⟨v, hv, hnz⟩
  refine ⟨eval x p, ?_, ?_⟩
  · intro y hy
    rw [powerProduct_eval hm, powerProduct_eval hm, eval_intTerm, eval_intTerm]
    congr 2
    apply List.map_congr_left
    intro t ht
    obtain ⟨v, hv, _⟩ := facts t ht
    rw [hv y hy, hv.atPoint]
  · rw [powerProduct_eval hm, eval_intTerm]
    apply mul_ne_zero hc'
    apply List.prod_ne_zero
    intro hz
    obtain ⟨t, ht, he⟩ := List.mem_map.mp hz
    obtain ⟨v, hv, hnz⟩ := facts t ht
    exact pow_ne_zero _ (hv.atPoint ▸ hnz) he

theorem checkTarget_iff {test : CPoly → Bool} {t : Option CPoly} :
    checkTarget test t = true ↔ ∀ p ∈ t, test p = true := by
  cases t <;> simp [checkTarget]

end QS.Cert.Branch
