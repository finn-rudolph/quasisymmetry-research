module

public import QS.Proofs.QuarticRigidityHalfSplit
import QS.Lib.CertSum

/-! All support checks in a product or derivative see only the bitwise
union of the codes of each row. Cache those independently of the
coefficient computations, including for rows discarded by truncation. -/

@[expose] public section

namespace QS.Quartic.Ellipse.Half.Split

open QS.Cert PressureInput

noncomputable section

def mark (t : OTab) : OTab :=
  t.map fun a => (a.1, a.2.map fun e => (e.1, [(1,orAll e.2)]))

private theorem or_single (m : ℕ) : orAll [(1,m)] = m := by
  change m ||| 0 = m
  simp

theorem carry_mark {t u s r : OTab} (ht : mark t = s) (hu : mark u = r)
    (h : carry s r = true) : carry t u = true := by
  subst s r
  rcases t with _ | ⟨N,T⟩ <;> rcases u with _ | ⟨M,U⟩ <;> try contradiction
  simpa only [mark, Option.map_some, carry, mulOk, List.all_map, Function.comp_def, or_single]
    using h

def rateOk (rs : List (ℕ × CPoly)) (cs : List ℕ) : OTab → Bool
  | some (_, T) => dOk rs cs T
  | none => false

def rate (rs : List (ℕ × CPoly)) (t : OTab) : OTab :=
  t.map fun a => (a.1, DT rs a.2)

private theorem comps_mark (p : CPoly) (rs : List (ℕ × CPoly)) (i : ℕ) :
    compsOk [(1,orAll p)] rs i = compsOk p rs i := by
  induction rs generalizing i with
  | nil => rfl
  | cons t ts ih =>
    change (Nat.ble i t.1 && noCarry (orAll [(1,orAll p)]) (orAll t.2) &&
      compsOk [(1,orAll p)] ts (Nat.succ t.1)) =
      (Nat.ble i t.1 && noCarry (orAll p) (orAll t.2) && compsOk p ts (Nat.succ t.1))
    rw [or_single, ih]

theorem rate_eq {a b c : OTab} {rs : List (ℕ × CPoly)} {cs : List ℕ}
    (ha : a = b) (hb : mark b = c) (hg : rateOk rs cs c = true) :
    DO rs cs a = rate rs b := by
  subst a c
  rcases b with _ | ⟨N,T⟩
  · contradiction
  have h : dOk rs cs T = true := by
    simpa only [mark, Option.map_some, rateOk, dOk, List.all_map, Function.comp_def,
      or_single, comps_mark] using hg
  simp only [DO, rate, Option.map_some, h, Bool.cond_true]

end

end QS.Quartic.Ellipse.Half.Split
