module

public import QS.Lib.CertBranchModel
import QS.Lib.CertBranchSubstitution
public import Mathlib.FieldTheory.IsAlgClosed.Basic
import Mathlib.Tactic.Ring

/-! Weighted dilation of a branch, including its inverse relations and target. -/

public section

namespace QS.Cert.Branch

private def wtAt (ws : List ℤ) (i : ℕ) : ℤ := ws[i]?.getD 0

variable {K : Type*} [Field K]

private def dilate (ws : List ℤ) (a : K) (x : ℕ → K) (i : ℕ) : K := a ^ wtAt ws i * x i

private theorem mono_shift (x : ℕ → K) (m : ℕ) :
    mono x m = mono (fun i => x (i + 1)) (m / 256) * x 0 ^ (m % 256) := by
  rw [mono_eq_prod x (Nat.le_succ m), Finset.prod_range_succ', digit_zero,
    mono_eq_prod (fun i => x (i + 1)) (Nat.div_le_self m 256)]
  simp only [digit_succ]

private theorem mono_dilate (ws : List ℤ) (a : K) (ha : a ≠ 0) (x : ℕ → K) (m : ℕ) :
    mono (dilate ws a x) m = a ^ weight ws m * mono x m := by
  induction ws generalizing m x with
  | nil =>
    have he : dilate [] a x = x := by funext i; simp [dilate, wtAt]
    simp [he, weight]
  | cons w ws ih =>
    rw [mono_shift (dilate _ _ _), mono_shift x]
    have he : (fun i => dilate (w :: ws) a x (i + 1)) =
        dilate ws a (fun i => x (i + 1)) := by funext i; simp [dilate, wtAt]
    rw [he, ih]
    change _ * (a ^ w * x 0) ^ (m % 256) =
      a ^ (w * (↑(m % 256) : ℤ) + weight ws (m / 256)) * _
    rw [zpow_add₀ ha, zpow_mul, zpow_natCast, mul_pow]
    ring

private theorem eval_hasWeight {ws : List ℤ} {e : ℤ} {p : CPoly} (hh : hasWeight ws e p = true)
    (a : K) (ha : a ≠ 0) (x : ℕ → K) :
    eval (dilate ws a x) p = a ^ e * eval x p := by
  induction p with
  | nil => simp
  | cons t p ih =>
    obtain ⟨ht, hp⟩ : intIsZero ((weight ws t.2).sub e) = true ∧ hasWeight ws e p = true := by
      simpa [hasWeight] using hh
    have he : weight ws t.2 = e := sub_eq_zero.mp ((intIsZero_iff _).mp ht)
    rw [eval_cons, eval_cons, mono_dilate _ a ha, he, ih hp]
    ring

private theorem homogeneous_weight {ws : List ℤ} {p : CPoly} (hh : homogeneous ws p = true) :
    ∃ e, hasWeight ws e p = true := by
  cases p with
  | nil => exact ⟨0, rfl⟩
  | cons t ts =>
    refine ⟨weight ws t.2, ?_⟩
    change (intIsZero ((weight ws t.2).sub (weight ws t.2)) && hasWeight ws (weight ws t.2) ts) = true
    rw [Bool.and_eq_true]
    exact ⟨(intIsZero_iff _).mpr (sub_self _), hh⟩

private theorem dilate_value {n : ℕ} {x : ℕ → K} {p : CPoly} {v : K}
    (hv : Value n x p v) {ws : List ℤ} {e : ℤ} (hh : hasWeight ws e p = true)
    {a : K} (ha : a ≠ 0) : Value n (dilate ws a x) p (a ^ e * v) := by
  intro y hy
  let z := fun i => y i / a ^ wtAt ws i
  have hz : Agree n z x := by
    intro i hi
    simp [z, hy i hi, dilate, mul_comm, zpow_ne_zero _ ha]
  have he : dilate ws a z = y := by
    funext i
    change _ * (_ / _) = _
    rw [mul_comm, div_mul_cancel₀ _ (zpow_ne_zero _ ha)]
  rw [← he, eval_hasWeight hh a ha, hv z hz]

private theorem atOne_value {n j : ℕ} {x : ℕ → K} {p : CPoly} {v : K}
    (hv : Value n x p v) (hj : j < n) (hx : x j = 1) : Value n x (atOne j p) v :=
  fun y hy => (atOne_eval y ((hy j hj).trans hx) p).trans (hv y hy)

