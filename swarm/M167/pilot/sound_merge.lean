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
