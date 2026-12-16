module

public import QS.Lib.PressureInputEqv
import QS.Lib.CertSum

/-! Exact intermediate comparisons for the half-speed entries.
The operations before the final comparison keep the original scale, key
order, coefficients and unreduced codes. This allows replacement even under
the support and carry checks. A consecutive block with empty Laurent
reduction leaves no state for the insertion of the preceding terms. -/

@[expose] public section

namespace QS.Quartic.Ellipse.Half.Split

open QS.Cert PressureInput

noncomputable section

def sameP (p : CPoly) : CPoly → Bool :=
  List.rec (motive := fun _ => CPoly → Bool) isNil
    (fun t _ recP q => List.rec (motive := fun _ => Bool) false
      (fun u us _ => Nat.beq t.2 u.2 && intIsZero (Int.add t.1 (Int.neg u.1)) && recP us) q) p

theorem sameP_eq {p q : CPoly} (h : sameP p q = true) : p = q := by
  induction p generalizing q with
  | nil => exact (isNil_eq_true h).symm
  | cons t ts ih =>
    cases q with
    | nil => contradiction
    | cons u us =>
      change (Nat.beq t.2 u.2 && intIsZero (t.1 + -u.1) && sameP ts us) = true at h
      simp only [Bool.and_eq_true, Nat.beq_eq, intIsZero_iff, ← sub_eq_add_neg, sub_eq_zero] at h
      rw [ih h.2, Prod.ext h.1.2 h.1.1]

theorem empty_append {p q : CPoly} (hp : isNil (redP p) = true)
    (hq : isNil (redP q) = true) : isNil (redP (p ++ q)) = true := by
  have aux : redP (p ++ q) = redP p := by
    clear hp
    induction p with
    | nil => exact isNil_eq_true hq
    | cons t ts ih =>
      exact congrArg (addAux (t.1, redCode t.2) (fun ys => ys)) ih
  exact aux.symm ▸ hp

theorem empty_split {p : CPoly} (n : ℕ) (h : isNil (redP (p.take n)) = true)
    (k : isNil (redP (p.drop n)) = true) : isNil (redP p) = true := by
  simpa only [List.take_append_drop] using empty_append h k


/-- Require a listed key and compare its unmodified rows with a literal.
Repeated keys must match at every occurrence. -/
def test (t : OTab) (k : ℕ × ℕ) (p : CPoly) : Bool :=
  match t with
  | none => false
  | some (_, T) => T.any (fun e => e.1 == k) &&
      T.all fun e => !(e.1 == k) || sameP e.2 p

def patch (t : OTab) (k : ℕ × ℕ) (p : CPoly) : OTab :=
  t.map fun a => (a.1, a.2.map fun e => if e.1 == k then (e.1, p) else e)

theorem patch_eq {t : OTab} {k : ℕ × ℕ} {p : CPoly} (h : test t k p = true) :
    t = patch t k p := by
  rcases t with _ | ⟨N,T⟩
  · contradiction
  simp only [test, Bool.and_eq_true, List.all_eq_true] at h
  simp only [patch, Option.map_some, Option.some.injEq, Prod.mk.injEq, true_and]
  symm
  refine Eq.trans (List.map_congr_left (g := id) ?_) (List.map_id _)
  intro e he
  split
  · rename_i hk
    have heq := h.2 e he
    simp only [hk, Bool.not_true, Bool.false_or] at heq
    rw [← sameP_eq heq]
    rfl
  · rfl

theorem next_patch {t u : OTab} {k : ℕ × ℕ} {p : CPoly}
    (h : t = u) (hp : test t k p = true) : t = patch u k p := by
  subst u
  exact patch_eq hp

/-- Separate the evaluation of the carry check from the product.
This lets several entry checks share one proof of the guard. -/
def carry : OTab → OTab → Bool
  | some (_, T), some (_, U) => mulOk T U
  | _, _ => false

def product (n : ℕ) : OTab → OTab → OTab
  | some (N, T), some (M, U) => some (N * M, normT (thT n (mulAll T U)))
  | _, _ => none

theorem product_eq {n : ℕ} {a b x y : OTab} (ha : a = x) (hb : b = y)
    (hg : carry x y = true) : mulO n a b = product n x y := by
  subst a b
  rcases x with _ | ⟨N,T⟩ <;> rcases y with _ | ⟨M,U⟩ <;> try contradiction
  change mulOk T U = true at hg
  simp only [mulO, hg, Bool.cond_true, product]

/-- Dense literals store a common multiple of the high digits, then
successive pairs of a local code and a signed coefficient. No decoding
invariant is assumed by the equality checker. -/
def unpack (base step bias : ℕ) (n : ℕ) : ℕ → CPoly :=
  Nat.rec (motive := fun _ => ℕ → CPoly) (fun _ => [])
    (fun _ r z =>
      (Int.subNatNat (Nat.mod z bias) (Nat.div bias 2),
       Nat.add base (Nat.mod (Nat.div z bias) step)) ::
       r (Nat.div z (Nat.mul step bias))) n

end

end QS.Quartic.Ellipse.Half.Split
