module

public import QS.Lib.AngularEightPoly
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.Ring

/-!
# A memoized determinant certificate: the table of trailing minors (M197)

The plain Laplace evaluator `detI` repeats sub-determinants: `≈ e · n!` products, about 110,000 for
`n = 8`, and its kernel check of the X155 matrix was killed at the 4 GB cap. Here a generator supplies,
level by level, the minors of the last `k` rows on column lists `cs`; the kernel checks each entry by one
Laplace step along its first row, looking up the `k` sub-minors in the previous level (fail-closed: a
missing entry rejects). That is `∑_k C(n,k)·k = n·2^(n-1)` products, 1,024 for `n = 8`.

`chainOk_sound`: if the check passes, every entry is the determinant of its minor. No hypothesis on the
data beyond the check; replacing the table by anything else fails the check or proves a true fact.
Nothing here is specific to X155.
-/

@[expose] public section

namespace QS.AngularEight

open Finset

/-- A level of the table: (column list, value of the minor on the trailing rows). -/
abbrev MinorTable := List (List ℕ × IPoly)

/-- The value stored for the column list `cs`, if any. -/
def findMinor (t : MinorTable) (cs : List ℕ) : Option IPoly :=
  (t.find? fun e => e.1 == cs).map Prod.snd

/-- `p j = true` for every `j : Fin n`, computably. -/
def allFin : (n : ℕ) → (Fin n → Bool) → Bool
  | 0, _ => true
  | n + 1, p => p 0 && allFin n fun j => p j.succ

/-- One entry `(cs, v)` of level `k + 1` for an `n × n` matrix `A`: Laplace along row `n - (k + 1)`,
with the `k + 1` sub-minors found in the previous level `t`. -/
def entryOk (A : ℕ → ℕ → IPoly) (n k : ℕ) (t : MinorTable) (e : List ℕ × IPoly) : Bool :=
  Nat.ble (k + 1) n &&
  allFin (k + 1) (fun j => (findMinor t (e.1.eraseIdx j)).isSome) &&
  eqI (altSum (k + 1) fun j =>
    mulI (A (n - (k + 1)) (e.1.getD j 0)) ((findMinor t (e.1.eraseIdx j)).getD [])) e.2

/-- Levels `k + 1, k + 2, …` checked in turn, each against the previous one. -/
def chainOk (A : ℕ → ℕ → IPoly) (n : ℕ) : ℕ → MinorTable → List MinorTable → Bool
  | _, _, [] => true
  | k, prev, cur :: rest => (cur.all fun e => entryOk A n k prev e) && chainOk A n (k + 1) cur rest

/-- The full certificate: levels `1, …, n` from the empty minor, ending with `(range n, d)`. -/
def tableOk (A : ℕ → ℕ → IPoly) (n : ℕ) (levels : List MinorTable) (d : IPoly) : Bool :=
  chainOk A n 0 [([], [1])] levels && (levels.length == n) &&
    (levels.getLast? == some [(List.range n, d)])

/-! ### Position hints

`findMinor` scans the previous level and compares column lists: about 3.9 s of kernel time for the
lookups of an `8 × 8` table (M197 measurement), most of the `tableOk` time when the entries are
constants. With position hints, each sub-minor is read at its hinted position and accepted only if its
column list matches (one comparison). The hints are untrusted: a wrong hint fails the check, and the
soundness proof does not depend on them. -/

/-- The value at position `h` of the level, if its column list is `cs` (fail-closed). -/
def minorAt (t : MinorTable) (cs : List ℕ) (h : ℕ) : Option IPoly :=
  match t[h]? with
  | some e => cond (e.1 == cs) (some e.2) none
  | none => none

/-- `entryOk` with the sub-minors read at the hinted positions `hs`. -/
def entryOkH (A : ℕ → ℕ → IPoly) (n k : ℕ) (t : MinorTable) (e : List ℕ × IPoly) (hs : List ℕ) : Bool :=
  Nat.ble (k + 1) n &&
  allFin (k + 1) (fun j => (minorAt t (e.1.eraseIdx j) (hs.getD j 0)).isSome) &&
  eqI (altSum (k + 1) fun j =>
    mulI (A (n - (k + 1)) (e.1.getD j 0)) ((minorAt t (e.1.eraseIdx j) (hs.getD j 0)).getD [])) e.2

