module

public import QS.Defs.CertTable
public import QS.Lib.CertSum
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

/-! Soundness of the table check (`QS.CertTableSound`): a word of X91's tables decodes to the code whose
monomial is the product of its letters. -/

public section

namespace QS.Cert

/-! ### Unit codes -/

theorem digit_unit (j : ℕ) : ∀ i, digit (256 ^ j) i = if i = j then 1 else 0 := by
  induction j with
  | zero =>
    intro i
    cases i with
    | zero => simp [digit]
    | succ i => rw [digit_succ]; simp [digit_zero_left]
  | succ j ih =>
    intro i
    cases i with
    | zero => simp [digit_zero, pow_succ]
    | succ i =>
      rw [digit_succ, pow_succ, Nat.mul_div_cancel _ (by norm_num), ih]
      simp

theorem mono_unit {A : Type*} [CommMonoid A] (x : ℕ → A) (j : ℕ) : mono x (256 ^ j) = x j := by
  have hj : j < 256 ^ j := Nat.lt_pow_self (by norm_num)
  rw [mono_eq_prod x (le_refl _)]
  simp_rw [digit_unit j, pow_ite, pow_one, pow_zero]
  rw [Finset.prod_ite_eq']
  simp [hj]

theorem digit_add_unit (a j : ℕ) : digit (a + 256 ^ j) j = (digit a j + 1) % 256 := by
  unfold digit
  rw [Nat.add_div_right _ (by positivity)]
  omega

theorem mono_add_unit {A : Type*} [CommMonoid A] (x : ℕ → A) (a j : ℕ) (h : digit a j < 255) :
    mono x (a + 256 ^ j) = mono x a * x j := by
  rw [mono_add x a (256 ^ j) (fun i => ?_), mono_unit]
  rw [digit_unit]
  split_ifs with hi
  · subst hi; omega
  · simpa using digit_lt a i

/-! ### The alphabet and one letter -/

theorem lookup_eq (alph : List (ℕ × Bool)) : ∀ l, lookup alph l = alph[l]? := by
  induction alph with
  | nil => intro l; rfl
  | cons a alph ih =>
    intro l
    cases l with
    | zero => rfl
    | succ l => exact ih l

theorem letterStep_spec {A : Type*} [CommRing A] (x : ℕ → A) (alph : List (ℕ × Bool)) (l : ℕ) (zl : A)
    (hpos : ∀ j, alph[l]? = some (j, false) → zl = x j)
    (hneg : ∀ j, alph[l]? = some (j, true) → x j * zl = 1)
    (acc acc' : ℕ) (h : letterStep alph l acc = some acc') : mono x acc' = mono x acc * zl := by
  unfold letterStep at h
  rw [lookup_eq] at h
  rcases he : alph[l]? with _ | ⟨j, inv⟩
  · rw [he] at h; exact absurd h (by simp)
  · rw [he] at h
    cases inv with
    | false =>
      have h' : (bif Nat.beq (Nat.mod (Nat.div acc (Nat.pow 256 j)) 256) 255 then none
          else some (Nat.add acc (Nat.pow 256 j))) = some acc' := h
      cases hb : Nat.beq (Nat.mod (Nat.div acc (Nat.pow 256 j)) 256) 255
      · rw [hb, Bool.cond_false, Option.some.injEq] at h'
        have hd : digit acc j ≠ 255 := by
          intro hd; exact Nat.ne_of_beq_eq_false hb hd
        have hd' : digit acc j < 255 := lt_of_le_of_ne (Nat.le_of_lt_succ (digit_lt acc j)) hd
        rw [← h', hpos j he]
        exact mono_add_unit x acc j hd'
      · rw [hb, Bool.cond_true] at h'; exact absurd h' (by simp)
    | true =>
      have h' : (bif Nat.beq (Nat.mod (Nat.div acc (Nat.pow 256 j)) 256) 0 then none
          else some (Nat.sub acc (Nat.pow 256 j))) = some acc' := h
      cases hb : Nat.beq (Nat.mod (Nat.div acc (Nat.pow 256 j)) 256) 0
      · rw [hb, Bool.cond_false, Option.some.injEq] at h'
        have hd : digit acc j ≠ 0 := by
          intro hd; exact Nat.ne_of_beq_eq_false hb hd
        have hle : 256 ^ j ≤ acc := by
          by_contra hlt
          exact hd (by unfold digit; rw [Nat.div_eq_of_lt (Nat.lt_of_not_le hlt)])
        have hacc : acc = acc' + 256 ^ j := by
          rw [← h']; show acc = acc - 256 ^ j + 256 ^ j; omega
        have hd' : digit acc' j < 255 := by
          have h1 := digit_add_unit acc' j
          rw [← hacc] at h1
          have h2 := digit_lt acc' j
          by_contra h3
          have h4 : digit acc' j = 255 := by omega
          rw [h4] at h1
          exact hd h1
        rw [hacc, mono_add_unit x acc' j hd', mul_assoc, hneg j he, mul_one]
      · rw [hb, Bool.cond_true] at h'; exact absurd h' (by simp)

/-! ### Words -/

theorem factors_succ (n : ℕ) :
    TStar.factors (n + 1) = ⟨n % 24, Nat.mod_lt _ (by decide)⟩ :: TStar.factors (n / 24) := by
  rw [TStar.factors]

theorem decodeN_spec {A : Type*} [CommRing A] (x : ℕ → A) (z : Fin 24 → A) (alph : List (ℕ × Bool))
    (hpos : ∀ (l : Fin 24) (j : ℕ), alph[(l : ℕ)]? = some (j, false) → z l = x j)
    (hneg : ∀ (l : Fin 24) (j : ℕ), alph[(l : ℕ)]? = some (j, true) → x j * z l = 1) (n : ℕ) :
    ∀ w acc m, decodeN alph n w acc = some m →
      mono x m = mono x acc * ((TStar.factors w).map z).prod := by
  induction n with
  | zero =>
    intro w acc m h
    have h' : (bif Nat.beq w 0 then some acc else none) = some m := h
    cases hw : Nat.beq w 0
    · rw [hw, Bool.cond_false] at h'; exact absurd h' (by simp)
    · rw [hw, Bool.cond_true, Option.some.injEq] at h'
      have hw0 := Nat.eq_of_beq_eq_true hw
      subst hw0; subst h'
      simp [TStar.factors]
  | succ n ih =>
    intro w acc m h
    have h' : (bif Nat.beq w 0 then some acc else
        Option.rec (motive := fun _ => Option ℕ) none (fun acc' => decodeN alph n (Nat.div (Nat.sub w 1) 24) acc')
          (letterStep alph (Nat.mod (Nat.sub w 1) 24) acc)) = some m := h
    cases hw : Nat.beq w 0
    · rw [hw, Bool.cond_false] at h'
      have hw' : w ≠ 0 := Nat.ne_of_beq_eq_false hw
      obtain ⟨v, rfl⟩ : ∃ v, w = v + 1 := ⟨w - 1, by omega⟩
      rcases hs : letterStep alph (Nat.mod (Nat.sub (v + 1) 1) 24) acc with _ | acc'
      · rw [hs] at h'; exact absurd h' (by simp)
      · rw [hs] at h'
        have hm := ih _ _ _ h'
        have hv : Nat.sub (v + 1) 1 = v := by simp
        rw [hv] at hs h'
        have hstep := letterStep_spec x alph (v % 24) (z ⟨v % 24, Nat.mod_lt _ (by decide)⟩)
          (fun j hj => hpos ⟨v % 24, _⟩ j hj) (fun j hj => hneg ⟨v % 24, _⟩ j hj) acc acc' hs
        rw [hm, factors_succ, List.map_cons, List.prod_cons, hstep, mul_assoc]
        rfl
    · rw [hw, Bool.cond_true, Option.some.injEq] at h'
      have hw0 := Nat.eq_of_beq_eq_true hw
      subst hw0; subst h'
      simp [TStar.factors]

