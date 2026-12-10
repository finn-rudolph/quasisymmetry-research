module

public import QS.Lib.CertWeightedCodes
import Mathlib.Tactic.Ring

public section
namespace QS.Cert.Place

open MvPolynomial
noncomputable section

private abbrev slots (ps : Pairs) := ps.flatMap fun t => [t.1,t.2]

private def cancelStep (m a b : ℕ) := m - min (digit m a) (digit m b) * (256^a + 256^b)

private theorem digit_step (m a b i : ℕ) (hab : a ≠ b) :
    digit (cancelStep m a b) i = if i = a then digit m i - digit m b
      else if i = b then digit m i - digit m a else digit m i := by
  let k := min (digit m a) (digit m b)
  have ha : k ≤ digit m a := min_le_left .. 
  have hb : k ≤ digit (m - k*256^a) b := by
    rw [digit_remove ha, ite_eq_right hab.symm]
    exact min_le_right ..
  change digit (m - k*(256^a + 256^b)) i = _
  rw [Nat.mul_add, ← Nat.sub_sub, digit_remove hb, digit_remove ha]
  by_cases h : i = a
  · subst i; simp [hab, k]; omega
  · by_cases h' : i = b
    · subst i; simp [h, k]; omega
    · simp [h,h']

private theorem digit_outside {ps : Pairs} (hd : (slots ps).Nodup) (m i : ℕ) (hi : i ∉ slots ps) :
    digit (cancelCode ps m) i = digit m i := by
  induction ps generalizing m with
  | nil => rfl
  | cons t ps ih =>
    obtain ⟨a,b⟩ := t
    change (a :: b :: slots ps).Nodup at hd
    change i ∉ a :: b :: slots ps at hi
    simp only [List.nodup_cons, List.mem_cons, not_or] at hd hi
    change digit (cancelCode ps (cancelStep m a b)) i = _
    rw [ih hd.2.2 _ hi.2.2, digit_step m a b i hd.1.1]
    simp [hi.1,hi.2.1]

private theorem digit_paired {ps : Pairs} (hd : (slots ps).Nodup) (m a b : ℕ) (ht : (a,b) ∈ ps) :
    digit (cancelCode ps m) a = digit m a - digit m b ∧
    digit (cancelCode ps m) b = digit m b - digit m a := by
  induction ps generalizing m with
  | nil => simp at ht
  | cons t ps ih =>
    obtain ⟨i,j⟩ := t
    change (i :: j :: slots ps).Nodup at hd
    simp only [List.nodup_cons, List.mem_cons, not_or] at hd
    change digit (cancelCode ps (cancelStep m i j)) a = _ ∧ digit (cancelCode ps (cancelStep m i j)) b = _
    rcases List.mem_cons.mp ht with h | ht
    · cases h
      rw [digit_outside hd.2.2 _ _ hd.1.2, digit_outside hd.2.2 _ _ hd.2.1,
        digit_step m a b a hd.1.1, digit_step m a b b hd.1.1]
      simp [Ne.symm hd.1.1]
    · have ha : a ∈ slots ps := List.mem_flatMap.mpr ⟨(a,b), ht, by simp⟩
      have hb : b ∈ slots ps := List.mem_flatMap.mpr ⟨(a,b), ht, by simp⟩
      have an : a ≠ i := fun h => hd.1.2 (h ▸ ha)
      have bn : b ≠ i := fun h => hd.1.2 (h ▸ hb)
      have an' : a ≠ j := fun h => hd.2.1 (h ▸ ha)
      have bn' : b ≠ j := fun h => hd.2.1 (h ▸ hb)
      simpa [digit_step _ _ _ _ hd.1.1, an,bn,an',bn'] using ih hd.2.2 (cancelStep m i j) ht

theorem normalized_code {n : ℕ} {ps : Pairs} (hp : pairsValid n ps = true) (m : ℕ) :
    normalizedExps ps (codeExps n m) = codeExps n (cancelCode ps m) := by
  have hs : (slots ps).Nodup ∧ ∀ i ∈ slots ps, i < n := by
    simpa only [pairsValid, slots, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true, and_comm] using hp
  ext i
  change (match (ps ++ ps.map Prod.swap).lookup i.val with
    | some j => if h : j < n then digit m i - digit m j else digit m i
    | none => digit m i) = digit (cancelCode ps m) i
  cases hl : (ps ++ ps.map Prod.swap).lookup i.val with
  | none =>
    apply (digit_outside hs.1 _ _ ?_).symm
    intro hi
    obtain ⟨⟨a,b⟩, hab, hi⟩ := List.mem_flatMap.mp hi
    have h := List.lookup_eq_none_iff.mp hl
    simp at hi
    rcases hi with hi | hi
    · exact (by simpa [hi] using h (a,b) (by simp [hab]) : False)
    · exact (by simpa [hi] using h (b,a) (List.mem_append_right _ (List.mem_map.mpr ⟨(a,b),hab,rfl⟩)) : False)
  | some j =>
    have hm : (i.val,j) ∈ ps ++ ps.map Prod.swap := by
      obtain ⟨l,r,h,_⟩ := List.lookup_eq_some_iff.mp hl
      rw [h]; simp
    rcases List.mem_append.mp hm with h | h
    · have hj := hs.2 j (List.mem_flatMap.mpr ⟨(i.val,j),h, by simp⟩)
      simpa [hj] using (digit_paired hs.1 m _ _ h).1.symm
    · obtain ⟨⟨b,a⟩,hb,h⟩ := List.mem_map.mp h
      cases h
      have hj := hs.2 b (List.mem_flatMap.mpr ⟨(b,i.val),hb, by simp⟩)
      simpa [hj] using (digit_paired hs.1 m _ _ hb).2.symm

private theorem cancel_fixed (ps : Pairs) (m : ℕ)
    (h : ps.all (fun ij => digit m ij.1 == 0 || digit m ij.2 == 0) = true) :
    cancelCode ps m = m := by
  induction ps with
  | nil => rfl
  | cons t ps ih =>
    simp at h
    change cancelCode ps (m - min _ _ * _) = m
    rcases h.1 with h' | h' <;> simp [h', ih (by simpa using h.2)]

private theorem normal_eval_terms {n : ℕ} {ps : Pairs} (hp : pairsValid n ps = true) (p : CPoly) :
    normalForm ps (eval (polyLetters n) p) =
      ((p.map fun t => monomial (codeExps n (cancelCode ps t.2)) (t.1 : ℚ))).sum := by
  induction p with
  | nil => simp [normalForm]
  | cons t p ih =>
    rw [eval_cons, normalForm_add, mono_polyLetters,
      ← map_intCast (C : ℚ →+* MvPolynomial (Fin n) ℚ), C_mul_monomial, mul_one,
      normalForm_monomial, normalized_code hp, ih]
    simp

theorem normal_reduce {n : ℕ} {ps : Pairs} (hp : pairsValid n ps = true) (p : Poly)
    (hv : p.valid n = true) :
    normalForm ps (p.ordinary n) = (p.reduce ps).qeval (polyLetters n) := by
  rw [ordinary_as_qeval hv]
  change normalForm ps (C _ * _) = C _ * _
  rw [normalForm_C_mul, normal_eval_terms hp]
  congr 1
  unfold Poly.reduce reducePairs
  split
  next h =>
    simp only [Bool.or_eq_true, List.isEmpty_iff, List.all_eq_true] at h
    have he : ∀ t ∈ p.num, cancelCode ps t.2 = t.2 := by
      rcases h with h | h
      · subst ps; simp [cancelCode]
      · intro t ht; exact cancel_fixed _ _ (by simpa only [List.all_eq_true, Bool.or_eq_true] using h t ht)
    unfold eval
    apply congrArg List.sum
    apply List.map_congr_left
    intro t ht
    rw [he t ht, mono_polyLetters, ← map_intCast (C : ℚ →+* MvPolynomial (Fin n) ℚ), C_mul_monomial, mul_one]
  next =>
    rw [eval_sumAll]
    generalize p.num = ts
    induction ts with
    | nil => simp
    | cons t ts ih =>
      simp only [List.map_cons, List.sum_cons, sumEval_cons, ← ih]
      congr 1
      rw [eval_cons, eval_nil, add_zero, mono_polyLetters, ← map_intCast (C : ℚ →+* MvPolynomial (Fin n) ℚ), C_mul_monomial, mul_one]

end
end QS.Cert.Place