/-- `f a h` for every entry `a`, with `h` its hint (`[]` if the hints run out). -/
def allHinted {α : Type} (f : α → List ℕ → Bool) : List α → List (List ℕ) → Bool
  | [], _ => true
  | a :: as, hs => f a (hs.headD []) && allHinted f as hs.tail

/-- `chainOk` with hints, level by level. -/
def chainOkH (A : ℕ → ℕ → IPoly) (n : ℕ) :
    ℕ → MinorTable → List MinorTable → List (List (List ℕ)) → Bool
  | _, _, [], _ => true
  | k, prev, cur :: rest, hl =>
    allHinted (entryOkH A n k prev) cur (hl.headD []) && chainOkH A n (k + 1) cur rest hl.tail

/-- `tableOk` with position hints. -/
def tableOkH (A : ℕ → ℕ → IPoly) (n : ℕ) (levels : List MinorTable) (hints : List (List (List ℕ)))
    (d : IPoly) : Bool :=
  chainOkH A n 0 [([], [1])] levels hints && (levels.length == n) &&
    (levels.getLast? == some [(List.range n, d)])

section Sound

variable {R : Type*} [CommRing R] (x : R)

/-- The minor of the last `k` rows of `A` on the columns `cs`, evaluated at `x`. -/
def trueMinor (A : ℕ → ℕ → IPoly) (n k : ℕ) (cs : List ℕ) : R :=
  (Matrix.of fun i j : Fin k => evalI x (A (n - k + i) (cs.getD j 0))).det

/-- Every entry of the level is its minor. -/
def TableSound (A : ℕ → ℕ → IPoly) (n k : ℕ) (t : MinorTable) : Prop :=
  ∀ e ∈ t, evalI x e.2 = trueMinor x A n k e.1

theorem allFin_spec : ∀ (n : ℕ) (p : Fin n → Bool), allFin n p = true → ∀ j, p j = true
  | 0, _, _, j => j.elim0
  | n + 1, p, h, j => by
    simp only [allFin, Bool.and_eq_true] at h
    refine Fin.cases h.1 (fun i => ?_) j
    exact allFin_spec n (fun j => p j.succ) h.2 i

theorem getD_eraseIdx_succAbove {k : ℕ} (cs : List ℕ) (j : Fin (k + 1)) (i : Fin k) :
    (cs.eraseIdx j).getD i 0 = cs.getD (j.succAbove i) 0 := by
  rw [List.getD_eq_getElem?_getD, List.getD_eq_getElem?_getD, List.getElem?_eraseIdx]
  unfold Fin.succAbove
  split_ifs with h1 h2 h2
  · rfl
  · exact absurd (by simpa [Fin.lt_def] using h1) h2
  · exact absurd (by simpa [Fin.lt_def] using h2) h1
  · rfl

theorem findMinor_sound {A : ℕ → ℕ → IPoly} {n k : ℕ} {t : MinorTable} (ht : TableSound x A n k t)
    {cs : List ℕ} {v : IPoly} (h : findMinor t cs = some v) : evalI x v = trueMinor x A n k cs := by
  simp only [findMinor, Option.map_eq_some_iff] at h
  obtain ⟨e, he, rfl⟩ := h
  have hmem := List.mem_of_find?_eq_some he
  have hkey : e.1 = cs := beq_iff_eq.mp
    (List.find?_some (p := fun e : List ℕ × IPoly => e.1 == cs) he)
  rw [ht e hmem, hkey]

