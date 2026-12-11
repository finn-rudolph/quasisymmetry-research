module

public import QS.Lib.PolynomialCutoff
public import QS.Lib.CertRegularDerivative
import Mathlib.Tactic.Ring

/-! Ordinary iterated derivatives of integral polynomials for a supplied
differential chart. A missing derivative makes the computation fail. -/

@[expose] public section
namespace QS.Cert.JetSubstitution
open Place

noncomputable section

def deriv (ds : List (Option Poly)) (p : CPoly) : Option CPoly := do
  let q ← coeffDerivative [] ds ⟨p,1⟩
  if q.den = 1 then some q.num else none

def jet (ds : List (Option Poly)) (p : CPoly) : ℕ → Option CPoly
  | 0 => some p
  | j+1 => do deriv ds (← jet ds p j)

variable {F : Type} [Field F] [Algebra ℂ F] [CharZero F]

def Motion (δ : Derivation ℂ F F) (x : ℕ → F) (ds : List (Option Poly)) : Prop :=
  (∀ i ≥ ds.length, δ (x i) = 0) ∧
  ∀ i q, ds[i]? = some (some q) → 0 < q.den ∧ δ (x i) = q.value x

theorem jet_spec {δ : Derivation ℂ F F} {x : ℕ → F} {ds : List (Option Poly)}
    (hm : Motion δ x ds) (p : CPoly) (n : ℕ) {q : CPoly} (hq : jet ds p n = some q) :
    eval x q = δ^[n] (eval x p) := by
  induction n generalizing q with
  | zero => cases hq; rfl
  | succ n ih =>
    obtain ⟨v,hv,hq⟩ := Option.bind_eq_some_iff.mp hq
    obtain ⟨w,hw,hq⟩ := Option.bind_eq_some_iff.mp hq
    split at hq
    · rename_i hden
      cases hq
      have he := (coeffDerivative_spec δ x (ps := []) (by simp) (by simp) hm.1 hm.2
        (show 0 < (⟨v,1⟩ : Poly).den from Nat.zero_lt_one) hw).2
      simpa only [Poly.value,hden,Nat.cast_one,div_one,ih hv,Function.iterate_succ_apply'] using he
    · contradiction

end
end QS.Cert.JetSubstitution