/-! ### Tables -/

theorem chunkTerms_spec {A : Type*} [CommRing A] (x : ℕ → A) (z : Fin 24 → A) (alph : List (ℕ × Bool))
    (hpos : ∀ (l : Fin 24) (j : ℕ), alph[(l : ℕ)]? = some (j, false) → z l = x j)
    (hneg : ∀ (l : Fin 24) (j : ℕ), alph[(l : ℕ)]? = some (j, true) → x j * z l = 1) (s : ℕ) (c : ℤ) :
    ∀ (chunk : List (ℤ × ℕ)) ps, chunkTerms alph s c chunk = some ps →
      sumEval x ps = (c : A) * mono x s *
        (chunk.map fun (t : ℤ × ℕ) => (t.1 : A) * ((TStar.factors t.2).map z).prod).sum := by
  intro chunk
  induction chunk with
  | nil =>
    intro ps h
    have h' : some [] = some ps := h
    rw [Option.some.injEq] at h'; subst h'; simp
  | cons t chunk ih =>
    intro ps h
    have h' : Option.rec (motive := fun _ => Option (List CPoly)) none
        (fun m => Option.rec (motive := fun _ => Option (List CPoly)) none
          (fun ps => some ([(Int.mul c t.1, m)] :: ps)) (chunkTerms alph s c chunk))
        (decode alph s t.2) = some ps := h
    rcases hd : decode alph s t.2 with _ | m
    · rw [hd] at h'; exact absurd h' (by simp)
    · rw [hd] at h'
      rcases hr : chunkTerms alph s c chunk with _ | qs
      · rw [hr] at h'; exact absurd h' (by simp)
      · rw [hr] at h'
        have h'' : [(Int.mul c t.1, m)] :: qs = ps := Option.some.inj h'
        subst h''
        have hm := decodeN_spec x z alph hpos hneg 64 t.2 s m hd
        rw [sumEval_cons, ih qs hr, List.map_cons, List.sum_cons, eval_cons, eval_nil, hm]
        rw [show ((Int.mul c t.1, m).1 : ℤ) = c * t.1 from rfl]
        push_cast
        ring