theorem entryOk_sound {A : ℕ → ℕ → IPoly} {n k : ℕ} {t : MinorTable} (ht : TableSound x A n k t)
    {e : List ℕ × IPoly} (h : entryOk A n k t e = true) : evalI x e.2 = trueMinor x A n (k + 1) e.1 := by
  simp only [entryOk, Bool.and_eq_true] at h
  obtain ⟨⟨hkn, hall⟩, heq⟩ := h
  have hkn : k + 1 ≤ n := Nat.le_of_ble_eq_true hkn
  rw [← evalI_eq_of_eqI x _ _ heq, evalI_altSum, trueMinor, Matrix.det_succ_row_zero]
  refine Finset.sum_congr rfl fun j _ => ?_
  have hfound := allFin_spec _ _ hall j
  obtain ⟨v, hv⟩ := Option.isSome_iff_exists.mp hfound
  rw [evalI_mulI, hv, Option.getD_some, findMinor_sound x ht hv, mul_assoc]
  congr 2
  unfold trueMinor
  congr 1
  ext i i'
  simp only [Matrix.of_apply, Matrix.submatrix_apply, Fin.val_succ]
  rw [getD_eraseIdx_succAbove]
  congr 2
  omega

theorem chainOk_sound {A : ℕ → ℕ → IPoly} {n : ℕ} :
    ∀ (levels : List MinorTable) (k : ℕ) (prev : MinorTable), TableSound x A n k prev →
      chainOk A n k prev levels = true →
      ∀ last, levels.getLast? = some last → TableSound x A n (k + levels.length) last
  | [], _, _, _, _, last, h => by simp at h
  | cur :: rest, k, prev, hprev, h, last, hlast => by
    simp only [chainOk, Bool.and_eq_true, List.all_eq_true] at h
    have hcur : TableSound x A n (k + 1) cur := fun e he => entryOk_sound x hprev (h.1 e he)
    cases rest with
    | nil =>
      simp only [List.getLast?_singleton, Option.some.injEq] at hlast
      subst hlast
      simpa using hcur
    | cons c r =>
      have := chainOk_sound (c :: r) (k + 1) cur hcur h.2 last (by
        rw [List.getLast?_cons_cons] at hlast; exact hlast)
      simpa [Nat.add_assoc, Nat.add_comm 1] using this

/-- **Soundness of the minor table:** a passing certificate gives the determinant. -/
theorem det_eq_of_tableOk {n : ℕ} (A : ℕ → ℕ → IPoly) (levels : List MinorTable) (d : IPoly)
    (h : tableOk A n levels d = true) :
    (Matrix.of fun i j : Fin n => evalI x (A i j)).det = evalI x d := by
  simp only [tableOk, Bool.and_eq_true, beq_iff_eq] at h
  obtain ⟨⟨hchain, hlen⟩, hlast⟩ := h
  have h0 : TableSound x A n 0 [([], [1])] := by
    intro e he
    simp only [List.mem_singleton] at he
    subst he
    simp [trueMinor]
  have hs := chainOk_sound x levels 0 _ h0 hchain _ hlast
  have := hs (List.range n, d) (List.mem_singleton_self _)
  rw [this, trueMinor, zero_add, hlen]
  congr 1
  ext i j
  simp only [Matrix.of_apply, Nat.sub_self, zero_add, List.getD_eq_getElem?_getD,
    List.getElem?_range j.isLt, Option.getD_some]

theorem minorAt_sound {A : ℕ → ℕ → IPoly} {n k : ℕ} {t : MinorTable} (ht : TableSound x A n k t)
    {cs : List ℕ} {h : ℕ} {v : IPoly} (hv : minorAt t cs h = some v) :
    evalI x v = trueMinor x A n k cs := by
  unfold minorAt at hv
  split at hv
  · rename_i e he
    cases hc : (e.1 == cs)
    · rw [hc] at hv; exact absurd hv (by simp)
    · rw [hc] at hv
      simp only [Bool.cond_true, Option.some.injEq] at hv
      subst hv
      rw [ht e (List.mem_of_getElem? he), beq_iff_eq.mp hc]
  · exact absurd hv (by simp)

