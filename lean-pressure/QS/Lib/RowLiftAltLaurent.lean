module

public import QS.Lib.CertSum
import QS.Lib.CertUnit
import QS.Lib.CertDeriv
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! M193 (companion 19, row `N` of M190's pilot G). **Laurent elimination of the guards.**

M190's certificates check `Σ mᵢ Jᵢ = g₁ (x_k x_ki - 1) + g₂ (x_nu x_ni - 1)` with large guard multipliers
`g₁, g₂` (for row `N`: 10,308 and 3,311 terms, more than half of the product terms). Here the kernel instead
substitutes `x_ki = x_k⁻¹` and `x_ni = x_nu⁻¹` in every factor and clears the denominators by a common power
`x_k ^ S x_nu ^ T`. Under the guards nothing changes, and the transformed identity holds exactly, so the
guard pairs disappear.

- `elimCode ui uj S m` (with `ui = 256 ^ i`, `uj = 256 ^ j`): remove all `b` factors `x j` of the monomial
  `m` and add `S - b` factors `x i`. If `x i x j = 1`, `b ≤ S` and digit `i` stays below 256, its monomial
  is `x i ^ S` times the monomial of `m` (`mono_elimCode`).
- `elimP`, `elimOk`: the same for every term of a polynomial, and the bound check.
- `insertSortP`: insertion sort with merging. Substitution keeps the order of the high digits, so a jet
  that was sorted is nearly sorted afterwards and insertion from the right is nearly linear.
- `checkLaurent ik iki inu ini S T cs`: for pairs `((a, b), q, p)`, the bounds, and `checkSum` of the pairs
  `(q with shifts (a, b), sorted p with shifts (S - a, T - b))`.
- `checkLaurent_sound`: if it passes and `x ik x iki = 1`, `x inu x ini = 1`, then `Σ eval q * eval p = 0`.

Everything else (merge, products, carry checks) is M190's checker (`QS.Lib.CertCheck`, `QS.Lib.CertSum`). -/

@[expose] public section

namespace QS.RowLiftAlt

open QS.Cert

noncomputable section

/-- The code `m` with its `b` factors of variable `j` removed and `S - b` factors of variable `i` added,
for `ui = 256 ^ i`, `uj = 256 ^ j` and `b` the digit `j` of `m`. -/
def elimCode (ui uj S m : ℕ) : ℕ :=
  Nat.add (Nat.sub m (Nat.mul (Nat.mod (Nat.div m uj) 256) uj))
    (Nat.mul (Nat.sub S (Nat.mod (Nat.div m uj) 256)) ui)

/-- `elimCode` on every code of `p`. -/
def elimP (ui uj S : ℕ) (p : CPoly) : CPoly :=
  List.rec (motive := fun _ => CPoly) [] (fun t _ r => (t.1, elimCode ui uj S t.2) :: r) p

/-- `true` iff for every code of `p`, digit `j` is at most `S` and digit `i` plus `S` is below 256. -/
def elimOk (ui uj S : ℕ) (p : CPoly) : Bool :=
  List.rec (motive := fun _ => Bool) true
    (fun t _ r => Nat.ble (Nat.mod (Nat.div t.2 uj) 256) S &&
      Nat.blt (Nat.add (Nat.mod (Nat.div t.2 ui) 256) S) 256 && r) p

/-- Both substitutions: `x iki = x ik⁻¹` with shift `a`, then `x ini = x inu⁻¹` with shift `b`. -/
def lauP (ik iki inu ini a b : ℕ) (p : CPoly) : CPoly :=
  elimP (Nat.pow 256 inu) (Nat.pow 256 ini) b (elimP (Nat.pow 256 ik) (Nat.pow 256 iki) a p)

/-- The bounds of both substitutions of `lauP`. -/
def lauOk (ik iki inu ini a b : ℕ) (p : CPoly) : Bool :=
  elimOk (Nat.pow 256 ik) (Nat.pow 256 iki) a p &&
    elimOk (Nat.pow 256 inu) (Nat.pow 256 ini) b (elimP (Nat.pow 256 ik) (Nat.pow 256 iki) a p)

/-- Insertion sort with merging of equal codes (from the right; linear on sorted input). -/
def insertSortP (p : CPoly) : CPoly :=
  List.rec (motive := fun _ => CPoly) [] (fun t _ r => addAux t (fun ys => ys) r) p

/-- The transformed pairs: the first factor with shifts `(a, b)`, the second, sorted, with `(S - a, T - b)`. -/
def lauPairs (ik iki inu ini S T : ℕ) (cs : List ((ℕ × ℕ) × CPoly × CPoly)) : List (CPoly × CPoly) :=
  List.rec (motive := fun _ => List (CPoly × CPoly)) []
    (fun c _ r => (lauP ik iki inu ini c.1.1 c.1.2 c.2.1,
      insertSortP (lauP ik iki inu ini (Nat.sub S c.1.1) (Nat.sub T c.1.2) c.2.2)) :: r) cs

/-- The bounds of every pair. -/
def lauAllOk (ik iki inu ini S T : ℕ) (cs : List ((ℕ × ℕ) × CPoly × CPoly)) : Bool :=
  List.rec (motive := fun _ => Bool) true
    (fun c _ r => Nat.ble c.1.1 S && Nat.ble c.1.2 T && lauOk ik iki inu ini c.1.1 c.1.2 c.2.1 &&
      lauOk ik iki inu ini (Nat.sub S c.1.1) (Nat.sub T c.1.2) c.2.2 && r) cs

/-- **The Laurent check.** The bounds hold and the transformed products sum to zero. -/
def checkLaurent (ik iki inu ini S T : ℕ) (cs : List ((ℕ × ℕ) × CPoly × CPoly)) : Bool :=
  lauAllOk ik iki inu ini S T cs && checkSum (lauPairs ik iki inu ini S T cs)

end

/-! ### Soundness -/

variable {A : Type*} [CommRing A] (x : ℕ → A)

/-- Removing all `b` factors of variable `j`. -/
theorem mono_sub_units {j : ℕ} : ∀ b m : ℕ, digit m j = b →
    mono x m = mono x (m - b * 256 ^ j) * x j ^ b ∧
      ∀ i, i ≠ j → digit (m - b * 256 ^ j) i = digit m i := by
  intro b
  induction b with
  | zero => intro m _; simp
  | succ b ih =>
    intro m hm
    have h0 : digit m j ≠ 0 := by omega
    have hd : digit (m - 256 ^ j) j = b := by rw [digit_sub_unit h0]; simp [hm]
    obtain ⟨h1, h2⟩ := ih (m - 256 ^ j) hd
    have he : m - 256 ^ j - b * 256 ^ j = m - (b + 1) * 256 ^ j := by
      rw [Nat.sub_sub]; congr 1; ring
    refine ⟨?_, fun i hi => ?_⟩
    · rw [mono_sub_unit x h0, h1, he, pow_succ]; ring
    · rw [← he, h2 i hi, digit_sub_unit h0]
      simp [hi]

/-- Adding `e` factors of variable `i`. -/
theorem mono_add_units {i : ℕ} : ∀ e m : ℕ, digit m i + e < 256 →
    mono x (m + e * 256 ^ i) = mono x m * x i ^ e := by
  intro e
  induction e with
  | zero => intro m _; simp
  | succ e ih =>
    intro m hm
    have hd : digit (m + 256 ^ i) i = digit m i + 1 := by
      rw [digit_add_unit]; omega
    have h1 := ih (m + 256 ^ i) (by omega)
    have he : m + 256 ^ i + e * 256 ^ i = m + (e + 1) * 256 ^ i := by ring
    rw [← he, h1, mono_add_unit x m i (by omega), pow_succ]
    ring

/-- One code: under `x i x j = 1` the substituted monomial is `x i ^ S` times the monomial. -/
theorem mono_elimCode {i j S m : ℕ} (hij : i ≠ j) (hx : x i * x j = 1) (hb : digit m j ≤ S)
    (ha : digit m i + S < 256) :
    mono x (elimCode (Nat.pow 256 i) (Nat.pow 256 j) S m) = x i ^ S * mono x m := by
  have hc : elimCode (Nat.pow 256 i) (Nat.pow 256 j) S m =
      (m - digit m j * 256 ^ j) + (S - digit m j) * 256 ^ i := rfl
  obtain ⟨h1, h2⟩ := mono_sub_units x (digit m j) m rfl
  rw [hc, mono_add_units x (S - digit m j) _ (by rw [h2 i hij]; omega), h1]
  have hS : x i ^ S = x i ^ (S - digit m j) * x i ^ digit m j := by
    rw [← pow_add, Nat.sub_add_cancel hb]
  have hone : (x i * x j) ^ digit m j = 1 := by rw [hx, one_pow]
  rw [hS]
  linear_combination (-(mono x (m - digit m j * 256 ^ j) * x i ^ (S - digit m j))) * hone

theorem eval_elimP {i j S : ℕ} (hij : i ≠ j) (hx : x i * x j = 1) :
    ∀ p : CPoly, elimOk (Nat.pow 256 i) (Nat.pow 256 j) S p = true →
      eval x (elimP (Nat.pow 256 i) (Nat.pow 256 j) S p) = x i ^ S * eval x p := by
  intro p
  induction p with
  | nil => intro _; simp [elimP]
  | cons t p ih =>
    intro h
    have h' : (Nat.ble (digit t.2 j) S && Nat.blt (digit t.2 i + S) 256 &&
        elimOk (Nat.pow 256 i) (Nat.pow 256 j) S p) = true := h
    simp only [Bool.and_eq_true, Nat.ble_eq, Nat.blt_eq] at h'
    obtain ⟨⟨hb, ha⟩, hr⟩ := h'
    show eval x ((t.1, elimCode (Nat.pow 256 i) (Nat.pow 256 j) S t.2) ::
      elimP (Nat.pow 256 i) (Nat.pow 256 j) S p) = _
    rw [eval_cons, eval_cons, ih hr, mono_elimCode x hij hx hb ha]
    ring