theorem tableTerms_spec {A : Type*} [CommRing A] (x : ℕ → A) (z : Fin 24 → A) (alph : List (ℕ × Bool))
    (hpos : ∀ (l : Fin 24) (j : ℕ), alph[(l : ℕ)]? = some (j, false) → z l = x j)
    (hneg : ∀ (l : Fin 24) (j : ℕ), alph[(l : ℕ)]? = some (j, true) → x j * z l = 1) (s : ℕ) (c : ℤ) :
    ∀ (chunks : List (List (ℤ × ℕ))) ps, tableTerms alph s c chunks = some ps →
      sumEval x ps = (c : A) * mono x s * (chunks.map fun chunk =>
        (chunk.map fun (t : ℤ × ℕ) => (t.1 : A) * ((TStar.factors t.2).map z).prod).sum).sum := by
  intro chunks
  induction chunks with
  | nil =>
    intro ps h
    have h' : some [] = some ps := h
    rw [Option.some.injEq] at h'; subst h'; simp
  | cons ch chunks ih =>
    intro ps h
    have h' : Option.rec (motive := fun _ => Option (List CPoly)) none
        (fun ps => Option.rec (motive := fun _ => Option (List CPoly)) none
          (fun qs => some (List.append ps qs)) (tableTerms alph s c chunks))
        (chunkTerms alph s c ch) = some ps := h
    rcases hc : chunkTerms alph s c ch with _ | ps1
    · rw [hc] at h'; exact absurd h' (by simp)
    · rw [hc] at h'
      rcases hr : tableTerms alph s c chunks with _ | qs
      · rw [hr] at h'; exact absurd h' (by simp)
      · rw [hr] at h'
        have h'' : List.append ps1 qs = ps := Option.some.inj h'
        subst h''
        rw [show List.append ps1 qs = ps1 ++ qs from rfl, sumEval_append, chunkTerms_spec x z alph hpos hneg s c ch ps1 hc, ih qs hr, List.map_cons, List.sum_cons]
        ring

/-- **Soundness of the table check.** -/
theorem checkTable_sound (alph : List (ℕ × Bool)) (s : ℕ) (c : ℤ) (T : TStar.TermTable) (P : CPoly)
    (h : checkTable alph s c T P = true) {A : Type} [CommRing A] (x : ℕ → A) (z : Fin 24 → A)
    (hpos : ∀ (l : Fin 24) (j : ℕ), alph[(l : ℕ)]? = some (j, false) → z l = x j)
    (hneg : ∀ (l : Fin 24) (j : ℕ), alph[(l : ℕ)]? = some (j, true) → x j * z l = 1) :
    eval x P = (c : A) * mono x s * T.numerator z := by
  unfold checkTable at h
  rcases ht : tableTerms alph s c T.chunks with _ | ps
  · rw [ht] at h; exact absurd h (by simp)
  · rw [ht] at h
    have h' : isNil (addP (sumAll ps) (negP P)) = true := h
    have h0 := congrArg (eval x) (isNil_eq_true h')
    rw [eval_addP, eval_negP, eval_sumAll, eval_nil,
      tableTerms_spec x z alph hpos hneg s c T.chunks ps ht] at h0
    unfold TStar.TermTable.numerator
    linear_combination -h0

end QS.Cert