private theorem scale_exists [IsAlgClosed K] (w : ℤ) (hw : w ≠ 0) {v : K} (hv : v ≠ 0) :
    ∃ a : K, a ≠ 0 ∧ a ^ w * v = 1 := by
  cases w with
  | ofNat n =>
    have hn : 0 < n := Nat.pos_of_ne_zero (fun h => hw (by simp [h]))
    obtain ⟨a, he⟩ := IsAlgClosed.exists_pow_nat_eq v⁻¹ hn
    refine ⟨a, ?_, ?_⟩
    · intro h; simp [h, hn.ne', hv.symm] at he
    · change a ^ (n : ℤ) * v = 1
      simp [he, hv]
  | negSucc n =>
    obtain ⟨a, he⟩ := IsAlgClosed.exists_pow_nat_eq v (Nat.zero_lt_succ n)
    refine ⟨a, ?_, ?_⟩
    · intro h; simp [h, hv.symm] at he
    · simp [zpow_negSucc, he, hv]

theorem applyNormalize_model [IsAlgClosed K] {st st' : State} {x : ℕ → K} {j i : ℕ}
    {ws : List ℤ} (hm : Counter st x) (hc : applyNormalize st j i ws = some st') :
    ∃ y : ℕ → K, Counter st' y := by
  simp only [applyNormalize, Option.bind_eq_bind, Option.bind_eq_some_iff, Option.pure_def,
    Option.some.injEq, requireB_some, Bool.and_eq_true, admissibleCoord] at hc
  obtain ⟨⟨g, inv⟩, hg, _, ⟨⟨⟨⟨⟨⟨⟨hj, _⟩, _⟩, hw⟩, hcomb⟩, heqs⟩, ht⟩, hhyps⟩, rfl⟩ := hc
  have hj' : j < st.arity := (Nat.blt_eq ..).mp hj
  have hw' : wtAt ws j ≠ 0 := by
    intro hz
    have he := (intIsZero_iff _).mpr hz
    simp [wtAt] at he
    simp [he] at hw
  obtain ⟨_, v, hv, hnz, _⟩ := hm.hyps _ (List.mem_of_getElem? hg)
  have he := (combination_eval hcomb x).2
  have hxg : x j = eval x g := by simpa using he
  have hx : x j ≠ 0 := (hxg.trans hv.atPoint) ▸ hnz
  obtain ⟨a, ha, hax⟩ := scale_exists (wtAt ws j) hw' hx
  let y := dilate ws a x
  have hyj : y j = 1 := hax
  refine ⟨y, ?_, ?_, ?_⟩
  · intro f hf
    obtain ⟨p, hp, rfl⟩ := List.mem_map.mp hf
    obtain ⟨e, hh⟩ := homogeneous_weight (List.all_eq_true.mp heqs p hp)
    exact atOne_value (by simpa using dilate_value (hm.eqs p hp) hh ha :
      Value st.arity y p 0) hj' hyj
  · rintro ⟨f, k⟩ hf
    obtain ⟨⟨p, l⟩, hp, heq⟩ := List.mem_map.mp hf
    cases heq
    obtain ⟨hl, v, hval, hnz, hinv⟩ := hm.hyps _ hp
    have hh := List.all_eq_true.mp hhyps (p, l) hp
    have hscale := dilate_value hval hh ha
    refine ⟨hl, _, atOne_value hscale hj' hyj, mul_ne_zero (zpow_ne_zero _ ha) hnz, ?_⟩
    change (a ^ (-(wtAt ws l)) * v) * (a ^ wtAt ws l * x l) = 1
    calc
      _ = ((a ^ wtAt ws l)⁻¹ * a ^ wtAt ws l) * (v * x l) := by rw [zpow_neg]; ring
      _ = _ := by simp [zpow_ne_zero _ ha, hinv]
  · intro f hf
    obtain ⟨p, hp, rfl⟩ := Option.map_eq_some_iff.mp hf
    obtain ⟨e, hh⟩ := homogeneous_weight (checkTarget_iff.mp ht p hp)
    obtain ⟨v, hval, hnz⟩ := hm.target p hp
    exact ⟨_, atOne_value (dilate_value hval hh ha) hj' hyj, mul_ne_zero (zpow_ne_zero _ ha) hnz⟩

end QS.Cert.Branch