theorem eval_lauP {ik iki inu ini a b : ℕ} (hk : ik ≠ iki) (hn : inu ≠ ini) (hxk : x ik * x iki = 1)
    (hxn : x inu * x ini = 1) (p : CPoly) (h : lauOk ik iki inu ini a b p = true) :
    eval x (lauP ik iki inu ini a b p) = x ik ^ a * x inu ^ b * eval x p := by
  have h' : (elimOk (Nat.pow 256 ik) (Nat.pow 256 iki) a p &&
      elimOk (Nat.pow 256 inu) (Nat.pow 256 ini) b (elimP (Nat.pow 256 ik) (Nat.pow 256 iki) a p)) = true := h
  rw [Bool.and_eq_true] at h'
  show eval x (elimP (Nat.pow 256 inu) (Nat.pow 256 ini) b
    (elimP (Nat.pow 256 ik) (Nat.pow 256 iki) a p)) = _
  rw [eval_elimP x hn hxn _ h'.2, eval_elimP x hk hxk _ h'.1]
  ring

theorem eval_insertSortP (p : CPoly) : eval x (insertSortP p) = eval x p := by
  induction p with
  | nil => rfl
  | cons t p ih =>
    show eval x (addAux t (fun ys => ys) (insertSortP p)) = _
    rw [eval_addAux x t (fun ys => ys) 0 (fun zs => by simp), ih, eval_cons]
    ring

