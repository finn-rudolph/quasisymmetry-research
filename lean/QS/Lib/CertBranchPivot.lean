module

public import QS.Lib.CertBranchModel
import QS.Lib.CertBranchSubstitution
import Mathlib.Tactic.LinearCombination

/-! At a point of the pivot equation, the transformed value is the old value times a
power of the slope. The new inverse coordinates are assigned successively. -/

public section

namespace QS.Cert.Branch

variable {K : Type*} [Field K] {n j : ℕ} {x : ℕ → K} {D b : CPoly} {d : K}

private theorem pivot_value {p r : CPoly} {v : K} (hp : pivotForm j D b p = some r)
    (hv : Value n x p v) (hD : Value n x D d)
    (hr : ∀ y, Agree n y x → eval y D * y j = eval y b) :
    Value n x r (d ^ degreeAt j p * v) := by
  intro y hy
  rw [pivotForm_eval y hp (hr y hy), hD y hy, hv y hy]

private theorem pivot_one {p r : CPoly} {inv : ℕ} (hp : pivotForm j D b p = some r)
    (hh : HypOK n x (p, inv)) (hD : Value n x D d) (hd : d ≠ 0)
    (hr : ∀ y, Agree n y x → eval y D * y j = eval y b) :
    let changed := Nat.blt 0 (degreeAt j p)
    let m := bif changed then Nat.succ n else n
    ∃ y : ℕ → K, n ≤ m ∧ Agree n y x ∧ HypOK m y (r, bif changed then n else inv) := by
  obtain ⟨hi, v, hv, hnz, he⟩ := hh
  have heval := pivot_value hp hv hD hr
  dsimp only
  cases hz : Nat.blt 0 (degreeAt j p) <;> simp only [Bool.cond_true, Bool.cond_false]
  · have hz' : degreeAt j p = 0 := by
      have h : ¬ 0 < degreeAt j p := fun h => by simp [(Nat.blt_eq ..).mpr h] at hz
      omega
    exact ⟨x, le_rfl, fun _ _ => rfl, hi, v, by simpa [hz'] using heval, hnz, he⟩
  · let v' := d ^ degreeAt j p * v
    have hv' : v' ≠ 0 := mul_ne_zero (pow_ne_zero _ hd) hnz
    let y := Function.update x n v'⁻¹
    have ha : Agree n y x := agree_update x n v'⁻¹
    exact ⟨y, Nat.le_succ _, ha, Nat.lt_succ_self _, v', heval.extend (Nat.le_succ _) ha, hv',
      by simp [y, hv']⟩

private theorem pivotHyps_model {hs out : List (CPoly × ℕ)} {m : ℕ}
    (hc : pivotHyps j D b hs n = some (out, m))
    (hh : ∀ h ∈ hs, HypOK n x h) (hD : Value n x D d) (hd : d ≠ 0)
    (hr : ∀ y, Agree n y x → eval y D * y j = eval y b) :
    ∃ y : ℕ → K, n ≤ m ∧ Agree n y x ∧ ∀ h ∈ out, HypOK m y h := by
  induction hs generalizing n x out with
  | nil =>
    simp [pivotHyps] at hc
    obtain ⟨rfl, rfl⟩ := hc
    exact ⟨x, le_rfl, fun _ _ => rfl, by simp⟩
  | cons h hs ih =>
    obtain ⟨p, inv⟩ := h
    simp only [pivotHyps, Option.bind_eq_bind, Option.bind_eq_some_iff, Option.pure_def,
      Option.some.injEq] at hc
    obtain ⟨r, hp, ⟨tail, next⟩, ht, heq⟩ := hc
    cases heq
    obtain ⟨y, hnm, hy, hhead⟩ := pivot_one hp (hh _ List.mem_cons_self) hD hd hr
    obtain ⟨z, hmk, hz, htail⟩ := ih ht
      (fun h hmem => (hh h (.tail _ hmem)).extend hnm hy) (hD.extend hnm hy)
      (fun z hz => hr z ((hz.restrict hnm).trans hy))
    refine ⟨z, hnm.trans hmk, (hz.restrict hnm).trans hy, ?_⟩
    intro h hmem
    rcases List.mem_cons.mp hmem with rfl | hmem
    · exact hhead.extend hmk hz
    · exact htail _ hmem

theorem applyPivot_model [CharZero K] {st st' : State} {i s : ℕ} {den : UnitProduct}
    (hm : Counter st x) (hc : applyPivot st i j s den b = some st') :
    ∃ y : ℕ → K, Counter st' y := by
  simp only [applyPivot, Option.bind_eq_bind, Option.bind_eq_some_iff, Option.pure_def,
    requireB_some, Bool.and_eq_true] at hc
  obtain ⟨p, hp, D, hu, _, hg, eqs, heqs, ⟨hyps, m⟩, hhs, hlast⟩ := hc
  have htarget : ∃ target : Option CPoly,
      (match st.target with
       | none => some none
       | some t => (pivotForm j D b t).map some) = some target ∧
      State.mk m eqs hyps target = st' := by
    cases h : st.target <;> simpa [h, Option.bind_eq_some_iff] using hlast
  obtain ⟨target, ht, rfl⟩ := htarget
  obtain ⟨d, hD, hd⟩ := hm.unitValue hu
  have hr (y) (hy : Agree st.arity y x) : eval y D * y j = eval y b := by
    have he := (combination_eval hg.2 y).2
    rw [hm.eqs _ (List.mem_of_getElem? hp) y hy] at he
    simp [mono_zero] at he
    linear_combination -he
  obtain ⟨y, hnm, ha, hhyps⟩ := pivotHyps_model hhs hm.hyps hD hd hr
  refine ⟨y, ?_, hhyps, ?_⟩
  · intro g hg
    obtain ⟨f, hf, hfg⟩ := collect_mem heqs hg
    have h := pivot_value hfg (hm.eqs f (List.mem_of_mem_eraseIdx hf)) hD hr
    exact (by simpa using h : Value st.arity x g 0).extend hnm ha
  · intro t hmem
    cases ht0 : st.target with
    | none =>
      simp [ht0] at ht
      subst target
      simp at hmem
    | some f =>
      simp only [ht0, Option.map_eq_some_iff] at ht
      obtain ⟨r, hfr, rfl⟩ := ht
      obtain rfl : r = t := by simpa using hmem
      obtain ⟨v, hv, hnz⟩ := hm.target f (by simp [ht0])
      exact ⟨_, (pivot_value hfr hv hD hr).extend hnm ha, mul_ne_zero (pow_ne_zero _ hd) hnz⟩

end QS.Cert.Branch
