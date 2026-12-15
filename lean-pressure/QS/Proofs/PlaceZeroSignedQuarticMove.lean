module

public import QS.Proofs.PlaceZeroSignedJets
import QS.Lib.CertSum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Substitute the two signed jets and the three profile restrictions
before computing the upper weight of C₄₂. -/

@[expose] public section

namespace QS.PressurePlace.SignedZero.Quartic

open scoped LaurentSeries WithZero
open Cert Rows Face

noncomputable section

open Formula

def plug (σ : ℕ → Formula) : Formula → Formula
  | c z => c z
  | Formula.x i => σ i
  | add a b => add (plug σ a) (plug σ b)
  | mul a b => mul (plug σ a) (plug σ b)

theorem plug_val {E : Type*} [Field E] (z : ℕ → E) (σ : ℕ → Formula) (f : Formula) :
    (plug σ f).val z = f.val (fun i => (σ i).val z) := by
  induction f <;> simp_all only [val, plug]

def special (i : ℕ) :=
  if i = 26 ∨ i = 35 ∨ i = 40 ∨ i = 41 then zeroF
  else if i = 37 then add (mul (c 2) (x 27)) (mul (c (-4)) (x 25)) else x i

def project (i : ℕ) := plug (move (-1)) (plug signedVar (special i))

def validE (P : CPoly) :=
  P.all (fun t => decide (t.2 < 256 ^ 49)) && (substitute project 49 P).safe

def movedE (P : CPoly) := reduce (substitute project 49 P).poly

variable {F : IntermediateField ℂ ℂ⸨X⸩} {k x p Y R q t : F} {h : Curve F k}
  {u : ℕ → ℂ} {v : Valuation F ℤᵐ⁰} {J A : ℂ}

theorem special_eval (hb : u 26 = 0) (hi : u 35 = 0) (ha : 2*u 27-4*u 25-u 37 = 0)
    (hc : u 40 = 0) (hd : u 41 = 0) :
    (fun i => (special i).val (jet h x p Y u)) = jet h x p Y u := by
  funext i
  unfold special
  split
  · rename_i hh
    rcases hh with rfl | rfl | rfl | rfl <;> norm_num [zeroF, val, jet, hb, hi, hc, hd]
  split
  · subst i
    norm_num [val, jet, ← sub_eq_zero.mp ha, map_sub, map_mul, map_ofNat, sub_eq_add_neg]
  rfl

theorem project_zero {P : CPoly} (nk : k ≠ 0) (hn : u 2 * u 3 = 1) (hj : J ^ 2 = -1)
    (hp : R + q = p) (hq : q + q = p - algebraMap ℂ F J * Y)
    (hb : u 26 = 0) (hi : u 35 = 0) (ha : 2*u 27-4*u 25-u 37 = 0)
    (hc : u 40 = 0) (hd : u 41 = 0)
    (ht : t = x - algebraMap ℂ F (-J * u 2) / k ^ 2)
    (hs : validE P = true) (hz : eval (jet h x p Y u) P = 0) :
    eval (inputs h u J t R q) (movedE P) = 0 := by
  have hv := valid_inputs (h := h) (t := t) (R := R) (q := q) nk hn hj
  have he : t = x - ((-1 : ℤ) : F) * algebraMap ℂ F (J * u 2) / k ^ 2 := by
    simp [ht, neg_mul]
  rw [validE, Bool.and_eq_true] at hs
  rw [movedE, reduce_field _ hv.first hv.second hv.sign, eval_poly _ hs.2, val_substitute _ _ hs.1]
  simp only [project, plug_val]
  rw [move_eval he, hp, hq]
  unfold inputs
  rw [signed_jet h x p Y hj u, special_eval hb hi ha hc hd, hz]

end

end QS.PressurePlace.SignedZero.Quartic