theorem lauPairs_sum {ik iki inu ini S T : ℕ} (hk : ik ≠ iki) (hn : inu ≠ ini)
    (hxk : x ik * x iki = 1) (hxn : x inu * x ini = 1) :
    ∀ cs : List ((ℕ × ℕ) × CPoly × CPoly), lauAllOk ik iki inu ini S T cs = true →
      ((lauPairs ik iki inu ini S T cs).map fun c => eval x c.1 * eval x c.2).sum =
        x ik ^ S * x inu ^ T * (cs.map fun c => eval x c.2.1 * eval x c.2.2).sum := by
  intro cs
  induction cs with
  | nil => intro _; simp [lauPairs]
  | cons c cs ih =>
    intro h
    have h' : (Nat.ble c.1.1 S && Nat.ble c.1.2 T && lauOk ik iki inu ini c.1.1 c.1.2 c.2.1 &&
        lauOk ik iki inu ini (S - c.1.1) (T - c.1.2) c.2.2 && lauAllOk ik iki inu ini S T cs) = true := h
    simp only [Bool.and_eq_true, Nat.ble_eq] at h'
    obtain ⟨⟨⟨⟨ha, hb⟩, h1⟩, h2⟩, hr⟩ := h'
    show List.sum (List.map (fun c => eval x c.1 * eval x c.2)
      ((lauP ik iki inu ini c.1.1 c.1.2 c.2.1,
        insertSortP (lauP ik iki inu ini (S - c.1.1) (T - c.1.2) c.2.2)) ::
          lauPairs ik iki inu ini S T cs)) = _
    rw [List.map_cons, List.sum_cons, ih hr, List.map_cons, List.sum_cons, eval_insertSortP,
      eval_lauP x hk hn hxk hxn _ h1, eval_lauP x hk hn hxk hxn _ h2]
    have eS : x ik ^ S = x ik ^ c.1.1 * x ik ^ (S - c.1.1) := by
      rw [← pow_add, Nat.add_sub_cancel' ha]
    have eT : x inu ^ T = x inu ^ c.1.2 * x inu ^ (T - c.1.2) := by
      rw [← pow_add, Nat.add_sub_cancel' hb]
    rw [eS, eT]
    ring

/-- **Soundness of the Laurent check.** Under the guards `x ik x iki = 1` and `x inu x ini = 1`, the
products of the original pairs sum to zero. -/
theorem checkLaurent_sound {ik iki inu ini S T : ℕ} (cs : List ((ℕ × ℕ) × CPoly × CPoly))
    (h : checkLaurent ik iki inu ini S T cs = true) (hk : ik ≠ iki) (hn : inu ≠ ini)
    (hxk : x ik * x iki = 1) (hxn : x inu * x ini = 1) :
    (cs.map fun c => eval x c.2.1 * eval x c.2.2).sum = 0 := by
  have h' : (lauAllOk ik iki inu ini S T cs && checkSum (lauPairs ik iki inu ini S T cs)) = true := h
  rw [Bool.and_eq_true] at h'
  have h0 := checkSum_sound x _ h'.2
  rw [lauPairs_sum x hk hn hxk hxn cs h'.1] at h0
  have e : (x ik * x iki) ^ S * (x inu * x ini) ^ T = 1 := by rw [hxk, hxn, one_pow, one_pow, one_mul]
  calc (cs.map fun c => eval x c.2.1 * eval x c.2.2).sum
      = (x ik * x iki) ^ S * (x inu * x ini) ^ T * (cs.map fun c => eval x c.2.1 * eval x c.2.2).sum := by
        rw [e, one_mul]
    _ = x iki ^ S * x ini ^ T * (x ik ^ S * x inu ^ T * (cs.map fun c => eval x c.2.1 * eval x c.2.2).sum) := by
        ring
    _ = 0 := by rw [h0, mul_zero]

end QS.RowLiftAlt
