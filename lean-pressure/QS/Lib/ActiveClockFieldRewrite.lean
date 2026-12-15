module

public import QS.Lib.ActiveClockFieldPacked
import Mathlib.Tactic.Ring

/-! Reduction of checked packed expressions using short monomial identities. -/

@[expose] public section

namespace QS.ActiveClock.Packed

open Cert RowLift
noncomputable section

structure Rule where
  c : ℤ
  ids : List ℕ
  rhs : Packed

def strip : List ℕ → ℕ → Option ℕ
  | [], m => some m
  | i :: is, m =>
    if Nat.beq (digit m i) 0 then none else strip is (m - 256 ^ i)

def rewriteTerm (r : Rule) (a : ℤ × ℕ) : Packed :=
  match strip r.ids a.2 with
  | none => raw [a]
  | some m =>
    if a.1 / r.c * r.c == a.1 then times (raw [(a.1 / r.c,m)]) r.rhs else raw [a]

def rewriteBy (p : Packed) (r : Rule) : Packed :=
  let q := collect (p.terms.map (rewriteTerm r))
  ⟨q.terms, p.ok && q.ok⟩

def rewriteAll (p : Packed) (rs : List Rule) : Packed := rs.foldl rewriteBy p

variable {R : Type*} [CommRing R] {x : ℕ → R} {p q : Packed} {a b : R} {r : Rule}

def Rule.Holds (r : Rule) (x : ℕ → R) : Prop :=
  Gives x r.rhs ((r.c : R) * (r.ids.map x).prod)

theorem strip_sound (x : ℕ → R) {is : List ℕ} {m n : ℕ} (h : strip is m = some n) :
    mono x m = (is.map x).prod * mono x n := by
  induction is generalizing m with
  | nil =>
    obtain rfl := Option.some.inj h
    rw [List.map_nil, List.prod_nil, one_mul]
  | cons i is ih =>
    rw [strip] at h
    split at h
    · contradiction
    next hi =>
      have hh : digit m i ≠ 0 := fun ht => hi (by rw [ht]; rfl)
      rw [mono_sub_unit x hh, ih h, List.map_cons, List.prod_cons]
      ring

theorem single (x : ℕ → R) (a : ℤ × ℕ) : Gives x (raw [a]) ((a.1 : R) * mono x a.2) := by
  intro _
  change eval x [a] = _
  rw [eval_cons, eval_nil, add_zero]

theorem rewriteTerm_sound (h : r.Holds x) (t : ℤ × ℕ) :
    Gives x (rewriteTerm r t) ((t.1 : R) * mono x t.2) := by
  unfold rewriteTerm
  split
  · exact single x t
  next m hm =>
    split
    next hc =>
      have h₁ : ((t.1 / r.c : ℤ) : R) * r.c = (t.1 : R) := by
        rw [← Int.cast_mul, beq_iff_eq.mp hc]
      rw [strip_sound x hm, ← h₁]
      convert (single x (t.1 / r.c, m)).mul h using 1
      ring
    · exact single x t

theorem Gives.rewriteBy (hp : Gives x p a) (h : r.Holds x) : Gives x (p.rewriteBy r) a := by
  intro ho
  have h₁ : p.ok = true := (Bool.and_eq_true_iff.mp ho).1
  have h₂ : (collect (p.terms.map (rewriteTerm r))).ok = true :=
    (Bool.and_eq_true_iff.mp ho).2
  change val x (collect (p.terms.map (rewriteTerm r))) = _
  rw [collect_val h₂, ← hp h₁, List.map_map]
  unfold val eval
  congr 1
  apply List.map_congr_left
  intro t ht
  exact rewriteTerm_sound h t (List.all_eq_true.mp h₂ _ (List.mem_map.mpr ⟨_, ht, rfl⟩))

theorem Gives.rewriteAll (hp : Gives x p a) {rs : List Rule} (h : ∀ r ∈ rs, Rule.Holds r x) :
    Gives x (p.rewriteAll rs) a := by
  induction rs generalizing p with
  | nil => exact hp
  | cons r rs ih =>
    exact ih (hp.rewriteBy (h r List.mem_cons_self)) fun q hq => h q (List.mem_cons_of_mem _ hq)

theorem Gives.checked (hp : Gives x p a) (hq : Gives x q b) (h : check p q = true) : a = b := by
  have he := check_eq x h
  simp only [check, Bool.and_eq_true] at h
  rw [hp h.1.1, hq h.1.2] at he
  exact he

end

end QS.ActiveClock.Packed
