module

public import QS.Lib.ChartExpressions
public import QS.Lib.CertSum
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! A row certificate uses an ambient alphabet consisting of chart letters followed by raw
letters. A frozen raw row is substituted by a checked polynomial division identity.
Every cofactor multiplies a relation that vanishes at the specified point. -/

@[expose] public section

namespace QS.Cert.ChartRowCert

noncomputable section

def liftRow (n : ℕ) (p : CPoly) : CPoly := p.map fun t => (t.1,t.2 * 256^n)

theorem mono_lift {A : Type} [CommMonoid A] (x : ℕ → A) (m n : ℕ) :
    mono x (m * 256^n) = mono (fun i => x (n+i)) m := by
  induction n generalizing x with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, ← mul_assoc, ChartCalc.Expr.mono_uncons]
    simp only [Nat.mul_mod_left, pow_zero, one_mul, Nat.mul_div_cancel _ (by decide : 0 < 256)]
    simpa [Nat.succ_add, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using ih (fun i => x (i+1))

theorem eval_lift {A : Type} [CommRing A] (x : ℕ → A) (n : ℕ) (p : CPoly) :
    eval x (liftRow n p) = eval (fun i => x (n+i)) p := by
  simp [eval, liftRow, List.map_map, Function.comp_def, mono_lift]

def divisionCheck (n : ℕ) (L : ℤ) (S : ℕ) (fac : ℤ) (shift : ℕ) (rel : ℕ → CPoly)
    (raw target : CPoly) (cs : List (CPoly × ℕ)) : Bool :=
  checkSum (([(L,S)],liftRow n raw) :: ([(-fac,shift)],target) :: cs.map (fun q => (q.1,rel q.2)))

theorem division_sound {A : Type} [CommRing A] (x : ℕ → A) {n : ℕ} {L fac : ℤ} {S shift : ℕ}
    {rel : ℕ → CPoly} (hr : ∀ j, eval x (rel j) = 0) {raw target : CPoly} {cs : List (CPoly × ℕ)}
    (h : divisionCheck n L S fac shift rel raw target cs = true) :
    L * mono x S * eval (fun i => x (n+i)) raw = fac * mono x shift * eval x target := by
  have e := checkSum_sound x _ h
  have zero : (cs.map fun q => eval x q.1 * eval x (rel q.2)).sum = 0 := by simp [hr]
  simp only [List.map_cons,List.sum_cons,List.map_map,Function.comp_def,zero,eval_cons,eval_nil,
    Int.cast_neg,neg_mul,add_zero,eval_lift] at e
  linear_combination e

end
end QS.Cert.ChartRowCert