theorem entryOkH_sound {A : ℕ → ℕ → IPoly} {n k : ℕ} {t : MinorTable} (ht : TableSound x A n k t)
    {e : List ℕ × IPoly} {hs : List ℕ} (h : entryOkH A n k t e hs = true) :
    evalI x e.2 = trueMinor x A n (k + 1) e.1 := by
  simp only [entryOkH, Bool.and_eq_true] at h
  obtain ⟨⟨hkn, hall⟩, heq⟩ := h
  have hkn : k + 1 ≤ n := Nat.le_of_ble_eq_true hkn
  rw [← evalI_eq_of_eqI x _ _ heq, evalI_altSum, trueMinor, Matrix.det_succ_row_zero]
  refine Finset.sum_congr rfl fun j _ => ?_
  have hfound := allFin_spec _ _ hall j
  obtain ⟨v, hv⟩ := Option.isSome_iff_exists.mp hfound
  rw [evalI_mulI, hv, Option.getD_some, minorAt_sound x ht hv, mul_assoc]
  congr 2
  unfold trueMinor
  congr 1
  ext i i'
  simp only [Matrix.of_apply, Matrix.submatrix_apply, Fin.val_succ]
  rw [getD_eraseIdx_succAbove]
  congr 2
  omega

theorem allHinted_spec {α : Type} (f : α → List ℕ → Bool) :
    ∀ (as : List α) (hs : List (List ℕ)), allHinted f as hs = true → ∀ a ∈ as, ∃ h, f a h = true
  | [], _, _, a, ha => absurd ha (List.not_mem_nil)
  | b :: as, hs, hall, a, ha => by
    simp only [allHinted, Bool.and_eq_true] at hall
    rcases List.mem_cons.mp ha with rfl | ha
    · exact ⟨_, hall.1⟩
    · exact allHinted_spec f as hs.tail hall.2 a ha

theorem chainOkH_sound {A : ℕ → ℕ → IPoly} {n : ℕ} :
    ∀ (levels : List MinorTable) (hl : List (List (List ℕ))) (k : ℕ) (prev : MinorTable),
      TableSound x A n k prev → chainOkH A n k prev levels hl = true →
      ∀ last, levels.getLast? = some last → TableSound x A n (k + levels.length) last
  | [], _, _, _, _, _, last, h => by simp at h
  | cur :: rest, hl, k, prev, hprev, h, last, hlast => by
    simp only [chainOkH, Bool.and_eq_true] at h
    have hcur : TableSound x A n (k + 1) cur := fun e he => by
      obtain ⟨hs, hok⟩ := allHinted_spec _ cur _ h.1 e he
      exact entryOkH_sound x hprev hok
    cases rest with
    | nil =>
      simp only [List.getLast?_singleton, Option.some.injEq] at hlast
      subst hlast
      simpa using hcur
    | cons c r =>
      have := chainOkH_sound (c :: r) hl.tail (k + 1) cur hcur h.2 last (by
        rw [List.getLast?_cons_cons] at hlast; exact hlast)
      simpa [Nat.add_assoc, Nat.add_comm 1] using this

/-- **Soundness of the hinted minor table:** a passing certificate gives the determinant, whatever
the hints. -/
theorem det_eq_of_tableOkH {n : ℕ} (A : ℕ → ℕ → IPoly) (levels : List MinorTable)
    (hints : List (List (List ℕ))) (d : IPoly) (h : tableOkH A n levels hints d = true) :
    (Matrix.of fun i j : Fin n => evalI x (A i j)).det = evalI x d := by
  simp only [tableOkH, Bool.and_eq_true, beq_iff_eq] at h
  obtain ⟨⟨hchain, hlen⟩, hlast⟩ := h
  have h0 : TableSound x A n 0 [([], [1])] := by
    intro e he
    simp only [List.mem_singleton] at he
    subst he
    simp [trueMinor]
  have hs := chainOkH_sound x levels hints 0 _ h0 hchain _ hlast
  have := hs (List.range n, d) (List.mem_singleton_self _)
  rw [this, trueMinor, zero_add, hlen]
  congr 1
  ext i j
  simp only [Matrix.of_apply, Nat.sub_self, zero_add, List.getD_eq_getElem?_getD,
    List.getElem?_range j.isLt, Option.getD_some]

end Sound

end QS.AngularEight
