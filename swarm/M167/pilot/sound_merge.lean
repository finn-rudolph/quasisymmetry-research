-- M167 pilot: calibration of the soundness lemma (§7 of result.md). The unconditional part:
-- the merge is a sum of coefficient functions. Core Lean only.
set_option autoImplicit false

namespace M167S

abbrev Poly := List (Int × Nat)

def addAux (x : Int × Nat) (k : Poly → Poly) : Poly → Poly
  | [] => x :: k []
  | y :: ys =>
    bif Nat.blt x.2 y.2 then x :: k (y :: ys)
    else bif Nat.beq x.2 y.2 then
      (bif x.1 + y.1 == 0 then k ys else (x.1 + y.1, x.2) :: k ys)
    else y :: addAux x k ys

def addP : Poly → Poly → Poly
  | [], ys => ys
  | x :: xs, ys => addAux x (addP xs) ys

/-- The coefficient of the monomial with code `n`. -/
def sem : Poly → Nat → Int
  | [], _ => 0
  | (c, m) :: ps, n => (if n = m then c else 0) + sem ps n

theorem sem_cons (c : Int) (m : Nat) (ps : Poly) (n : Nat) :
    sem ((c, m) :: ps) n = (if n = m then c else 0) + sem ps n := rfl

theorem sem_addAux (x : Int × Nat) (k : Poly → Poly) (base : Nat → Int)
    (hk : ∀ zs n, sem (k zs) n = base n + sem zs n) :
    ∀ ys n, sem (addAux x k ys) n = (if n = x.2 then x.1 else 0) + base n + sem ys n := by
  intro ys
  induction ys with
  | nil =>
    intro n
    obtain ⟨c, m⟩ := x
    simp only [addAux, sem_cons, hk, sem]
    omega
  | cons y ys ih =>
    intro n
    obtain ⟨c, m⟩ := x
    obtain ⟨d, p⟩ := y
    simp only [addAux]
    cases h1 : Nat.blt m p
    · cases h2 : Nat.beq m p
      · simp only [Bool.cond_false, sem_cons, ih]
        split <;> split <;> omega
      · have hmp : m = p := Nat.eq_of_beq_eq_true h2
        subst hmp
        cases h3 : (c + d == 0)
        · simp only [Bool.cond_false, Bool.cond_true, sem_cons, hk]
          split <;> omega
        · have hcd : c + d = 0 := by simpa using h3
          simp only [Bool.cond_false, Bool.cond_true, hk, sem_cons]
          split <;> omega
    · simp only [Bool.cond_true, sem_cons, hk]
      split <;> split <;> omega

theorem sem_addP : ∀ xs ys n, sem (addP xs ys) n = sem xs n + sem ys n := by
  intro xs
  induction xs with
  | nil => intro ys n; simp [addP, sem]
  | cons x xs ih =>
    intro ys n
    obtain ⟨c, m⟩ := x
    simp only [addP]
    rw [sem_addAux (c, m) (addP xs) (sem xs) (fun zs n => ih zs n) ys n, sem_cons]

end M167S

namespace M167S

/-- Field i (bits 8i..8i+7) of a code. -/
def field (m : Nat) : Nat → Nat
  | 0 => m % 256
  | i + 1 => field (m / 256) i

/-- No carry: if every field of the sum stays below 256, fields add. This is what makes `shiftP`
(multiplication of monomials by adding codes) correct. -/
theorem field_add : ∀ (i a b : Nat), (∀ j, field a j + field b j < 256) →
    field (a + b) i = field a i + field b i := by
  intro i
  induction i with
  | zero =>
    intro a b h
    have h0 := h 0
    simp only [field] at h0 ⊢
    omega
  | succ i ih =>
    intro a b h
    have h0 := h 0
    simp only [field] at h0 ⊢
    have hdiv : (a + b) / 256 = a / 256 + b / 256 := by omega
    rw [hdiv]
    exact ih (a / 256) (b / 256) (fun j => by simpa [field] using h (j + 1))

/-- No borrow: subtracting the unit of field i lowers field i by one and keeps the others,
when field i is at least 1. This is what makes the derivative `derivP` correct. -/
theorem field_sub_unit : ∀ (i m : Nat), 1 ≤ field m i →
    ∀ j, field (m - 256 ^ i) j = if j = i then field m j - 1 else field m j := by
  intro i
  induction i with
  | zero =>
    intro m hm j
    simp only [field] at hm
    cases j with
    | zero => rw [if_pos rfl]; simp only [field, Nat.pow_zero]; omega
    | succ j =>
      rw [if_neg (by omega)]
      simp only [field, Nat.pow_zero]
      have : (m - 1) / 256 = m / 256 := by omega
      rw [this]
  | succ i ih =>
    intro m hm j
    simp only [field] at hm
    have hpos : 1 ≤ m / 256 := by
      rcases Nat.eq_zero_or_pos (m / 256) with h | h
      · rw [h] at hm
        have : ∀ k, field 0 k = 0 := by
          intro k; induction k with
          | zero => rfl
          | succ k ihk => simpa [field] using ihk
        rw [this] at hm; omega
      · exact h
    have hm' : m - 256 ^ (i + 1) = (m / 256 - 256 ^ i) * 256 + m % 256 := by
      have h1 : 256 ^ (i + 1) = 256 ^ i * 256 := Nat.pow_succ 256 i
      have h2 : 256 ^ i ≤ m / 256 := by
        have hfi : ∀ k x, 1 ≤ field x k → 256 ^ k ≤ x := by
          intro k
          induction k with
          | zero => intro x hx; simp only [field] at hx; simp; omega
          | succ k ihk =>
            intro x hx
            simp only [field] at hx
            have := ihk (x / 256) hx
            rw [Nat.pow_succ]; omega
        exact hfi i (m / 256) hm
      rw [h1]
      have := Nat.div_add_mod m 256
      rw [Nat.sub_mul]
      omega
    cases j with
    | zero =>
      rw [if_neg (by omega)]
      simp only [field]
      rw [hm']; omega
    | succ j =>
      simp only [field, Nat.add_right_cancel_iff]
      rw [hm']
      have : ((m / 256 - 256 ^ i) * 256 + m % 256) / 256 = m / 256 - 256 ^ i := by omega
      rw [this]
      exact ih (m / 256) hm j

end M167S
